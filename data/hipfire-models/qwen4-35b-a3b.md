# hipfire-models/qwen4-35b-a3b

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Qwen (Alibaba), con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, disenado para equilibrar calidad de razonamiento y coste de inferencia. La variante aqui descrita es una compilacion cuantizada del proyecto comunitario hipfire-models, orientada especificamente a GPUs AMD con arquitectura RDNA (objetivos `gfx1201` y `gfx1151`) mediante su formato propietario HFQ, que integra en un unico archivo el modelo base, los shards de embeddings PLE Q8F16 y la cabeza MTP nativa.

El interes inmediato de esta ficha reside en que es una de las primeras publicaciones publicas que adapta un modelo Qwen4 a hardware AMD consumer y profesional, con cuantizaciones que van desde 3,44 hasta 6,125 bits por peso efectivos y cifras medidas de KLD frente al profesor BF16, velocidad autoregresiva y rendimiento con 8 sesiones concurrentes. El repositorio ocupa 722,2 GB en total, repartidos en multiples variantes cuantizadas.

El proyecto es experimental: no hay descargas ni valoraciones registradas, la documentacion procede de la propia model card del autor y no se han publicado benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion/GDN, trunk y cabeza MTP; arquitectura base Qwen4-35B-A3B (no se detalla en la model card) |
| Parametros totales | 35B (segun el identificador del modelo) |
| Parametros activos | A3B, ~3B activos por token (segun el identificador del modelo) |
| Longitud de contexto | No disponible (las mediciones del autor se realizan a 32K) |
| Tipos de cuantizacion | HFQ propietario: MQ4-GPTQ3 (4 bit), W344 (~3,44 bpw), W3 (~3,7 bpw), W5-GPTQ3 (5,125 bpw), W6-GPTQ3 (6,125 bpw), trunk simetrico MQ6G256V2 o Q8F16, sidecar HC8 E4M3 opcional, draft DFlash2 MQ4v2 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.hfq` (monolitico), sidecar `.hc8`, draft `.mq4v2.hfq` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo Qwen4-35B-A3B de forma detallada: solo indica que se trata de un MoE de 35B con 3B activos y que la variante publicada es "text-only; vision tower omitted", es decir, la torre de vision ha sido eliminada. El autor si documenta la estructura del empaquetado hipfire: cada archivo `.hfq` es monolitico e incluye los 128 shards Q8F16 de embeddings PLE (21,76 GB, transmitidos desde RAM del host), la cabeza MTP nativa con 31 tensores `mtp.*` procedentes de la revision `c93e56b8` upstream y un total de 1133 entradas. No se requiere fichero sidecar para PLE ni para MTP.

Los datos de entrenamiento (tokens, composicion del dataset, RLHF o DPO) no aparecen en la informacion disponible. Las innovaciones tecnicas documentadas son de inferencia y cuantizacion, no de entrenamiento: trunk simetrico MQ6G256V2 con decodificacion autoregresiva un 6-8% mas rapida que el trunk Q8F16 a cambio de un incremento de KLD de 0,005-0,014; modo opt-in `HIPFIRE_QWEN4_TRUNK_A8_DECODE=1` que mejora entre un 12% y un 14% la velocidad AR en flujo unico; sidecar HC8 E4M3 para los pesos del mezclador de hiper-conexiones, que reduce un ~40% el tiempo de GPU del mezclador manteniendo routers y selectores de expertos en BF16; y un draft ligero DFlash2 (396,88 MB) para decodificacion especulativa. El proyecto tambien aplica GPTQ3 con calibracion ("xts") como alternativa a RTN simetrico.

## Capacidades

- Generacion de texto en modo solo texto (la torre de vision no esta incluida).
- Razonamiento autoregresivo con modo de decodificacion especulativa (DFlash2 y MTP) que eleva la velocidad de ~100 a ~160-250 tokens/s segun configuracion.
- Servicio concurrente orientado a 8 sesiones simultaneas: las variantes W344 alcanzan 334,1 tokens/s agregados (41,8 tokens/s por sesion) con 8 solicitudes.
- Modelo MoE con ~3B parametros activos, lo que reduce el coste computacional por token frente a un denso de 35B.
- Capacidades de tool calling, function calling, soporte de agentes o multi-turno largo: no disponibles (no documentadas en la informacion proporcionada).
- Capacidades multilingues: no disponibles.
- Capacidades de vision y audio: no disponibles; vision explicitamente omitida.

## Casos de uso

- Servicio local en GPU AMD RDNA de gama profesional: con la variante W344 el modelo cabe en 17,16 GiB de VRAM, dejando 14,06 GiB libres en una Radeon AI PRO R9700 (32 GiB); permite atender peticiones en local sin salida a la nube.
- Atencion a usuarios concurrentes en 8 sesiones: las variantes W344 y W368 estan optimizadas para C=8 (hasta 334,1 y 311,4 tokens/s agregados respectivamente), adecuadas para backends de chat multiusuario con presupuestos de VRAM ajustados.
- Sustituto de bajo coste del modelo BF16 de 35B: con W6-Q8 (KLD 0,0306 en prefill y 0,0417 en decode, 92,5% de coincidencia top-1) se logra calidad cercana al BF16 en 27,51 GiB de VRAM, util para evaluacion de calidad sin infraestructura de 70B.
- Despliegue con decodificacion especulativa: el draft DFlash2 (396,88 MB) y la cabeza MTP integrada permiten pasar de ~92 tokens/s autoregresivos a 139-254 tokens/s segun variante, adecuado para aplicaciones interactivas sensibles a latencia.
- Pipeline de generacion de texto en lote con maximo rendimiento: W344 con `A8=1` ofrece 118,6 tokens/s autoregresivos y 206,8 tokens/s con DFlash2 en una unica R9700, util para transcripcion, resumen o clasificacion en lotes.
- Entorno de investigacion sobre cuantizacion de MoE: el repositorio publica variantes MQ4, W344, W368, W5, W6 con cifras de KLD medidas frente al profesor BF16, lo que lo hace adecuado como banco de pruebas para cuantizacion en hardware AMD.
- Inferencia en GPU integrada RDNA (`gfx1151`): el proyecto declara compatibilidad con este objetivo (por ejemplo, Radeon 8060S o similares), aunque las mediciones publicadas se realizan solo en `gfx1201`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica metricas propias de calidad de cuantizacion (KLD frente al profesor BF16 `Qwen/Qwen4-35B-A3B@c93e56b8`) y de velocidad en una Radeon AI PRO R9700 de 32 GiB (`gfx1201`), con 40/40 capas residentes en VRAM:

| Variante | VRAM residente (libre a 32K) | KLD prefill / decode 4c | Top-1 decode | Velocidad AR / DFlash2 / MTP (32K) |
|---|---:|---:|---:|---|
| w6-xts-q8 | 27,51 GiB (3,71 GiB) | 0,0306 / 0,0417 | 92,5% | 92,1 / 139,7 / 164,3 tok/s |
| w5-xts-q8 | 23,67 GiB (7,55 GiB) | 0,0393 / 0,0482 | 91,1% | 93,4 / 150,3 / –; C=8: 206,8 tok/s |
| w5-xts | 23,38 GiB (7,85 GiB) | 0,0475 / 0,0602 | 90,3% | 99,4 (112,5 con A8=1) / 161,4 / –; C=8: 229,4 tok/s |
| mq4-xts | 19,36 GiB (11,87 GiB) | 0,0744 / 0,1028 | no disponible | 159,5 / 237,8 / 254,0 tok/s |
| w368-rco-gsq-xts-q8 | 18,3 GiB (~13,3 GiB) | 0,0974 / 0,1126 | 87,8% | C=1: 92,7; C=4: 192,7; C=8: 273,2 tok/s |
| w368-rco-gsq-xts | 18,0 GiB (~13,6 GiB) | 0,1011 / 0,1208 | 87,0% | C=1: 108,7; C=4: 206,2; C=8: 311,4 tok/s |
| w344-rco-gsq-xts | 17,16 GiB (14,06 GiB) | 0,1195–0,1246 / 0,1427–0,1482 | no disponible | 103,7 (118,6 con A8=1) / 185,8 (206,8 con A8=1) / –; C=4: 228,1; C=8: 334,1 tok/s |

Las cifras de W6/W5/MQ4/W3/TQ3/W344 se volvieron a medir el 2026-12-26 sobre el head de split `4945067c6` (PRs #1449, #1454 y #1456) con `HIPFIRE_QWEN4_TRUNK_A8_DECODE=false`; las filas w368 conservan sus mediciones previas al split (PR #1391, `3faa8d0f8`). El autor indica que la variante por defecto (`mq4-xts`) es la que entrega stock `hipfire` con MQ4-GPTQ3, con "beta pins" para las mediciones de velocidad.

## Requisitos de hardware

- VRAM estimada: entre 17,16 GiB (W344) y 27,51 GiB (W6-Q8) residentes para 40/40 capas, con 3,71-14,06 GiB libres a 32K de contexto. El modelo necesita ademas streaming de los 21,76 GB de shards PLE desde RAM del host.
- GPU objetivo: AMD Radeon AI PRO R9700 de 32 GiB (`gfx1201`) para todas las cifras publicadas; el autor declara soporte para `gfx1151` (iGPU RDNA) sin mediciones publicadas.
- GPU NVIDIA: no disponible (el stack hipfire no documenta soporte CUDA en esta model card).
- Cabe en consumer GPU de 16 GiB: no disponible; la variante mas ligera (W344) necesita 17,16 GiB residentes, por lo que una GPU consumer de 16 GiB no es suficiente segun los datos publicados.
- Opciones de despliegue: runtime propietario `hipfire` (libreria `hipfire`), con requisito minimo `beta >= a392714c71` o los PRs #1449, #1454 y #1456 segun variante. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 92,1-159,5 tokens/s autoregresivos en flujo unico (hasta 118,6 con A8=1 en W344), 139,7-254,0 tokens/s con decodificacion especulativa (DFlash2/MTP) y hasta 334,1 tokens/s agregados con C=8 (41,8 tokens/s por sesion en W344).
- Sidecar opcional `.hc8`: anade unos 340 MiB de VRAM y reduce ~40% el tiempo de GPU del mezclador HC; tiene 355.213.312 B (unos 331 MiB) como archivo.
- Ficheros individuales: el `.hfq` monolitico mayor es W6-Q8 con 50.473.664.536 B (47,01 GiB); el mas pequeno de los troncales es W344 con 42,37 GB aproximados (39,46 GiB, mq4-xts por defecto). El draft DFlash2 ocupa 396.882.944 B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (HFQ, este repo) | 35B totales / ~3B activos | no disponible (medido a 32K) | Apache-2.0 | Hugging Face, formato `.hfq`, runtime hipfire | 17,16-27,51 GiB residentes; 103-159 tok/s AR en R9700 |
| Qwen/Qwen4-35B-A3B (upstream BF16) | 35B totales / ~3B activos | no disponible | Apache-2.0 | Hugging Face | Referencia de calidad (profesor BF16 usado para KLD); sin cuantizar |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se han identificado comparables en la informacion proporcionada |

No hay modelos comparables documentados en la informacion disponible mas alla del propio Qwen4-35B-A3B upstream; por tanto no se ofrecen cifras comparativas con otros MoE de tamano similar.

## Limitaciones y advertencias

- Estado experimental: el tag `experimental` figura explicitamente en la model card y el runner `hipfire` requiere versiones concretas (`beta >= a392714c71` o PRs #1449, #1454 y #1456), lo que introduce fragilidad en los despliegues.
- Sin benchmarks academicos: no hay resultados publicados de MMLU, HumanEval, GSM8K u otros, de modo que la calidad frente a modelos de proposito general no esta avalada por evaluaciones externas.
- Sin soporte de vision: la torre de vision ha sido eliminada, por lo que las tareas multimodales no son posibles.
- Impacto de la cuantizacion: las variantes mas agresivas tienen KLD medida de 0,1195-0,1482 (W344) y 0,0974-0,1126 (W368), con top-1 de 87-87,8% en decode; pueden degradar tareas de razonamiento sensible a precision numerica.
- Riesgo de alucinacion: no documentado en la informacion disponible; como en cualquier modelo de lenguaje, debe asumirse y mitigarse en produccion.
- Rendimiento dependiente de la memoria del host: los 21,76 GB de embeddings PLE se transmiten desde RAM del sistema en cada peticion, por lo que el ancho de banda de memoria del host afecta a la latencia.
- Soporte de hardware restringido: sin soporte CUDA documentado; solo AMD RDNA (`gfx1201`, `gfx1151`).
- Licencia Apache-2.0: permite uso comercial segun los terminos estandar de Apache-2.0; no se han detectado clausulas adicionales en la informacion disponible.
- Fichero unico de gran tamano: los `.hfq` van de 39,46 GiB a 47,01 GiB, lo que exige una descarga unica con SHA-256 publicado pero puede ser incompatible con herramientas que asumen sharding estandar de safetensors.
- No hay informacion sobre datos de entrenamiento, sesgos o idiomas; los sesgos conocidos no se pueden evaluar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hipfire-models/qwen4-35b-a3b
- Modelo base upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio hipfire: https://github.com/warpfront/hipfire
- PR #1446 (`memory.embed_host`): https://github.com/warpfront/hipfire/pull/1446
- PR #1449 (soporte W5/W6 y de medicion con Q8 trunk): https://github.com/warpfront/hipfire/pull/1449
- PR #1454: https://github.com/warpfront/hipfire/pull/1454
- PR #1456 (soporte W368/W344): https://github.com/warpfront/hipfire/pull/1456
