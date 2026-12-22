# -*- coding: utf-8 -*-
import os
import sys
from PIL import Image, ImageDraw

def create_image():
    width, height = 1024, 1024
    image = Image.new('RGB', (width, height), (220, 225, 240))
    draw = ImageDraw.Draw(image)

    # Colors
    col_wall = (252, 246, 235)
    col_frame = (220, 200, 180)
    col_sky = (180, 210, 235)
    col_table = (210, 180, 140)
    col_table_edge = (180, 150, 110)
    col_outline = (50, 40, 35)
    
    # Cat colors
    col_cat_base = (140, 95, 60)
    col_cat_stripe = (70, 45, 30)
    col_cat_belly = (220, 200, 180)
    col_cat_inner_ear = (240, 170, 170)
    col_eye_bg = (245, 245, 245)
    col_pupil = (30, 30, 30)
    col_nose = (235, 140, 150)
    
    # Mug and coffee colors
    col_mug_body = (110, 200, 160)
    col_mug_rim = (225, 235, 220)
    col_coffee_inside = (70, 40, 20)
    col_coffee = (90, 50, 25)
    col_dot = (240, 245, 235)
    
    # Shadows
    col_shadow = (175, 155, 135)

    # 1. Background: Warm cream kitchen wall
    draw.rectangle([0, 0, 1024, 680], fill=col_wall)
    
    # Window high up on wall
    draw.rectangle([700, 80, 920, 320], fill=col_sky, outline=col_outline, width=6)
    draw.line([(810, 80), (810, 320)], fill=col_outline, width=6)
    draw.line([(700, 200), (920, 200)], fill=col_outline, width=6)

    # Wooden tabletop band across lower third (y from 680 to 1024)
    draw.rectangle([0, 680, 1024, 1024], fill=col_table)
    draw.rectangle([0, 680, 1024, 710], fill=col_table_edge, outline=col_outline, width=6)

    # Soft shadows under cat and mug
    draw.ellipse([180, 850, 520, 930], fill=col_shadow)
    draw.ellipse([580, 890, 960, 970], fill=col_shadow)

    # 2. Cat Drawing (Left side, large, head center 400, 470, radius 175)
    # Ears (drawn behind head)
    # Left Ear
    draw.polygon([(260, 370), (220, 180), (360, 290)], fill=col_cat_base, outline=col_outline, width=8)
    draw.polygon([(275, 340), (245, 210), (335, 285)], fill=col_cat_inner_ear)
    # Right Ear
    draw.polygon([(460, 350), (500, 170), (530, 300)], fill=col_cat_base, outline=col_outline, width=8)
    draw.polygon([(470, 325), (490, 200), (510, 285)], fill=col_cat_inner_ear)

    # Tail curled around base/left only
    draw.arc([150, 750, 320, 900], start=90, end=270, fill=col_cat_base, width=35)
    # Orange/dark band on tail
    draw.arc([165, 765, 305, 885], start=120, end=240, fill=col_cat_stripe, width=20)

    # Cat Body
    draw.ellipse([220, 520, 520, 900], fill=col_cat_base, outline=col_outline, width=8)
    # Lighter belly
    draw.ellipse([280, 620, 460, 880], fill=col_cat_belly)

    # Cat Head
    draw.ellipse([225, 295, 575, 645], fill=col_cat_base, outline=col_outline, width=8)
    
    # Head stripes
    draw.line([(380, 310), (360, 350)], fill=col_cat_stripe, width=8)
    draw.line([(420, 310), (440, 350)], fill=col_cat_stripe, width=8)

    # Huge wide innocent eyes (white with pupils offset up-left + highlights)
    # Left Eye
    draw.ellipse([290, 400, 380, 510], fill=col_eye_bg, outline=col_outline, width=6)
    draw.ellipse([315, 420, 365, 480], fill=col_pupil)
    draw.ellipse([325, 430, 340, 445], fill=(255, 255, 255))
    # Right Eye
    draw.ellipse([410, 400, 500, 510], fill=col_eye_bg, outline=col_outline, width=6)
    draw.ellipse([435, 420, 485, 480], fill=col_pupil)
    draw.ellipse([445, 430, 460, 445], fill=(255, 255, 255))

    # Pink oval nose (44x30) at (400, 470)
    draw.ellipse([378, 455, 422, 485], fill=col_nose, outline=col_outline, width=4)
    
    # Flat deadpan mouth
    draw.line([(400, 485), (400, 515)], fill=col_outline, width=4)
    draw.line([(370, 515), (430, 515)], fill=col_outline, width=4)

    # Whiskers fanning diagonally
    draw.line([(290, 475), (180, 450)], fill=col_outline, width=3)
    draw.line([(290, 495), (170, 490)], fill=col_outline, width=3)
    draw.line([(290, 515), (180, 530)], fill=col_outline, width=3)
    draw.line([(510, 475), (620, 450)], fill=col_outline, width=3)
    draw.line([(510, 495), (630, 490)], fill=col_outline, width=3)
    draw.line([(510, 515), (620, 530)], fill=col_outline, width=3)

    # Paws neat at bottom
    draw.ellipse([270, 830, 340, 900], fill=col_cat_base, outline=col_outline, width=6)
    draw.ellipse([390, 830, 460, 900], fill=col_cat_base, outline=col_outline, width=6)
    
    # One paw raised with coffee droplet
    draw.polygon([(440, 750), (490, 700), (510, 760), (450, 780)], fill=col_cat_base, outline=col_outline, width=6)
    # Coffee droplet on raised paw
    draw.ellipse([480, 680, 498, 702], fill=col_coffee, outline=col_outline, width=3)

    # 3. Mug Drawing (Right side, teal rounded-rect body x 670-930 y 650-815, pale mouth ellipse x 630-700 y 645-820)
    # Handle arc on top near right end (drawn behind or integrated)
    draw.arc([880, 680, 960, 785], start=270, end=90, fill=col_outline, width=12)
    draw.arc([890, 690, 950, 775], start=270, end=90, fill=col_mug_body, width=8)

    # Mug Body (rounded rect approximation using rectangle + circles)
    draw.rounded_rectangle([670, 650, 930, 815], radius=40, fill=col_mug_body, outline=col_outline, width=8)

    # White polka dots on mug
    dot_coords = [(720, 690), (780, 730), (740, 780), (830, 680), (860, 750), (800, 790)]
    for dx, dy in dot_coords:
        draw.ellipse([dx, dy, dx+30, dy+30], fill=col_dot)

    # Pale mouth ellipse drawn AFTER body with dark coffee inside
    draw.ellipse([630, 645, 700, 820], fill=col_coffee_inside, outline=col_outline, width=8)
    draw.ellipse([645, 665, 685, 800], fill=col_coffee_inside)
    # Mug rim lip highlight
    draw.arc([630, 645, 700, 820], start=270, end=90, fill=col_mug_rim, width=6)

    # 4. Coffee Spill and Puddle
    # Thick brown stream from mouth to glossy puddle ellipse x 570-960 y 835-930
    stream_polygon = [
        (670, 720),
        (570, 850),
        (630, 880),
        (700, 790)
    ]
    draw.polygon(stream_polygon, fill=col_coffee, outline=col_outline)

    # Connects to base of cat's tail (touches around x=320, y=830)
    draw.polygon([(570, 850), (320, 830), (340, 880), (600, 900)], fill=col_coffee)

    # Glossy puddle ellipse x 570-960 y 835-930
    draw.ellipse([570, 835, 960, 930], fill=col_coffee, outline=col_outline, width=8)
    # Inner gloss highlight on puddle
    draw.ellipse([620, 855, 850, 885], fill=(120, 70, 35))

    # Splash droplets
    draw.ellipse([520, 880, 545, 905], fill=col_coffee, outline=col_outline, width=3)
    draw.ellipse([540, 820, 560, 840], fill=col_coffee, outline=col_outline, width=3)
    draw.ellipse([920, 825, 945, 850], fill=col_coffee, outline=col_outline, width=3)

    # Two pale steam curls above mug
    draw.arc([650, 530, 710, 630], start=0, end=180, fill=(240, 235, 225), width=5)
    draw.arc([680, 480, 740, 580], start=180, end=360, fill=(240, 235, 225), width=5)

    # Validate size
    if image.size != (1024, 1024):
        raise ValueError(f"Invalid image size: {image.size}")

    # Output handling
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(output_dir, exist_ok=True)
    output_path = f"{output_dir}/entry.png"
    
    image.save(output_path, 'PNG')
    
    # Best-effort also write /output/entry.png when dir is not /output
    if output_dir != '/output':
        try:
            os.makedirs('/output', exist_ok=True)
            image.save('/output/entry.png', 'PNG')
        except Exception:
            pass

    file_size = os.path.getsize(output_path)
    print(f"{output_path} {file_size}")

if __name__ == '__main__':
    create_image()
