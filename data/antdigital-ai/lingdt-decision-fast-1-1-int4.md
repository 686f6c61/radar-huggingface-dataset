# antdigital-ai/LingDT-Decision-Fast-1.1-INT4

## Resumen

LingDT-Decision-Fast-1.1-INT4 es la version cuantizada a 4 bits de LingDT-Decision-Fast-1.1, un modelo de decision no autorregresivo desarrollado por Ant Digital (antdigital-ai) y construido sobre el backbone Ling-3.0-Tiny. A diferencia de un LLM generativo convencional, no produce texto token a token: cabezales especializados predicen directamente salidas estructuradas (clasificacion multi-etiqueta, seleccion multiple, extraccion de campos y puntuacion), lo que reduce latencia y aumenta el rendimiento en tareas de enrutamiento y extraccion.

El modelo combina una arquitectura hibrida de atencion con mezcla de expertos (MoE): 7.900 millones de parametros totales y aproximadamente 1.300 millones activos, con una ventana de contexto de 64.000 tokens. La variante INT4 conserva la licencia Apache 2.0 del modelo base y los pesos en formato safetensors con codigo personalizado (`custom_code`).

Su relevancia actual radica en que aborda un cuello de botella habitual en sistemas de agentes: decidir entre muchas opciones o extraer campos de forma fiable y rapida. Frente a la inferencia opcion por opcion con el mismo modelo, la seleccion multipla nativa mejora el Micro SetEM en 9,47 puntos porcentuales y multiplica por 6,60 el throughput en ZeroToN, con una reduccion del 82,75 % en la latencia P95 sobre una NVIDIA H20 a batch 256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion hibrida y mezcla de expertos (MoE), prediccion no autorregresiva con cabezales especializados; backbone Ling-3.0-Tiny |
| Parametros totales | 7,9 mil millones (segun la model card) |
| Parametros activos | Aproximadamente 1,3 mil millones (MoE) |
| Longitud de contexto | 64.000 tokens |
| Tipos de cuantizacion | INT4 (esta variante); el modelo base se distribuye sin cuantizar |
| Idiomas soportados | Ingles y chino (`en`, `zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `custom_code` (requiere cargar codigo personalizado del repositorio) |
| Tamano del repositorio | 10,7 GB |
| Tarea principal | Clasificacion multi-etiqueta, seleccion multiple, extraccion estructurada, puntuacion y enrutamiento de agentes |
| Etiquetas | `int4`, `decision-model`, `multi-label-classification`, `multi-choice`, `non-autoregressive`, `mixture-of-experts`, `structured-prediction`, `information-extraction`, `agent-routing` |
| Modelo base | antdigital-ai/LingDT-Decision-Fast-1.1 |

## Arquitectura y entrenamiento

LingDT-Decision-Fast-1.1 emplea un backbone Ling-3.0-Tiny con atencion hibrida y una capa de mezcla de expertos que activa alrededor de 1,3 mil millones de parametros sobre un total de 7,9 mil millones. Sobre ese backbone, el modelo incorpora cabezales especializados que predicen directamente salidas estructuradas, evitando la decodificacion autoregresiva token a token. Esta es la clave de su eficiencia: en lugar de generar una respuesta textual con instrucciones, produce de una sola pasada la seleccion o extraccion solicitada.

El modelo soporta de forma nativa los modos Multi-choice y Extract, ademas de Choice, Noul y Score. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos se consideran no disponibles. La informacion publicada se centra en la evaluacion sobre ZeroToN (12.128 preguntas de 19 fuentes, con 2 a 147 candidatos por pregunta y 0 a 28 respuestas correctas en las etiquetas de referencia) y en 13 benchmarks establecidos de seleccion multiple, 10 de extraccion y 15 de seleccion unica.

## Capacidades

- Seleccion multiple nativa (Multi-choice): selecciona el conjunto completo de opciones correctas con un numero variable desconocido de respuestas, sin inferencia opcion por opcion.
- Clasificacion multi-etiqueta y seleccion unica (Choice).
- Extraccion estructurada (Extract): recuperacion de campos o valores a partir de texto.
- Modos Noul (juicio por opcion) y Score (puntuacion), utiles como alternativas o componentes de sistemas de decision.
- Prediccion estructurada no autorregresiva: menor latencia y mayor throughput que la generacion token a token.
- Enrutamiento de agentes: apto para decidir que herramienta o rama de un flujo debe activarse.
- Multilingue en ingles y chino.
- Integracion con APIs de decision: OpenRouter documenta el tipo `multi_choice` para endpoints de Ant Digital, y existe despliegue gestionado en DTMaaS.
- No requiere modo de razonamiento con etiquetas think: la decision es directa.

## Casos de uso

- Enrutamiento de agentes: el modelo clasifica la peticion del usuario entre un conjunto de herramientas o intenciones y devuelve la seleccion en una sola pasada, reduciendo la latencia frente a un LLM generativo.
- Extraccion de informacion en documentos: procesa facturas, contratos o formularios para recuperar campos estructurados (entidades, fechas, importes) con 65,95 % de promedio en 10 benchmarks de extraccion.
- Atencion al cliente automatizada: clasificacion de intenciones y emociones en conversaciones multi-turno, apoyandose en la ventana de 64.000 tokens para contexto largo.
- Moderacion y clasificacion legal: seleccion multiple sobre categorias normativas, con resultados competitivos en los 13 benchmarks de seleccion multiple evaluados.
- Sistemas de recomendacion y filtrado: seleccion multi-etiqueta de categorias o atributos para un item, sin necesidad de generar texto explicativo.
- Pipelines de evaluacion automatizada: puntuacion (modo Score) de respuestas o candidatos dentro de un flujo de CI, con baja latencia (mediana de 1,99 s en System One segun la model card).
- Recuperacion aumentada con reordenacion: eleccion entre multiples fragmentos candidatos (hasta 147 en ZeroToN) para seleccionar el conjunto relevante.
- Despliegue en entornos con restricciones de VRAM: al estar cuantizado a INT4, permite servir el modelo en hardware mas modesto que la version base.

## Benchmarks y rendimiento

Los resultados publicados corresponden al modelo base LingDT-Decision-Fast-1.1; la model card no desglosa metricas especificas de la variante INT4.

| Evaluacion | Metrica | Resultado | Posicion |
|---|---|---|---|
| ZeroToN (seleccion multiple nativa) | Micro SetEM | 79,66 % | 1 de 14 configuraciones |
| ZeroToN (seleccion multiple nativa) | Micro F1 | 92,39 % | 1 de 14 configuraciones |
| ZeroToN (seleccion multiple nativa) | MN Macro SetEM | 61,94 % | 4 de 14 configuraciones |
| 13 benchmarks de seleccion multiple | Macro SetEM | 71,39 % | 1 de 24 modelos (25,77 pp por delante de Fastino/GLiDE) |
| 10 benchmarks de extraccion | Media | 65,95 % | Lidera 7 de 10; 0,88 pp por encima de Qwen-27B |
| 15 benchmarks de seleccion unica | Macro accuracy | 85,37 % | 6 de 16; 1,61 pp por delante de start-lux-4b |
| ZeroToN frente a Noul por opcion | Micro SetEM | +9,47 pp | Inferencia nativa |
| ZeroToN frente a Noul por opcion | Throughput | 6,60x | H20, batch 256 |

Eficiencia medida en la model card (una NVIDIA H20, batch 256): 125,92 preguntas/s con Multi-choice frente a 19,07 con Noul; latencia P95 de 2,24 s frente a 12,97 s (-82,75 %). En System One, la latencia mediana de solicitud fue de 1,99 s, con una P99 90,45 ms por encima de la mediana; la comparacion usa lineas base historicas de ejecuciones separadas, por lo que el hardware y la configuracion de servicio pueden diferir.

## Requisitos de hardware

- El repositorio ocupa 10,7 GB en INT4; la VRAM real de inferencia depende del codigo personalizado y de la implementacion de los cabezales, y no se detalla en la informacion disponible.
- La model card reporta mediciones en NVIDIA H20 a batch 256 (125,92 preguntas/s, P95 de 2,24 s). No se publican mediciones en GPU de consumo.
- No se dispone de guia oficial de VRAM para A100, H100 o RTX 4090; debe validarse experimentalmente con el modelo cargado.
- El modelo requiere `trust_remote_code` o la carga del codigo personalizado (`custom_code`) del repositorio; no es compatible con kernels genericos sin ese codigo.
- El despliegue esta documentado a traves de la guia de inferencia del repositorio (USAGE.md), OpenRouter (endpoints de Ant Digital) y DTMaaS; no se confirma soporte en vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- La cuantizacion INT4 reduce el peso en disco, pero el rendimiento real y la compatibilidad de kernels deben verificarse en el entorno de destino.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingDT-Decision-Fast-1.1-INT4 | 7,9B totales / ~1,3B activos | 64K | Decision no autorregresiva, MoE, INT4 | Apache 2.0 | Hugging Face, ModelScope, OpenRouter, DTMaaS |
| LingDT-Decision-Fast-1.1 (base) | 7,9B totales / ~1,3B activos | 64K | Igual, sin cuantizar | Apache 2.0 | Hugging Face |
| Fastino/GLiDE | No disponible | No disponible | Referencia en seleccion multiple | No disponible | No disponible |
| Qwen-27B (linea base generativa) | 27B (segun la model card) | No disponible | Generativa autorregresiva | No disponible | No disponible |
| start-lux-4b | 4B (segun la model card) | No disponible | Referencia en seleccion unica | No disponible | No disponible |

En las evaluaciones de la model card, LingDT-Decision-Fast-1.1 supera a Fastino/GLiDE en 25,77 puntos porcentuales de Macro SetEM en seleccion multiple, a Qwen-27B en 0,88 puntos en extraccion y a start-lux-4b en 1,61 puntos en seleccion unica. No se dispone de comparativas detalladas de las variantes INT4 frente a otros modelos cuantizados.

## Limitaciones y advertencias

- Es un modelo de decision, no un generador de texto: no produce respuestas conversacionales ni razonamiento en lenguaje natural.
- La model card no documenta sesgos conocidos; al estar entrenado en ingles y chino, el rendimiento fuera de esos idiomas no esta garantizado.
- Riesgo de alucinacion en extraccion: aunque predice estructuras, puede seleccionar opciones o campos incorrectos, especialmente con cifras de candidatos o respuestas correctas fuera del rango evaluado (2 a 147 candidatos, 0 a 28 correctas en ZeroToN).
- La variante INT4 puede degradar la precision respecto al modelo base; no se publican metricas especificas de la version cuantizada.
- Requiere codigo personalizado (`custom_code`), lo que introduce dependencia de la implementacion del autor y complica la portabilidad entre motores de inferencia.
- Las comparativas de latencia con otros modelos usan lineas base historicas de ejecuciones separadas, con posible variacion de hardware y configuracion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del backbone Ling-3.0-Tiny y los del codigo personalizado.
- El modelo se actualizo por ultima vez el 30 de diciembre de 2026 y tiene un uso muy reducido (31 descargas), lo que implica poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.1-INT4
- Modelo base: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.1
- Backbone Ling-3.0-Tiny: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Informe tecnico en arXiv: https://arxiv.org/abs/2612.26357
- Repositorio ZeroToN: https://github.com/antdigital-ai/ZeroToN
- Coleccion en ModelScope: https://www.modelscope.cn/collections/antdigital/LingDT-Decision-Fast-11
- OpenRouter: https://openrouter.ai/antdigital
- Documentacion de la Decisions API de OpenRouter: https://openrouter.ai/docs/guides/features/decisions#5-multi_choice-multi-label-selection
- DTMaaS: https://maas.antdigital.com/models/modelservice-1795057387430001240
- Guia de inferencia (USAGE.md) y demos (examples.json): incluidos en el repositorio de Hugging Face
