#!/usr/bin/env python3
"""Write one complete fried rice recipe to /output/entry.txt."""

import os

RECIPE = """BROWN-BUTTER MISO FRIED RICE, CRISPY CRUST - serves 2; 2 cups (400 g) day-old rice.

SAUCE: 1 tbsp miso, 1 tbsp soy, 1 tsp rice vinegar, 1 tsp honey, 1 tsp sesame oil. PROTEIN: 150 g chicken thigh, diced 1 cm. VEG: 80 g peas, 2 spring onions. EGG: 2. AROMATICS: 3 garlic cloves, 1 tbsp ginger, 1 tsp chilli flakes.

1. High heat: 1 tbsp butter till nutty, 30 sec. Sear chicken 2 min, stir 1 min, remove.
2. 1 tbsp butter; fry garlic, ginger, chilli 20 sec.
3. Add rice, press flat, leave alone 2 min - the upgrade: a golden crackling crust, paella-style.
4. Sauce round the edges; toss 1 min, breaking the crust in.
5. Push aside, scramble eggs 30 sec, fold in peas, chicken; toss 1 min. Scatter spring onions.

VARIATIONS: 150 g prawns + 2 tbsp kimchi for the chicken. Or 150 g shiitake, seared hard.

TIPS: (1) Fridge-cold day-old rice only - fresh rice clumps. (2) Wok screaming hot, never crowded; cook in two batches. (3) Don't touch the rice for 2 min - the crust is where the smoke lives.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE)
