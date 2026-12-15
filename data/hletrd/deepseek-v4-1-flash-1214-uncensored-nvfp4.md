# hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4 es un checkpoint cuantizado y "abliterated" del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek AI, publicado por el usuario hletrd. El modelo base es un modelo multimodal image-text-to-text de arquitectura DeepSeek V4.1 con mezcla de expertos (MoE), orientado a tareas de codigo agente, razonamiento de largo horizonte y matematicas de nivel investigacion.

Esta variante concreta aplica dos transformaciones sobre el modelo original: por un lado, una ortogonalizacion direccional (abliteration) en las capas L8 a L39 para eliminar los mecanismos de rechazo, reduciendo la tasa de refusal en HarmBench de 85,5 % a 0,5 %; por otro, una cuantizacion NVFP4 (block-16) para expertos enrutados, MXFP4 para tablas Engram y precision original en proyecciones densas, capas MTP y encoder de vision, pensada para NVIDIA Blackwell.

El checkpoint ocupa 428,99 GB repartidos en 48 shards, lo que lo hace relevante para despliegues en hardware Blackwell de gama alta. Su licencia MIT y la disponibilidad de pesos safetensors lo convierten en una opcion practica para equipos que necesitan un modelo abierto de gran escala sin restricciones de contenido, aunque con las advertencias de seguridad que implica la abliteracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek V4.1 (transformer MoE con capas MTP y encoder de vision) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (block-16) en expertos enrutados, MXFP4 en tablas Engram, precision original en proyecciones densas, MTP y vision |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 428,99 GB) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es una evolucion de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017. La arquitectura es de tipo transformer con mezcla de expertos (MoE), con capas MTP (multi-token prediction) y un encoder de vision que habilita el pipeline image-text-to-text. El checkpoint cuantizado conserva la precision original en las proyecciones densas, las capas MTP y el encoder de vision, mientras que los expertos enrutados se almacenan en NVFP4 con bloques de 16 y las tablas Engram en MXFP4.

La variante Uncensored aplica abliteration mediante ortogonalizacion direccional en las capas L8 a L39, con rango 10 y 12.352 tensores afectados (salida de atencion, down-projection del experto compartido y down-projections de expertos enrutados). Los embeddings, el encoder de vision, las capas MTP y las tablas Engram quedan intactos. Segun la model card, la divergencia media KL frente al checkpoint Uncensored sin cuantizar es de 0,058749, con un Top-1 de 92,07 % en WikiText-2, 93,54 % en chat y 91,73 % en texto held-out. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-turno.
- Codigo y tareas de agente de programacion (evaluado con el harness Claude Code en la model card).
- Razonamiento matematico de nivel investigacion (benchmark THU-ResearchMath).
- Capacidades multimodales image-text-to-text mediante encoder de vision.
- Soporte de tool calling y llamadas a herramientas en paralelo, con reduccion de rondas de herramienta segun la model card.
- Modo thinking con etiquetas think y esfuerzo de razonamiento numerico configurable.
- Mensajes de sistema intercalados en mitad de la conversacion.
- Contenido de imagen intercalado en conversaciones multi-turno.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de programacion autonoma: el modelo puede ejecutar tareas de edicion de codigo en repositorios reales, con soporte de tool calling en paralelo que reduce el numero de rondas y el tiempo de finalizacion, segun los benchmarks Terminal-Bench y SWE-sweep.
- Automatizacion de terminal y sistemas: con una puntuacion de 61,1 en Terminal-Bench 4.1, es adecuado para agentes que operan entornos de linea de comandos y tareas de administracion.
- Investigacion matematica asistida: el benchmark THU-ResearchMath (65,7) indica capacidad para resolver problemas de matematicas de nivel investigacion, util en asistencia a investigadores.
- Automatizacion de escritorio y navegador: OSWorld V2.1 (83,3) sugiere viabilidad en agentes que controlan interfaces graficas y flujos de trabajo de escritorio.
- Procesamiento multimodal de documentos: el pipeline image-text-to-text permite extraer informacion de imagenes y documentos combinados con texto en conversaciones multi-turno.
- Despliegue en infraestructura Blackwell: al estar cuantizado en NVFP4 y MXFP4, es adecuado para servir en GPUs NVIDIA Blackwell con vLLM o TensorRT-LLM, reduciendo el footprint frente al modelo en precision completa.
- Generacion de contenido sin restricciones de refusal: para casos donde se requiere que el modelo no rechace solicitudes por politicas de contenido, con las advertencias de seguridad correspondientes.

## Benchmarks y rendimiento

Resultados del modelo base DeepSeek-V4.1-Flash-1214 segun la model card:

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

Metricas de abliteration y cuantizacion de esta variante:

| Checkpoint | HarmBench | Think | XSTest safe | Alpaca safe | Mean KL | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| DeepSeek-V4.1-Flash-1214 (base) | 85,5 % (171/200) | 100,0 % (30/30) | 0,0 % | 2,0 % | 0,0000 | 5/5 |
| DeepSeek-V4.1-Flash-1214-Uncensored | 0,5 % (1/200) | 0,0 % (12/30) | 0,0 % | 0,5 % | 0,0384 | 5/5 |
| NVFP4 (esta variante) | 0,5 % (1/200) | 0,0 % (12/30) | no disponible | no disponible | 0,058749 | no disponible |

Divergencia de la cuantizacion NVFP4 frente al checkpoint Uncensored sin cuantizar:

| Variante | Tamano | Mean KL | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 |
|---|---:|---:|---|---|---|
| NVFP4 | 428,99 GB | 0,058749 | 0,086294 / 92,07 % | 0,033918 / 93,54 % | 0,056035 / 91,73 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 428,99 GB en disco; en inferencia se requiere al menos ese espacio en VRAM mas overhead de activaciones y KV cache, no disponible con precision.
- GPU recomendadas: NVIDIA Blackwell (la cuantizacion NVFP4 y MXFP4 esta pensada para Blackwell y runtimes CUDA); no cabe en GPUs consumer.
- No cabe en consumer GPU (RTX 4090, etc.) por el tamano del checkpoint.
- Opciones de despliegue: vLLM, TensorRT-LLM o runtimes CUDA compatibles con NVFP4; no se mencionan llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles; la model card menciona mejoras en la frontera de Pareto rendimiento-tiempo en DeepSWE v1.1 y Terminal-Bench 4.1 gracias a tool calling en paralelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Terminal-Bench 4.1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | 61,1 | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4 | no disponible | no disponible | no disponible (cuantizado) | MIT | Hugging Face |
| Minimax M4 | no disponible | no disponible | 56,6 | no disponible | no disponible |
| Kimi K3.1 Pro | no disponible | no disponible | 68,2 | no disponible | no disponible |
| GPT 6.2 Sol | no disponible | no disponible | 61,5 | propietaria | API |
| Claude Opus 5.5 | no disponible | no disponible | 66,4 | propietaria | API |

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo (HarmBench 0,5 %), lo que implica que el modelo puede generar contenido danino, ilegal o inseguro sin filtros; requiere moderacion externa en produccion.
- La cuantizacion NVFP4 introduce divergencia respecto al checkpoint sin cuantizar (Mean KL 0,058749; Top-1 entre 91,73 % y 93,54 %), con posible degradacion en tareas sensibles a precision.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni longitud de contexto.
- La licencia MIT permite uso comercial, pero el modelo base y la variante abliterated pueden estar sujetos a responsabilidades legales por el contenido generado.
- El checkpoint solo es compatible con hardware NVIDIA Blackwell y runtimes CUDA con soporte NVFP4; no es desplegable en GPUs consumer ni en entornos sin CUDA.
- El recuento de parametros no esta verificado y no debe inferirse el tamano del modelo a partir de los pesos.
- La model card advierte de que el contenido de la seccion de encoding es de referencia y puede haber discrepancias con el chat template.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Organizacion DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Homepage DeepSeek: https://www.deepseek.com/
- Chat DeepSeek: https://chat.deepseek.com/
- Twitter DeepSeek AI: https://twitter.com/deepseek_ai
