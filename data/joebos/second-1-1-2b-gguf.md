# joebos/Second-1.1-2B-GGUF

## Resumen

Second-1.1-2B-GGUF es la distribucion cuantizada del modelo Second-1.1-2B, un modelo de lenguaje de 1.881.825.088 parametros (aproximadamente 1,88 mil millones) desarrollado por joebos y especializado en el analisis de partidas de ajedrez. El modelo base se distribuye en safetensors bajo el identificador joebos/Second-1.1-2B, mientras que este repositorio ofrece los pesos en formato GGUF con cuantizacion Q4_K_M, pensados para ejecucion local en navegador mediante WebAssembly (wllama) o en escritorio con llama.cpp.

El modelo resuelve un problema concreto: ofrecer revision y estudio de partidas de ajedrez (post-game review) ejecutandose de forma local, sin depender de servicios en la nube. Segun la model card, es el modelo por defecto del navegador para la aplicacion Second, disponible como extension de Chrome y Edge, y esta disenado explicitamente para no intervenir durante partidas en vivo ni en puzles (la extension falla de forma cerrada en esos casos).

Su relevancia actual radica en la combinacion de un tamano reducido (apto para consumer hardware e incluso navegador), una licencia permisiva Apache 2.0 y un enfoque de uso muy acotado (analisis de ajedrez) con evaluacion publicada sobre un testset congelado de 320 elementos. La longitud de contexto no esta documentada en la informacion disponible; el ejemplo de ejecucion de la model card usa `-c 1024`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, detalle no especificado) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa 1024 tokens) |
| Tipos de cuantizacion | Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (monolitico y shards para navegador); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, innovaciones concretas). Se sabe que es un modelo de ~1,88 mil millones de parametros con un template de prompt estructurado y "non-thinking" documentado en `docs/prompt_format.md`, lo que indica un formato de entrada especifico para tareas de ajedrez y ausencia de modo de razonamiento extendido.

Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card menciona un sistema de evaluacion con "Reward v3" y una rubrica "debiased" puntuada por un modelo externo (gemini-3.8-flash), lo que sugiere un proceso de optimizacion orientado a recompensa, pero no se confirma el metodo de entrenamiento. Los tags incluyen chess, lichess y stockfish, lo que apunta a datos y herramientas del dominio del ajedrez.

## Capacidades

- Generacion de texto orientada al dominio del ajedrez: analisis y revision de partidas (post-game review).
- Evaluacion de posiciones y veredictos sobre jugadas, con una "verdict accuracy" reportada del 100 % en el testset interno.
- Generacion de explicaciones con control de longitud: la metrica "Length in Target Band" es del 100 % en el testset.
- Ejecucion local en navegador (Chrome y Edge) mediante WebAssembly con wllama, usando shards de menos de 500 MB.
- Ejecucion en escritorio con llama.cpp.
- Formato de prompt estructurado y template "non-thinking" documentado.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni multilingueismo mas alla del ingles.

## Casos de uso

- Revision de partidas de ajedrez: el modelo analiza una partida ya finalizada y genera comentarios sobre las jugadas, aprovechando su entrenamiento especifico en ajedrez (tags chess, lichess, stockfish) y su template de prompt estructurado.
- Estudio y entrenamiento personal: un jugador puede cargar el modelo en local para repasar partidas propias sin enviar datos a la nube, gracias a la licencia Apache 2.0 y al formato GGUF.
- Extension de navegador: integracion en Chrome y Edge como asistente de analisis post-partida, con ejecucion en WebAssembly y shards de menos de 500 MB compatibles con la cache OPFS.
- Aplicaciones de escritorio offline: despliegue con llama.cpp en equipos sin GPU dedicada, dado el reducido tamano del modelo cuantizado (~1,2 GB en Q4_K_M).
- Demos web sin instalacion: uso del Space joebos/second-chess-demo como referencia para integrar el modelo en una interfaz web.
- Evaluacion y benchmarking de modelos de dominio: el repositorio publica informes de evaluacion (eval/reports) que sirven como referencia para comparar modelos especializados en ajedrez.
- Prototipado de asistentes de ajedrez con salvaguardas: el diseno "fail closed" durante partidas en vivo y puzles (extension/src/lock.ts) sirve de ejemplo para implementar restricciones de uso en produccion.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el testset congelado `testset-1.1` (320 elementos, Reward v3):

| Metrica | Resultado |
|---|---|
| Hard-Fail Rate | 2,81 % (9 / 320) |
| Mean Reward | 0,9530 |
| Verdict Accuracy | 100,0 % |
| Length in Target Band | 100,0 % |
| Debiased Rubric (gemini-3.8-flash) | 3,60 / 5,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M monolitico ocupa aproximadamente 1,2 GB, por lo que la inferencia cabe en GPUs consumer con 4 GB o mas de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente; el modelo tambien puede ejecutarse en CPU.
- Cabe en consumer GPU: si, con amplio margen, dado el tamano del archivo cuantizado.
- Ejecucion en navegador: Chrome y Edge mediante wllama (WebAssembly), con tres shards de menos de 500 MB para cache OPFS.
- Opciones de despliegue: llama.cpp (llama-cli con `--hf-file`), wllama (WebAssembly), y cualquier runner compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Second-1.1-2B-GGUF | ~1,88 B | no disponible | Apache 2.0 | GGUF |
| Alternativas de ~2 B en GGUF | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: el modelo esta especializado en analisis de ajedrez; su uso como modelo generalista de texto no esta respaldado por la documentacion.
- Solo ingles: el unico idioma declarado es `en`.
- Contexto limitado o no documentado: el ejemplo de la model card usa 1024 tokens, lo que restringe conversaciones y partidas largas.
- Riesgo de alucinacion: no se documentan medidas especificas de mitigacion mas alla de las metricas del testset interno; el Hard-Fail Rate del 2,81 % indica que una fraccion de las salidas falla.
- Benchmarks no estandarizados: las metricas publicadas (Mean Reward, Debiased Rubric) son internas y no comparables directamente con MMLU, HumanEval o GSM8K.
- Restricciones de uso: la model card indica que el modelo es estrictamente para revision y estudio post-partida; la extension falla de forma cerrada durante partidas en vivo y puzles.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento fuera del dominio del ajedrez.
- Sin datos de arquitectura ni de entrenamiento: dificulta evaluar sesgos y comportamiento fuera de distribucion.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/joebos/Second-1.1-2B-GGUF
- Modelo base (safetensors): https://huggingface.co/joebos/Second-1.1-2B
- Demo web: https://huggingface.co/spaces/joebos/second-chess-demo
- Extension Chrome Web Store: https://chromewebstore.google.com/detail/second-local-ai-chess-coa/ddckghabjikodlmagijjaljbdcebeglb
- Landing page: https://kleinebossie.github.io/second
- Codigo fuente e informes de evaluacion: https://github.com/kleinebossie/second
- Informe de evaluacion: https://github.com/kleinebossie/second/blob/main/eval/reports/Second-1.1-2B.md
- Formato de prompt: https://github.com/kleinebossie/second/blob/main/docs/prompt_format.md
- wllama (WebAssembly): https://github.com/ngxson/wllama
