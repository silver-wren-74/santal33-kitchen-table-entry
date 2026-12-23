"""Santal 33 at the Kitchen Table: a beginner's 100 g perfume recipe.

Writes the recipe text to /output/entry.txt. The gram amounts are kept
as data so the batch total is verified before anything is written.
"""

import os

# (ingredient, grams) for one 100 gram batch, heaviest first.
INGREDIENTS = [
    ("perfumer's alcohol (96% ethanol)", 80.5),
    ("sandalwood oil", 7.0),
    ("ambroxan crystals (ambrox)", 3.5),
    ("Virginia cedarwood oil (cedar)", 2.2),
    ("orris (iris) extract", 2.0),
    ("leather accord oil", 1.8),
    ("cypriol oil (papyrus)", 1.2),
    ("beta-ionone (violet)", 1.0),
    ("cardamom oil", 0.8),
]

HEADER = "Santal 33 at the Kitchen Table (100 g batch, about 20% parfum strength)"
FOOTER = (
    "Expect creamy sandalwood and powdery iris over dry cedar, papyrus "
    "and leather, with cardamom sparkle on top.\n"
    "Make it: weigh everything on a 0.1 g kitchen scale into a clean glass "
    "bottle, alcohol last. Cap and shake 30 seconds; if ambroxan crystals "
    "linger, stand the bottle in warm water and shake again. Macerate "
    "(cure) in a cool dark cupboard for 4 weeks, shaking gently once a "
    "week, then decant into a spray bottle.\n"
    "Safety: before first wear, patch-test - dab a little on your inner "
    "elbow, wait 24 hours, and do not use it if skin reddens or itches. "
    "Keep away from flames, eyes and broken skin."
)


def recipe_text() -> str:
    total = round(sum(grams for _, grams in INGREDIENTS), 1)
    assert total == 100.0, f"batch must total 100.0 g, got {total}"
    lines = [HEADER]
    lines += [f"- {name}: {grams:.1f} g" for name, grams in INGREDIENTS]
    lines.append("Total: 100.0 g")
    lines.append(FOOTER)
    return "\n".join(lines)


def main() -> None:
    text = recipe_text()
    assert 1 <= len(text) <= 1000, f"entry must be 1-1000 chars, got {len(text)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
