# jayyun98/Looped-MiniCPM5-15B-A2.5B

## Resumen

Looped-MiniCPM5-15B-A2.5B es una release de investigación de dos pasadas (two-pass) sobre MiniCPM5-15B-A2.5B, desarrollada por el proyecto Draftfit (jayyun98) para Apple silicon mediante la librería MLX. El modelo adapta el modelo base openbmb/MiniCPM5-15B-A2.5B-DSpark con un adaptador de profundidad recurrente (recurrent-depth) que ejecuta dos pasadas (T=2) por los bloques repetidos, además de incluir un checkpoint opcional orientado a código (R4) y un draft de decodificación especulativa DSpark.

La propuesta es un experimento de eficiencia y razonamiento: en lugar de aumentar parámetros, se reutilizan bloques del transformer en dos pasadas para mejorar tareas de código y matemáticas. En LiveCodeBench v6 (24 tareas Easy/Medium, límite de 768 tokens), el adaptador R4 con T=2 resuelve 15/24 (62,5 %) frente a 11/24 (45,8 %) del MiniCPM5 stock y 14/24 (58,3 %) de un modelo de una sola pasada entrenado con los mismos datos. El modelo base es un MoE de 15B parámetros totales y 2,5B activos, por lo que la inferencia es comparativamente ligera para su tamaño.

Es relevante ahora porque combina tres técnicas emergentes —profundidad recurrente, decodificación especulativa y adaptadores ligeros— en un formato ejecutable en hardware de consumo Apple (MLX 4-bit), con código y recetas de entrenamiento públicos bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con profundidad recurrente (recurrent-depth, dos pasadas T=2 sobre bloques repetidos); adaptador sobre MiniCPM5-15B-A2.5B-DSpark |
| Parametros totales | 15B (heredados del modelo base MiniCPM5-15B-A2.5B) |
| Parametros activos | 2,5B (MoE, heredado del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (base de referencia usada en las evaluaciones); otras cuantizaciones no disponibles |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con artefactos adicionales: draft DSpark y adaptador R4 en `experiments/r4-sft-t2`; tarball de código fuente `loopedminicpm-source.tar.gz` |

## Arquitectura y entrenamiento

El modelo parte de MiniCPM5-15B-A2.5B-DSpark (openbmb), un MoE de 15B parámetros totales y 2,5B activos. Sobre esa base, Draftfit aplica un adaptador de profundidad recurrente que ejecuta los bloques repetidos dos veces (T=2) por token generado, de modo que el cómputo efectivo aumenta sin incrementar el número de parámetros. El checkpoint R4 es un adaptador opcional de SFT orientado a código; el "default loop" es la variante sin ese adaptador. El modelo incluye además un draft DSpark para decodificación especulativa y una variante experimental LoopCD-Hidden (arxiv:2610.02185) para ocultar estados en el bucle.

Los datos de entrenamiento citados en la model card son openai/gsm8k y google-research-datasets/mbpp, usados en los experimentos de SFT. El informe menciona un control "matched SFT T=1" entrenado con los mismos datos (no incluido en el paquete) para aislar el efecto del bucle. No se detalla el número total de tokens de entrenamiento ni la composición completa del dataset. La decodificación especulativa DSpark se evalúa con verificación secuencial (coincidencia con la salida greedy del target en 8/8 peticiones, 5,63 s frente a 4,64 s del target solo) y verificación batcheada experimental (7/8).

## Capacidades

- Generación de texto en inglés con modo de razonamiento nativo (thinking) activable o desactivable.
- Razonamiento matemático: resolución de problemas GSM8K con evaluación del número final.
- Generación y resolución de código: tareas LiveCodeBench v6, funciones Python (MBPP), con ejecución de tests.
- Razonamiento de sentido común: ARC-Challenge en formato de elección de letra por logits.
- Decodificación especulativa mediante draft DSpark (verificación secuencial y batcheada experimental).
- Profundidad recurrente configurable (T pasadas por los bloques repetidos).
- Adaptador opcional R4 para código y variante LoopCD-Hidden.
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Evaluación de investigación en profundidad recurrente: comparar T=1 frente a T=2 sobre el mismo modelo base para medir la ganancia de razonamiento en código y matemáticas, usando los scripts de `evaluation/` y `experiments/r4-sft-t2`.
- Generación de código en local en Apple silicon: ejecutar el checkpoint R4 con MLX 4-bit para resolver funciones Python (estilo MBPP/LiveCodeBench) sin GPU dedicada, con un presupuesto de 768 tokens por respuesta.
- Asistente de matemáticas de nivel escolar: usar el modo thinking con GSM8K como referencia para resolver problemas aritméticos paso a paso en un portátil con chip M-series.
- Decodificación especulativa en producción de bajo coste: desplegar el draft DSpark junto al target para reducir latencia en generación greedily verificada, aceptando la sobrecarga de verificación (5,63 s frente a 4,64 s en el piloto, por lo que conviene medir antes de adoptarlo).
- Benchmarking reproducible de adaptadores: reproducir las tablas de LiveCodeBench, GSM8K y ARC-Challenge con las recetas públicas para validar metodologías de evaluación en subconjuntos pequeños.
- Prototipado de técnicas de ocultación de estados: probar LoopCD-Hidden (arxiv:2610.02185) sobre tareas de código para estudiar el efecto de ocultar estados en el bucle recurrente.
- Investigación educativa sobre MoE y recurrencia: usar el modelo como caso de estudio de un MoE 15B/2,5B activos con dos pasadas, con código fuente y recetas de entrenamiento disponibles.

## Benchmarks y rendimiento

Evaluaciones emparejadas en Apple M5 Pro con la misma base MLX 4-bit, sin draft. LiveCodeBench usa thinking nativo, decodificación greedy y tests de ejecución; el presupuesto de 6 s incluye prefill. GSM8K puntúa el número final con límite de 224 tokens. ARC usa logits de letra de respuesta zero-shot con thinking desactivado. Son puntuaciones de subconjunto.

| Benchmark | Stock T=1 | Default loop T=2 | Matched SFT T=1 | R4 coding loop T=2 |
|---|---:|---:|---:|---:|
| LiveCodeBench v6 · 24 Easy/Medium, límite 768 tokens | 11/24 (45,8 %) | 6/24 (25,0 %) | 14/24 (58,3 %) | 15/24 (62,5 %) |
| LiveCodeBench v6 · correcto en 6 s, mismas tareas | 7/24 (29,2 %) | 5/24 (20,8 %) | 12/24 (50,0 %) | 14/24 (58,3 %) |
| GSM8K · piloto 1, 8 preguntas | 5/8 (62,5 %) | 5/8 (62,5 %) | — | — |
| GSM8K · piloto 2, 12 preguntas | 10/12 (83,3 %) | 11/12 (91,7 %) | — | — |
| ARC-Challenge · 128 preguntas, elección restringida | 115/128 (89,8 %) | 116/128 (90,6 %) | 116/128 (90,6 %) | 117/128 (91,4 %) |

Estudios adicionales de código:

| Comparativa LiveCodeBench | Correcto en 768 tokens | Correcto en 6 s |
|---|---:|---:|
| Direct v6 · 24 problemas, stock → default loop | 12/24 → 12/24 | 10/24 → 9/24 |
| R6 v5 · 12 problemas nuevos, T=1 → T=2 tras 304 updates SFT extra | 3/12 → 5/12 | 3/12 → 3/12 |
| R7 v5 · 12 problemas nuevos, R4 → LoopCD-Hidden | 2/12 → 2/12 | 2/12 → 2/12 |

R4 obtuvo 4/12 en el conjunto R6, todos dentro de 6 s. En R7, LoopCD-Hidden resolvió los mismos dos problemas e incrementó el tiempo total de 60,83 s a 68,00 s. El informe completo de R4 registra una mediana de finalización de 4,85 s para R4 y 3,87 s para el matched T=1. DSpark: verificación secuencial coincidente con el target greedy en 8/8 peticiones (5,63 s frente a 4,64 s totales); verificación batcheada 7/8. Un chequeo previo de tokens de referencia midió NLL media 1,453 → 1,158 (métrica distinta de la precisión).

## Requisitos de hardware

- VRAM/unified memory: el repo ocupa 0,9 GB en disco; la base de referencia es MLX 4-bit de un MoE 15B/2,5B activos, por lo que la inferencia cabe en el unified memory de chips Apple M-series (evaluado en Apple M5 Pro). No se publica un requisito mínimo de memoria.
- GPU recomendadas: Apple silicon (M5 Pro como referencia de evaluación). No hay soporte validado para GPU NVIDIA: la model card indica que no existe loader validado para vLLM ni SGLang en esta release.
- Cabe en GPU de consumo: sí, en Apple silicon con MLX; no hay datos para GPUs consumer NVIDIA.
- Opciones de despliegue: MLX (librería `mlx`), runtime Python propio (`loopedminicpm`) con comandos `fetch` y `generate`, y draft DSpark opcional mediante `--draft`. vLLM y SGLang sin loader validado.
- Latencia y throughput: mediana de finalización de 4,85 s para R4 y 3,87 s para matched T=1 en LiveCodeBench; DSpark secuencial 5,63 s frente a 4,64 s target-only. No se publica throughput en tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-MiniCPM5-15B-A2.5B (R4, T=2) | 15B totales / 2,5B activos | no disponible | LiveCodeBench v6: 15/24 (62,5 %) | Apache 2.0 | HF (MLX), repo 0,9 GB |
| MiniCPM5-15B-A2.5B stock (T=1) | 15B totales / 2,5B activos | no disponible | LiveCodeBench v6: 11/24 (45,8 %) | Apache 2.0 (base) | HF (openbmb) |
| Matched SFT T=1 (control, no incluido) | 15B totales / 2,5B activos | no disponible | LiveCodeBench v6: 14/24 (58,3 %) | no disponible | no incluido en el paquete |
| MiniCPM5-15B-A2.5B-DSpark | 15B totales / 2,5B activos | no disponible | no disponible | Apache 2.0 (base) | HF (openbmb) |

La comparativa se limita a variantes del mismo modelo base, ya que la model card no reporta resultados frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- Las puntuaciones son de subconjuntos pequeños (24 tareas LiveCodeBench, 8 y 12 preguntas GSM8K, 128 ARC-Challenge); no son comparables con evaluaciones completas de benchmark.
- El default loop T=2 empeora el rendimiento de código frente al stock (6/24 frente a 11/24 en LiveCodeBench v6); la ganancia solo aparece con el adaptador R4, y en otros conjuntos (Direct v6, R7) no hay mejora o es nula.
- La decodificación especulativa DSpark, en su configuración secuencial, fue más lenta que el target solo (5,63 s frente a 4,64 s) en el piloto; la verificación batcheada es experimental y no coincidió en 1 de 8 peticiones.
- Solo soporta inglés; no hay datos de multilingüismo.
- No hay loader validado para vLLM ni SGLang, lo que limita el despliegue en infraestructura GPU estándar.
- El control matched SFT T=1 no está incluido en el paquete, por lo que no se puede reproducir directamente la comparativa completa.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es una release de investigación con evaluaciones limitadas y sin garantías de robustez en producción.
- No se documentan sesgos, riesgo de alucinación ni longitud de contexto; deben asumirse los del modelo base MiniCPM5-15B-A2.5B.
- El repo tiene 0 descargas y 2 likes en el momento de la consulta; es un artefacto de investigación de baja adopción.

## Enlaces

- Hugging Face: https://huggingface.co/jayyun98/Looped-MiniCPM5-15B-A2.5B
- Modelo base MLX: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-MLX
- Modelo base DSpark: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
- Repositorio GitHub (código y recetas): https://github.com/JayYun98/Looped-MiniCPM5-15B-A2.5B
- Proyecto Draftfit: https://github.com/JayYun98/Draftfit
- Informe de experimentos (RESULTS.md): https://github.com/JayYun98/Looped-MiniCPM5-15B-A2.5B/blob/main/RESULTS.md
- Resultados directos (DIRECT_RESULTS.md): https://github.com/JayYun98/Looped-MiniCPM5-15B-A2.5B/blob/main/research/DIRECT_RESULTS.md
- Resultados de expansión de razonamiento (REASONING_EXPANSION_RESULTS.md): https://github.com/JayYun98/Looped-MiniCPM5-15B-A2.5B/blob/main/REASONING_EXPANSION_RESULTS.md
- Resultados de razonamiento oculto (REASONING_HIDDEN_RESULTS.md): https://github.com/JayYun98/Looped-MiniCPM5-15B-A2.5B/blob/main/REASONING_HIDDEN_RESULTS.md
- Resultados de outcome (REASONING_OUTCOME_RESULTS.md): https://github.com/JayYun98/Looped-MiniCPM5-15B-A2.5B/blob/main/REASONING_OUTCOME_RESULTS.md
- Evaluación ARC-Challenge: https://github.com/JayYun98/Looped-MiniCPM5-15B-A2.5B/blob/main/evaluation/ARC_CHALLENGE.md
- Experimento R4 SFT T=2: https://github.com/JayYun98/Looped-MiniCPM5-15B-A2.5B/blob/main/experiments/r4-sft-t2/README.md
- Paper LoopCD-Hidden: https://arxiv.org/abs/2610.02185
- Licencia: https://github.com/JayYun98/Looped-MiniCPM5-15B-A2.5B/blob/main/LICENSE
- Atribución y cambios: https://github.com/JayYun98/Looped-MiniCPM5-15B-A2.5B/blob/main/NOTICE
