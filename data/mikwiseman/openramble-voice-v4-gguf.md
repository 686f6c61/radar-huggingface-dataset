# mikwiseman/openramble-voice-v4-gguf

## Resumen

OpenRamble Voice v4 (GGUF) es la distribucion cuantizada en formato GGUF de OpenRamble Voice v4, un modelo de reconocimiento automatico del habla (ASR) de 0,6B parametros (~627 millones de pesos) desarrollado por mikwiseman y derivado de `moondream/parakeet-ultra` y `nvidia/parakeet-tdt-0.6b-v3`. Emplea arquitectura Parakeet con decodificacion TDT (Token-and-Duration Transducer), un esquema no autorregresivo que predice simultaneamente tokens y duraciones, lo que permite transcripcion rapida y streaming sin el coste de un decoder autoregresivo clasico.

El modelo esta disenado para dictado largo y ruidoso en entornos reales, con deteccion automatica de idioma, cabecera de actividad de voz (VAD) integrada y soporte para 25 idiomas europeos. Su relevancia practica radica en que un unico fichero `Q4_K_M` de 486 MB concentra el modelo completo, funciona en CPU y GPU consumer, y se integra directamente con OpenRamble, Handy y transcribe.cpp sin necesidad de VAD externo.

La version v4 mejora sustancialmente a v3 en griego (WER de 32,52% a 17,11% en FLEURS), en cambio de idioma trilingue EN-RU-EL (de 14,88% a 9,92%), en robustez frente a musica de fondo y en recuperacion de respuestas cortas y silenciosas, reduciendo la tasa de edicion de caracteres en Dictation Bench a 1,04%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Token-and-Duration Transducer), variante `tdt-0.6b-ultra` |
| Parametros totales | 627.265.543 (~0,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; segmentacion automatica por VAD integrado) |
| Tipos de cuantizacion | Q4_K_M (486 MB), Q8_0 (740 MB) |
| Idiomas soportados | 25 idiomas europeos: en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (con metadatos de 73 claves para transcribe.cpp y Handy) |

## Arquitectura y entrenamiento

El modelo sigue la familia Parakeet de NVIDIA, basada en un encoder de audio y una decodificacion TDT (Token-and-Duration Transducer). A diferencia de los modelos seq2seq con decoder autoregresivo, TDT predice en cada paso tanto el token siguiente como su duracion, lo que reduce el numero de pasos de decodificacion y habilita inferencia rapida y en streaming. El modelo incluye una cabecera de actividad de voz integrada que segmenta grabaciones largas sin necesidad de un VAD externo.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos figuran como no disponibles. Si se documenta que la variante v4 incorpora mejoras sobre v3 en robustez frente a ruido (musica de fondo, conversaciones cruzadas, cafe), en deteccion de cambio de idioma y en recuperacion de habla silenciosa, evaluadas con intervalos de confianza bootstrap al 95% sobre conjuntos emparejados. El modelo base declarado es `moondream/parakeet-ultra`, con `nvidia/parakeet-tdt-0.6b-v3` como referencia adicional.

## Capacidades

- Reconocimiento automatico del habla (ASR) en 25 idiomas europeos con deteccion automatica de idioma.
- Segmentacion automatica de grabaciones largas mediante cabecera VAD integrada, sin VAD externo.
- Robustez frente a ruido de fondo, musica y habla superpuesta (talk-over), con mejoras medidas en ruso y griego.
- Manejo de cambio de idioma dentro de una misma locucion (bilingue RU-EN y trilingue EN-RU-EL).
- Recuperacion de respuestas cortas y de habla silenciosa que retorna tras pausas.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de vision o audio generativo: es exclusivamente un modelo de transcripcion.
- Compatibilidad directa con los motores OpenRamble (`ore`), Handy (>= 0.10.0) y transcribe.cpp.

## Casos de uso

- Dictado de escritorio en tiempo real: integrado en OpenRamble (Mac, iPhone, Windows, Linux, Android) o Handy, el modelo transcribe dictado largo y desordenado en el idioma activo con deteccion automatica, usando el fichero `Q4_K_M` de 486 MB en CPU o GPU local.
- Subtitulado y transcripcion de reuniones multilingues: la segmentacion VAD integrada permite procesar grabaciones largas sin pipeline adicional, y el soporte de cambio de idioma cubre reuniones con participantes en ingles, ruso y griego.
- Notas de voz en movil: el tamano reducido de `Q4_K_M` (486 MB) y la inferencia en CPU lo hacen viable en iPhone y Android dentro de la app OpenRamble, sin conexion a red.
- Transcripcion de audio en entornos ruidosos: los benchmarks de cafe (Google SVQ, `N1`, `N2`) muestran WER de ~8% en ingles y ~11-13% en ruso, adecuado para grabaciones de campo, entrevistas o notas tomadas en la calle.
- Pipeline de procesamiento por lotes con transcribe.cpp: la CLI `transcribe-cli -m openramble-voice-v4-Q4_K_M.gguf speech.wav` permite transcripcion masiva en servidores Linux x86_64 sin dependencias pesadas.
- Accesibilidad y transcripcion asistida: la recuperacion de respuestas cortas y habla silenciosa (38/39 respuestas cortas conservadas en limpio, 21/26 en ruido) lo hace util para usuarios con volumen de voz bajo o pausas frecuentes.
- Integracion en flujos de dictado medico o legal en varios idiomas europeos: la licencia CC-BY-4.0 permite uso comercial con atribucion, y el soporte de 25 idiomas cubre la mayoria de lenguas oficiales de la UE.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en Linux x86_64 con los GGUF entregados en el motor `ore` de OpenRamble (`db3f0c8`), emparejados contra Voice v3 sobre los mismos clips con intervalos bootstrap al 95%. Menor es mejor salvo en las tasas de no edicion y palabras conservadas.

| Suite | Voice v3 (Q4_K_M) | Voice v4 (Q4_K_M) | Voice v4 (Q8_0) | Delta emparejado (v4 Q4 - v3 Q4, IC 95%) |
|---|---:|---:|---:|---|
| Dictation Bench (151 clips), tasa sin edicion | 52,32% | 52,98% | 51,66% | +0,66 pp [-3,97; +5,30] |
| Dictation Bench (151 clips), caracteres a cambiar | 1,14% | 1,04% | 1,15% | -0,10 pp [-0,22; +0,02] |
| FLEURS limpio EN / RU WER (100 clips cada uno) | 5,89% / 5,58% | 5,80% / 5,21% | 5,61% / 4,99% | -0,09 [-0,52; +0,36] / -0,37 [-1,09; +0,31] |
| FLEURS limpio griego WER (`el`, 50 clips) | 32,52% | 17,11% | 17,03% | -15,41 pp |
| Cambio bilingue RU-EN WER (100 clips) | 5,74% | 5,45% | 5,76% | -0,29 [-0,68; +0,09] |
| Cambio trilingue EN-RU-EL WER (50 clips) | 14,88% | 9,92% | 9,25% | -4,96 [-6,32; -3,65] |
| Cafe ruidoso EN / RU WER (`N1`, 100 clips cada uno) | 8,09% / 12,11% | 8,04% / 11,37% | 7,86% / 11,05% | -0,05 [-0,61; +0,56] / -0,74 [-1,89; +0,33] |
| Google SVQ sala real EN / RU (`N2`, 730 / 761 clips) | 11,23% / 13,94% | 11,23% / 13,43% | 10,64% / 13,22% | 0,00 [-1,22; +1,33] / -0,52 [-1,35; +0,90] |
| Talk-over ruso WER (`N6 ru`, 100 clips) | 15,30% | 13,60% | 11,74% | -1,70 [-4,01; +0,20] |
| Griego ruidoso WER (`X1 el`, 25 clips) | 46,51% | 33,39% | 32,72% | -13,12 [-17,11; -8,97] |
| Media WER en otros 22 idiomas europeos (1.100 clips) | 11,41% | 10,88% | 10,55% | 0 regresiones; `bg`, `ro`, `sl` significativamente mejores |
| Respuestas cortas silenciosas conservadas (limpio / ruido / falsos positivos en ruido puro) | 35 / 13 / 0 | 38 / 21 / 0 | 39 / 26 / 0 | +3 limpio, +8 ruido, 0 falsos positivos |
| Palabras de habla silenciosa que retorna conservadas (`joint-v1`, 6 clips) | 110 | 129 | 128 | +19 palabras (sin colapso en Q8_0) |

## Requisitos de hardware

- VRAM estimada: ~0,5 GB para `Q4_K_M` y ~0,75 GB para `Q8_0`, mas buffers de activacion y audio; en la practica cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con >= 1 GB de VRAM libre; funciona igualmente en CPU. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier RTX o equivalente; tambien en Apple Silicon via Metal en el motor `ore`.
- Opciones de despliegue: OpenRamble (motor `ore` en C y Metal), Handy (>= 0.10.0, basado en transcribe.cpp), `transcribe-cli` de transcribe.cpp, y carga manual del GGUF en el directorio de modelos de Handy.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor indica que `Q4_K_M` ofrece la carga y la velocidad CPU/GPU mas rapidas y la menor tasa de edicion en Dictation Bench.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| OpenRamble Voice v4 (Q4_K_M) | ~0,6B | 25 europeos | CC-BY-4.0 | GGUF, OpenRamble / Handy / transcribe.cpp | VAD integrado, deteccion automatica de idioma, 486 MB |
| OpenRamble Voice v3 (Q4_K_M) | ~0,6B | 25 europeos | CC-BY-4.0 | GGUF | Version anterior; peor en griego y cambio de idioma |
| `nvidia/parakeet-tdt-0.6b-v3` | ~0,6B | no disponible en la informacion | no disponible | pesos originales (no GGUF en esta ficha) | Modelo base declarado; sin cuantizacion GGUF publicada aqui |
| `moondream/parakeet-ultra` | no disponible | no disponible | no disponible | no disponible | Modelo base declarado en los metadatos del Hub |

No se dispone en la informacion proporcionada de comparativas directas frente a Whisper large-v3, Canary o modelos ASR de otros autores; los unicos datos comparativos publicados son los pares v4 frente a v3 de la tabla de benchmarks.

## Limitaciones y advertencias

- Es un modelo exclusivamente ASR: no genera texto libre, no hace razonamiento, no soporta tool calling ni vision.
- El WER en griego sigue siendo elevado en condiciones ruidosas (33,39% en `X1 el` con `Q4_K_M`, 32,72% con `Q8_0`), aunque mejora notablemente respecto a v3 (46,51%).
- El WER en ruso con habla superpuesta (talk-over) se situa en 13,60% con `Q4_K_M` y 11,74% con `Q8_0`; no es adecuado para entornos con solapamiento severo de voces.
- La deteccion automatica de idioma puede confundirse en clips muy cortos o con cambio de idioma frecuente; los benchmarks muestran WER de 9,92% en cambio trilingue EN-RU-EL.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; es obligatorio acreditar al autor y conservar el aviso de licencia.
- El modelo se distribuye solo en GGUF; no hay en esta ficha pesos en safetensors ni versiones para frameworks como vLLM o TGI.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-15; la validacion comunitaria es practicamente inexistente.
- El rendimiento se ha medido en Linux x86_64 con el motor `ore`; no hay datos publicados de latencia o throughput en otras plataformas (Windows, Android, iPhone) mas alla de la afirmacion del autor de que funciona en todas ellas.

## Enlaces

- Hugging Face: https://huggingface.co/mikwiseman/openramble-voice-v4-gguf
- Codigo fuente, motor y benchmarks: https://github.com/mikwiseman/openramble
- App OpenRamble (Mac, iPhone, Windows, Linux, Android): https://waiwai.is/ramble
- Handy: https://github.com/cjpais/Handy
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Modelo base: https://huggingface.co/moondream/parakeet-ultra
- Modelo base adicional: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
