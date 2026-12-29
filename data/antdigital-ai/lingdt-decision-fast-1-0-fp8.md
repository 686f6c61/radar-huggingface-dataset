# antdigital-ai/LingDT-Decision-Fast-1.0-FP8

## Resumen

LingDT-Decision-Fast-1.0-FP8 es la version cuantizada en FP8 del modelo LingDT-Decision-Fast-1.0, desarrollado por antdigital-ai (Ant Digital Technologies) y publicado en Hugging Face. Se trata de un modelo de decision especializado en prediccion estructurada no autorregresiva, disenado para tareas de eleccion multiple (single-choice), extraccion de informacion, puntuacion (scoring) y enrutamiento de agentes (agent routing), en lugar de generacion libre de texto.

El modelo esta construido sobre el backbone Ling-3.0-Tiny de inclusionAI y emplea una arquitectura de mezcla de expertos (MoE) con el identificador de arquitectura `bailing_moe_v3`. Su proposito es ofrecer una alternativa rapida y de baja latencia frente a modelos de razonamiento generativos, produciendo decisiones estructuradas directamente. La variante FP8 reduce el peso del modelo base para facilitar el despliegue en produccion, con un repositorio de 17,7 GB en safetensors.

Es relevante en el contexto actual porque cubre la brecha entre los LLM generativos y las tareas de clasificacion y extraccion estructurada, sustituyendo la generacion autorregresiva por prediccion estructurada nativa, lo que reporta ventajas en consistencia de formato y latencia para pipelines de agentes y sistemas de atencion al cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (identificador `bailing_moe_v3`), no autorregresiva, con modulo de prediccion estructurada |
| Parametros totales | 7.893.392.800 (~7,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (esta variante); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre el backbone Ling-3.0-Tiny de inclusionAI y utiliza la arquitectura `bailing_moe_v3`, una mezcla de expertos. A diferencia de los modelos generativos tradicionales, LingDT-Decision-Fast-1.0 opera mediante una decodificacion no autorregresiva con prediccion estructurada: en lugar de generar secuencias token a token, produce directamente una decision estructurada (opcion de multipregunta, puntuacion o campos extraidos). Esta variante FP8 es una cuantizacion del modelo base `antdigital-ai/LingDT-Decision-Fast-1.0` (relacion quantized en el Hub).

El modelo esta especializado en cuatro modos de operacion: Noul, Choice (single-choice), Score (puntuacion) y Extract (extraccion de informacion). No se dispone de informacion detallada en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas especificas de RLHF o DPO. La variante FP8 mantiene las capacidades del modelo original, cuyos benchmarks y notas de despliegue publicados corresponden al modelo base.

## Capacidades

- Prediccion de opcion unica (single-choice) sobre 15 benchmarks de evaluacion, con precision macro del 85,56%.
- Extraccion de informacion estructurada sobre 10 benchmarks, con puntuacion macro de extraccion del 66,65%.
- Puntuacion (scoring) de candidatos o alternativas.
- Enrutamiento de agentes (agent routing), pensado para seleccionar la herramienta o ruta adecuada.
- Prediccion estructurada no autorregresiva, que elimina la generacion libre de tokens y produce directamente salidas estructuradas.
- Modelo de decision (decision-model) entrenado para clasificacion, extraccion y seleccion.
- Capacidades multilingues limitadas a ingles y chino.
- Soporte de codigo personalizado (`custom_code`) via `trust_remote_code` con Transformers.
- Soporte de despliegue mediante plugins de vLLM y SGLang.
- No se documentan capacidades de vision, audio, tool calling generativo ni modo thinking en la informacion disponible.

## Casos de uso

- Clasificacion de intenciones en atencion al cliente: el modelo puede asignar una consulta de usuario a una categoria predefinida dentro de un conjunto cerrado, por ejemplo con el benchmark BANKING77 donde obtiene el 93,90%. Su prediccion estructurada garantiza que la etiqueta devuelta pertenezca siempre al conjunto valido, sin necesidad de parsear texto generado.
- Extraccion de informacion de documentos: puede extraer entidades y campos estructurados de facturas, formularios o contratos, con una puntuacion macro de extraccion del 66,65% en los 10 benchmarks evaluados.
- Enrutamiento de agentes: dado un prompt y un catalogo de herramientas o subagentes, el modelo selecciona la ruta mas adecuada, usando la modalidad Noul/Choice. Su naturaleza no autorregresiva reduce la latencia en la toma de decision dentro de bucles de agentes.
- Sistemas de recomendacion y puntuacion: la modalidad Score permite puntuar candidatos o alternativas, util para ranking y filtrado en pipelines de recomendacion.
- Moderacion y control de calidad: clasificacion de contenido o validacion de respuestas en conjuntos cerrados de categorias (tareas tipo TypeSafe), donde se indica el 84,31% en TypeSafe-102.
- Clasificacion de transferencias entre dominios: con los benchmarks Transfer-v9-dev (83,56%) y Transfer-v4-test (87,35%), el modelo es adecuado para tareas de clasificacion que requieren generalizacion entre dominios.
- Pipelines de ingestion de datos: la salida estructurada del modo Extract evita el coste de postprocesado con expresiones regulares o parsers de JSON, integrandose directamente en un pipeline de datos.

## Benchmarks y rendimiento

Los benchmarks publicados corresponden al modelo base `LingDT-Decision-Fast-1.0` (la model card de la variante FP8 indica explicitamente que los resultados describen el modelo original).

Resumen:

| Capacidad | Suite de evaluacion | Metrica | Puntuacion |
|---|---|---|---|
| Single-choice | 15 benchmarks | Precision macro | 85,56% |
| Extract | 10 benchmarks | Puntuacion macro de extraccion | 66,65% |

Resultados detallados de single-choice (seleccion de benchmarks; se comparan con SII-Decision-27B, Jev 1.13.0 y start-lux-4b):

| Benchmark | LingDT-Decision-Fast-1.0 | SII-Decision-27B | Jev 1.13.0 | start-lux-4b |
|---|---|---|---|---|
| SemIf-144 | 93,75 | 97,92 | 96,53 | 93,75 |
| Scienthoon-pooled | 79,61 | 76,75 | 75,03 | 74,91 |
| WANLI-256 | 71,48 | 76,17 | 75,39 | 74,22 |
| TypeSafe-102 | 84,31 | 88,24 | 88,24 | 87,25 |
| JevBench-231 | 94,81 | 87,45 | 86,15 | 87,88 |
| BANKING77-3080 | 93,90 | 80,45 | 80,65 | 89,03 |
| Transfer-v9-dev | 83,56 | 80,59 | 85,47 | 79,92 |
| Decision-v7-dev | 85,52 | 84,97 | 84,73 | 86,47 |
| Decision-v7-test | 85,50 | 84,00 | 83,17 | 87,00 |
| Transfer-v4-dev | 83,84 | 83,38 | 85,82 | 84,60 |
| Transfer-v4-test | 87,35 | 87,96 | 87,50 | 87,96 |
| MASSIVE-en | 87,14 | 87,43 | 86,86 | 88,29 |
| Nimble-282 | 89,36 | 93,97 | 92,20 | 79,79 |
| JEVal | 98,67 | 79,58 | 79,56 | 76,46 |
| OpenDecision | 64,53 | 79,87 | 79,66 | 78,81 |

El modelo supera en 1,80 puntos porcentuales a start-lux-4b, el mejor baseline de clase 4B en la comparativa. No se han publicado resultados de benchmarks de la variante FP8 concreta en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~7,9B de parametros en FP8 (1 byte por parametro), el peso ocuparia aproximadamente 8 GB, mas overhead de activaciones y KV cache. Con contexto largo, se recomienda al menos 16 GB de VRAM; las cuantizaciones adicionales no estan disponibles en la informacion.
- GPU recomendadas: GPU de datacenter como A100 (40/80 GB), H100 (80 GB) o L40S para produccion con throughput alto; para inferencia individual, GPU con 16 GB o mas como RTX 4080 o RTX 4090.
- Si cabe en consumer GPU: si, en GPUs consumer de gama alta con 16 GB o mas (RTX 4090, RTX 4080, curisticamente con margen reducido). En GPUs de 8-12 GB no cabe con comodidad en FP8.
- Opciones de despliegue: Transformers con `trust_remote_code`, plugins de vLLM y SGLang (ver USAGE.md del repositorio). No se documentan otros runtimes en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Al ser un modelo no autorregresivo, se espera latencia inferior a la de modelos generativos equivalentes, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (single-choice) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingDT-Decision-Fast-1.0-FP8 | ~7,9B (MoE) | no disponible | 85,56% (modelo base) | Apache-2.0 | Hugging Face, ModelScope, OpenRouter |
| SII-Decision-27B | 27B | no disponible | 84,58% | no disponible | referenciado en la model card |
| Jev 1.13.0 | no disponible | no disponible | por debajo de 85,56% | no disponible | referenciado en la model card |
| start-lux-4b | 4B | no disponible | por debajo de 85,56% (1,80 pp menos) | no disponible | referenciado en la model card |

La model card menciona una comparativa de 17 modelos; los 11 mostrados son los que puntuan igual o por debajo de LingDT (85,56%), encabezados por SII-Decision-27B con 84,58%. La ventaja clave respecto a baselines de 27B es el tamano (~3,4 veces menor) con una precision superior en esta suite.

## Limitaciones y advertencias

- Riesgo de alucinacion: al predecir directamente decisiones estructuradas, el modelo no genera texto libre; el riesgo principal es la seleccion incorrecta de una opcion o la extraccion erronea de campos, no la fabricacion de texto.
- Idiomas: solo soporta ingles (en) y chino (zh); no hay soporte documentado de castellano ni de otros idiomas.
- Dominio: el modelo esta especializado en tareas de decision y extraccion estructurada, no en generacion libre de texto, chat general ni razonamiento largo. Usarlo como modelo conversacional no es adecuado.
- Contexto: la longitud de contexto no esta documentada, lo que limita la planificacion de cargas con documentos extensos.
- Variante FP8: la cuantizacion a FP8 puede introducir una degradacion de precision frente al modelo base; no hay benchmarks publicados especificos del modelo cuantizado.
- Licencia Apache-2.0: permite uso comercial, modificacion y redistribucion con atribucion; no obstante, revisar las condiciones de los modelos de origen (backbone Ling-3.0-Tiny de inclusionAI) si se redistribuye.
- Requiere codigo personalizado (`custom_code`), por lo que hay que habilitar `trust_remote_code=True` en Transformers y confiar en el codigo del repositorio.
- Uso en produccion: los resultados OpenDecision (64,53%) y WANLI-256 (71,48%) muestran precision inferior a la media del modelo en algunos dominios, por lo que se recomienda evaluar en el dominio concreto antes de desplegar.
- El modelo tiene pocas descargas (31) y 0 likes en el momento de la consulta, sin señales de adopcion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.0-FP8
- Modelo base: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.0
- Backbone Ling-3.0-Tiny (inclusionAI): https://huggingface.co/inclusionAI/Ling-3.0-tiny
- ModelScope: https://www.modelscope.cn/models/antdigital/LingDT-Decision-Fast-1.0
- OpenRouter: https://openrouter.ai/antdigital/lingdt-decision-fast-1.0:free
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.26357
