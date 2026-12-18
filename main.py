"""Kitchen Perfumery: an original inspired-by Black Opium recipe entry.

Writes one beginner DIY perfume recipe (at most 1000 characters) to
/output/entry.txt. The recipe is an original interpretation of publicly
known notes, not the branded product's formula.
"""

from pathlib import Path

# Fragrance materials in grams. Every amount is a multiple of 0.1 g so it
# can be weighed on an ordinary kitchen scale.
OIL_GRAMS = {
    "vanilla oleoresin/absolute": 0.4,
    "black coffee CO2 extract/absolute": 0.3,
    "jasmine absolute/oil": 0.3,
    "orange blossom absolute": 0.2,
    "pear accord (skin-safe fragrance oil)": 0.2,
    "patchouli oil": 0.2,
    "pink pepper oil": 0.1,
    "cedarwood oil": 0.1,
}
ALCOHOL_GRAMS = 8.2

ENTRY = """Inspired-by Black Opium - original recipe, not the branded formula (10.0g batch)
Use skin-safe materials; weigh on a 0.1g kitchen scale:
Vanilla oleoresin/absolute 0.4g
Black coffee CO2 extract/absolute 0.3g
Jasmine absolute/oil 0.3g
Orange blossom absolute 0.2g
Pear accord (skin-safe fragrance oil) 0.2g
Patchouli oil 0.2g
Pink pepper oil 0.1g
Cedarwood oil 0.1g
Oils total 1.8g; perfumer's alcohol (perfumery ethanol) 8.2g; total 10.0g (about 18% EDP).
Method: put a 10ml spray bottle on the scale, tare between additions. Add base first: patchouli, cedarwood, vanilla, black coffee. Then white-flower heart: jasmine, orange blossom. Then pear, pink pepper. Add alcohol, cap, shake 30 seconds.
Macerate/cure 14 days in a dark cupboard, shake daily the first week; black coffee-vanilla deepens, edges soften.
Safety: patch-test 1 spray on inner elbow, wait 24 hours; stop if red/itchy. Flammable: keep from flames, heat, eyes. External use only."""


def main() -> None:
    oil_total = round(sum(OIL_GRAMS.values()), 10)
    assert oil_total == 1.8, oil_total
    assert round(oil_total + ALCOHOL_GRAMS, 10) == 10.0
    assert all(round(g * 10) == g * 10 for g in OIL_GRAMS.values())
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip()

    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    # Read back: exact text, UTF-8, no trailing newline added.
    assert out.read_text(encoding="utf-8") == ENTRY
    assert not ENTRY.endswith("\n")


if __name__ == "__main__":
    main()
