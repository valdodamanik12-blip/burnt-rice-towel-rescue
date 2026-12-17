"""Write a three-step burnt-rice rescue to the output directory."""

import os

# Order matters: never stir (that mixes char through everything),
# lift only the clean top layer, absorb the smell under a damp
# towel instead of re-steaming, then fluff gently so grains stay
# separate rather than crushed.
ENTRY = (
    "1. Off heat, don't stir. Spoon top rice into a clean bowl, "
    "leaving scorched bottom and layer above it.\n"
    "2. Cover with a damp towel 5 minutes to absorb burnt "
    "smell without steaming rice mushy.\n"
    "3. Fluff gently with a spoon; air 2 minutes if smell "
    "lingers, then serve."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
