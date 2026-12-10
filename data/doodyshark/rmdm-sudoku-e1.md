# DoodyShark/rmdm-sudoku-e1

## Resumen

R-MDM Sudoku 9×9 (experimento E1) es un conjunto de modelos de difusión enmascarada recursiva (recursive masked diffusion models) entrenados específicamente para resolver puzles de Sudoku de 9×9. Lo desarrolla el usuario DoodyShark en el contexto de un proyecto de la asignatura Deep Learning de la ETH, y reimplementa el setup del artículo "Recursive Scaling in Masked Diffusion Models" (Carballo-Castro et al., arXiv 2606.18022). El objetivo del experimento E1 es comprobar si el número de bucles (loops) que una celda necesita hasta que su predicción se vuelve correcta sigue la profundidad de propagación de dicha celda.

El modelo principal es un transformer con bloques de 6 capas (dimensión 384, 6 cabezas) con atención completa y pérdida calculada en cada bucle, con un esquema de bucles que decae linealmente de 10 a 1 durante el entrenamiento. Se entrenó durante 10 épocas (281.940 pasos) con batch de 64 sobre una única RTX 5060 Ti, optimizador AdamW con lr 3e-4, 2000 pasos de warmup y decaimiento coseno. El repositorio incluye tres variantes (main, c2, c1), de las cuales solo main y c2 son utilizables.

Es relevante como artefacto de investigación: demuestra que la difusión enmascarada con bucles recursivos puede resolver Sudoku 9×9 con alta tasa de acierto (hasta 99,0% con 10 pasos de denoising) en hardware de consumo, y aporta evidencia preliminar sobre la correlación entre profundidad de propagación y bucles necesarios. No es un modelo de propósito general: es un solver especializado de Sudoku.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con difusión enmascarada recursiva (looped transformer); bloque de 6 capas, d=384, 6 cabezas, atención completa |
| Parametros totales | no disponible (repo de 0,8 GB; el checkpoint main es un state_dict en model.pt) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de Sudoku 9×9, 81 celdas) |
| Tipos de cuantizacion | no disponible (solo pesos en PyTorch, model.pt) |
| Idiomas soportados | no aplica (tarea simbólica de Sudoku) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch state_dict (.pt) con claves `args`, `model` y, en snapshots, `step` |

## Arquitectura y entrenamiento

La arquitectura es un transformer con difusión enmascarada recursiva: el modelo aplica un bloque de 6 capas de forma iterada (loops) sobre las 81 celdas del tablero, con atención completa entre todas las celdas. La pérdida se calcula en cada bucle durante el entrenamiento. El número de bucles por paso de entrenamiento decae linealmente a lo largo del entrenamiento (por ejemplo, de 10 a 1 en el run main, y de 20 a 1 en c2). La variante c2 reduce el bloque a 2 capas y restringe la atención a celdas pares (misma fila, columna o caja), lo que modela la estructura del Sudoku.

El entrenamiento se realizó durante 10 épocas (281.940 pasos) con batch de 64, AdamW con lr 3e-4, 2000 pasos de warmup y decaimiento coseno, sobre una RTX 5060 Ti. Cada modelo se entrenó con una sola semilla, por lo que los resultados son preliminares. La variante c1 (pérdida solo en el último bucle) colapsó: los estados ocultos de todas las celdas se volvieron idénticos en el paso 2000 y el modelo se quedó en nivel de azar; el autor apunta que inicializar pequeñas las capas residuales de salida (estilo GPT-2) evita el colapso y planea repetir el experimento. El dataset proviene de Shah et al. (2024) y se redistribuye en Apache-2.0 desde el repositorio llm-reasoning-logic-puzzles.

## Capacidades

- Resolución de Sudoku 9×9 completo mediante decodificación por difusión enmascarada con muestreo iterativo (temperature 0.8, top-2) y decodificación greedy de un paso.
- Generación de soluciones válidas con tasa de acierto medida (Valid Puzzle Rate) de hasta 99,0% con 10 pasos de denoising y 10 bucles.
- Razonamiento iterativo controlado por el número de bucles (L) y de pasos de denoising (T), ambos configurables en evaluación.
- Decodificación de un solo paso (T=1) con calidad dependiente de L: 95,3% con L=10 en el modelo main.
- No soporta tool calling, function calling, agentes, multilingüismo, visión, audio ni modo thinking: es un solver simbólico especializado.
- Capacidad analítica asociada: el script `e1_collect.py` y `e1_stats.py` permiten medir la correlación entre profundidad de celda y bucles necesarios (Spearman ρ).

## Casos de uso

- Investigación sobre difusión enmascarada recursiva: el modelo sirve como banco de pruebas reproducible para estudiar cómo el número de bucles afecta a la corrección de predicciones celda a celda, con scripts de recolección y estadística incluidos.
- Estudio de propagación de información en Sudoku: usar `e1_collect.py` para medir la profundidad de propagación de cada celda y correlacionarla con los bucles necesarios (ρ ≈ 0,54 en main, 0,65 en c2).
- Generación de soluciones de Sudoku en pipelines de validación: integrar el checkpoint main con `eval.py --L 10` para resolver lotes de puzles con alta tasa de acierto (99,0% con T=10).
- Comparación de arquitecturas de atención: usar c2 (atención solo entre celdas pares) frente a main (atención completa) para evaluar el impacto de la estructura del dominio en la calidad y en el número de bucles requeridos.
- Reproducción de resultados académicos: replicar las tablas de Valid Puzzle Rate y de correlación de Spearman del PDF `E1_results.pdf` con las mismas semillas y configuración.
- Docencia y experimentación en hardware de consumo: entrenar o afinar variantes en una RTX 5060 Ti (10 épocas, 281.940 pasos) como ejemplo práctico de difusión enmascarada aplicada a lógica.
- Análisis de fallos de entrenamiento: usar los snapshots tempranos de c1 (`c1/snapshots/model_{1000,2000,5000,10000}.pt`) para estudiar el colapso de representación y probar inicializaciones alternativas.

## Benchmarks y rendimiento

Valid Puzzle Rate sobre 2000 puzles de test (filas 4096 a 6095), con el muestreador del artículo (temperature 0.8, top-2), para T pasos de denoising:

| Modelo | L | T = 1 | T = 10 |
|---|---|---|---|
| main, final | 5 | 74,2% | 99,0% |
| main, final | 10 | 95,3% | 98,6% |
| C2, epoch 9 | 10 | 60,8% | 95,7% |
| C2, epoch 9 | 20 | 88,4% | 93,0% |
| C2, final (degradado) | 20 | 10,4% | 32,9% |

Decodificación greedy de un paso sobre 1024 puzles de validación: main alcanza 88,5% con L=5 y 96,7% con L=10 (el artículo reporta 63,6% y 94,2% respectivamente).

Experimento E1 en el primer paso de denoising, 2000 puzles de test; ρ es la correlación de Spearman entre la profundidad de una celda y el bucle a partir del cual su predicción se mantiene correcta:

| Modelo | ρ profundidad singles | ρ profundidad basic+ | Rondas singles por bucle |
|---|---|---|---|
| main, final, L = 10 | 0,544 | 0,549 | ~7 |
| C2, epoch 9, L = 20 | 0,651 | 0,641 | ~2 |

## Requisitos de hardware

- Entrenamiento: una única RTX 5060 Ti fue suficiente para 10 épocas (281.940 pasos) con batch de 64 y bloques de 6 capas (d=384).
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,8 GB) y la dimensión del modelo (d=384, 6 capas), cabe holgadamente en cualquier GPU de consumo con 8 GB o más.
- GPU recomendadas: RTX 5060 Ti (usada en entrenamiento), RTX 4090, A100 o H100 para lotes grandes; cualquier GPU consumer moderna es suficiente para inferencia individual.
- Cabe en GPU de consumo: sí, con amplio margen.
- Opciones de despliegue: PyTorch nativo con `eval.py` y `e1_collect.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (los pesos son un state_dict de PyTorch, no GGUF ni safetensors).
- Latencia y throughput: no disponibles. El coste depende linealmente de L (bucles) y T (pasos de denoising); la configuración más rápida documentada es T=1 con L=10 (95,3% de acierto).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| R-MDM Sudoku E1 (main) | no disponible (d=384, 6 capas) | 81 celdas | Sudoku 9×9 | Apache-2.0 | Hugging Face |
| R-MDM Sudoku E1 (c2) | no disponible (2 capas, atención entre pares) | 81 celdas | Sudoku 9×9 | Apache-2.0 | Hugging Face |
| Setup del artículo (Carballo-Castro et al.) | no disponible | 81 celdas | Sudoku 9×9 | no disponible | Paper arXiv 2606.18022 |
| Solver de Shah et al. (2024) | modelo de lenguaje causal | no disponible | Puzles lógicos | Apache-2.0 (dataset) | GitHub kulinshah98/llm-reasoning-logic-puzzles |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, salvo las cifras del artículo citadas por el autor (63,6% y 94,2% en greedy de un paso con L=5 y L=10).

## Limitaciones y advertencias

- Modelo especializado exclusivamente en Sudoku 9×9; no es un modelo de lenguaje general ni admite otras tareas.
- Resultados preliminares con una sola semilla por modelo; la variabilidad entre semillas no está caracterizada.
- El checkpoint final de c2 está degradado: en los últimos 30k pasos el schedule entrena con 1 o 2 bucles y la resolución de un paso a L=20 cae del 91% al 15%; debe usarse `c2/epochs/model_253746.pt` (época 9).
- La variante c1 falló por colapso de representación (estados ocultos idénticos en el paso 2000); se conserva solo como referencia.
- El número de bucles L debe especificarse obligatoriamente en evaluación (`--L`), ya que el modelo se entrenó con un schedule de bucles; usar un L distinto al de entrenamiento puede degradar el rendimiento.
- No hay información sobre sesgos, alucinación o comportamiento fuera de distribución más allá de la tasa de puzles inválidos reportada.
- Licencia Apache-2.0 permite uso comercial, pero el modelo depende del dataset de Shah et al. (2024), también Apache-2.0; conviene verificar la atribución de datos.
- No se documentan formatos de cuantización ni integración con runtimes de inferencia estándar, lo que limita su despliegue en producción fuera de PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DoodyShark/rmdm-sudoku-e1
- Dataset: https://huggingface.co/kalandarX/rmdm-sudoku-l5
- Paper de referencia: "Recursive Scaling in Masked Diffusion Models" (Carballo-Castro et al., arXiv 2606.18022)
- Repositorio de código: DL_Project GitHub repo, rama `hypo_1`, carpeta `original-paper/` (URL exacta no disponible)
- Dataset original (Shah et al., 2024): https://github.com/kulinshah98/llm-reasoning-logic-puzzles
- Resultados preliminares: `E1_results.pdf` incluido en el repositorio del modelo
