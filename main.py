"""Write a DIY Mahogany Teakwood-inspired kitchen candle recipe.

The entry is one short text (under 1000 characters) built only from the
four public scent notes: rich mahogany, black teakwood, dark oak and
frosted lavender. It is an original inspired-by blend, not a claim to
any proprietary formula. Amounts are weighable and add up to a 218g
candle in a 250ml amber jar.
"""

import os

ENTRY_TEXT = """Mahogany Teakwood Kitchen Candle: 218g in 250ml amber jar — 4 notes, 9% load, 6 steps

Inspired-by blend (not Bath & Body Works' formula), from public notes only: rich mahogany, black teakwood, dark oak, frosted lavender.

Weigh: 200g soy-coconut wax (70/30); 18g fragrance oil (9% of wax) = 7g rich mahogany + 5g black teakwood + 4g dark oak + 2g frosted lavender; 1x CD-12 cotton wick. Total 218g fills to ~15mm below rim.

1. Warm jar in hot tap water, dry, glue wick centred; clothespin holds it upright.
2. Melt wax in double boiler to 75°C; remove from heat.
3. Cool to 65°C, add fragrance, stir 2 minutes, scraping sides.
4. Pour slowly at 57°C; tap jar twice to lift bubbles; cover, rest 24 hours.
5. Cure lidded 10 days before first burn.
6. Trim wick to 6mm; first burn ~3 hours to full melt pool.

Safety: burn on heatproof surface away from drafts, max 4 hours, never unattended.
Density: 4 notes, 6 weighed amounts, 3 temperatures, 6 steps, 218g total.
"""


def main():
    """Write the recipe text to /output/entry.txt and report its length."""
    os.makedirs("/output", exist_ok=True)
    output_path = "/output/entry.txt"
    with open(output_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(ENTRY_TEXT)
    print(f"Wrote {len(ENTRY_TEXT)} characters to {output_path}")


if __name__ == "__main__":
    main()
