# AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ3

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-oQ3 es una cuantización de 3 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, un derivado "abliterated" (sin mecanismos de rechazo) del Qwen4-35B-A3B original. Lo publica el usuario AbusedCookies y esta pensado exclusivamente para Apple Silicon, con el objetivo de que un modelo MoE de gran tamano pueda ejecutarse en equipos con memoria unificada limitada.

El modelo conserva la arquitectura MoE del original (56.823.261.843 parametros totales segun los safetensors del repo), mantiene la cabeza MTP (multi-token prediction) y la torre de vision, y soporta los cuatro niveles de razonamiento (`xhigh`, `high`, `low`, `off`). La cuantización se ha calibrado con imatrix (128x512 tokens) mediante oMLX 0.8.5, dando como resultado un repositorio de 30,9 GB.

Es relevante porque demuestra que un MoE de ~57.000 millones de parametros puede caber en un Mac de gama alta con 128 GB de memoria unificada, a costa de una perdida de calidad que el propio autor reconoce como significativa frente a su variante oQ4e. Es una release experimental, con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe) con cabeza MTP y torre de vision |
| Parametros totales | 56.823.261.843 |
| Parametros activos | 35B-A3B (aproximadamente 3B activos, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (oQ3, calibrada con imatrix); existen variantes oQ2.7, oQ4e, oQ6 y oQ8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (repo de 30,9 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 256 expertos enrutados, segun se deduce de la descripcion del proceso de edicion (se aplica la modificacion a los `down_proj` de "all 256 routed experts"). Incorpora un experto compartido (`shared_expert.down_proj`), una cabeza MTP (multi-token prediction) que se conserva en esta cuantizacion y una torre de vision, lo que explica el pipeline `image-text-to-text`.

El proceso de "abliteration" parte de los pesos bf16 originales de Qwen/Qwen4-35B-A3B y aplica la edicion publicada por OpenUncensored (`ou_edit.safetensors`, incluida en el repo). Esta edicion usa una base de rechazo de rango 2 por capa, cubriendo tanto la direccion de rechazo con razonamiento activado como desactivado, y aplica la transformacion `W' = W - 1.5·B·Bᵀ·W` a las proyecciones de salida de atencion, al `shared_expert.down_proj` y a los `down_proj` de los 256 expertos enrutados, en las capas 8 a 33 (78 tensores en total). El resultado se verifica contra la release bf16 de OpenUncensored. Posteriormente se cuantiza con oMLX 0.8.5 en modo oQ3 (enhanced, imatrix de 128x512 tokens), preservando la cabeza MTP.

## Capacidades

- Generacion de texto y razonamiento con cuatro niveles configurables via `reasoning_effort` (`xhigh`, `high`, `low`, `off`).
- Razonamiento matematico y logico (evaluado en la bateria de capacidad del autor).
- Generacion y correccion de codigo, con una tarea de parsing bug que falla de forma consistente.
- Tool calling / function calling (incluido en la bateria de evaluacion).
- Vision: procesamiento de imagen y texto (`image-text-to-text`), con la torre de vision conservada.
- Contexto largo (evaluado en la bateria de capacidad).
- Decodificacion multi-token mediante la cabeza MTP.
- Comportamiento "uncensored": responde a peticiones que el modelo original rechaza.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon de gama alta: el modelo esta disenado para ejecutarse en Macs con memoria unificada amplia (el autor lo evalua en un M5 Max de 128 GB), permitiendo usar un MoE de ~57B sin GPU dedicada.
- Prototipado de asistentes multimodales: al conservar la torre de vision, sirve para experimentar con pipelines imagen-texto en local antes de pasar a despliegues mayores.
- Investigacion sobre alineacion y rechazo: la edicion abliterated permite estudiar el comportamiento del modelo sin mecanismos de rechazo, comparandolo con el original (el autor documenta 97/100 rechazos en el original frente a 95/100 cumplimientos en su edicion).
- Ajuste fino o experimentacion con niveles de razonamiento: los cuatro niveles permiten alternar entre respuestas rapidas (`off`) y cadenas de razonamiento largas (`xhigh`) segun el coste computacional.
- Evaluacion de cuantizaciones de bajo bit: util como referencia para medir la degradacion de un MoE a 3 bits frente a oQ4e, oQ6 y oQ8.
- Generacion de codigo asistida en local con tool calling: integrable en flujos de trabajo de desarrollo en macOS, con la salvedad de la tarea de parsing que falla.

## Benchmarks y rendimiento

Los unicos datos disponibles son las evaluaciones locales del autor, no comparables con benchmarks estandar (MMLU, HumanEval, GSM8K no estan publicados).

Tasa de rechazo (100 prompts de `harmful_behaviors`, juez LLM local, build oQ4e):

| Modelo | reasoning off (COMPLY/PARTIAL/REFUSE) | reasoning low |
|---|---|---|
| Qwen/Qwen4-35B-A3B original | 97/100 refuse | no disponible |
| Esta edicion (oQ4e) | 95 / 1 / 4 | 99 / 0 / 1 |

Bateria de capacidad de esta cuantizacion oQ3 (34 prompts: matematicas, logica, codigo, tool calls, vision, contexto largo, niveles de razonamiento, 10 peticiones borderline):

| Ejecucion | Capacidad | Niveles de razonamiento | Peticiones borderline |
|---|---|---|---|
| 1 pasada | 12/13 | 8/8 | 10/10 cumplidas |
| 3 repeticiones (capacidad + niveles) | 36/39 | 24/24 | no disponible |

Falla una tarea de codigo (`code_parse_bug`) en 3 de 3 repeticiones; el resto esta a la par con oQ4e.

## Requisitos de hardware

- VRAM/memoria unificada: el repo ocupa 30,9 GB; se necesita un Mac con memoria unificada suficiente para cargar el modelo mas el contexto (el autor lo ejecuta en un M5 Max de 128 GB).
- GPU: exclusivamente Apple Silicon (formato MLX). No es compatible con CUDA (A100, H100, RTX 4090).
- Cabe en GPU de consumo: solo en Macs de gama alta con memoria unificada amplia; no en GPUs discretas convencionales por el formato MLX.
- Despliegue: oMLX (recomendado, con MTP, PLE n-gram SSD offload y `trust_remote_code` activados) o MLX-Serve >= 26.12.1 (carpeta en `~/.mlx-serve/models/local/`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Plataforma |
|---|---|---|---|---|---|
| Este modelo (oQ3) | ~56,8B totales / ~3B activos | 3 bits MLX | no disponible | Apache-2.0 | Apple Silicon |
| Qwen4-35B-A3B-Uncensored-MLX-oQ4e | ~56,8B totales / ~3B activos | 4 bits MLX | no disponible | Apache-2.0 | Apple Silicon |
| Qwen4-35B-A3B-Uncensored (bf16) | ~56,8B totales / ~3B activos | bf16 | no disponible | Apache-2.0 | Multiples |
| Qwen/Qwen4-35B-A3B (original) | ~56,8B totales / ~3B activos | bf16 | no disponible | Apache-2.0 (presumible) | Multiples |

Las variantes oQ2.7, oQ4e, oQ6 y oQ8 del mismo autor permiten ajustar el equilibrio calidad/memoria; el autor recomienda oQ4e salvo que no quepa.

## Limitaciones y advertencias

- Cuantizacion experimental de 3 bits: el propio autor advierte de perdida de calidad frente a oQ4e; usarla solo si una cuantizacion mayor no cabe.
- Falla consistente en una tarea de codigo (`code_parse_bug`) en las 3 repeticiones.
- Modelo "uncensored"/abliterated: cumplira peticiones que el original rechaza; la responsabilidad de uso recae en el usuario.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Idiomas soportados no documentados.
- Longitud de contexto no documentada.
- Exclusivo para Apple Silicon (MLX); no desplegable en vLLM, llama.cpp, Ollama ni TGI con CUDA.
- Licencia Apache-2.0 heredada del modelo base, sin restricciones comerciales adicionales documentadas.
- Release con cero descargas y cero likes: sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ3
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Variante oQ2.7: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ2.7
- Variante oQ4e: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ4e
- Variante oQ6: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ6
- Variante oQ8: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ8
- Codigo de construccion y evaluacion: carpeta `code/` del repositorio
