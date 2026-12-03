# flintglass/PrismSQL-35B-A3B-GGUF

## Resumen

PrismSQL-35B-A3B es un modelo especializado en text-to-SQL desarrollado por flintglass, construido sobre una arquitectura Qwen3 de tipo Mixture of Experts (MoE) con 35.505.251.456 parametros totales y aproximadamente 3.000 millones de parametros activos por token. El modelo base es `flintglass/PrismSQL-35B-A3B`, y esta ficha corresponde a las cuantizaciones GGUF verificadas publicadas para su ejecucion con llama.cpp y Ollama.

El modelo resuelve el problema de la traduccion de lenguaje natural a consultas SQL complejas, con especial enfasis en consultas que involucran multiples JOINs y esquemas relacionales. Segun la model card, alcanza un 74,73% en la metrica Complex SQL (+2,62 puntos respecto a su referencia interna) y un 64,14% en Macro (+2,15 puntos), con una media de 27,1 tokens generados por consulta, lo que se traduce en una latencia muy baja gracias a su reducido numero de parametros activos.

La relevancia actual del modelo radica en su combinacion de precision en SQL complejo con velocidad de inferencia de clase 3B, algo posible gracias a la arquitectura MoE. Se distribuye bajo licencia Apache 2.0 y esta disponible exclusivamente en ingles, con cuantizaciones Q4_K_M (~20 GB) y Q6_K (~29 GB) que permiten su despliegue en estaciones de trabajo con 24-48 GB de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (basado en Qwen3) |
| Parametros totales | 35.505.251.456 |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `--ctx-size 16384`) |
| Tipos de cuantizacion | Q4_K_M (~20 GB), Q6_K (~29 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts sobre la familia Qwen3, con 35.500 millones de parametros totales de los que solo unos 3.000 millones se activan por token. Esta configuracion permite obtener la calidad representacional de un modelo de gran tamano manteniendo un coste computacional por token propio de un modelo de 3B, lo que explica las velocidades de 80-120 tok/s reportadas en la model card para hardware de 24-32 GB.

La informacion disponible no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que el modelo es un especialista text-to-SQL "Live-SQLite Execution-Verified", lo que sugiere un proceso de verificacion de las consultas generadas mediante ejecucion contra bases de datos SQLite reales durante la evaluacion o el entrenamiento, aunque no se especifican los detalles del pipeline. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion alternativa.

## Capacidades

- Generacion de consultas SQL a partir de lenguaje natural (text-to-SQL), con especial rendimiento en consultas complejas y multi-JOIN.
- Razonamiento sobre esquemas relacionales y construccion de joins multiples (+11,77 puntos en Multi-Joins segun la model card).
- Generacion de consultas concisas: media de 27,1 tokens por consulta.
- Conversacional, segun los tags del repositorio.
- Compatible con endpoints (tag `endpoints_compatible`).
- Capacidades de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles (`en`).
- Vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de consultas para analistas de datos: el modelo traduce preguntas en lenguaje natural a SQL sobre un esquema dado, permitiendo a perfiles no tecnicos consultar bases de datos sin escribir SQL manualmente. Su alta tasa en Complex SQL lo hace adecuado para informes con agregaciones y subconsultas.
- Generacion de SQL con multiples JOINs en entornos analiticos: gracias a la mejora de +11,77 puntos en Multi-Joins, es util para consultas que cruzan varias tablas normalizadas, tipicas de esquemas transaccionales y almacenes de datos relacionales.
- Integracion en herramientas de BI y notebooks: puede incrustarse en asistentes de cuadernos o plataformas de analitica para autocompletar y generar consultas a partir de descripciones, con baja latencia (80-120 tok/s en Q4_K_M) que permite respuestas interactivas.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantizacion Q4_K_M (~20 GB) cabe en GPUs de 24 GB como la RTX 4090 y en equipos Apple Silicon de 24-32 GB, lo que permite ejecutar el modelo localmente sin infraestructura en la nube, relevante para entornos con datos sensibles.
- Generacion de consultas en pipelines de datos y ETL: el modelo puede producir SQL para transformaciones y validaciones dentro de flujos automatizados, con la ventaja de que su velocidad de clase 3B reduce el coste por consulta en volumen.
- Servicio de text-to-SQL en produccion con llama.cpp u Ollama: mediante `llama-server` o `ollama run` se puede exponer un endpoint compatible con la API de chat, integrable en aplicaciones web internas de consulta a bases de datos SQLite y relacionales.
- Evaluacion y experimentacion en investigacion de text-to-SQL: al ser Apache 2.0 y estar disponible en GGUF, sirve como base reproducible para comparar estrategias de prompting, esquemas y verificacion por ejecucion.

## Benchmarks y rendimiento

Los datos disponibles en la model card son los siguientes (metricas internas del autor, sin detalle de los conjuntos de evaluacion):

| Metrica | Resultado | Variacion reportada |
|---|---|---|
| Complex SQL | 74,73% | +2,62 pts |
| Macro | 64,14% | +2,15 pts |
| Multi-Joins | no disponible (mejora de +11,77 pts) | +11,77 pts |
| Single Joins | no disponible (mejora de +5,00 pts) | +5,00 pts |
| Tokens medios por consulta | 27,1 | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, ni la comparacion con modelos de referencia que permita contextualizar estas cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: ~20 GB con Q4_K_M y ~29 GB con Q6_K (tamanos de archivo indicados en la model card).
- GPU recomendadas: la model card cita ejecucion a 80-120 tok/s en GPUs y Apple Silicon de 24-32 GB; para Q6_K se recomienda hardware de 32-48 GB de RAM/VRAM.
- Cabe en GPU de consumo: si, Q4_K_M en GPUs de 24 GB (por ejemplo RTX 4090) y en equipos Apple Silicon de 24-32 GB; Q6_K requiere 32-48 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/flintglass/PrismSQL-35B-A3B-GGUF:Q4_K_M`); otros motores como vLLM o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: 80-120 tok/s en Q4_K_M sobre hardware de 24-32 GB, segun la model card.
- Contexto de ejecucion: el ejemplo de la model card usa `--ctx-size 16384` con `--jinja`.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (especialistas text-to-SQL de tamano similar) que permitan una comparacion con parametros, contexto, rendimiento y licencia verificables. La model card solo referencia el propio modelo base `flintglass/PrismSQL-35B-A3B` como termino de comparacion de sus metricas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PrismSQL-35B-A3B | 35,5B totales / ~3B activos | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: el modelo esta entrenado y etiquetado unicamente para ingles (`en`); el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea inferior.
- Especializacion estrecha: es un modelo text-to-SQL; su utilidad fuera de la generacion de consultas SQL no esta documentada.
- Riesgo de alucinacion: como todo modelo generativo, puede producir SQL sintacticamente valido pero semanticamente incorrecto o referenciar tablas y columnas inexistentes; se recomienda validacion por ejecucion antes de usar las consultas en produccion.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Metricas sin contexto: los porcentajes de la model card (74,73% Complex SQL, 64,14% Macro) no van acompanados de la descripcion de los conjuntos de evaluacion ni de comparaciones externas, por lo que deben tomarse con cautela.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3 subyacente, no detalladas en la informacion disponible.
- Contexto: la longitud maxima de contexto no esta especificada; el ejemplo usa 16.384 tokens, pero no se confirma que sea el limite del modelo.
- Formato: las cuantizaciones publicadas son solo Q4_K_M y Q6_K; no hay versiones de menor precision para hardware mas limitado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismSQL-35B-A3B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismSQL-35B-A3B
