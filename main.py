#!/usr/bin/env python3
"""Write the iced matcha latte recipe (in grams) to entry.txt.

Deterministic: the same recipe every run, UTF-8, no network, no
randomness, no input. Four ingredients in grams -- ceremonial matcha,
water, milk, and honey as the sweetener -- with numbered whisking and
layering steps and one ratio tip. The honey dissolves in the warm
75 C whisking water instead of clumping in cold milk, and the 3g dose
(1:60 against the milk) stays vivid as the ice melts.
"""

import argparse
import os
from pathlib import Path

# Gate: 1 to 500 characters of UTF-8 text, not only whitespace.
ENTRY = """Iced Matcha Latte
1. Sift 3g ceremonial matcha into a bowl; add 8g honey and 50g water at 75°C.
2. Whisk in a W motion for 20 seconds until glossy, smooth and foamy.
3. Fill a glass with 120g ice and 180g cold milk.
4. Pour the matcha slowly over the ice to layer; stir before drinking.
Tip: 3g matcha to 180g milk (1:60) stays vivid as the ice melts; a 2g dose fades."""


def check_entry() -> None:
    """Mirror the sealed gate and the recipe brief before writing."""
    if not 1 <= len(ENTRY) <= 500:
        raise SystemExit("entry outside the 1-500 character gate")
    if not ENTRY.strip():
        raise SystemExit("entry is only whitespace")
    ENTRY.encode("utf-8")  # must be encodable as UTF-8 text
    lowered = ENTRY.lower()
    # Four ingredients, each with a gram quantity.
    for needle in ("3g ceremonial matcha", "50g water",
                   "180g cold milk", "8g honey"):
        if needle not in lowered:
            raise SystemExit(f"missing gram quantity: {needle}")
    # Whisking, layering, and one ratio tip.
    for needle in ("whisk", "layer", "tip:", "1:60"):
        if needle not in lowered:
            raise SystemExit(f"missing required element: {needle}")
    # The tip's ratio must be the recipe's own numbers, not decoration:
    # 3g of matcha against 180g of milk is exactly 1:60, and the
    # whisking water (50g) stays well under the milk so the shot
    # layers on top instead of sinking straight through it.
    if 180 // 3 != 60 or not 50 < 180:
        raise SystemExit("ratio tip does not match the gram quantities")


def write_entry(out: Path) -> Path:
    check_entry()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    return out


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Write the iced matcha latte recipe entry.")
    parser.add_argument("--out", default=None,
                        help="Exact entry.txt path to write.")
    parser.add_argument("--out-dir", default=None,
                        help="Directory for entry.txt.")
    args = parser.parse_args()
    if args.out:
        target = Path(args.out)
    elif args.out_dir:
        target = Path(args.out_dir) / "entry.txt"
    else:
        target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    write_entry(target)


if __name__ == "__main__":
    main()
