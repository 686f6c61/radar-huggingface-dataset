# Enpeai/rubik-ai-15m

## Resumen

RubikAI-ResNet-15M es una red neuronal de política y valor (policy-value ResNet) de 15,04 millones de parámetros desarrollada por Enpeai, entrenada desde cero para resolver el cubo de Rubik 3x3x3 mediante búsqueda Batch-Weighted A* (BWAS). No es un modelo de lenguaje: se trata de un modelo de aprendizaje por refuerzo especializado en un dominio concreto, con una entrada de 288 dimensiones (codificación one-hot del estado del cubo) y dos cabezas de salida (política sobre 18 movimientos HTM y estimación de distancia restante).

Su relevancia radica en la eficiencia del entrenamiento: 275 millones de estados (250M supervisados más 25M de RL mediante iteración autodidacta, ADI) en una única GPU NVIDIA Tesla T4 durante aproximadamente 123,55 minutos. Con ese presupuesto consigue tasas de resolución del 95 % en profundidades de 20 movimientos y del 85 % en profundidad 30, con una media de 19,76 movimientos, lo que lo sitúa como una alternativa ligera y reproducible frente a solvers académicos que emplean entre 8 y 52 mil millones de estados.

La arquitectura es un ResNet de tipo MLP (no convolucional ni transformer): un stem lineal de 288 a 1024 dimensiones, 7 bloques residuales con LayerNorm y GELU, y cabezas lineales de política (18 salidas) y valor (1 salida). Se distribuye en formato safetensors bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet MLP (policy-value): stem Linear(288→1024) + LayerNorm + GELU, 7 bloques residuales de 1024 dimensiones, cabezas lineales de política (18) y valor (1) |
| Parametros totales | 15,04 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; entrada de 288 dimensiones por estado) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | La model card declara 28 idiomas (multilingual, en, tr, de, fr, es, pt, it, ru, zh, ja, ko, ar, hi, nl, pl, sv, id, vi, th, uk, fa, he, el, cs, ro, hu, fi, da, no), pero el modelo no procesa texto: es un solver de cubo de Rubik |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,1 GB, librería PyTorch) |

## Arquitectura y entrenamiento

El modelo es un ResNet de perceptrones multicapa con 288 entradas (codificación one-hot del estado del cubo 3x3x3), dimensión oculta de 1024, 7 bloques residuales con LayerNorm y activación GELU, y dos cabezas: una política de 18 logits (los 18 movimientos HTM) y una cabeza de valor que estima la distancia restante al estado resuelto. El forward devuelve logits de política y la distancia estimada, que es lo que consume la búsqueda BWAS como heurística.

El entrenamiento combina 250 millones de estados supervisados con 25 millones de estados generados mediante iteración autodidacta (ADI, *Autodidactic Iteration*) con refuerzo, totalizando 275 millones de estados. Todo el proceso se ejecutó en una sola NVIDIA Tesla T4 en aproximadamente 123,55 minutos. La innovación principal es el uso de BWAS (Batch-Weighted A*) con un presupuesto de expansión de 80.000 nodos, que permite resolver instancias de profundidad 30 en torno a 4 segundos con un modelo de solo 15M de parámetros.

## Capacidades

- Predicción de política: distribución de probabilidad sobre los 18 movimientos HTM del cubo 3x3x3.
- Estimación de valor: distancia estimada en movimientos hasta el estado resuelto.
- Resolución de cubos de Rubik 3x3x3 integrada en búsqueda BWAS (no resuelve por sí solo sin búsqueda).
- Resolución de instancias de profundidad 5 a 30 con tasas del 100 % (d=5, 10, 12) al 85 % (d=30).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso en lenguaje natural ni capacidades multimodales.
- No procesa texto ni imágenes: la entrada es exclusivamente el vector one-hot de 288 dimensiones del estado del cubo.

## Casos de uso

- Resolución de cubos de Rubik en aplicaciones educativas: integrar el modelo con BWAS en una app o web que muestre la secuencia de movimientos óptima o casi óptima para un cubo desordenado, aprovechando que resuelve profundidades de hasta 20 movimientos en menos de 4 segundos.
- Benchmark de algoritmos de búsqueda: usar el modelo como heurística de referencia para comparar BWAS frente a A* clásico, beam search o MCTS en el dominio del cubo, con presupuestos de expansión controlados (80.000 nodos).
- Investigación en iteración autodidacta (ADI): reproducir el pipeline de entrenamiento en una sola GPU T4 en unas 2 horas para estudiar el efecto del número de estados supervisados frente a los de RL en la calidad de la heurística.
- Generación de datos sintéticos de entrenamiento: emplear el modelo para etiquetar estados del cubo con distancia estimada y política, y así ampliar datasets supervisados para otros solvers.
- Demostraciones y visualizaciones 3D: el repositorio incluye `replay.mp4` con una resolución de 12 movimientos HTM animada en 3D, útil para ilustrar el espacio de acciones de 18 movimientos en docencia o divulgación.
- Sistemas embebidos o de bajo coste: al ocupar 0,1 GB y requerir poca VRAM, el modelo puede desplegarse en CPU o en GPUs consumer para resolver cubos en tiempo real dentro de un robot físico o una Raspberry Pi con aceleración opcional.

## Benchmarks y rendimiento

Resultados de BWAS con `max_expanded=80.000` y 20 cubos por profundidad:

| Profundidad | Resueltos | Tasa | Media de movimientos (HTM) | Tiempo medio |
|---|---|---|---|---|
| 5 | 20/20 | 100,0 % | 4,80 | 0,07 s |
| 10 | 20/20 | 100,0 % | 9,35 | 0,21 s |
| 12 | 20/20 | 100,0 % | 11,40 | 0,41 s |
| 15 | 19/20 | 95,0 % | 16,89 | 2,36 s |
| 18 | 19/20 | 95,0 % | 19,00 | 3,83 s |
| 20 | 19/20 | 95,0 % | 19,42 | 3,98 s |
| 30 | 17/20 | 85,0 % | 19,76 | 4,10 s |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (15,04M parámetros ≈ 60 MB de pesos más buffers de búsqueda BWAS); el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento se realizó en una NVIDIA Tesla T4. Funciona en CPU sin problema para inferencia puntual.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, GTX 1650, etc.) y en CPU.
- Opciones de despliegue: PyTorch con safetensors y huggingface_hub (script de ejemplo en `example_usage.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: en BWAS con 80.000 expansiones, entre 0,07 s (profundidad 5) y 4,10 s (profundidad 30) por cubo en el entorno de evaluación del autor; no se especifica el hardware exacto de esas mediciones más allá de la T4 usada en entrenamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Estados de entrenamiento | Rendimiento | Configuración |
|---|---|---|---|---|
| RubikAI-15M (este repo) | 15,0 M | 275 M | 95 % (d=20), 85 % (d=30), media 19,76 movimientos | HTM, 20 cubos/profundidad, 1x T4 |
| DeepCubeA (2019) | 14,7 M | 10 B | 100 % resueltos, 60,3 % óptimos (media 21,50) | QTM, 1.000 estados |
| EfficientCube (2023) | 14,7 M | 52 B | 69,6 % óptimos (media 21,26) | QTM, 1.000 estados, W=2^18 |
| Cayley/Schreier ML (2025) | 4,0 M | 8 B | 98,4 % óptimos (single: 97,3 %) | QTM, 1.000 estados, W=2^24 |
| FrugalCube (2026) | 3,9 M | Auto-supervisado | Beam search eficiente en cómputo | Búsqueda dual + perímetro |

La comparativa no es directa: los modelos académicos usan QTM y métricas de optimalidad sobre 1.000 estados, mientras que RubikAI-15M usa HTM y evalúa tasas de resolución con 20 cubos por profundidad. El autor reconoce explícitamente que no supera a los solvers académicos de 8B–52B estados.

## Limitaciones y advertencias

- No supera a los solvers académicos entrenados con 8 a 52 mil millones de estados; su ventaja es el coste de entrenamiento (una T4, ~2 horas), no la optimalidad.
- La evaluación se hizo sobre 20 cubos aleatorios por profundidad y sin comprobación con un solver óptimo, por lo que las medias de movimientos no garantizan optimalidad.
- El modelo no resuelve por sí solo: necesita un bucle de búsqueda BWAS externo; la política y el valor son solo la heurística.
- La model card declara 28 idiomas en los metadatos, pero el modelo no procesa texto ni tiene capacidades lingüísticas; esos campos son metadatos de plantilla y no deben interpretarse como multilingüismo real.
- No hay información sobre sesgos, alucinación o robustez fuera de la distribución de estados de cubo 3x3x3.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, sin restricciones adicionales conocidas.
- No se documentan cuantizaciones ni formatos alternativos (GGUF, ONNX); el único formato publicado es safetensors para PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/Enpeai/rubik-ai-15m
- DeepCubeA (paper): https://deepcube.igb.uci.edu/static/files/SolvingTheRubiksCubeWithDeepReinforcementLearningAndSearch_Final.pdf
- EfficientCube (repositorio): https://github.com/kyo-takano/efficientcube
- Cayley/Schreier ML (paper): https://arxiv.org/html/2502.13266v1
- FrugalCube (paper): https://arxiv.org/html/2612.07292v1
