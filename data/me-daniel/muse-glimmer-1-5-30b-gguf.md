# Me-Daniel/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Muse Glimmer 1.5 30B, desarrollado por Meta (repositorio base `meta-models/Muse-Glimmer-1.5-30B`) y empaquetada por el usuario Me-Daniel para su uso con llama.cpp. El modelo original es un modelo abierto de 30B orientado a programacion y trabajo con agentes: escritura y correccion de codigo, invocacion de herramientas y resolucion de problemas paso a paso. Admite entrada de texto, imagenes y video, y devuelve texto.

La relevancia de esta ficha esta en la cuantizacion: reduce un modelo de 27.854.794.240 parametros (14 GB en pesos originales aproximados en 8 bits) a ficheros de 8,4 GB, 8,9 GB y 12,4 GB, permitiendo ejecutarlo en Macs de 16 GB y tarjetas graficas de 10, 12 y 16 GB. El autor reporta metricas de deriva (drift) frente a la version de 8 bits: 0,118 para el fichero de 8,9 GB (frente a 0,173 de la version anterior), 0,038 para el nuevo 12,4 GB (frente a 0,052) y 0,139 para el de 8,4 GB (frente a 0,167 de OM-IQ2_XXS).

El repositorio incluye ademas una guia de ejecucion con llama-server, recomendaciones de contexto y memoria por maquina, y soporte para decodificacion especulativa con el modelo auxiliar DFlash-2 de Meta. La licencia es Apache 2.0. Los datos de arquitectura interna, longitud de contexto nativa e idiomas soportados no se detallan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de Meta; cuantizacion GGUF para llama.cpp) |
| Parametros totales | 27.854.794.240 (27,85B) segun metadatos del Hub |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; los ejemplos de ejecucion usan `-c 32768` y `--fit-ctx 8192` |
| Tipos de cuantizacion | IQ2_XXS (8,4 GB), IQ2_S (8,9 GB), IQ3_S (12,4 GB); tambien ficheros heredados de 9,1 GB, 9,8 GB y 12,4 GB |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion proporcionada describe solo la capa de cuantizacion, no la arquitectura interna del modelo base. El modelo original es de 27,85B parametros, con 52 capas segun la figura de la model card (representadas de entrada a salida), y un modulo de vision dedicado de 1,7 GB (lector de imagenes, cargado via mmproj en llama.cpp). No se detalla si emplea transformer denso, MoE o una arquitectura hibrida, ni el numero de tokens de entrenamiento, la composicion del dataset o el uso de RLHF/DPO.

El proceso de cuantizacion, en cambio, esta documentado: los ficheros de 8,4 GB y 8,9 GB se generaron con una tecnica denominada DMix, que mezcla los tensores segun la deriva medida y luego ajusta ("traina") los valores de escalado internos de los pesos comprimidos para acercarse a las respuestas de la version de 8 bits, con mayor proporcion de codigo en el texto de entrenamiento. La deriva se mide como distancia en las elecciones de palabras frente al modelo de 8 bits sobre 96 prompts de prueba no vistos en el entrenamiento (48 prompts para el fichero de 8,4 GB). El nuevo fichero de 12,4 GB se mezclo sin entrenamiento adicional y se construyo sobre el fichero BD-IQ3_S de bitizer.

Un elemento reseñable es el soporte de decodificacion especulativa: el modelo auxiliar DFlash-2 de Meta (1,9 GB) propone varios tokens por adelantado que el modelo principal valida, con ganancias reportadas de aproximadamente 1,4x en velocidad de generacion (por ejemplo, de 15,8 a 22,6 tokens/s con el fichero de 12,4 GB y de 17,3 a 24,1 tokens/s con el de 8,9 GB en un Mac M5 Pro). Tambien se menciona un parametro de esfuerzo de razonamiento (`--reasoning-effort`), con valores `low`, `high` y `xhigh` (predeterminado) para equilibrar profundidad de razonamiento y latencia.

## Capacidades

- Generacion de texto y razonamiento paso a paso, con modo de esfuerzo de razonamiento configurable (`low`, `high`, `xhigh`).
- Generacion, correccion y depuracion de codigo.
- Resolucion de problemas matematicos.
- Invocacion de herramientas (tool calling / function calling), probada principalmente como llamadas individuales.
- Uso como agente en tareas de varios pasos.
- Entrada multimodal: texto, imagenes y video; salida solo en texto. El lector de imagenes es un componente separado de 1,7 GB que puede desactivarse con `--no-mmproj` o mantenerse en memoria normal con `--no-mmproj-offload`.
- Conversacion multiturno (pipeline `conversational`, `image-text-to-text`).
- Compatibilidad con la API de endpoints (`endpoints_compatible`) y con servidor OpenAI-like de llama-server (`http://localhost:9931`).
- Decodificacion especulativa con el modelo auxiliar DFlash-2 (`--spec-type draft-dflash2`).
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en estaciones de trabajo personales: con el fichero IQ3_S (12,4 GB) en una tarjeta de 16 GB o un Mac de 24 GB o mas, sirve como asistente local de codigo via llama-server, sin depender de la nube y con la privacidad que ello implica.
- Revision y correccion de codigo en integracion continua: el soporte de tool calling permite conectar el modelo a herramientas de linting o al sistema de ficheros para aplicar parches; las pruebas del autor cubren llamadas individuales, por lo que el diseno debe contemplar un orquestador que gestione cada turno.
- Agentes ligados a capturas de pantalla o documentacion escaneada: al aceptar imagenes, el modelo puede interpretar diagramas de arquitectura, capturas de errores o pestanas de documentacion y proponer cambios de codigo; en GPUs de 12 GB conviene usar `--no-mmproj-offload`.
- Asistente de depuracion de problemas matematicos o algoritmicos: el modo de razonamiento `high` o `xhigh` esta recomendado por Meta para problemas dificiles, lo que resulta adecuado para explicar derivaciones o analizar complejidad algoritmica.
- Entorno educativo o de investigacion en maquinas modestas: el fichero IQ2_XXS (8,4 GB) cabe en GPUs de 10 GB y en Macs pequenos, permitiendo experimentar con un modelo de 27,85B en hardware asequible, con la cautela de que la deriva es mayor (0,139 frente a 0,118 del IQ2_S).
- Evaluacion de cuantizaciones y decodificacion especulativa: el repositorio documenta deriva, memorias y velocidades por fichero, por lo que sirve como caso de estudio para investigadores que comparan tecnicas de compresion (DMix frente a metodos Q2/IQ standard) en modelos de ~28B.
- Despliegue en aplicaciones de escritorio basadas en llama.cpp (LM Studio u otras): los ficheros GGUF con rangos de memoria documentados por tipo de maquina simplifican la seleccion de cuantizacion segun el hardware del usuario.
- Chat local con soporte de imagenes en Mac de 16 GB: con el fichero IQ2_S y sin el modelo auxiliar, se dispone de un asistente conversacional multimodal razonablemente rapido (17,3 tokens/s con decodificacion especulativa en un M5 Pro).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas proporcionadas son de deriva frente al modelo de 8 bits, no de calidad absoluta:

| Fichero | Deriva frente a 8 bits | Comparativa indicada por el autor |
|---|---|---|
| IQ2_XXS (8,4 GB) | 0,139 (48 prompts) | 16% menos que OM-IQ2_XXS (0,167) |
| IQ2_S (8,9 GB) | 0,118 (96 prompts) | 32% menos que la version anterior de 9,1 GB (0,173) |
| IQ3_S nuevo (12,4 GB) | 0,038 (96 prompts) | 27% menos que la version anterior de 12,4 GB (0,052); BD-IQ3_S (12,2 GB) obtiene 0,042 |

| Velocidad en Mac M5 Pro (tokens/s) | Sin DFlash-2 | Con DFlash-2 |
|---|---|---|
| IQ3_S (12,4 GB) | 15,8 | 22,6 |
| IQ2_S (8,9 GB) | 17,3 | 24,1 |
| IQ2_XXS (8,4 GB) | 16,5 | 22,6 |

En pruebas de llamadas a herramientas, codigo y matematicas, el autor indica que el IQ2_S no mostro perdida clara frente al fichero anterior de 9,1 GB. El IQ2_XXS fue evaluado en cuatro tareas (dos de tool calling, matematicas y seguimiento de instrucciones) sin perdida clara frente a ese mismo fichero. No se proporcionan numeros de estas pruebas en la informacion disponible.

## Requisitos de hardware

- Memoria por maquina segun la model card: IQ3_S (12,4 GB) para Macs de 24 GB o mas y GPUs de 16 GB o mas; IQ2_S (8,9 GB) para Macs de 16 GB y GPUs de 12 GB; IQ2_XXS (8,4 GB) para GPUs de 10 GB (necesita 0,8 GiB menos de memoria que el IQ2_S).
- La descarga incluye el lector de imagenes de Meta de 1,7 GB; con `--no-mmproj` se desactiva para ahorrar memoria (modo solo texto).
- En GPUs de 10 GB el autor recomienda cerrar otras aplicaciones y usar `--fit-target 384 --fit-ctx 8192 --no-mmproj-offload`; si se agota la memoria, subir 384 a 768.
- En GPUs de 12 GB, para usar imagenes, se recomienda `--no-mmproj-offload` para que el lector permanezca en memoria normal (lectura mas lenta).
- El modelo auxiliar DFlash-2 anade 1,9 GB: en Macs de 16 GB debe omitirse o usarse solo con `-c 16384 --no-mmproj` y otras apps cerradas; en GPUs de 10 y 12 GB, omitirlo; en Macs de 24 GB y GPUs de 16 GB cabe solo texto (`--no-mmproj`); con 32 GB en Mac o 24 GB en GPU cabe tambien con imagenes.
- Contexto: los ejemplos usan `-c 32768`; la longitud maxima nativa no esta documentada.
- Despliegue: llama.cpp (build posterior al 18 de diciembre de 2026, probado con b4db4eb), aplicaciones basadas en llama.cpp como LM Studio (con version reciente incluida) y llama-server con interfaz web en `http://localhost:9931`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y rendimiento conocidos solo para Mac M5 Pro (ver tabla de benchmarks): 15,8-24,1 tokens/s segun fichero y uso o no de DFlash-2. Para GPUs no hay cifras disponibles.
- GPU recomendadas: tarjetas de 10, 12 y 16 GB o mas, y Macs con 16, 24 y 32 GB de memoria unificada; no se nombran modelos concretos como A100, H100 o RTX 4090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-GGUF (IQ2_S) | 27,85B | No documentado | Deriva 0,118 frente a 8 bits; sin benchmarks publicados | Apache 2.0 | Hugging Face (este repo) |
| Muse-Glimmer-1.5-30B (base, 8 bits) | 27,85B | No documentado | Referencia de deriva 0 | Apache 2.0 | `meta-models/Muse-Glimmer-1.5-30B` y `meta-models/Muse-Glimmer-1.5-30B-GGUF` |
| OM-IQ2_XXS | No disponible | No disponible | Deriva 0,167 (peor que IQ2_XXS en 48 prompts) | No disponible | No disponible |
| BD-IQ3_S (bitizer) | No disponible | No disponible | Deriva 0,042 (peor que el IQ3_S nuevo) | No disponible | Fichero base de la cuantizacion de 12,4 GB |

No se dispone de datos de modelos comparables de la misma categoria (otros ~30B multimodales abiertos) en la informacion proporcionada. Los unicos puntos de comparacion son el modelo de 8 bits de Meta y los ficheros de cuantizacion mencionados.

## Limitaciones y advertencias

- No hay benchmarks estandar publicados; las metricas de deriva miden fidelidad al modelo de 8 bits, no calidad absoluta ni comparacion con otros modelos.
- Los resultados de tool calling provienen sobre todo de llamadas individuales; solo el fichero antiguo de 12,4 GB se probo en conversaciones multimturno (25 conversaciones). El uso agente real puede degradarse respecto a lo medido.
- Las metricas de deriva se calcularon sobre conjuntos de prueba pequenos (48 y 96 prompts) no vistos en entrenamiento, por lo que la variabilidad estadistica es apreciable.
- El fichero IQ2_XXS deriva aproximadamente 1,4 veces mas que la version antigua de 9,1 GB; conviene usarlo solo cuando el IQ2_S no cabe.
- El repo ocupa 71,7 GB y aloja varias cuantizaciones y versiones heredadas; es necesario seleccionar el fichero concreto en la descarga.
- La cuantizacion IQ2/IQ3 a 2-3 bits puede afectar a tareas largas o sensibles a formato; el autor no documenta evaluaciones de contexto largo.
- Los idiomas soportados no estan documentados; no hay garantia de calidad multilingue.
- Requiere una build reciente de llama.cpp (posterior al 18 de diciembre de 2026, b4db4eb probada); aplicaciones como LM Studio necesitan una version interna compatible.
- En GPUs de 10 GB hay que usar la configuracion ajustada de contexto (`--fit-target`) y cerrar otras aplicaciones; incluso asi el contexto puede quedar reducido a 8192 tokens.
- La licencia Apache 2.0 permite uso comercial y modificacion, siempre respetando los terminos y avisos de atribucion de la licencia.
- No se han publicado datos de sesgos, alucinacion ni seguridad en la informacion disponible.

## Enlaces

- Repositorio Hugging Face (cuantizacion GGUF): https://huggingface.co/Me-Daniel/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Ficheros BD-IQ3_S de bitizer: referencia mencionada en la model card, sin enlace proporcionado
- Modelo auxiliar DFlash-2: mencionado en la model card (1,9 GB), sin enlace proporcionado
