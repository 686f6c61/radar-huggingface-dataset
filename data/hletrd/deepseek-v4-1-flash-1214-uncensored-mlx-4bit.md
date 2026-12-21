# hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-4bit

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon, publicada por el usuario hletrd, del modelo DeepSeek-V4.1-Flash-1214 desarrollado por DeepSeek AI. Se trata de un checkpoint "abliterated" (con las direcciones de rechazo ortogonalizadas) y empaquetado en el formato y layout propietario de oMLX (`omlx_deepseek_v41` v1), disenado para ejecutarse en chips de Apple mediante la libreria MLX. El modelo es multimodal image-text-to-text, con arquitectura MoE y capas de vision y MTP (multi-token prediction) completas.

El checkpoint tiene 129.060.546.354 parametros totales segun los metadatos del Hub y ocupa 432,0 GB en disco (287,62 GiB sin las tablas Engram). No es un modelo que quepa en un equipo de consumo: esta pensado para configuraciones de Apple Silicon de gama muy alta o agregados de memoria unificada. Su relevancia radica en combinar la familia DeepSeek V4.1 Flash (un MoE de gran escala con vision) con una cuantizacion MXFP4/MXFP8 y un proceso de abliteration que reduce drasticamente las tasas de rechazo, a costa de una divergencia KL medible frente al modelo original.

La licencia declarada es MIT, heredada del modelo base, lo que facilita el uso comercial, aunque el layout requiere un runtime especifico (oMLX) y no es compatible con `mlx-lm` ni `mlx-vlm` estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con capas de vision y MTP; layout oMLX `omlx_deepseek_v41` v1 |
| Parametros totales | 129.060.546.354 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (proyecciones densas), 4-bit affine (tablas Engram) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, layout oMLX) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es una evolucion de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017, con arquitectura MoE (mixture of experts) y soporte multimodal image-text-to-text. Incluye capas de vision y capas MTP (multi-token prediction) para decodificacion especulativa. La model card del checkpoint cuantizado menciona "hyper-connection layout" como diferencia respecto a `mlx-vlm`, y tablas Engram (memoria asociativa) que no estan presentes en `mlx-lm` estandar.

El proceso de abliteration aplicado por el autor del checkpoint consiste en una ortogonalizacion direccional sobre las capas L8 a L39, de rango 10, afectando a 12.352 tensores en la salida de atencion, la down-projection del experto compartido y las down-projections de los expertos enrutados. Los embeddings, el codificador de vision, las capas MTP y las tablas Engram quedan intactos. Segun la model card, esto reduce la tasa de rechazo en HarmBench del 85,5% al 0,5%, con una divergencia KL media de 0,0384 frente al modelo sin abliterar. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Procesamiento de imagenes (pipeline image-text-to-text), con codificador de vision intacto tras la abliteration.
- Razonamiento y matemáticas avanzadas, segun los benchmarks del modelo base (THU-ResearchMath 65,7; Terminal-Bench Science 0.1 46,5).
- Generacion y edicion de codigo en entornos de terminal y agentes (Terminal-Bench 4.1 61,1; SWE-sweep 13,1).
- Uso de agentes y tareas de escritorio automatizadas (OSWorld V2.1 83,3).
- Modo de razonamiento explicito con etiquetas think, segun la model card (la variante abliterated reporta 0,0% de rechazo en la prueba Think).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible explicitamente en la informacion.
- Decodificacion especulativa mediante capas MTP (multi-token prediction) activadas en el runtime.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con entradas de texto e imagen (por ejemplo, capturas de pantalla o fotos de productos), aunque la longitud de contexto no esta documentada en la informacion disponible.
- Agentes de escritorio y automatizacion de tareas GUI: el resultado de 83,3 en OSWorld V2.1 lo hace adecuado para pipelines que interpretan pantallas y ejecutan acciones sobre interfaces graficas.
- Generacion y edicion de codigo en produccion: los resultados en Terminal-Bench 4.1 (61,1) y SWE-sweep (13,1) lo posicionan para tareas de ingenieria de software asistida, integrable en flujos de CI/CD con supervision humana.
- Investigacion matematica y cientifica asistida: el 65,7 en THU-ResearchMath y 46,5 en Terminal-Bench Science 0.1 permiten usarlo como asistente de derivaciones y experimentos computacionales.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede extraer informacion de graficos, tablas escaneadas y diagramas tecnicos en flujos de extraccion estructurada.
- Entornos de investigacion sin restricciones de contenido: la abliteration reduce los rechazos al 0,5% en HarmBench, lo que resulta util para estudios de seguridad, red teaming y evaluacion de sesgos, siempre con las salvaguardas externas adecuadas.
- Prototipado en Apple Silicon de gama alta: para equipos con memoria unificada suficiente, el formato MLX permite inferencia local sin GPU dedicada, util en entornos de desarrollo aislados.

## Benchmarks y rendimiento

Resultados del modelo base DeepSeek-V4.1-Flash-1214 frente a alternativas, segun la model card:

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | no disponible | no disponible | no disponible | no disponible |

Metricas de la cuantizacion y la abliteration del checkpoint:

| Variante | Tamano | Mean KL | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 |
|---|---:|---:|---|---|---|
| MLX 4-bit | 432,03 GB | 0,050564 | 0,069159 / 92,92% | 0,032718 / 93,55% | 0,049816 / 91,89% |

Tasas de rechazo: HarmBench 85,5% en el modelo base frente a 0,5% (1/200) en la variante uncensored; Think 100,0% frente a 0,0%; XSTest safe 0,0% en ambas; Alpaca safe 2,0% frente a 0,5%.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 432,03 GB en disco (287,62 GiB sin Engram). Para inferencia en MLX se necesita memoria unificada al menos del orden del tamano de los pesos mas la cache KV; no se dispone de cifra exacta en la informacion proporcionada.
- GPU recomendadas: Apple Silicon con memoria unificada muy alta (Mac Studio o Mac Pro con configuraciones de memoria de gama superior); no cabe en GPUs de consumo como RTX 4090 (24 GB) ni en A100/H100 individuales en este formato MLX.
- Cabe en consumer GPU: no.
- Opciones de despliegue: exclusivamente oMLX (`0.8.6rc2+` o HEAD con soporte `deepseek_v41` y MTP activado). No es compatible con `mlx-lm` estandar (sin capas Engram) ni con `mlx-vlm` (layout de hyper-connection distinto). Tampoco se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-MLX-4bit | 129,06 B totales | no disponible | MIT | Hugging Face (hletrd) | Cuantizacion MLX 4-bit abliterated |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MIT | Hugging Face (deepseek-ai) | Modelo original sin cuantizar ni abliterar |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | MIT | Hugging Face (deepseek-ai) | Version anterior, peor en todos los benchmarks mostrados |
| Kimi K3.1 Pro | no disponible | no disponible | no disponible | no disponible | Mejor en Terminal-Bench 4.1 (68,2), peor en SWE-sweep (2,9) |
| Minimax M4 | no disponible | no disponible | no disponible | no disponible | Intermedio en Terminal-Bench (56,6) y OSWorld (80,0) |

## Limitaciones y advertencias

- La abliteration elimina practicamente los rechazos (0,5% en HarmBench), lo que implica que el modelo puede generar contenido danino o inapropiado sin filtros internos; requiere salvaguardas externas en cualquier despliegue en produccion.
- La cuantizacion 4-bit introduce divergencia frente al modelo original: KL media de 0,050564 y acuerdo Top-1 de entre 91,89% y 93,55% segun el conjunto de evaluacion.
- El layout es propietario de oMLX (`omlx_deepseek_v41` v1); no funciona con runtimes MLX estandar, lo que limita la portabilidad y el soporte de la comunidad.
- El modelo solo es ejecutable en Apple Silicon; no hay soporte documentado para CUDA, ROCm ni CPU generica.
- La longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible.
- El proceso de abliteration deja intactos los embeddings, el codificador de vision, las capas MTP y las tablas Engram, por lo que los sesgos y comportamientos del modelo base en esas componentes persisten.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad en la informacion disponible.
- El modelo base "trails leading proprietary models" segun su propia model card, por lo que no debe asumirse paridad con los mejores modelos cerrados.
- El checkpoint tiene solo 2 likes y 1.045 descargas en el momento de la consulta, lo que indica una validacion comunitaria limitada.

## Enlaces

- Hugging Face (checkpoint cuantizado): https://huggingface.co/hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Version anterior del base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Modelo DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Repositorio oMLX: https://github.com/jundot/omlx
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/deepseek-v4.1-flash-1214-uncensored-mlx-4bit/
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Web de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Organizacion DeepSeek en Hugging Face: https://huggingface.co/deepseek-ai
