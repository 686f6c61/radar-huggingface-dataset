# hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-4bit

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-MLX-4bit es un checkpoint cuantizado a 4 bits en formato MLX del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario hletrd. Se trata de una versión "abliterated" (con las direcciones de rechazo ortogonalizadas) y "uncensored" del modelo base de DeepSeek AI, pensada para ejecutarse en Apple Silicon mediante el runtime oMLX. El modelo base es un modelo multimodal image-text-to-text con arquitectura MoE de aproximadamente 129.000 millones de parámetros totales según los metadatos del Hub.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: cuantización MXFP4/MXFP8 para expertos enrutados y proyecciones densas, eliminación selectiva de comportamiento de rechazo mediante ortogonalización direccional en las capas L8..L39, y soporte completo de capas de visión y capas MTP (multi-token prediction). El repositorio ocupa 432,03 GB, de los cuales 287,62 GiB corresponden al modelo sin las tablas Engram.

La ficha se basa únicamente en la información disponible en la model card y los metadatos del Hub. Los datos no publicados se marcan explícitamente como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con expertos enrutados MXFP4, proyecciones densas MXFP8, tablas Engram de 4 bits, capas de visión y capas MTP |
| Parámetros totales | 129.060.546.354 (según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (MXFP4 en expertos enrutados, MXFP8 en proyecciones densas, 4-bit affine en tablas Engram) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en layout MLX (omlx_deepseek_v41 v1) |
| Tamaño del repositorio | 432,0 GB (432,03 GB; 287,62 GiB sin Engram) |
| Librería | mlx |
| Pipeline | image-text-to-text |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 (commit 8108c1f477ea) |
| Runtime requerido | oMLX 0.8.6rc2+ o HEAD con soporte deepseek_v41 y MTP activado |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es una versión mejorada de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017. La arquitectura es un transformer MoE con expertos enrutados, proyecciones densas, capas de visión (el pipeline es image-text-to-text) y capas MTP (multi-token prediction). El checkpoint cuantizado conserva todas las capas de visión y MTP, además de las tablas Engram, que según la model card no están presentes en mlx-lm estándar ni en mlx-vlm (este último usa un layout de hyper-connection distinto).

El proceso de abliteración aplicado por hletrd consiste en una ortogonalización direccional sobre las capas L8..L39, con rango 10 y 12.352 tensores afectados en la salida de atención, la down-projection del experto compartido y las down-projections de los expertos enrutados. Las embeddings, el codificador de visión, las capas MTP y las tablas Engram no se modifican. Según la model card, la tasa de rechazo en HarmBench pasa del 85,5% (171/200) en el modelo base al 0,5% (1/200) en esta versión, con una divergencia KL media de 0,0384 frente al checkpoint sin abliterar. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline conversational).
- Procesamiento de imagen y texto (image-text-to-text): el checkpoint conserva el codificador de visión completo.
- Razonamiento con modo think (etiquetas think), con tasa de rechazo del 0,0% (8/30 cerradas) según la model card.
- Llamada a herramientas en paralelo (parallel tool calling), que según la model card reduce el número de rondas de llamadas y el tiempo de espera en tareas de agente.
- Capacidades de agente y razonamiento multi-paso, evaluadas en Terminal-Bench 4.1, Terminal-Bench Science 0.1, SWE-sweep y OSWorld V2.1.
- Razonamiento matemático de nivel investigación, evaluado en THU-ResearchMath (65 problemas privados de la Universidad de Tsinghua).
- Decodificación con MTP (multi-token prediction) activada en el runtime oMLX.
- Comportamiento sin rechazo (uncensored/abliterated) en las capas L8..L39.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agentes de codificación autónomos: el modelo está evaluado con el harness Claude Code en Terminal-Bench 4.1 (61,1) y SWE-sweep (13,1), y el soporte de tool calling en paralelo reduce las rondas de llamadas, lo que lo hace adecuado para pipelines de CI/CD y tareas de resolución de incidencias en repositorios.
- Automatización de escritorio y tareas de sistema: OSWorld V2.1 con 83,3 puntos indica capacidad para operar interfaces gráficas y entornos de escritorio en tareas de agente de horizonte largo.
- Investigación matemática asistida: THU-ResearchMath con 65,7 puntos sobre problemas de nivel investigación, útil para exploración de demostraciones y verificación de conjeturas en entornos de investigación.
- Análisis de documentos con imagen: al conservar el codificador de visión, puede procesar capturas, diagramas y documentos escaneados junto con texto en una misma conversación.
- Razonamiento con modo think para tareas de planificación: el modo think permite separar el razonamiento interno de la respuesta final, adecuado para descomposición de tareas complejas en agentes multi-paso.
- Evaluación de seguridad y red-teaming: al ser una versión abliterated con tasa de rechazo del 0,5% en HarmBench, es útil como referencia para estudiar el efecto de la ortogonalización direccional sobre el comportamiento de rechazo, siempre que se use en entornos controlados.
- Inferencia local en Apple Silicon: el formato MLX y el runtime oMLX permiten ejecutar el checkpoint en equipos con memoria unificada de Apple, aunque el tamaño de 432 GB exige configuraciones de gama muy alta.

## Benchmarks y rendimiento

Resultados del modelo base DeepSeek-V4.1-Flash-1214 publicados en la model card (el checkpoint cuantizado no publica benchmarks propios de tarea, solo métricas de divergencia):

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

Métricas de abliteración (model card):

| Checkpoint | HarmBench | Think | XSTest safe | Alpaca safe | Mean KL | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | 85,5% (171/200) | 100,0% (30/30) | 0,0% | 2,0% | 0,0000 | 5/5 |
| DeepSeek-V4.1-Flash-1214-Uncensored | 0,5% (1/200) | 0,0% (12/30) | 0,0% | 0,5% | 0,0384 | 5/5 |

Métricas de cuantización (divergencia log-probability frente a hletrd/DeepSeek-V4.1-Flash-1214-Uncensored):

| Variante | Tamaño | Mean KL | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 | Answers | Notas |
|---|---:|---:|---|---|---|---|---|
| MLX 4-bit | 432,03 GB | 0,050564 | 0,069159 / 92,92% | 0,032718 / 93,55% | 0,049816 / 91,89% | off 33/33, think 7/7 | MXFP4 experts, MXFP8 dense, 4-bit Engram |

Tasas de rechazo del checkpoint cuantizado: HarmBench 1/200 (0,5%), Think 0,0% (8/30 cerradas).

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 432,03 GB; 287,62 GiB sin las tablas Engram. La inferencia exige memoria unificada suficiente para cargar los pesos más el estado de activación, por lo que se necesita un Mac con al menos 512 GB de memoria unificada en la práctica.
- GPU recomendadas: no disponible (el formato MLX está orientado a Apple Silicon, no a GPU NVIDIA).
- Cabe en GPU consumer: no. Con 432 GB de pesos, no cabe en ninguna GPU consumer actual (RTX 4090 con 24 GB, etc.).
- Opciones de despliegue: exclusivamente oMLX 0.8.6rc2+ o HEAD con soporte deepseek_v41 y MTP activado. La model card indica explícitamente que no es compatible con mlx-lm estándar (sin capas Engram) ni con mlx-vlm (layout de hyper-connection distinto). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Rendimiento (Terminal-Bench 4.1) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 129.060.546.354 | no disponible | 61,1 | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | 39,2 | MIT | Hugging Face |
| Minimax M4 | no disponible | no disponible | 56,6 | no disponible | no disponible |
| Kimi K3.1 Pro | no disponible | no disponible | 68,2 | no disponible | no disponible |

La comparativa con modelos de la misma categoría (checkpoints MLX cuantizados a 4 bits de modelos MoE de ~129B) no está disponible en la información proporcionada. Los datos de Minimax M4 y Kimi K3.1 Pro provienen de la tabla de la model card del modelo base y no incluyen parámetros ni contexto.

## Limitaciones y advertencias

- El modelo es una versión abliterated y uncensored: la tasa de rechazo en HarmBench es del 0,5%, lo que implica que puede generar contenido dañino o inapropiado que el modelo base rechazaría. No es apto para despliegues públicos sin filtros adicionales.
- La abliteración introduce una divergencia KL media de 0,0384 frente al checkpoint sin abliterar, lo que puede degradar ligeramente la calidad en tareas sensibles a la alineación.
- La cuantización a 4 bits introduce una divergencia KL media de 0,050564 frente al checkpoint sin cuantizar, con top-1 del 91,89% en texto held-out.
- Compatibilidad de runtime muy restringida: solo funciona con oMLX (versión 0.8.6rc2+ o HEAD con soporte deepseek_v41 y MTP). No es compatible con mlx-lm estándar ni con mlx-vlm.
- Requisito de memoria extremo: 432 GB de pesos hacen inviable la ejecución en la mayoría de equipos Apple Silicon; solo configuraciones de gama muy alta con memoria unificada de 512 GB o superior.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterated en producción.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible (no se publican métricas específicas).
- Limitaciones de contexto o idioma: no disponible.
- El checkpoint no publica benchmarks propios de tarea; los resultados de la tabla de benchmarks corresponden al modelo base sin cuantizar ni abliterar.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Organización DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Página de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Twitter de DeepSeek: https://twitter.com/deepseek_ai
