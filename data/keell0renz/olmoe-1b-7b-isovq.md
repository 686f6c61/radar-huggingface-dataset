# keell0renz/OLMoE-1B-7B-IsoVQ

## Resumen

OLMoE-1B-7B-IsoVQ es una compresión de cuantización vectorial del modelo MoE abierto OLMoE-1B-7B-0924 de AllenAI (6.9B parámetros totales, 1.3B activos, 16 capas y 64 expertos por capa). La desarrolla el usuario keell0renz y se publica bajo licencia Apache-2.0. La técnica empleada, denominada IsoVQ-Opt (Isotropic Dual-Rotated 4D Vector Quantization con ajuste KL diferenciable de codebook y escalas), reduce el checkpoint en BF16 de 13.8 GiB a 2.62 GiB (2.31 bits por parámetro), con una compresión de 6.92x en los expertos enrutados y sin poda de neuronas (1024/1024 neuronas por experto intactas).

El problema que resuelve es la brecha de calidad de las técnicas de compresión estructural de MoE: los mergers de expertos (MoBE, Sub-MoE, D²-MoE) a 4x de reducción degradan WikiText-2 PPL hasta 24.4–47.0, mientras que IsoVQ-Opt alcanza 12.76 PPL frente a los 10.15 del BF16 original con una reducción mayor (6.92x). Además, permite ejecutar el modelo en una única GPU de 8 GB de VRAM.

La relevancia práctica es que ofrece un checkpoint de un MoE abierto de referencia con calidad de perplexity próxima al original y requisitos de memoria de un modelo de 2.6 GiB, facilitando evaluación e investigación en GPUs de consumo. El repositorio ocupa 2.8 GB en Hugging Face y fue creado y actualizado el 31 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer (base OLMoE-1B-7B-0924: 16 capas, 64 expertos por capa) con cuantización vectorial vector-quantization IsoVQ 4D |
| Parámetros totales | 6.9B (modelo base) |
| Parámetros activos | 1.3B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 2.31 bits por parámetro en expertos enrutados; técnica IsoVQ-Opt (dual-rotated Hadamard + vector quantization 4D + ajuste KL; codebook y escalas); también existe variante IsoVQ-Mix "cold" |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (checkpoint propio con script `run_isovq_hf.py`; tamaño del repo 2.8 GB) |

## Arquitectura y entrenamiento

El checkpoint deriva de `allenai/OLMoE-1B-7B-0924`, un transformer MoE con 16 capas, 64 expertos por capa, 6.9B parámetros totales y 1.3B activos. IsoVQ-Opt aplica una rotación dual isotrópica basada en Hadamard y vector quantization de dimensión 4 sobre los expertos enrutados, seguida de un ajuste diferenciable de codebook y escalas mediante KL tuning sobre un conjunto canary, con 160 segundos de ajuste `cb4` + scale KL sin bytes adicionales. No hay poda de neuronas: los 1024/1024 parámetros por experto se conservan.

Según la model card, la compresión alcanza 6.92x en los expertos enrutados (de 13.8 GiB en BF16 a 2.62 GiB) con 12.76 WikiText-2 PPL frente a 10.15 del stock BF16, y KL top-64 de canary de 0.216 frente a 0.0 del original. No se especifica en la model card información sobre los datos de entrenamiento originales, número de tokens, RLHF/DPO ni innovaciones de decodificación propias del modelo base.

## Capacidades

- Generación de texto autoregresiva mediante el modelo base OLMoE-1B-7B-0924.
- Razonamiento y respuesta a preguntas de opción múltiple (MCQ avg 46.0% en la evaluación del autor frente al 54.5% del BF16 original).
- Enrutamiento sparse MoE con 1.3B parámetros activos, que reduce el coste de cómputo por token frente a modelos densos del mismo tamaño total.
- Soporte de tool calling, function calling y capacidades de agente: no disponibles en la información proporcionada.
- Multilingüismo: no disponible (idiomas no declarados).
- Capacidades especiales: el checkpoint incluye un script propio (`run_isovq_hf.py`) para inferencia sin forks personalizados; no se documentan modos think, visión ni audio.

## Casos de uso

- Investigación y reproducción de resultados en una GPU de consumo única: con 2.62 GiB de checkpoint, el modelo cabe en gráficas de 8 GB y permite ejecutar experimentos de perplexity o generación sin hardware de datacenter.
- Evaluación rápida de técnicas de compresión de MoE: usar el checkpoint como referencia canónica de IsoVQ frente a mergers estructurales (MoBE, Sub-MoE, D²-MoE) midiendo PPL en WikiText-2 y KL top-64.
- Prototipado de asistentes de texto en portátiles o estaciones de trabajo: el checkout completo de 2.8 GB se descarga y despliega con `huggingface-cli` y el script incluido, sin necesidad de ensamblar pesos cuantizados a mano.
- Comparación de eficiencia de modelos abiertos en equipos pequeños: útil como punto intermedio entre un modelo de 7B denso y un MoE completo en BF16 para estudios de latencia y memoria.
- Desarrollo de pipelines de cuantización extremas en entornos docentes: permite ejecutar y medir PPL en pruebas de asignatura o talleres con una sola GPU de 8 GB.
- Benchmarking de calidad post-cuantización: la tabla de la model card incluye MCQ avg y KL, útil como plantilla de evaluación para validar checkpoints nuevos.

## Benchmarks y rendimiento

Datos publicados en la model card (todos en 16 capas):

| Checkpoint | Routed cut | Tamaño en disco | WikiText-2 PPL (menor es mejor) | Canary top-64 KL (menor es mejor) | MCQ avg (mayor es mejor) |
|---|---|---|---|---|---|
| Stock BF16 (OLMoE-1B-7B-0924) | 1.0x | 13.8 GiB | 10.15 | 0.000 | 54.5% |
| Mergers estructurales (D²-MoE / Sub-MoE / MoBE, healed) | 4.0x | ~4.1 GiB | 24.4–47.0 | 0.78–1.72 | 35–42% |
| IsoVQ-Mix (cold, sin healing) | 6.92x | 2.62 GiB | 13.48 | 0.258 | 45.5% |
| IsoVQ-Opt (160 s de cb4+scale KL tune, 0 bytes extra) | 6.92x | 2.62 GiB | 12.76 | 0.216 | 46.0% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 2.62 GiB de pesos; la model card indica que funciona en 1 GPU de 8 GB, con margen para activaciones y caché KV.
- GPU recomendadas: RTX 3060 8 GB, RTX 4060 8 GB, RTX 4070 y superiores; también válidas A100, H100 y cualquier GPU con 8 GB o más.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 8 GB de VRAM según el autor. No se documenta una configuración de mínimo absoluto.
- Opciones de despliegue: script propio `run_isovq_hf.py` incluido en el repositorio; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (formatos de pesos no disponibles). La model card de la familia IsoVQ menciona SGLang aguas arriba para el modelo flagship de 422B, no para este checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (WikiText-2 PPL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OLMoE-1B-7B-0924 (BF16) | 6.9B totales / 1.3B activos | no disponible | 10.15 | Apache-2.0 | Hugging Face |
| OLMoE-1B-7B-IsoVQ (este) | 6.9B totales / 1.3B activos, 2.31 bits | no disponible | 12.76 | Apache-2.0 | Hugging Face (0 descargas, 0 me gusta) |
| Mergers estructurales de OLMoE (D²-MoE / Sub-MoE / MoBE) | 6.9B comprimidos ~4.0x | no disponible | 24.4–47.0 | heredada del base | artículos/repos de investigación |
| keell0renz/Qwen3-30B-A3B-IsoVQ | 30B MoE | no disponible | no disponible | no disponible | Hugging Face (familia IsoVQ) |

## Limitaciones y advertencias

- La cuantización a 2.31 bits implica pérdida medible de calidad: MCQ avg cae de 54.5% a 46.0% y PPL sube de 10.15 a 12.76; no es equivalente al BF16 para tareas sensibles.
- La evaluación se limita a 16 capas, WikiText-2 PPL, KL top-64 en canary y MCQ avg; no hay validación en código, matemáticas, agentes ni tareas multilingües.
- No se dispone de información sobre idiomas soportados ni sobre longitud de contexto del checkpoint, lo que impide planificar despliegues en producción sin pruebas propias.
- Riesgo de alucinación: no evaluado específicamente en la información proporcionada; el modelo base es de tamaño medio (1.3B activos), por lo que el riesgo es inherente.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene conservar atribución al modelo base de AllenAI; no se documentan restricciones adicionales.
- Dependencia de un script propio (`run_isovq_hf.py`) y ausencia de formatos contiguos con vLLM, llama.cpp o TGI: la integración requiere trabajo adicional.
- El repositorio tiene 0 descargas y 0 me gusta, y fue publicado el día 31 de diciembre de 2026: la validación por la comunidad es nula, por lo que conviene reproducir las métricas antes de confiar en él.
- Sesgos conocidos del modelo base no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/keell0renz/OLMoE-1B-7B-IsoVQ
- Modelo base: https://huggingface.co/allenai/OLMoE-1B-7B-0924
- Companion flagship 422B: https://huggingface.co/keell0renz/Mistral-5-Flash-422B-IsoVQ
- Companion 30B: https://huggingface.co/keell0renz/Qwen3-30B-A3B-IsoVQ
