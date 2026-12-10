# hommy98/loop-transformer-qwen3-0.6B-repro

## Resumen

LoopRes Qwen3-0.6B es un checkpoint de tipo looped transformer obtenido mediante fine-tuning de Qwen/Qwen3-0.6B-Base con el método LoopRes descrito en el paper arXiv:2611.31094. Lo desarrolla el usuario hommy98 como reproducción independiente y no oficial del método, y su propósito es demostrar que el esquema de loops con residuales de atención aporta mejoras medibles sobre un baseline SFT entrenado con los mismos datos y el mismo presupuesto de pasos, incluso a una escala de 0,6B que el paper original no cubre.

El modelo mantiene la pila de 28 capas de Qwen3-0.6B pero la divide en prelude/core/coda (7/14/7) y ejecuta el core tres veces, lo que añade profundidad efectiva sin añadir parámetros: el coste extra es de caché KV, no de pesos. Sobre la suite de siete benchmarks (AIME 2025, AIME 2026, AMC 2023, OlympiadBench, MATH-500, HumanEval+ y MBPP+) pasa de una media de 21,12 en el baseline SFT a 28,82, una mejora de +7,71 puntos (+36,5 % relativo).

Es relevante ahora porque el paper de LoopRes solo reporta backbones desde 1,7B, y este checkpoint es, según el autor, el primero de 0,6B construido sobre un LLM preentrenado que reporta una ganancia completa en suite de benchmarks frente a un SFT equivalente. El repositorio incluye además el baseline SFT en el subdirectorio `sft/`, lo que permite reproducir la comparación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoopResForCausalLM (transformer denso con loops en el core y residuales de atención) |
| Parametros totales | 596.267.008 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada (el empaquetado de datos usa documentos de 16.384 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso derivado de Qwen3-0.6B con 28 capas, dimensión oculta 1024 y 16 cabezas de atención con 8 cabezas KV. Las capas se reparten en prelude/core/coda = 7/14/7, y el core de 14 capas se ejecuta tres veces (`steps=3`, `loop_layers=[7, 21]`). El bucle no añade parámetros: cada par (capa, paso) tiene su propia capa de caché KV, lo que da 28 + 2×14 = 56 capas de caché en total. Con `attn_res_blocks=2` las 14 capas del core forman dos bloques de 7, y con `previous_step=1` cada lectura abarca el prelude, los dos bloques del paso inmediatamente anterior y los bloques ya completados del paso actual. Cada subcapa lee dos veces (antes de la atención y antes del MLP, incluyendo la suma de actualización acumulada del bloque), con una clave estática por fuente y una clave loop-aware entrenable por bloque y paso.

El entrenamiento usa el dataset oahzxl/LoopRes-Qwen3-SFT en su split de Qwen3-235B-A22B: 572.442 preguntas de matemáticas y código respondidas con thinking activado por Qwen3-235B-A22B. Los datos se descargan y preprocesan con los scripts oficiales del repositorio LoopRes, que empaquetan cada documento en 16.384 tokens. El baseline SFT del subdirectorio `sft/` se entrenó con los mismos datos empaquetados y el mismo schedule; solo difiere el bucle. El código oficial (`loopres/model.py`) se usa sin modificaciones en las matemáticas del loop, el kernel de lectura y la pérdida; el punto de entrada de entrenamiento se publica como `loopres0p6b.yaml`.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento matemático: problemas de competición (AIME, AMC, OlympiadBench) y MATH-500.
- Generación de código: resolución de problemas estilo HumanEval+ y MBPP+.
- Modo thinking: el dataset de entrenamiento contiene respuestas con thinking activado por Qwen3-235B-A22B, por lo que el modelo está entrenado en ese régimen de razonamiento extendido.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el método de loops aporta profundidad efectiva, pero no se declaran capacidades de agente.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: ninguna adicional (sin visión ni audio).

## Casos de uso

- Evaluación de investigación sobre looped transformers: sirve como punto de partida a escala pequeña para reproducir o extender los resultados de LoopRes sin necesidad de GPUs de gran capacidad, comparando directamente contra el baseline incluido en `sft/`.
- Experimentos académicos de bajo coste: un modelo de 0,6B permite iterar sobre variantes de loops, ventanas de residuales o schedules de entrenamiento en hardware de consumo y validar hipótesis antes de escalar a 1,7B o 4B.
- Generación de código asistida en entornos con recursos limitados: con 596M parámetros puede desplegarse en una sola GPU consumer para autocompletado y resolución de problemas sencillos, aceptando la menor calidad frente a modelos mayores.
- Razonamiento matemático educativo: resolución de problemas de nivel escolar y de competición con trazas de razonamiento, útil para prototipos de tutores automáticos que necesiten ejecutarse localmente.
- Benchmarking de métodos de entrenamiento: el par loop/SFT con datos idénticos permite aislar el efecto del bucle en pipelines de evaluación propios, incluyendo pruebas de significación estadística con bootstrap emparejado.
- Base para fine-tuning específico de dominio: al ser apache-2.0 y de tamaño reducido, es adecuado como punto de partida para ajustes en tareas de matemáticas o código con presupuestos de cómputo pequeños.
- Docencia y divulgación: permite explicar en un taller cómo funciona un looped transformer con un checkpoint real que cabe en memoria de una GPU de gama media.

## Benchmarks y rendimiento

Resultados publicados en la model card, con el mismo protocolo de evaluación para ambos checkpoints:

| Benchmark | Muestras | SFT (0.6B) | LoopRes (0.6B) | Delta |
|---|---|---|---|---|
| AIME 2025 | 16 | 1,46 | 3,96 | +2,50 |
| AIME 2026 | 16 | 0,42 | 2,71 | +2,29 |
| AMC 2023 | 16 | 21,72 | 30,78 | +9,06 |
| OlympiadBench | 1 | 16,30 | 26,22 | +9,93 |
| MATH-500 | 1 | 46,00 | 58,40 | +12,40 |
| HumanEval+ | 4 | 29,12 | 38,41 | +9,30 |
| MBPP+ | 2 | 32,80 | 41,27 | +8,47 |
| Media de siete benchmarks | | 21,12 | 28,82 | +7,71 (+36,5 % relativo) |

El bootstrap emparejado sobre preguntas (4.000 remuestreos) da intervalos del 95 % estrictamente por encima de cero para AMC 2023, OlympiadBench, MATH-500, HumanEval+ y MBPP+. Los dos AIME tienen intervalos que tocan cero (30 problemas cada uno y ambos modelos cerca del suelo), por lo que son direccionalmente positivos pero no significativos individualmente. Las puntuaciones absolutas son bajas porque 0,6B está muy por debajo del backbone más pequeño del paper.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16 los 596M parámetros ocupan aproximadamente 1,2 GB de pesos; en fp32, unos 2,4 GB. A ello hay que sumar la caché KV, que en este modelo es mayor de lo habitual porque cada par (capa, paso) tiene su propia capa de caché (56 en total frente a 28).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16 con contexto moderado; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, con las de gama alta sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6 GB o más, incluidas GTX 1660, RTX 3050/3060/4060 y superiores.
- Opciones de despliegue: transformers (librería declarada); el tag `endpoints_compatible` sugiere compatibilidad con Inference Endpoints. No se documentan variantes GGUF, por lo que llama.cpp y Ollama no están soportados de forma nativa sin conversión. vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles. El coste computacional es superior al de un Qwen3-0.6B estándar porque el core se ejecuta tres veces, aunque el número de parámetros sea el mismo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media 7 benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoopRes Qwen3-0.6B (este) | 596M | no disponible | 28,82 | apache-2.0 | Hugging Face |
| Qwen3-0.6B-Base (base) | 596M | no disponible | no evaluado en esta suite | apache-2.0 | Hugging Face |
| Baseline SFT del repo (`sft/`) | 596M | no disponible | 21,12 | apache-2.0 | Hugging Face |
| LoopRes Qwen3-1.7B (repro del autor) | ~1,7B | no disponible | 55,4 (paper 55,8) | apache-2.0 | Hugging Face |
| LoopRes Qwen3.5-2B (repro del autor) | ~2B | no disponible | 63,9 (paper 64,1) | apache-2.0 | Hugging Face |

La comparación más directa es contra su propio baseline SFT, que comparte datos, schedule y tokenizador. Frente a los otros dos checkpoints del mismo autor, la escala marca la diferencia: el salto de 0,6B a 1,7B casi duplica la media de la suite. No se dispone de datos de benchmarks de Qwen3-0.6B-Base en esta misma suite para comparar directamente.

## Limitaciones y advertencias

- No es un checkpoint oficial: el paper de LoopRes no reporta resultados a 0,6B, y el autor declara explícitamente que no hace afirmaciones más allá de lo medido.
- Puntuaciones absolutas bajas: en los problemas más difíciles ambos modelos consumen la mayor parte del presupuesto de 32k tokens sin converger; AIME 2025 y AIME 2026 no alcanzan significación estadística individual.
- Solo inglés declarado: no hay soporte multilingüe documentado, aunque el modelo base Qwen3 sí es multilingüe.
- Riesgo de alucinación: inherente a un modelo de 0,6B entrenado sobre respuestas de un modelo mayor; las trazas de razonamiento pueden contener pasos incorrectos que conduzcan a respuestas erróneas con aparente confianza.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de Qwen3-0.6B-Base y de respuestas sintéticas de Qwen3-235B-A22B, puede heredar sesgos de ambos.
- Coste de caché KV superior al de un 0,6B estándar: 56 capas de caché en lugar de 28, lo que afecta al throughput en contextos largos.
- Sin variantes cuantizadas publicadas: no hay GGUF ni AWQ/GPTQ en el repositorio, lo que limita el despliegue en entornos sin transformers.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-0.6B-Base y del dataset de entrenamiento antes de un despliegue en producción.
- Fecha de creación del repositorio (2026-12-07) y referencia al paper arXiv:2611.31094: datos tal como aparecen en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hommy98/loop-transformer-qwen3-0.6B-repro
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/oahzxl/LoopRes-Qwen3-SFT
- Paper LoopRes: https://arxiv.org/abs/2611.31094
- Código oficial LoopRes: https://github.com/NUS-HPC-AI-Lab/LoopRes
- Reproducción Qwen3-1.7B: https://huggingface.co/hommy98/loop-transformer-qwen3-1.7B-repro
- Reproducción Qwen3.5-2B: https://huggingface.co/hommy98/loop-transformer-qwen3.5-2B-repro
