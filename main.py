"""Writes the product-photo prompt formula entry to /output/entry.txt."""

import os

TEMPLATE = (
    "TEMPLATE: Studio e-commerce photo of [PRODUCT: name+material+color], "
    "centered, filling 80% of frame. Lighting: [soft softbox, upper left]. "
    "Background: [seamless matte white]. Angle: [45-degree three-quarter]. "
    "Lens: [85mm f/8, tack sharp]. Style: [clean commercial, true color]. "
    "Soft contact shadow, no props, no text, no hands, 1:1."
)

EXAMPLE = (
    "EXAMPLE: Studio e-commerce photo of a matte sage ceramic mug, centered, "
    "filling 80% of frame. Lighting: soft softbox, upper left. Background: "
    "seamless matte white. Angle: 45-degree three-quarter. Lens: 85mm f/8, "
    "tack sharp. Style: clean commercial, true color. Soft contact shadow, "
    "no props, no text, no hands, 1:1."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = TEMPLATE + "\n\n" + EXAMPLE + "\n"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
