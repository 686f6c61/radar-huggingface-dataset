# jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4

## Resumen

Qwen4-35B-A3B-Spark-UC-NVFP4 es una cuantizacion derivada del modelo multimodal Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos), publicada por el usuario jnjn sobre el trabajo previo de DealignAI. El checkpoint esta optimizado para servir inferencia nativa en NVIDIA DGX Spark (GB10, SM121a) mediante vLLM, con pesos en NVFP4 y MXFP8, cache KV en NVFP4 y soporte de decodificacion especulativa (DFlash2 y MTP). La variante "UC" indica que parte de una version sin censura (uncensored) del modelo base.

El modelo resuelve el problema de desplegar un LLM multimodal de gran contexto (hasta 1 millon de tokens segun las etiquetas) en hardware Blackwell de gama workstation, reduciendo el peso del repositorio a 61,1 GB mediante cuantizacion mixta W4A4/W4A16/MXFP8. Es relevante porque combina razonamiento, tool calling, vision, video y contexto largo en un unico checkpoint ejecutable en una sola GPU GB10, con throughput medido de 102,4 tokens/s en decodificacion de un solo flujo usando DFlash2.

La ficha se basa exclusivamente en la informacion publicada en Hugging Face y en la model card del autor; los datos no disponibles se marcan como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida con atencion dispersa QSA y capas GDN de atencion lineal (segun la model card) |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | Hasta 1M tokens (etiqueta "1m-context") |
| Tipos de cuantizacion | NVFP4 (W4A4 en expertos MTP, W4A16 en lm_head, out_proj y MLP de vision), MXFP8 (QSA, GDN in_proj_qkv/z, lm_head en v0.3), BF16 en modulos sensibles; cache KV en NVFP4 |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | layered-dealignai-v0.3-apache-2.0-jnjn-additions (otra) |
| Formato de pesos | safetensors (repo 61,1 GB), libreria sglang |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35B parametros totales y 3B activos por token, combinando capas de atencion dispersa QSA (10 capas, indices 3, 7, 11, ..., 39) con 30 capas GDN de atencion lineal. Esta derivacion de jnjn no reentrena el modelo: aplica una cuantizacion mixta capa por capa sobre los pesos del checkpoint uncensored de DealignAI. Los expertos enrutados del modulo MTP se cuantizan a NVFP4 W4A4 (3072 tensores), los modulos no expertos del MTP se restauran a BF16, el lm_head se re-cuantiza a NVFP4 W4A16 (vocabulario completo de 248.320 tokens) y las proyecciones de atencion QSA y GDN pasan a MXFP8 con group_size 32.

La innovacion tecnica principal es la correccion del modulo MTP para decodificacion especulativa: en la version v0.41 se restauraron 29 tensores no expertos a BF16 y se re-cuantizaron los expertos a NVFP4, elevando la tasa de aceptacion del draft del 0% al 94,9% (longitud media de aceptacion 2,90). Tambien se habilita cache KV en NVFP4 y se ofrece un modelo draft companion DFlash2 para decodificacion especulativa. El autor recomienda `repetition_penalty=1.1` para suprimir bucles de razonamiento, validado en GPQA-Diamond (76,8% a 82,8% con tope de razonamiento de 32K). No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto multimodal (pipeline image-text-to-text) con soporte de vision y video.
- Razonamiento de varios pasos y modo de pensamiento (etiquetas think).
- Tool calling y function calling.
- Soporte de agentes y razonamiento multi-paso.
- Contexto largo de hasta 1M tokens.
- Multilingue en 7 idiomas: ingles, chino, japones, coreano, aleman, frances y espanol.
- Decodificacion especulativa mediante MTP y DFlash2.
- Variante sin censura (uncensored) heredada de DealignAI.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de hasta 1M tokens, manteniendo el historial completo del cliente sin truncar.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y llamadas a herramientas externas.
- Analisis de documentos e imagenes: al ser image-text-to-text, permite extraer informacion de capturas, diagramas o documentos escaneados en flujos de back-office.
- Procesamiento de video: la etiqueta "video" indica capacidad de analizar contenido audiovisual, util para moderacion o resumen de grabaciones.
- Asistentes de investigacion con contexto largo: el contexto de 1M tokens permite cargar libros tecnicos o bases de codigo completas para consultas y sintesis.
- Despliegue en estacion de trabajo DGX Spark: con 61,1 GB de pesos y cuantizacion NVFP4, es viable servir el modelo en una unica GB10 con vLLM, ideal para prototipado y evaluacion local.
- Agentes autonomos multi-paso: combinando tool calling, razonamiento y decodificacion especulativa (DFlash2 a 102,4 tok/s), es adecuado para agentes que ejecutan tareas encadenadas con baja latencia.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GSM8K | 95,68% | 1319 muestras, temperatura 0, 16-way paralelo (v0.4) |
| BoolQ | 93,09% | 3270 muestras, temperatura 0, 16-way paralelo (v0.4) |
| GPQA-Diamond | 76,8% a 82,8% | Con repetition_penalty=1.1, tope de razonamiento 32K |
| Aceptacion draft MTP | 94,9% | Longitud media de aceptacion 2,90 (v0.41) |
| Throughput decode (c1, DFlash2) | 102,4 tok/s | DGX Spark, vLLM 0.35.0rc1, pp=2048/tg=128 |
| Throughput decode (c1, MTP=2) | 90,6 tok/s | Misma configuracion |
| Throughput decode (c1, sin spec) | 62,6 tok/s | Misma configuracion |
| Throughput decode (c4, DFlash2) | 205,0 tok/s | Misma configuracion |
| Throughput decode depth 8192 (c1, DFlash2) | 91,6 tok/s | Frente a 87,8 con MTP=2 y 61,9 sin spec |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repositorio ocupa 61,1 GB en safetensors, por lo que se requiere al menos ese espacio mas overhead de cache KV (en NVFP4) y activaciones.
- GPU recomendadas: NVIDIA DGX Spark (GB10, SM121a) es el hardware validado por el autor con vLLM 0.35.0rc1.dev438.
- Cabe en GPU consumer: no disponible; el tamano de 61,1 GB supera la VRAM de GPUs consumer tipicas.
- Opciones de despliegue: vLLM (build nativo del repo sunshinejnjn/qwen4-sm121a-native), con plugin qwen4-dflash-plugin para DFlash2; la libreria declarada es sglang.
- Latencia y throughput: 102,4 tok/s en decodificacion de un solo flujo con DFlash2 (c1), 141,0 (c2) y 205,0 (c4); MTP=2 alcanza 90,6/127,4/149,3 tok/s; sin decodificacion especulativa, 62,6/95,0/122,0 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Spark-UC-NVFP4 (este) | 35B totales / 3B activos | 1M | layered-dealignai-v0.3-apache-2.0-jnjn-additions | Hugging Face, 454 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | Hugging Face |
| dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4 | 35B totales / 3B activos | no disponible | no disponible | Hugging Face |
| jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim (draft companion) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia es compuesta y restrictiva ("layered-dealignai-v0.3-apache-2.0-jnjn-additions"), con terminos adicionales del autor; revisar el archivo LICENSE antes de uso comercial.
- El modelo es una variante "uncensored", lo que implica menor filtrado de contenido y mayor riesgo de generar respuestas inapropiadas o daninas en produccion.
- Riesgo de alucinacion inherente a los LLM; no se han publicado evaluaciones de factualidad.
- El recuento de parametros no esta verificado; no deben inferirse tamanos de pesos o VRAM a partir de el.
- Requiere hardware Blackwell (SM121a) y una build especifica de vLLM; la portabilidad a otras GPUs no esta documentada.
- El plugin qwen4-dflash-plugin es necesario para DFlash2; sin el, vLLM falla al cargar la configuracion.
- El contexto de 1M tokens es una etiqueta del autor; no se han publicado pruebas de degradacion a esa longitud.
- La cuantizacion mixta (NVFP4/MXFP8/BF16) puede introducir perdida de precision frente al modelo base, aunque el autor reporta GSM8K 95,68% y BoolQ 93,09%.

## Enlaces

- Hugging Face: https://huggingface.co/jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Upstream uncensored: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Licencia: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4/blob/main/LICENSE
- Draft companion DFlash2: https://huggingface.co/jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim
- GitHub (scripts y recetas): https://github.com/sunshinejnjn/qwen4-sm121a-native
