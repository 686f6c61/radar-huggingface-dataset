# happypeepo/cohere-transcribe-2.0-nano-3bit

## Resumen

Cohere Transcribe 2.0 Nano 3-bit es una cuantización mixta de precisión de 3 bits, en formato MLX, del modelo de reconocimiento automático del habla `CohereLabs/cohere-transcribe-2.0-nano` de Cohere Labs. La publica el usuario happypeepo y se utiliza como motor MLX por defecto (`nano-q3`) en Cadence, una herramienta de transcripción. El modelo base es un sistema ASR (speech-to-text) de aproximadamente 442,5 millones de parámetros, y esta versión reduce el peso en disco a 219,5 MB, un 148 MB menos que la variante Q4.

El objetivo de esta variante es ofrecer transcripción multilingüe en 14 idiomas con un consumo de memoria muy bajo (277,3 MB de RSS en reposo y 297,1 MB en pico sobre un Apple M4 de 24 GB) y una latencia de 92-156 ms en inglés público, lo que supone entre 101 y 127 veces tiempo real. Es relevante para despliegues en dispositivos con recursos limitados, especialmente en hardware Apple Silicon, donde el runtime MLX aprovecha la GPU unificada.

La ficha se centra en esta cuantización concreta: un modelo de 3 bits con `group_size=32` por defecto (ampliado a 64 en capas del decodificador), cabezas de timestamps eliminadas y una tasa de error agregada del 6,57 % en FLEURS de 14 idiomas, solo 0,15 puntos porcentuales peor que la versión Q4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR `cohere_asr_v2`; detalles del transformer no publicados en la información disponible) |
| Parametros totales | 442.536.960 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits mixta (MLX), 3,000 bits/peso de código y 3,908 bits/peso con escalas y sesgos afines; `group_size=32` por defecto y 64 en capas del decodificador |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (repo de 0,2 GB) |

## Arquitectura y entrenamiento

El modelo base es `cohere-transcribe-2.0-nano`, un sistema de reconocimiento automático del habla de la familia `cohere_asr_v2` con 442,5 millones de parámetros. La información disponible no detalla la arquitectura interna del modelo base (tipo de encoder/decoder, mecanismo de atención ni composición del dataset de entrenamiento). Esta variante concreta es una cuantización de 3 bits realizada con MLX, con un presupuesto de 3,000 bits por peso de código y 3,908 bits por peso incluyendo escalas y sesgos afines.

La receta de cuantización emplea precisión mixta: `group_size=32` por defecto, ampliado a `group_size=64` en las capas del decodificador (con compensación de error por bloques) y en las segundas convoluciones pointwise. Además, se eliminan las cabezas `word_timestamp_head` y `word_boundary_head`, lo que reduce el peso y el consumo de memoria a costa de no ofrecer timestamps a nivel de palabra. El autor recomienda un límite de caché del asignador MLX de 12 MB (`cadence_recipe.cache_limit_mb = 12`).

## Capacidades

- Transcripción de voz a texto multilingüe en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Reconocimiento de habla en dominios variados: audio limpio (LibriSpeech), voz espontánea (Common Voice), reuniones (AMI) y audio financiero (Earnings 22).
- Inferencia en tiempo real: entre 101 y 127 veces tiempo real en las pruebas publicadas en inglés.
- Ejecución en hardware Apple Silicon mediante MLX, con bajo consumo de memoria.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada distinto de voz ni modo de razonamiento; la información disponible no las menciona.
- No se documenta soporte de timestamps a nivel de palabra en esta variante (las cabezas correspondientes están eliminadas).

## Casos de uso

- Transcripción en local en portátiles Apple Silicon: el modelo ocupa 219,5 MB en disco y 297,1 MB de RSS en pico, por lo que cabe holgadamente en un Mac de 16 GB o 24 GB y permite transcribir sin conexión ni GPU dedicada.
- Subtitulado y actas de reuniones: con un error del 7,76 % en AMI Meetings y una latencia de 107,3 ms (p50) en esas pruebas, es adecuado para generar transcripciones de reuniones con corrección posterior.
- Dictado y notas de voz: la latencia de 92-94 ms en Common Voice y FLEURS permite integrar el modelo en aplicaciones de dictado con respuesta casi inmediata.
- Procesamiento por lotes de archivos de audio en servidores modestos: el bajo consumo de memoria permite ejecutar varias instancias en paralelo en una sola máquina sin agotar la RAM.
- Transcripción multilingüe de contenido: cubre 14 idiomas con tasas de error entre el 4,28 % (alemán) y el 9,47 % (polaco), útil para pipelines de localización o análisis de contenido internacional.
- Integración en la herramienta Cadence: es el motor MLX por defecto (`nano-q3`) de Cadence, por lo que se puede usar directamente en ese ecosistema sin configuración adicional.
- Archivado y búsqueda de audio: al transcribir a alta velocidad (más de 100 veces tiempo real), permite indexar grandes volúmenes de grabaciones en poco tiempo.

## Benchmarks y rendimiento

Comparativa de cuantizaciones sobre Apple M4 de 24 GB con 700 clips de FLEURS:

| Nivel | Disco (MB) | RSS en reposo (MB) | RSS en pico (MB) | p50 (ms) | p95 (ms) | Error 14 idiomas (%) | Δ vs Q4 (pp) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q4 base | 367,1 | 371,3 | 673,5 | 130,5 | 212,1 | 6,42 % | — |
| **Q3 (este modelo)** | **219,5** | **277,3** | **297,1** | **136,2** | **220,3** | **6,57 %** | **+0,15** |
| Q2 compacto | 191,4 | 250,4 | 270,4 | 143,1 | 229,9 | 7,02 % | +0,60 |

Retención pública en inglés (`n=100` clips por conjunto, normalizador Whisper):

| Conjunto | WER Q3 (%) | Latencia p50 Q3 | RTFx Q3 | WER Q4 (%) |
|---|---:|---:|---:|---:|
| FLEURS English | 6,32 % | 94,1 ms | 101,2× | 6,18 % |
| LibriSpeech Clean | 1,11 % | 155,8 ms | 106,4× | 1,14 % |
| LibriSpeech Other | 2,90 % | 148,9 ms | 102,5× | 2,67 % |
| Common Voice En | 8,62 % | 92,3 ms | 126,6× | 7,43 % |
| AMI Meetings | 7,76 % | 107,3 ms | 103,7× | 7,37 % |
| Earnings 22 | 8,49 % | 152,5 ms | 107,5× | 8,52 % |

Desglose por idioma en FLEURS (50 clips por idioma; CER para ja, ko y zh; WER en el resto):

| Idioma | Código | Tasa de error | Idioma | Código | Tasa de error |
|---|---|---:|---|---|---:|
| Inglés | `en` | 5,50 % | Neerlandés | `nl` | 7,30 % |
| Francés | `fr` | 6,86 % | Polaco | `pl` | 9,47 % |
| Alemán | `de` | 4,28 % | Chino* | `zh` | 7,01 % |
| Italiano | `it` | 4,60 % | Japonés* | `ja` | 4,90 % |
| Español | `es` | 4,53 % | Coreano* | `ko` | 4,81 % |
| Portugués | `pt` | 8,32 % | Vietnamita | `vi` | 7,58 % |
| Griego | `el` | 9,42 % | Árabe | `ar` | 7,42 % |

## Requisitos de hardware

- VRAM/RAM estimada: 277,3 MB de RSS en reposo y 297,1 MB en pico en Apple M4 de 24 GB; en disco, 219,5 MB.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no se documenta soporte para GPU NVIDIA o AMD en esta variante.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; el consumo es inferior a 300 MB de memoria.
- Opciones de despliegue: runtime MLX; la herramienta Cadence lo usa como motor `nano-q3`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI (formatos distintos de MLX).
- Latencia y throughput: p50 de 136,2 ms y p95 de 220,3 ms en 700 clips FLEURS; entre 101,2× y 126,6× tiempo real en las pruebas de inglés.
- Ajuste recomendado: límite de caché del asignador MLX de 12 MB (`cadence_recipe.cache_limit_mb = 12`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Error 14 idiomas (FLEURS) | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano 3-bit (este) | 442,5 M | no disponible | 6,57 % | Apache-2.0 | MLX safetensors |
| Cohere Transcribe 2.0 Nano Q4 | 442,5 M | no disponible | 6,42 % | Apache-2.0 | MLX safetensors |
| Cohere Transcribe 2.0 Nano Q2 | 442,5 M | no disponible | 7,02 % | Apache-2.0 | MLX safetensors |
| CohereLabs/cohere-transcribe-2.0-nano (base) | 442,5 M | no disponible | no disponible | Apache-2.0 | safetensors |

No se dispone de datos de benchmarks de otros modelos ASR comparables en la información proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La cuantización a 3 bits introduce una degradación medible: +0,15 puntos porcentuales de error agregado frente a Q4, con empeoramiento relativo algo mayor en Common Voice En (8,62 % frente a 7,43 %) y LibriSpeech Other (2,90 % frente a 2,67 %).
- Las cabezas `word_timestamp_head` y `word_boundary_head` están eliminadas, por lo que no se generan timestamps a nivel de palabra.
- El modelo está pensado para MLX y Apple Silicon; no es portable directamente a otros runtimes sin reconversión.
- No se documentan sesgos específicos del modelo base ni del proceso de cuantización; al ser un modelo ASR, puede heredar sesgos acústicos y dialectales del dataset original.
- Riesgo de alucinación en audio ruidoso o con solapamiento de hablantes; las tasas de error en dominios difíciles (AMI, Earnings, Common Voice) son superiores al 7 %.
- El rendimiento en idiomas como polaco (9,47 %) y griego (9,42 %) es notablemente peor que en alemán (4,28 %) o español (4,53 %); conviene validar por idioma antes de producción.
- Licencia Apache-2.0, que permite uso comercial, pero debe verificarse la licencia y condiciones del modelo base `CohereLabs/cohere-transcribe-2.0-nano`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente y de un autor individual, sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/happypeepo/cohere-transcribe-2.0-nano-3bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio Cadence: https://github.com/happypeepo/Cadence
