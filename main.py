"""One-line pancake recipe.

Trick choice: brown butter. Whipped egg whites make taller cakes but eat
characters and add a separation step; lemon plus soda is a nice acid/base
pairing but the soda dose is fiddly. Brown butter is three words, plausible,
and gives a memorable nutty flavour a stranger can actually execute.

Five required pieces, in cooking order:
1. flour-to-liquid ratio as real amounts (250g flour to 300ml milk,
   a thick batter that holds its shape instead of spreading thin),
2. leavening (3 tsp baking powder = 1 tbsp for 250g flour, the standard
   dose for real lift; no extra acid needed),
3. rest time (10 minutes, hydrates the flour and relaxes lumps),
4. pan heat (medium heat),
5. bubble flip cue (flip when bubbles pop and edges set).
The brown-butter trick sits inside the wet ingredients so the sentence
never breaks stride, and "just lumpy" guards against overmixing.
"""

import os

LINE = (
    "Mix 250g flour, 3 tsp baking powder, ½ tsp salt, 2 tbsp sugar, "
    "300ml milk, 2 eggs, 40g brown butter till just lumpy; rest 10 min, "
    "cook on medium heat, flip when bubbles pop and edges set—"
    "tall, tender."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line length {len(LINE)} outside 1-200"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
        os.chmod("./entry.txt", 0o644)
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
