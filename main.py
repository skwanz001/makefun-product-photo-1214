"""Writes the product-photo prompt formula entry to /output/entry.txt."""

import os

TEMPLATE = (
    "Swap two brackets, your whole catalog matches.\n"
    'TEMPLATE: "Photorealistic studio e-commerce photo of [product], '
    "label facing camera, text '[label]' sharp and legible, centered, "
    "filling 80% of frame, three-quarter view at 45\u00b0, eye-level, "
    "85mm lens, f/8, deep focus. Seamless warm-white sweep, soft shadow "
    "beneath. One large softbox 45\u00b0 left, white bounce card right, "
    "no harsh reflections. True colors, clean minimal catalog style, "
    "square crop, generous margins, one familiar scale cue beside it. "
    "Negative: no people, props, clutter, warped label, extra text, "
    'duplicates, blur."'
)


EXAMPLE = (
    "EXAMPLE: same prompt with [product]=matte amber-glass soy candle, "
    "[label]=CEDAR No.4 \u2014 candle centered on warm-white sweep, "
    "softbox glow left, label crisp."
)


def main():
    text = TEMPLATE + "\n" + EXAMPLE + "\n"
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
