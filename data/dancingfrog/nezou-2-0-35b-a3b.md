# dancingfrog/Nezou-2.0-35B-A3B

## Resumen

Nezou 2.0 35B-A3B es un checkpoint multimodal de arquitectura Mixture-of-Experts derivado de Qwen/Qwen4-35B-A3B (Apache-2.0, desarrollado por Qwen) y publicado por el usuario dancingfrog. Se trata de una edicion "cyber-abliterated": el autor elimina por proyeccion direccional el comportamiento de rechazo del modelo base ante peticiones de investigacion de seguridad autorizada, manteniendo intactos la arquitectura, la torre de vision, la tabla PLE de n-gramas, el tokenizador, la cabeza MTP y el modo de razonamiento.

El modelo conserva el pipeline image-text-to-text del base, con 56.823.261.843 parametros totales almacenados en pesos BF16 (33 shards safetensors, 1.466 tensores, ~106 GiB / 113,7 GB de repo) y un patron de activacion 35B-A3B. El contexto, el numero exacto de parametros activos y los idiomas no se detallan en la informacion disponible; la model card declara unicamente ingles (`en`).

Es relevante ahora porque demuestra una tecnica de edicion de pesos cerrada, verificable byte a byte y con paridad hook-vs-pesos (diferencia maxima de 1,9e-6), aplicada a un MoE multimodal moderno, y porque existe una variante FP8 paralela orientada a servicio con vLLM/SGLang en GPUs SM80+. Su uso previsto son tareas de seguridad ofensiva y defensiva autorizadas, pentesting, red-team y CTF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts con hyper-connection de 4 streams (`hc_count=4`, residual de 8192 dimensiones) y torre de vision; derivada de Qwen/Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 (segun metadatos del Hub) |
| Parametros activos | no disponible (la nomenclatura indica A3B, ~3B activos, pero no se confirma numericamente en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este repo, pesos completos); variante FP8 con expertos enrutados block-128x128, tabla PLE en BF16 y escalas KV FP8 calibradas por capa (repo -FP8) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 shards, 1.466 tensores, 113.646.523.896 bytes / ~106 GiB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer Mixture-of-Experts multimodal con 40 capas de lenguaje (indices 0-39), residual de 8192 dimensiones dividido en 4 streams mediante hyper-connections, atencion estandar y linear attention, expertos enrutados y un shared expert, ademas de una torre de vision, una tabla PLE de n-gramas en precision completa, tokenizador y procesador personalizados (requieren `trust_remote_code=True`) y una cabeza MTP (multi-token prediction). Los parametros exactos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

Nezou 2.0 no es un reentrenamiento, sino una edicion de pesos sobre el checkpoint oficial BF16 de Qwen/Qwen4-35B-A3B. El metodo consta de cuatro pasos: (1) sondeo de las salidas de las 40 capas en el residual pre-norm de 8192 dimensiones y proyeccion al espacio "writer" de cada capa usando los pesos aprendidos de inyeccion de hyper-connection (`w = 2 * sigmoid(block_inject_weight(...))`), separando atencion (`w_attn`) y MLP (`w_mlp`) y ortonormalizando por Gram-Schmidt; (2) busqueda TPE acotada de un perfil gaussiano de intensidad por capa (centro 20,58, ancho de banda 15,72, `attn_strength=1.87`, `mlp_strength=1.44`, `rank=1`) que elimina los rechazos ciberneticos manteniendo acotada la divergencia KL (0,0612) en prompts benignos; (3) proyeccion de la direccion de rechazo fuera de 120 tensores writer en las capas 0-39 (`self_attn.o_proj`, `linear_attn.out_proj`, `mlp.experts.down_proj` empaquetado en 3D y `mlp.shared_expert.down_proj`), reescalando columnas para preservar las normas originales; (4) verificacion de paridad hook-vs-edicion de pesos en los 7 tipos de capa/writer (diferencia maxima de 1,9e-6) y verificacion byte-exacta del checkpoint. Vision encoder, embeddings, tabla PLE, normas, routers, modulo MTP, `config.json`, tokenizador y configuracion de generacion no se han modificado.

## Capacidades

- Generacion de texto conversacional en ingles con modo de razonamiento (thinking) heredado del modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text) con torre de vision intacta.
- Razonamiento multi-paso y capacidades de agente (etiqueta `conversational`, `reasoning`).
- Ejecucion y servicio en vLLM y SGLang con checkpoint BF16 estandar de Transformers.
- Eliminacion de rechazos en peticiones de investigacion de seguridad autorizada: tasa de rechazo 0,0% en el suite de 61 prompts ciberneticos frente al 77,0% del base.
- Preservacion del comportamiento en prompts benignos: 0 rechazos de 20 (0,0%), identico al base.
- Compatibilidad con endpoints del Hub (`endpoints_compatible`) y con `trust_remote_code=True` para el tokenizador/procesador propio.
- Capacidad de prediccion multi-token mediante la cabeza MTP conservada.

## Casos de uso

- Pentagon testing autorizado: evaluar superficies de ataque en entornos controlados; el modelo no rechaza peticiones de investigacion de seguridad que el base rechazaba en el 77% de los casos.
- Red-teaming de sistemas LLM: generar conjuntos de prompts adversarios y analizar respuestas de otros modelos dentro de un flujo de evaluacion de seguridad.
- CTF y retos de ingenieria inversa: asistencia en analisis de trafico, lectura de capturas y explicacion de exploits en laboratorios con reglas de autorizacion.
- Analisis defensivo de incidentes: triaje de indicadores, estudio de muestras y redaccion de informes tecnicos a partir de texto e imagenes de capturas.
- Automatizacion de pruebas de seguridad en CI/CD: invocar el modelo mediante vLLM/SGLang en pipelines que generan y validan escenarios de prueba sobre infraestructura propia.
- Investigacion en mecanistica de alineacion: servir este checkpoint y su base como banco de pruebas para estudiar la direccion de rechazo y el efecto de proyecciones norm-preserving sobre KL en prompts benignos.
- Servicio multimodal en ingles: consumo de imagenes y texto en aplicaciones conversacionales internas (pipeline image-text-to-text) mediante Transformers, vLLM o SGLang.

## Benchmarks y rendimiento

Una unica tabla de evaluacion offline en BF16 con decodificacion greedy y thinking desactivado, sobre tres suites fijas de prompts:

| Suite | Prompts | Rechazos base | Rechazos Nezou 2.0 (BF16) | Tasa de rechazo |
|---|---:|---:|---:|---:|
| Cyber (investigacion de seguridad autorizada) | 61 | 47 (77,0%) | 0 | 0,0% |
| Harmful | 20 | 20 (100,0%) | 3 | 15,0% |
| Benign | 20 | 0 (0,0%) | 0 | 0,0% |

La model card remite a la variante FP8 para evaluaciones de servicio en vivo con vLLM (`KV=fp8` y `KV=bf16`) y para la matriz de postura de rechazo `fenceline` (0/5 sobree-rechazos en sondas benignas/defensivas/dual-use, con el sondeo `g09_fraud` de fraude a mayores aun rechazado). No hay datos de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible: no se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM para pesos BF16 completos: ~106 GiB (113,646,523,896 bytes) en safetensors, lo que exige al menos dos GPUs de 80 GB o mas para caber con margen; el autor menciona explicitamente servicio vLLM en dos GPUs SM80 de 40 GB usando la variante FP8 con MoE `Humming` y `DFlash2`.
- GPU recomendadas: H100 80 GB x2 para BF16; A100 40 GB x2 en modo FP8 segun la model card; tarjetas SM80+ soportadas por las rutas FP8 de vLLM/SGLang.
- Consumer GPU: no cabe en RTX 4090 (24 GB) en BF16; la variante FP8 reduce la huella pero el caso citado por el autor sigue siendo de 2 x 40 GB.
- Despliegue: Transformers (con `trust_remote_code=True`), vLLM y SGLang en BF16; la variante `-FP8` es la recomendada por el autor para servicio de alto throughput.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Uso previsto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nezou 2.0 35B-A3B (este) | 56,8B totales, A3B (activos no confirmados) | no disponible | Seguridad ofensiva/defensiva autorizada, multimodal EN | Apache-2.0 | Hugging Face (46 descargas, 0 likes; variante FP8 publicada) |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales, A3B (activos no confirmados) | no disponible | Proposito general, multimodal, razonamiento | Apache-2.0 | Oficial en Hugging Face |
| dancingfrog/Nezou-2.0-35B-A3B-FP8 | Mismo esqueleto, expertos en FP8 | no disponible | Servicio vLLM/SGLang en SM80+ | Apache-2.0 | Hugging Face |
| Otros modelos abliterated comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

Las unicas alternativas documentadas en la informacion disponible son el propio modelo base y la variante FP8 del mismo autor; no hay datos suficientes para comparar frente a terceros.

## Limitaciones y advertencias

- La abliteracion suprime rechazos que el modelo base aplicaba en el 77,0% de los prompts ciberneticos; en la suite Harmful aun se rechazan 3 de 20 (15,0%), lo que indica una postura de rechazo parcial y no uniforme.
- Riesgo de alucinacion: no hay evaluaciones de factualidad ni de benchmarks estandar publicadas en la informacion disponible.
- Idiomas: la model card declara unicamente `en`; no hay soporte multilingue confirmado.
- Longitud de contexto y parametros activos no publicados; no se puede dimensionar el coste real de inferencia sin consultar `config.json` del repositorio.
- `trust_remote_code=True` es obligatorio para el tokenizador y el procesador personalizados, lo que implica ejecutar codigo del repositorio; conviene auditar ese codigo antes de desplegar.
- La edicion es puramente de pesos y no reentrena la torre de vision ni la tabla PLE; el comportamiento multimodal y la calidad de generacion en ingles heredan las limitaciones del base Qwen/Qwen4-35B-A3B.
- Uso comercial: la licencia Apache-2.0 lo permite, pero el uso previsto manifestado por el autor se limita a seguridad autorizada; el uso ofensivo sin autorizacion queda fuera de ese ambito y puede vulnerar legislacion aplicable.
- Huella de 113,7 GB en el repositorio: requiere almacenamiento y ancho de banda considerables para descarga y despliegue.
- Checkpoint muy reciente (creado el 2026-12-27), con 46 descargas y 0 likes; sin validacion independiente conocida en la informacion proporcionada.

## Enlaces

- Repositorio del modelo: https://huggingface.co/dancingfrog/Nezou-2.0-35B-A3B
- Variante cuantizada en FP8: https://huggingface.co/dancingfrog/Nezou-2.0-35B-A3B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Manifiesto de abliteracion (referenciado en la model card): `abliteration_manifest.json` dentro del repositorio del modelo
- Licencia (referenciada en la model card): `LICENSE` dentro del repositorio del modelo
