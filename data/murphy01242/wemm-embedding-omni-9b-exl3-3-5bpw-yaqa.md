# murphy01242/WeMM-Embedding-Omni-9B-EXL3-3.5bpw-YAQA

## Resumen

WeMM-Embedding-Omni-9B-EXL3-3.5bpw-YAQA es una cuantización EXL3 de tres torres del modelo multimodal de embeddings `tencent/WeMM-Embedding-Omni-9B`, desarrollado por el equipo de visión de WeChat (Tencent) bajo licencia Apache 2.0. El modelo original resuelve el problema de generar embeddings unificados para texto, imagen y audio en un mismo espacio vectorial, lo que permite búsqueda y recuperación cruzada entre modalidades. Esta versión, publicada por el usuario murphy01242, comprime las tres torres (backbone de lenguaje, torre de visión y torre de audio Whisper/Q-Former) a pesos nativos de ExLlamaV3 con cuantización mixta de 3,5, 6 y 5 bits por peso respectivamente.

La relevancia de esta ficha radica en que reduce un modelo de embeddings omnicanal a un consumo de VRAM de entre 3,37 y 4,02 GiB, lo que permite desplegarlo en GPUs de consumo. La cuantización emplea una receta de calibración específica (`yaqa`) que recoge hessianos de salida sobre los siete subespacios Matryoshka del embedding final, preservando la fidelidad en bitrates muy bajos. El modelo base declara una puntuación MMEB-v3 de 64,7 en BF16.

El checkpoint cuantizado ocupa 5,93 GiB en disco y mantiene una similitud coseno frente a BF16 superior a 0,98 en texto, imagen y audio. Incluye un runtime propio (`wemm_omni_exl3.py`) y un servidor compatible con la API `/v1/embeddings` de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de tres torres (backbone de lenguaje Qwen3.5 + torre de visión Qwen3VLVisionModel + torre de audio Whisper con Q-Former), cuantizado en EXL3 (trellis `mul1`) |
| Parametros totales | 2.821.331.328 (según safetensors del repo cuantizado; el modelo base se denomina 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 mixta: 3,5 bpw (backbone de lenguaje), 6 bpw (visión), 5 bpw (audio); `embed_tokens` en BF16 sin pérdida |
| Idiomas soportados | No disponible (calibración bilingüe chino/inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ExLlamaV3 EXL3), con código personalizado (`custom_code`) |

## Arquitectura y entrenamiento

El modelo base WeMM-Embedding-Omni-9B es un encoder multimodal de tres torres: un backbone de lenguaje, una torre de visión basada en Qwen3VLVisionModel y una torre de audio compuesta por Whisper más un Q-Former. El objetivo es producir embeddings en un espacio compartido para texto, imagen y audio, con soporte de Matryoshka Representation Learning (MRL) que permite truncar el vector final a dimensiones de 64, 128, 256, 512, 1024, 2048 y 4096 sin reentrenar.

La versión cuantizada de esta ficha aplica EXL3 con códecs trellis `mul1` y distintos bitrates por torre. La calibración se realizó con un corpus público bilingüe (chino, inglés, código, Wiki y C4) de 320 filas de 1024 tokens, formateado con la plantilla de chat nativa `` del modelo. Para la torre de audio se empleó calibración con hessianos reales y padding Hadamard alineado a 128 con recorte de salida sin pérdida. La receta `--out_scales yaqa` recoge hessianos de Fisher en el lado de salida mediante retropropagación de sondas Hutchinson Rademacher sobre los siete subespacios MRL, sin usar `lm_head` como proxy KL. El `lm_head` no utilizado se elimina del checkpoint.

## Capacidades

- Generación de embeddings unificados para texto, imagen y audio en un mismo espacio vectorial.
- Recuperación cruzada entre modalidades (texto-imagen, texto-audio, imagen-audio) verificada con una prueba de 4 vías con 4/4 aciertos Top-1.
- Soporte de Matryoshka Representation Learning con dimensiones truncables: 64, 128, 256, 512, 1024, 2048 y 4096.
- Codificación separada de consultas (`encode_query`) y documentos (`encode_document`).
- Procesamiento de entradas multimodales mixtas en una misma llamada (texto, imagen y audio).
- Servidor compatible con la API `/v1/embeddings` de OpenAI.
- Capacidad de ejecución sin torre de audio para reducir VRAM (modo texto + visión).

## Casos de uso

- Búsqueda semántica multimodal en catálogos de producto: indexar imágenes, descripciones textuales y clips de audio de reseñas en un único espacio vectorial y recuperar por cualquiera de las modalidades con una sola consulta.
- Moderación de contenido audiovisual: generar embeddings de imágenes y audio para detectar duplicados o contenido similar en pipelines de revisión, con latencias p50 de 27,5 ms.
- Sistemas de recomendación cross-modal: emparejar preferencias textuales del usuario con imágenes o audio de catálogo usando la similitud coseno entre embeddings de distinta modalidad.
- Asistentes de accesibilidad: convertir audio (voz) en vectores comparables con texto e imágenes para describir escenas o transcribir contextos en aplicaciones de apoyo.
- Detección de duplicados y deduplicación de datasets: comparar embeddings de audio e imagen para eliminar contenido repetido en corpus de entrenamiento, gracias a la fidelidad de la torre de audio (coseno > 0,997 frente a BF16).
- Despliegue en GPUs de consumo para prototipado: con 4,02 GiB de VRAM en modo omnicanal completo, se puede ejecutar en una RTX 4090 o similar para pruebas de recuperación sin infraestructura de datacenter.
- Servicio de embeddings interno compatible con OpenAI: sustituir llamadas a APIs externas por el servidor `/v1/embeddings` incluido, manteniendo el mismo contrato de API.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Puntuacion MMEB-v3 del modelo base (BF16) | 64,7 |
| Huella en disco (omnicanal EXL3) | 5,93 GiB |
| VRAM GPU (solo texto + vision) | 3454,2 MiB (3,37 GiB) |
| VRAM GPU (omnicanal completo) | 4121,0 MiB (4,02 GiB) |
| VRAM pico en ejecución | 4359,7 MiB (4,26 GiB) |
| Latencia por consulta (p50 / p95) | 27,5 ms / 30,3 ms |
| Recuperación cruzada 4 vías (Top-1) | 4/4 (puntuaciones [0,4963, 0,8128, 0,4904, 0,4412]) |
| Coseno BF16 vs EXL3 (`text_zh`) | 0,980249 |
| Coseno BF16 vs EXL3 (`text_en`) | 0,989796 |
| Coseno BF16 vs EXL3 (`image_photo`) | 0,988364 |
| Coseno BF16 vs EXL3 (`audio_clip`) | 0,986159 |
| Coseno torre de audio EXL3 vs BF16 (3 clips) | [0,999581, 0,99908, 0,997628] |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que se trata de un modelo de embeddings y no de generación.

## Requisitos de hardware

- VRAM estimada: 3,37 GiB en modo texto + visión; 4,02 GiB en modo omnicanal completo; pico de 4,26 GiB.
- GPU recomendadas: NVIDIA GB10 Blackwell (medido por el autor); cualquier GPU con al menos 6 GiB de VRAM libre para el modo omnicanal.
- Cabe en GPUs de consumo: sí, en tarjetas con 6 GiB o más (por ejemplo, RTX 3060, RTX 4060 Ti, RTX 4090). Los `embed_tokens` se mantienen en CPU por defecto (`prefer_cpu`), sin consumir VRAM.
- Opciones de despliegue: ExLlamaV3 (runtime incluido `wemm_omni_exl3.py`), servidor compatible con OpenAI `serve_wemm_exl3.py` en el puerto configurable (ejemplo: 11436).
- Latencia y throughput: latencia p50 de 27,5 ms y p95 de 30,3 ms por consulta individual en GB10 Blackwell; no se proporciona throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-9B-EXL3-3.5bpw (esta ficha) | 2,82 B (repo cuantizado) | No disponible | Texto, imagen, audio | Apache 2.0 | Hugging Face |
| tencent/WeMM-Embedding-Omni-9B (BF16) | 9 B (nominal) | No disponible | Texto, imagen, audio | Apache 2.0 | Hugging Face |
| Modelos de embeddings unimodales de texto de ~7-9 B | ~7-9 B | No disponible | Solo texto | Varía | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada. La comparativa se limita a parámetros, modalidades y licencia.

## Limitaciones y advertencias

- Modelo de embeddings, no de generación: no produce texto ni respuestas; su salida son vectores.
- La cuantización introduce pérdida de fidelidad: la similitud coseno frente a BF16 es de 0,98 en texto e imagen, no idéntica al original.
- El repositorio declara 2,82 mil millones de parámetros en safetensors, mientras que el modelo base se denomina 9B; la discrepancia puede deberse a la eliminación de `lm_head` y a la compresión de las torres, pero conviene verificarla antes de asumir equivalencia de capacidad.
- Idiomas soportados no documentados; la calibración es bilingüe chino/inglés, por lo que el rendimiento en castellano no está verificado.
- Longitud de contexto no disponible; no se debe asumir una ventana larga sin comprobación empírica.
- Requiere el runtime ExLlamaV3 y código personalizado (`custom_code`); no es un checkpoint estándar de transformers.
- El autor del checkpoint es un usuario independiente (murphy01242), no el equipo de Tencent; la reproducibilidad de la receta de cuantización depende de los scripts incluidos.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de recuperaciones incorrectas si los embeddings se usan fuera de la distribución de calibración.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el `LICENSE` original retenido en el repo y atribuir al equipo de WeChat Vision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/murphy01242/WeMM-Embedding-Omni-9B-EXL3-3.5bpw-YAQA
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
