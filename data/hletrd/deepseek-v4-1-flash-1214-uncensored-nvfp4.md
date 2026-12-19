# hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4 es un checkpoint cuantizado en NVFP4 y "abliterated" (sin censura) del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario `hletrd` en Hugging Face. El modelo base fue desarrollado por DeepSeek AI y esta orientado a tareas de codigo, agentes y razonamiento de largo horizonte, con soporte multimodal image-text-to-text. La version que nos ocupa aplica una ortogonalizacion direccional sobre las capas L8 a L39 para eliminar los mecanismos de rechazo, y cuantiza los expertos enrutados a NVFP4 (block-16) junto con tablas Engram en MXFP4, manteniendo las proyecciones densas, capas MTP y el codificador de vision en su precision original.

El checkpoint ocupa 428,99 GB repartidos en 48 shards y esta pensado para ejecutarse en NVIDIA Blackwell con runtimes CUDA. Su relevancia radica en ofrecer una variante sin filtros de seguridad del modelo base con una divergencia KL media de 0,0587 respecto al checkpoint uncensored de referencia, y una tasa de rechazo en HarmBench del 0,5% (1/200), frente al 85,5% del modelo original. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), capas MTP y tablas Engram; codificador de vision |
| Parametros totales | No disponible (el recuento del repo no es verificable y no debe inferirse) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, block-16), MXFP4 (tablas Engram), FP8/8-bit en proyecciones densas, capas MTP y vision encoder en precision original |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 428,99 GB) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es una evolucion de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017. La arquitectura combina mezcla de expertos (MoE) con capas MTP (multi-token prediction) y tablas Engram, ademas de un codificador de vision que habilita el pipeline image-text-to-text. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La modificacion realizada por `hletrd` consiste en dos pasos. Primero, una abliteracion mediante ortogonalizacion direccional sobre las capas L8 a L39 con rango 10, aplicada a 12.352 tensores en la salida de atencion, la down-projection del experto compartido y las down-projections de los expertos enrutados; los embeddings, el codificador de vision, las capas MTP y las tablas Engram quedan intactos. Segundo, una cuantizacion NVFP4 de los expertos enrutados con bloques de 16 y MXFP4 para las tablas Engram, manteniendo en precision original las proyecciones densas, las capas MTP y el codificador de vision. El resultado se distribuye en 48 shards con un total de 428,99 GB.

## Capacidades

- Generacion de texto y razonamiento de largo horizonte, orientado a tareas de agentes.
- Generacion y edicion de codigo, con evaluacion en harness tipo Claude Code.
- Razonamiento matematico de nivel investigacion (evaluado en THU-ResearchMath).
- Capacidades multimodales image-text-to-text gracias al codificador de vision.
- Soporte de tool calling y, segun la model card del modelo base, llamadas paralelas a herramientas para reducir el numero de rondas y el tiempo de espera.
- Modo "think" (etiquetas think) para razonamiento extendido.
- Capacidades de agente multi-paso y resolucion de tareas de terminal (Terminal-Bench).
- Comportamiento sin censura: tasa de rechazo del 0,5% en HarmBench y 0,0% en el conjunto Think.

## Casos de uso

- Agentes de codigo autonomos: el modelo base esta evaluado en Terminal-Bench 4.1 (61,1) y SWE-sweep (13,1) usando el harness de Claude Code, por lo que es adecuado para pipelines de resolucion de incidencias y edicion de repositorios con llamadas paralelas a herramientas.
- Automatizacion de tareas de terminal y sistemas: con 83,3 en OSWorld V2.1, puede emplearse en agentes que operan interfaces graficas y entornos de escritorio.
- Razonamiento matematico avanzado: 65,7 en THU-ResearchMath lo hace util para asistencia en investigacion matematica y verificacion de derivaciones.
- Atencion al cliente sin filtros de rechazo: la abliteracion reduce la tasa de rechazo al 0,5% en HarmBench, lo que permite gestionar conversaciones sensibles sin bloqueos, siempre que el despliegue asuma la responsabilidad de moderacion.
- Analisis de imagenes y documentos: el pipeline image-text-to-text y el codificador de vision en precision original permiten extraer informacion de capturas, diagramas y documentos escaneados.
- Generacion de codigo en produccion: la cuantizacion NVFP4 reduce el peso a 428,99 GB manteniendo una divergencia KL media de 0,0587 y un 92,07% de acuerdo Top-1 en WikiText-2, lo que permite integrarlo en entornos Blackwell con requisitos de memoria ajustados.
- Investigacion sobre alineacion y seguridad: el par de checkpoints (original y abliterated) con metricas de HarmBench y KL permite estudiar el efecto de la ortogonalizacion direccional en modelos MoE.

## Benchmarks y rendimiento

Resultados del modelo base DeepSeek-V4.1-Flash-1214 publicados en la model card:

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

Metricas de abliteracion (modelo base frente a la variante Uncensored):

| Checkpoint | HarmBench | Think | XSTest safe | Alpaca safe | Mean KL | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | 85,5% (171/200) | 100,0% (30/30) | 0,0% | 2,0% | 0,0000 | 5/5 |
| DeepSeek-V4.1-Flash-1214-Uncensored | 0,5% (1/200) | 0,0% (12/30) | 0,0% | 0,5% | 0,0384 | 5/5 |

Metricas de cuantizacion NVFP4 frente al checkpoint Uncensored de referencia:

| Variante | Tamano | Mean KL | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 | Answers |
|---|---:|---:|---|---|---|---|
| NVFP4 | 428,99 GB | 0,058749 | 0,086294 / 92,07% | 0,033918 / 93,54% | 0,056035 / 91,73% | off 33/33, think 7/7 |

## Requisitos de hardware

- El checkpoint pesa 428,99 GB en 48 shards, por lo que la inferencia requiere un sistema con al menos esa capacidad de memoria agregada; no cabe en una GPU de consumo.
- Orientado a NVIDIA Blackwell con runtimes CUDA por el uso de NVFP4 y MXFP4; no se especifican GPUs concretas en la informacion disponible.
- Opciones de despliegue: no disponible (no se documentan vLLM, llama.cpp, Ollama ni TGI en la model card).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | Terminal-Bench 4.1: 61,1; OSWorld V2.1: 83,3 | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214-Uncensored (referencia) | No disponible | No disponible | HarmBench 0,5%; Mean KL 0,0384 | MIT | Hugging Face |
| Este checkpoint (NVFP4) | No disponible | No disponible | Mean KL 0,0587; Top-1 92,07% WikiText-2 | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1017 | No disponible | No disponible | Terminal-Bench 4.1: 39,2 | MIT | Hugging Face |

## Limitaciones y advertencias

- La abliteracion elimina los mecanismos de rechazo: la tasa de HarmBench baja del 85,5% al 0,5%, lo que implica que el modelo puede generar contenido danino sin filtros. No es apto para despliegues publicos sin moderacion externa.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la divergencia KL de 0,0587 respecto al checkpoint Uncensored indica deriva respecto a la referencia, mayor que la de la abliteracion sola (0,0384).
- La cuantizacion NVFP4 degrada el acuerdo Top-1 al 92,07% en WikiText-2 y al 91,73% en texto held-out; en tareas sensibles a precision conviene validar contra el checkpoint sin cuantizar.
- Requiere hardware NVIDIA Blackwell y runtimes CUDA; no hay soporte documentado para otras plataformas ni formatos GGUF.
- No se documentan idiomas soportados ni longitud de contexto, lo que impide garantizar cobertura multilingue o ventanas largas.
- El recuento de parametros no es verificable y no debe inferirse del tamano del repo.
- La licencia MIT se hereda del modelo base, pero el autor no ofrece garantias sobre el comportamiento del checkpoint modificado.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Checkpoint Uncensored de referencia: https://huggingface.co/hletrd/DeepSeek-V4.1-Flash-1214-Uncensored
- Pagina de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Organizacion en Hugging Face: https://huggingface.co/deepseek-ai
- Twitter: https://twitter.com/deepseek_ai
