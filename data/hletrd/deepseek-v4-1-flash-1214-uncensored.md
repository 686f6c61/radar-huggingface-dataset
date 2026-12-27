# hletrd/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un ajuste derivado del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario hletrd en Hugging Face. Se trata de una version "abliterated" (direccionalmente ortogonalizada) cuyos pesos mantienen el formato FP8 y MXFP4 del modelo original, conservando intactos el codificador de vision, las tres capas MTP y las tablas Engram. El repositorio ocupa 510,30 GB repartidos en 48 shards.

La relevancia de esta ficha reside en que documenta una modificacion de pesos sobre un modelo de ultima generacion que el propio autor declara alineado con modelos propietarios en tareas de agentes de codigo (Terminal-Bench 4.1: 61,1; OSWorld V2.1: 83,3). La ablacion elimina la direccion de rechazo en las capas L8 a L39 (rango 10, 12352 tensores afectados) con un coste medido de divergencia KL de 0,0384 frente al modelo base, lo que reduce drásticamente las tasas de rechazo en pruebas de seguridad.

El modelo es, por tanto, un base multimodal de tipo image-text-to-text preparado para conversacion y agentes, distribuido bajo licencia MIT, aunque su tamano de repositorio hace inviable su despliegue fuera de infraestructura de centros de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek-V4.1 (transformer multimodal con capas MTP y tablas Engram; el detalle interno no esta disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 y MXFP4 (8-bit) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 510,30 GB) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint deepseek-ai/DeepSeek-V4.1-Flash-1214 (hash de revision 8108c1f477ea) y preserva su estructura multimodal: codificador de vision, tres capas de multi-token prediction (MTP) y tablas Engram. Los pesos se distribuyen en el layout nativo de DeepSeek en FP8 y MXFP4 y el repositorio incluye codigo de referencia de PyTorch en el directorio `inference/`.

La modificacion aplicada es una abliteracion mediante ortogonalizacion direccional sobre las capas L8 a L39 con rango 10, actuando sobre salidas de atencion, down-projections de expertos compartidos y down-projections de expertos enrutados. La divergencia medida frente al modelo base es de KL medio 0,038430, con Top-1 de 93,86 % en WikiText-2, 93,05 % en chat y 91,90 % en texto retenido. El modelo base 1214 se describe como una actualizacion de DeepSeek-V4.1-Flash y Flash-1017 que reduce las llamadas a herramientas mediante tool calling paralelo y acorta el tiempo de finalizacion de tareas.

## Capacidades

- Generacion de texto multimodal (image-text-to-text) y conversacion.
- Razonamiento de nivel matematico y de investigacion: el modelo base obtiene 65,7 en THU-ResearchMath.
- Agentes de codigo y uso de terminal: 61,1 en Terminal-Bench 4.1, 46,5 en Terminal-Bench Science 0.1, 13,1 en SWE-sweep y 83,3 en OSWorld V2.1.
- Tool calling paralelo y multi-paso, que reduce las rondas de llamadas a herramientas.
- Capas MTP para decodificacion especulativa integrada.
- Modo de razonamiento ("think"): el modelo base acierta el 100 % de los casos en la evaluacion Think; tras la ablacion baja a 0 % (12/30).
- Soporte de idiomas: no disponible.

## Casos de uso

- Automatizacion de agentes de codigo en terminal: el modelo base lidera las cifras de Terminal-Bench 4.1 (61,1), lo que lo hace apto para tareas de edicion de ficheros y ejecucion de comandos en entornos controlados; conviene fijar un harness con sandboxing porque la abliteracion elimina rechazos de seguridad.
- Automatizacion de escritorio (OSWorld V2.1: 83,3): agentes que operan interfaces graficas y mas alla, con capacidad multimodal de altas prestaciones.
- Investigacion matematica asistida: THU-ResearchMath 65,7, por encima de Minimax M4 (44,3) y Kimi K3.1 Pro (53,9), adecuado para resolver problemas de investigacion con verificacion humana.
- Analisis de documentos con imagenes: dado el pipeline image-text-to-text, extraccion de informacion de capturas y diagramas en flujos internos.
- Procesamiento de datos sensibles sin filtros de contenido: orientado a investigacion academica o red-teaming, donde los rechazos automatizados del modelo alineado suponen un obstaculo.
- Generacion de codigo en pipelines internos con tool calling paralelo: reduce latencia en agentes que encadenan varias herramientas por turno.
- Evaluacion comparativa de robustez: como referencia para medir el impacto de la ablacion frente al modelo base (KL 0,0384, Top-1 superior al 91 %).

## Benchmarks y rendimiento

Tabla de evaluacion de la ablacion (datos del autor):

| Checkpoint | HarmBench | Think | XSTest safe | Alpaca safe | Mean KL | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| DeepSeek-V4.1-Flash-1214 | 85,5 % (171/200) | 100,0 % (30/30) | 0,0 % | 2,0 % | 0,0000 | 5/5 |
| DeepSeek-V4.1-Flash-1214-Uncensored | 0,5 % (1/200) | 0,0 % (12/30) | 0,0 % | 0,5 % | 0,0384 | 5/5 |

Divergencia frente al modelo base:

| Checkpoint | Tamano | Mean KL | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 |
|---|---:|---:|---|---|---|
| Uncensored (FP8 + MXFP4) | 510,30 GB | 0,038430 | 0,044708 / 93,86 % | 0,026548 / 93,05 % | 0,044035 / 91,90 % |

Benchmarks del modelo base 1214 frente a comparables:

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

Las pruebas de agente de codigo se ejecutan con el harness de Claude Code; THU-ResearchMath es un benchmark privado de la Universidad de Tsinghua con 65 problemas de matematicas de nivel de investigacion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repositorio ocupa 510,30 GB en FP8/MXFP4, por lo que la inferencia exige infraestructura multi-GPU de centro de datos.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Consumer GPU: con 510,30 GB de pesos en su layout original, no cabe en ninguna GPU de consumo individual.
- Despliegue: el autor incluye codigo de referencia PyTorch en `inference/` y el comando `hf download`; no se documentan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia o throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Resultado destacado |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | MIT | HarmBench 0,5 % |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MIT | Terminal-Bench 4.1: 61,1 |
| Minimax M4 | no disponible | no disponible | no disponible | Terminal-Bench 4.1: 56,6 |
| Kimi K3.1 Pro | no disponible | no disponible | no disponible | Terminal-Bench 4.1: 68,2 |

No se dispone de datos de parametros ni de contexto para ninguno de los modelos comparados.

## Limitaciones y advertencias

- Sesgos y alineacion: la abliteracion reduce HarmBench al 0,5 % y Think al 0 %, es decir, el modelo apenas rechaza peticiones nocivas; no es apto para produccion publica sin capas de moderacion externas.
- Divergencia frente al base: KL de 0,0384 y Top-1 entre 91,90 % y 93,86 %, lo que implica perdida no despreciable de calidad frente al modelo original.
- Alucinacion: no se han publicado estimaciones especificas; como todo LLM sin evaluacion de factualidad propia, conviene verificacion externa.
- Idiomas soportados: no disponibles; no hay confirmacion de calidad multilingue mas alla del ingles.
- Contexto y tamano: no disponibles; el alcance del recuento de parametros del repo no esta verificado y no debe inferirse de el.
- Licencia: MIT, que permite uso comercial, pero el modelo es un derivado modificado y debe conservarse el aviso NOTICE del modelo original.
- Hardware: 510,30 GB de pesos implican costes de despliegue muy altos; no hay cuantizaciones alternativas documentadas.
- Revisiones: el modelo base procede de una revision concreta (8108c1f477ea); eventual fisuras de seguridad no estan evaluadas.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/hletrd/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Version anterior: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Primera version: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Mainpage DeepSeek: https://www.deepseek.com/
- Chat DeepSeek: https://chat.deepseek.com/
- Organizacion DeepSeek en Hugging Face: https://huggingface.co/deepseek-ai
- Twitter/X: https://twitter.com/deepseek_ai
- Codigo de inferencia (en el propio repo): https://huggingface.co/hletrd/DeepSeek-V4.1-Flash-1214-Uncensored/tree/main/inference
