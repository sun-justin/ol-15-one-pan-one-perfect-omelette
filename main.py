#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — writes the entry to /output/entry.txt."""

import os

ENTRY = """THE GOLDEN 3-EGG OMELETTE (serves 1, 6 minutes)
Whisk 3 large eggs, 1 tbsp cold water, 1/4 tsp salt and a pinch of white pepper until just blended, 20 seconds - no foam.
Melt 1 tbsp butter in an 8-inch nonstick pan over medium heat until it foams and smells nutty, about 1 minute.
Pour in the eggs; stir gently with a spatula for 20 seconds, then let set 30 seconds.
Scatter 2 tbsp grated Gruyere and 1 tbsp chopped chives over one half; fold in half and slide onto a warm plate, seam down, golden and just set.
VARIATIONS: (1) Smoky Spanish - swap the cheese for 2 tbsp diced chorizo and a pinch of smoked paprika. (2) Garden Green - wilt 2 tbsp spinach in the butter first, then add crumbled feta and lemon zest.
TIPS: (1) Cold water, not milk, keeps it fluffy. (2) Pull the pan off the heat 10 seconds early - residual heat finishes it, so it never overcooks. (3) If the butter browns past golden, wipe the pan and start over - scorched butter makes rubbery eggs."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
