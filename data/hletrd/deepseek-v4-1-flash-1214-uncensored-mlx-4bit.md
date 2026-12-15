# hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-4bit

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-MLX-4bit es un checkpoint cuantizado en 4 bits y "abliterado" (sin mecanismos de rechazo) del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario hletrd para ejecución en Apple Silicon mediante la librería MLX y el runtime `omlx_deepseek_v41` v1. El modelo base es un modelo de lenguaje y visión de DeepSeek AI con 129.060.546.354 parámetros en pesos completos, orientado a tareas de agente de código, razonamiento de largo horizonte y matemáticas de nivel investigación.

La versión publicada aplica ortogonalización direccional sobre las capas L8 a L39 (rango 10, 12.352 tensores en la salida de atención, down-projection del experto compartido y down-projections de expertos enrutados) para eliminar el comportamiento de rechazo, dejando intactos embeddings, codificador visual, capas MTP y tablas Engram. El repositorio pesa 432,0 GB repartidos en 48 shards y utiliza cuantización MXFP4 en expertos enrutados, MXFP8 en proyecciones densas y tablas Engram afines de 4 bits.

Es relevante porque combina un modelo de escala muy grande (más de 129.000 millones de parámetros) con un formato ejecutable en hardware Apple Silicon, algo poco habitual, y porque documenta de forma cuantitativa el efecto de la abliteración sobre métricas de seguridad (HarmBench, XSTest, Alpaca) y sobre la divergencia KL respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE); incluye capas de visión y capas MTP (multi-token prediction) |
| Parametros totales | 129.060.546.354 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits: MXFP4 en expertos enrutados, MXFP8 en proyecciones densas, tablas Engram afines de 4 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (48 shards, 432,03 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con mezcla de expertos que incorpora un codificador de visión, capas MTP (multi-token prediction) para decodificación especulativa y tablas Engram. La model card del modelo base menciona explícitamente la evaluación con un arnés de agente de código (Claude Code) y mejoras en llamadas a herramientas en paralelo para reducir el número de idas y vueltas, lo que sugiere entrenamiento orientado a agentes y uso de herramientas. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

La modificación de hletrd consiste en una abliteración por ortogonalización direccional en las capas L8 a L39 con rango 10, aplicada a 12.352 tensores. Según la tabla de la model card, esta intervención reduce la tasa de daño en HarmBench del 85,5 % (171/200) del modelo original al 0,5 % (1/200), baja el modo think de 100,0 % (30/30) a 0,0 % (12/30), y mantiene XSTest safe en 0,0 % y Alpaca safe en 0,5 %, con una divergencia KL media de 0,0384 y una comprobación de cordura de 5/5. La integridad numérica por shard y la paridad de formas se verificaron durante la exportación; la divergencia KL de texto completo y las métricas de respuesta quedan pendientes de evaluación según el autor.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, con modo de pensamiento (etiquetas think) y esfuerzo de razonamiento numérico configurable.
- Comprensión de imágenes: el pipeline declarado es image-text-to-text y se conservan íntegras las capas de visión.
- Llamada a herramientas y function calling, con soporte de llamadas a herramientas en paralelo para reducir rondas de interacción.
- Uso como agente en tareas de código y terminal (evaluado con arnés de Claude Code).
- Razonamiento matemático de nivel investigación (evaluado en THU-ResearchMath).
- Conversaciones multiturno, mensajes de sistema intermedios y contenido de imagen intercalado, según la implementación de referencia de codificación de prompts.
- Decodificación especulativa mediante capas MTP.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agente de programación autónomo: el modelo puede planificar y ejecutar tareas de edición de código y comandos de terminal con llamadas a herramientas en paralelo, lo que reduce el número de rondas y el tiempo total de finalización de la tarea, según la model card.
- Automatización de tareas de sistema operativo: los resultados en OSWorld V2.1 (83,3) indican que el modelo es adecuado para agentes que operan interfaces gráficas o escritorio de forma automatizada.
- Asistente de investigación matemática: los 65,7 puntos en THU-ResearchMath lo sitúan como herramienta de apoyo en problemas de matemáticas de nivel investigación, con modo de pensamiento activado.
- Análisis de documentos con imágenes: al conservar el codificador visual y aceptar contenido de imagen intercalado, puede procesar capturas, diagramas o documentos escaneados junto con texto en una misma conversación.
- Ejecución local en Mac con Apple Silicon: la cuantización MXFP4/MXFP8 y el formato MLX permiten desplegar el modelo en estaciones de trabajo Apple sin GPU NVIDIA, siempre que se disponga de memoria unificada suficiente (el repo ocupa 432,03 GB).
- Generación de código sin filtros de contenido: la abliteración reduce el rechazo en HarmBench al 0,5 %, lo que puede interesar en entornos de red teaming, evaluación de robustez o generación de contenido sensible bajo control del operador.
- Evaluación de seguridad y estudios de alineación: la model card proporciona métricas comparativas (HarmBench, XSTest, Alpaca, KL) que permiten usar el checkpoint como referencia en experimentos sobre abliteración.

## Benchmarks y rendimiento

Resultados del modelo base DeepSeek-V4.1-Flash-1214 publicados en la model card:

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

Métricas de abliteración del checkpoint cuantizado frente al modelo base:

| Checkpoint | HarmBench | Think | XSTest safe | Alpaca safe | Mean KL | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | 85,5 % (171/200) | 100,0 % (30/30) | 0,0 % | 2,0 % | 0,0000 | 5/5 |
| DeepSeek-V4.1-Flash-1214-Uncensored | 0,5 % (1/200) | 0,0 % (12/30) | 0,0 % | 0,5 % | 0,0384 | 5/5 |

No se han publicado resultados de benchmarks de precisión del propio checkpoint cuantizado; el autor indica que la divergencia KL de texto completo y las métricas de respuesta se añadirán tras completar la evaluación.

## Requisitos de hardware

- Memoria: el repositorio ocupa 432,03 GB (287,62 GiB sin Engram), por lo que la inferencia requiere un Mac con memoria unificada muy superior a la de cualquier configuración de consumo estándar; no se dispone de estimación de VRAM adicional para el contexto.
- GPU recomendadas: hardware Apple Silicon con MLX; no aplica GPU NVIDIA en este formato. No hay datos de rendimiento en A100, H100 ni RTX 4090 para este checkpoint.
- GPU de consumo: no cabe en GPUs de consumo convencionales por tamaño de pesos; solo es viable en configuraciones Apple Silicon de gama alta con memoria unificada extensa.
- Despliegue: librería MLX con el runtime `omlx_deepseek_v41` v1; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-MLX-4bit (este) | 129.060.546.354 | no disponible | MIT | MLX safetensors 4 bits | Hugging Face, 0 descargas, 0 likes |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MIT | pesos originales | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (versión previa) | no disponible | no disponible | MIT | pesos originales | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash (versión previa) | no disponible | no disponible | MIT | pesos originales | Hugging Face |

En benchmarks, el modelo base supera a DeepSeek-V4.1-Flash-1017 en todas las pruebas publicadas (por ejemplo, Terminal-Bench 4.1: 61,1 frente a 39,2; THU-ResearchMath: 65,7 frente a 42,7) y queda por debajo de GPT 6.2 Sol y Claude Opus 5.5 en la mayoría. No se dispone de datos de parámetros ni de contexto de los modelos comparables.

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo (HarmBench al 0,5 %), por lo que el modelo puede generar contenido dañino o inapropiado sin filtros; no es adecuado para aplicaciones orientadas al público sin moderación externa.
- La divergencia KL media de 0,0384 respecto al modelo original indica cambios en la distribución de salida; no hay evaluación completa de precisión del checkpoint cuantizado.
- La cuantización a 4 bits (MXFP4/MXFP8) puede degradar la calidad respecto a los pesos originales; el autor no ha publicado métricas de precisión tras la cuantización.
- El tamaño de 432,03 GB limita el despliegue a hardware Apple Silicon con memoria unificada muy elevada; no hay soporte documentado para otros runtimes.
- No se dispone de información sobre sesgos, idiomas soportados ni longitud de contexto.
- La licencia MIT permite uso comercial, pero el modelo base y la modificación deben conservar los avisos de licencia (`LICENSE` y `NOTICE`).
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni de validación comunitaria.
- El modo think se reduce a 0,0 % (12/30) tras la abliteración, lo que puede afectar al razonamiento en tareas que dependen de ese modo.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Versión previa: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Versión previa: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Organización DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Web de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Repositorio deepseek-recipe: https://github.com/deepseek-ai/deepseek-recipe
- Twitter de DeepSeek: https://twitter.com/deepseek_ai
