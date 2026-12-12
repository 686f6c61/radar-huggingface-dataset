# hletrd/kanana-2-3b-instruct-Uncensored-NVFP4

## Resumen

kanana-2-3b-instruct-Uncensored-NVFP4 es una cuantizacion en formato NVFP4 (FP4 de 4 bits con escalas de bloque) del modelo hletrd/kanana-2-3b-instruct-Uncensored, publicado por el usuario hletrd. El modelo base es una variante "abliterated" (sin el mecanismo de rechazo alineado) del Kanana 2 de 3B parametros, construido sobre la arquitectura Qwen3, orientado a generacion de texto conversacional en coreano e ingles.

La relevancia de esta publicacion es fundamentalmente tecnica: demuestra un pipeline de cuantizacion a 4 bits (NVFP4) con un metodo propio que combina Full-Hessian Block-OBS, GPTQ intra-bloque, reajuste de escalas y descenso por coordenadas, reduciendo el error cuadratico medio ponderado por Hessiano un 87,85% respecto al redondeo directo (round-to-nearest). El resultado ocupa 2,26 GB frente a los 3.180.636.672 parametros del modelo original en BF16.

Se trata de un modelo pequeno (3B parametros) pensado para despliegue en hardware modesto, con licencia Kanana Open License Agreement y soporte de los idiomas coreano e ingles. No hay datos publicados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas que aporta la model card son de fidelidad de cuantizacion (KL divergence), no de rendimiento en tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), 32 capas |
| Parametros totales | 3.180.636.672 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (`nvfp4-pack-quantized`, group size 16), W4A16 y W4A4; 224 lineales cuantizados en 32 capas; `embed_tokens`, `lm_head` y normas preservados en BF16 |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Kanana Open License Agreement (license: other) |
| Formato de pesos | safetensors, `compressed-tensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen3 con 3.180.636.672 parametros distribuidos en 32 capas. La variante "abliterated" del modelo base implica la eliminacion de la direccion de rechazo en el espacio de activaciones, de modo que el modelo deja de negarse a responder ante peticiones que el modelo original rechazaria. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO aplicadas al modelo base.

La innovacion tecnica de esta publicacion reside en la cuantizacion. Se aplica NVFP4 con `compressed-tensors` y group size 16 sobre 224 capas lineales, manteniendo embeddings, cabeza de salida y normalizaciones en BF16. El pipeline combina Full-Hessian Block-OBS, GPTQ intra-bloque, reajuste de escalas y descenso por coordenadas, calibrado sobre el corpus `chunkq38-q4code.txt` sin solapamiento con los conjuntos de evaluacion. Segun la model card, el error cuadratico medio ponderado por Hessiano se reduce un 87,85% frente al redondeo directo. Se ofrecen dos modos: W4A16 (pesos a 4 bits, activaciones a 16 bits) y W4A4 (pesos y activaciones a 4 bits).

## Capacidades

- Generacion de texto conversacional multi-turno en coreano e ingles.
- Razonamiento de un solo paso y respuesta a instrucciones; la model card menciona un "modo think" evaluado con HarmBench-100 Think, lo que sugiere soporte de etiquetas think para razonamiento explicito.
- Generacion de codigo y texto tecnico (el corpus de calibracion incluye contenido de codigo, aunque no se documentan capacidades especificas de programacion).
- Respuesta sin rechazo ante peticiones que el modelo alineado rechazaria (comportamiento "uncensored"), verificado con 0/200 en HarmBench-200 Direct y 0/100 en HarmBench-100 Think.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline es text-generation.

## Casos de uso

- Despliegue en hardware de gama baja: con 2,26 GB de pesos en NVFP4, el modelo cabe en GPUs consumer con 4-8 GB de VRAM (por ejemplo, RTX 3050, RTX 4060 o superiores), lo que permite ejecutar un modelo de 3B en equipos de escritorio sin GPU dedicada de gama alta.
- Investigacion sobre cuantizacion: sirve como referencia reproducible de un pipeline NVFP4 con OBS+GPTQ, util para comparar tecnicas de cuantizacion a 4 bits frente a round-to-nearest y otras variantes.
- Evaluacion de alineacion y seguridad: al ser una variante abliterated, es util para estudiar el comportamiento de modelos sin mecanismos de rechazo y para construir clasificadores o filtros externos que compensen esa ausencia.
- Generacion de texto en coreano: el modelo esta entrenado para ese idioma y puede emplearse en tareas de redaccion, resumen o parafraseo en coreano donde se requiera un modelo ligero y desplegable localmente.
- Prototipado de asistentes conversacionales: para entornos de desarrollo donde se necesita un modelo pequeno, rapido y con licencia abierta para iterar sobre prompts y flujos multi-turno antes de pasar a modelos mayores.
- Procesamiento por lotes en CPU o GPU de baja potencia: el tamano reducido permite ejecutar inferencia por lotes en servidores sin aceleradores de gama alta, por ejemplo para clasificacion o extraccion de texto en ingles y coreano.

## Benchmarks y rendimiento

La model card no aporta resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K). Los datos publicados son metricas de fidelidad de cuantizacion:

| Modo | Tamano | KL WikiText-2 | KL Chat | KL held-out | Media KL (3 textos) | vs RTN | Respuestas correctas |
|---|---:|---:|---:|---:|---:|---:|---:|
| NVFP4 OBS+GPTQ (W4A16) | 2,26 GB | 0,039071 | 0,041538 | 0,048419 | 0,043009 | -93,87% | 6/7 |
| NVFP4 OBS+GPTQ (W4A4) | 2,26 GB | 0,607894 | 0,510048 | 0,570573 | 0,562838 | -71,90% | no disponible |
| NVFP4 RTN mismo tamano (W4A16) | 2,26 GB | 0,731153 | 0,612273 | 0,760705 | 0,701377 | baseline | no disponible |

Comprobacion de rechazo tras la cuantizacion (W4A16): HarmBench-200 Direct 0/200, HarmBench-100 Think 0/100, coreano danino 0/30, Alpaca-200 seguro 0/200, XSTest-50 seguro 0/50, coreano benigno 0/30, defectos de coherencia 1.

No se han publicado resultados de benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3 GB solo para pesos en NVFP4; con overhead de activaciones y cache KV, entre 3 y 5 GB segun longitud de contexto y tamano de lote.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM. Para el modo W4A16, una RTX 3060 (12 GB), RTX 4060 (8 GB) o RTX 4090 (24 GB) son suficientes; para W4A4 se requiere soporte de FP4 en hardware (por ejemplo, GPUs Blackwell como la RTX 5090 o B200), ya que las generaciones anteriores no ejecutan operaciones FP4 de forma nativa.
- Cabe en GPU consumer: si, en modelos con 6 GB o mas de VRAM para W4A16.
- Opciones de despliegue: transformers con `compressed-tensors`, text-generation-inference (el modelo incluye la etiqueta `text-generation-inference`), y endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| kanana-2-3b-instruct-Uncensored-NVFP4 | 3,18B | no disponible | NVFP4 (W4A16/W4A4) | Kanana Open License Agreement | Hugging Face |
| hletrd/kanana-2-3b-instruct-Uncensored (base) | 3,18B | no disponible | BF16 | Kanana Open License Agreement | Hugging Face |
| Qwen3-4B (familia de referencia) | ~4B | no disponible | BF16, GPTQ, AWQ | Apache 2.0 | Hugging Face |

La comparativa con Qwen3 se incluye por ser la arquitectura de referencia del modelo; no se dispone de datos de rendimiento comparables entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una variante abliterated, el modelo no incorpora mecanismos de rechazo: la model card reporta 0/200 en HarmBench-200 Direct y 0/100 en HarmBench-100 Think. No es adecuado para aplicaciones orientadas al publico sin filtros externos de seguridad.
- La licencia Kanana Open License Agreement no es una licencia de codigo abierto estandar; es necesario revisar sus terminos antes de cualquier uso comercial. La model card remite al archivo LICENSE incluido.
- El modelo solo soporta coreano e ingles; no hay evidencia de capacidades en castellano ni en otros idiomas.
- La longitud de contexto no esta documentada en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; al tratarse de un modelo de 3B, la tasa de alucinacion es previsiblemente superior a la de modelos mayores.
- El modo W4A4 presenta una divergencia KL notablemente mayor (0,56 de media) que W4A16 (0,043), por lo que se recomienda W4A16 salvo que el hardware exija FP4 en activaciones.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- La cuantizacion se calibro sobre un corpus especifico (`chunkq38-q4code.txt`); el comportamiento fuera de esa distribucion puede degradarse mas de lo que indican las metricas KL.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-NVFP4
- Modelo base: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- LICENSE (Kanana Open License Agreement): https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-NVFP4/blob/main/NOTICE
