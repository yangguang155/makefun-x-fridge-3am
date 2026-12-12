# -*- coding: utf-8 -*-
"""make.fun entry: One Image: The Fridge at 3 A.M.
Slug: u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d
Pure-stdlib program that draws one PNG: inside a fridge at 3 a.m., the
leftovers hold a secret meeting around a pickle-jar table while the milk
stands guard and the cake pretends it was never touched.
Writes /output/entry.png (800x600).
"""
# A small scene renderer for the universal 3 a.m. fridge stare.
# It draws the quiet glow, the leftovers, and the decision that never quite happens.
import os, struct, zlib

W, H = 800, 600
px = bytearray(W * H * 3)

def set_px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i+3] = bytes(c)

def rect(x0, y0, x1, y1, c):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            set_px(x, y, c)

def circle(cx, cy, r, c):
    for y in range(cy - r, cy + r + 1):
        for x in range(cx - r, cx + r + 1):
            if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                set_px(x, y, c)

def ellipse(cx, cy, rx, ry, c):
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                set_px(x, y, c)

def eyes(cx, cy, gap=14, r=5, look=0):
    circle(cx - gap, cy, r + 3, (255, 255, 255))
    circle(cx + gap, cy, r + 3, (255, 255, 255))
    circle(cx - gap + look, cy, r, (30, 30, 40))
    circle(cx + gap + look, cy, r, (30, 30, 40))

def draw():
    # dark kitchen around an open, glowing fridge
    rect(0, 0, W, H, (18, 22, 44))
    rect(110, 30, 690, 575, (210, 225, 235))          # fridge shell
    rect(135, 55, 665, 550, (240, 248, 252))          # lit interior
    rect(135, 55, 665, 95, (255, 240, 170))           # warm light strip
    circle(400, 75, 16, (255, 210, 80))
    # shelves
    for sy in (235, 385, 530):
        rect(145, sy, 655, sy + 12, (170, 195, 210))
    # milk standing guard, top-left, with a stern look
    rect(185, 120, 255, 235, (250, 250, 250))
    rect(185, 120, 255, 150, (70, 130, 220))
    rect(205, 95, 235, 122, (250, 250, 250))
    eyes(220, 185, look=4)
    rect(205, 212, 235, 217, (30, 30, 40))
    # cake pretending it was never touched: one slice clearly missing
    ellipse(520, 215, 95, 26, (190, 200, 215))
    rect(445, 150, 595, 212, (245, 200, 215))
    rect(445, 150, 595, 172, (255, 240, 245))
    rect(540, 150, 595, 212, (240, 248, 252))          # the missing slice
    circle(480, 140, 13, (210, 40, 60))
    circle(520, 140, 13, (210, 40, 60))
    eyes(492, 192, look=-5)                            # shifty eyes
    # middle shelf: leftovers' secret meeting around a pickle jar
    rect(370, 300, 440, 385, (120, 180, 90))           # pickle jar table
    rect(370, 300, 440, 318, (90, 140, 65))
    for gx, gy in ((390, 345), (420, 360), (405, 330)):
        ellipse(gx, gy, 10, 18, (70, 150, 60))
    # noodle bowl conspirator (left)
    ellipse(255, 360, 70, 30, (230, 90, 70))
    ellipse(255, 345, 62, 20, (250, 220, 150))
    for nx in range(215, 300, 14):
        circle(nx, 338, 9, (245, 205, 110))
    eyes(255, 322, look=5)
    # roast chicken conspirator (right)
    ellipse(560, 345, 72, 42, (205, 130, 70))
    circle(615, 310, 24, (215, 145, 85))
    circle(640, 300, 10, (240, 220, 190))
    eyes(560, 330, look=-5)
    # cheese wedge whispering (far left)
    for i in range(70):
        rect(165, 385 - i, 165 + i, 386 - i, (250, 205, 80))
    circle(190, 368, 7, (225, 175, 55))
    circle(210, 378, 5, (225, 175, 55))
    eyes(195, 355, look=4)
    # bottom shelf: sleepy egg carton audience + a tomato lookout
    rect(190, 470, 360, 530, (215, 195, 170))
    for ex in (225, 275, 325):
        ellipse(ex, 468, 24, 30, (252, 248, 240))
        eyes(ex, 462, gap=9, r=3)
    circle(560, 485, 42, (220, 55, 45))
    rect(548, 438, 572, 452, (70, 160, 80))
    eyes(560, 478, look=0)
    # cold mist at the bottom
    for mx in range(160, 650, 46):
        ellipse(mx, 545, 42, 12, (225, 240, 248))

def write_png(path):
    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))
    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff)
    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(png)
    return len(png)

# Entry point: open the fridge door and render the scene as-is.
def main():
    draw()
    os.makedirs("/output", exist_ok=True)
    n = write_png("/output/entry.png")
    print(f"wrote /output/entry.png {W}x{H} {n} bytes")

if __name__ == "__main__":
    main()
