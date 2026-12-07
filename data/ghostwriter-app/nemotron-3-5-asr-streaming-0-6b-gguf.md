# ghostwriter-app/nemotron-3.5-asr-streaming-0.6b-gguf

## Resumen

Nemotron-3.5-asr-streaming-0.6b es un modelo de reconocimiento automatico del habla (ASR) desarrollado originalmente por NVIDIA y distribuido aqui como conversion GGUF por ghostwriter-app para su uso con transcribe.cpp. Resuelve el problema de transcripcion de voz a texto multilingue en 32 variantes de idioma (el tokenizador reconoce 40, de las cuales 8 estan en estado adaptation-ready y requieren fine-tuning), con puntuacion y capitalizacion incluidas. Su relevancia actual radica en que combina un encoder FastConformer cache-aware con un decoder RNN-T condicionado por prompt, lo que permite tanto transcripcion offline de alta precision como streaming por fragmentos seleccionable en tiempo de ejecucion.

El modelo tiene 637.991.968 parametros (aproximadamente 0,6 mil millones) y esta disenado para inferencia eficiente en CPU y aceleradores consumer, con cuantizaciones que van desde F32 (2,55 GB) hasta Q4_K_M (496 MB). La seleccion de idioma se realiza por llamada (por ejemplo, `--language es-ES`) o mediante un modo automatico que emite una etiqueta de idioma.

Esta ficha documenta la conversion GGUF, no el modelo original de NVIDIA, aunque las capacidades y limitaciones derivan del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer cache-aware (encoder) + RNN-T transducer condicionado por prompt (decoder) |
| Parametros totales | 637.991.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de atencion offline `att_context_size=[56, 13]`, 1,12 s; streaming con `--stream-att-right {0,3,6,13}`) |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | 32 variantes de idioma-locale: en-US, en-GB, es-US, es-ES, fr-FR, fr-CA, it-IT, pt-BR, pt-PT, nl-NL, de-DE, tr-TR, ru-RU, ar-AR, hi-IN, ja-JP, ko-KR, vi-VN, uk-UA, pl-PL, sv-SE, cs-CZ, nb-NO, da-DK, bg-BG, fi-FI, hr-HR, sk-SK, zh-CN, hu-HU, ro-RO, et-EE |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un sistema ASR de tipo transducer: un encoder FastConformer cache-aware procesa el audio y un decoder RNN-T condicionado por prompt genera la transcripcion. La naturaleza cache-aware del encoder permite reutilizar estado entre fragmentos, lo que habilita streaming por bloques sin recalcular todo el contexto. El modelo soporta dos rutas: offline con `att_context_size=[56, 13]` (ventana de 1,12 s, maxima precision) y streaming por fragmentos configurable con `--stream-chunk-ms 1120` y `--stream-att-right {0,3,6,13}`.

La seleccion de idioma se realiza mediante un prompt por llamada; existe un modo automatico que emite una etiqueta de idioma. El modelo incluye deteccion de idioma (`lang_detect: true`), timestamps a nivel de token (`timestamps: token`) y no soporta traduccion (`translate: false`). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La conversion GGUF fue portada desde el commit upstream 24b151a (fijado el 2026-06-08) y validada contra la referencia NeMo en el commit 909e94e de transcribe.cpp el 2026-06-08.

## Capacidades

- Transcripcion de voz a texto multilingue en 32 variantes de idioma-locale, con puntuacion y capitalizacion.
- Deteccion automatica de idioma con emision de etiqueta de idioma.
- Streaming por fragmentos seleccionable en tiempo de ejecucion (chunk de 1120 ms y ventana de atencion derecha configurable).
- Timestamps a nivel de token.
- Modo offline de maxima precision (`att_context_size=[56, 13]`).
- Seleccion de idioma por llamada (por ejemplo, `--language es-ES`).
- No soporta traduccion entre idiomas.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo ASR puro).

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo puede procesar audio de 16 kHz mono WAV con la ruta offline para maxima precision, o con streaming para transcripcion en vivo con latencia de fragmento de 1120 ms.
- Subtitulado y generacion de subtitulos: los timestamps a nivel de token permiten alinear el texto con el audio para generar subtitulos sincronizados.
- Asistentes de voz en tiempo real: el modo streaming cache-aware permite alimentar un pipeline de asistente conversacional con transcripcion incremental sin esperar al final del audio.
- Atencion al cliente multilingue: con 32 variantes de idioma y deteccion automatica, un mismo despliegue puede atender llamadas en es-ES, en-US, fr-FR, de-DE, etc., seleccionando el idioma por llamada o de forma automatica.
- Transcripcion de contenido audiovisual para indexacion y busqueda: la transcripcion con puntuacion y timestamps facilita la generacion de indices de busqueda sobre podcasts, videos y archivos de audio.
- Despliegue en dispositivos de borde: la cuantizacion Q4_K_M (496 MB) y Q5_K_M (560 MB) permiten ejecutar el modelo en CPU consumer y portatiles, con tasas de tiempo real de 30,25x en CPU de M4 Max y 10,59x en Ryzen 4750U.
- Accesibilidad: transcripcion en vivo de conversaciones para personas con discapacidad auditiva, usando el modo streaming y la deteccion automatica de idioma.

## Benchmarks y rendimiento

Resultados de WER (word error rate) en FLEURS test en (en-US) en modo offline con `att_context_size=[56, 13]`, decodificacion greedy RNN-T con normalizador whisper:

| Cuantizacion | Tamano | WER FLEURS en | WER LibriSpeech test-clean |
|---|---:|---:|---:|
| F32 | 2,55 GB | 7,97 % | 3,04 % |
| F16 | 1,28 GB | 7,97 % | 3,03 % |
| Q8_0 | 751 MB | 7,90 % | 3,06 % |
| Q6_K | 621 MB | 8,02 % | 3,07 % |
| Q5_K_M | 560 MB | 8,15 % | 3,10 % |
| Q4_K_M | 496 MB | 8,49 % | 3,28 % |
| Referencia NeMo | — | 7,99 % (NVIDIA reporta 7,91 % en-US) | 3,03 % |

WER por idioma en FLEURS con Q8_0 (offline):

| Idioma | WER / CER |
|---|---:|
| it | 5,78 % |
| es | 6,30 % |
| en | 7,90 % |
| pt | 8,52 % |
| hi | 8,61 % |
| de | 10,33 % |
| fr | 10,78 % |
| ru | 12,61 % |
| nl | 13,61 % |
| vi | 13,96 % |
| uk | 14,88 % |
| tr | 15,40 % |
| ar | 15,93 % |
| pl | 17,54 % |
| nb | 19,24 % |
| fi | 21,91 % |
| bg | 22,02 % |
| cs | 23,00 % |
| sk | 23,25 % |
| sv | 24,32 % |
| hr | 26,21 % |
| ro | 28,28 % |
| da | 28,51 % |
| et | 31,84 % |
| hu | 32,12 % |
| ja (CER) | 13,52 % |
| ko (CER) | 8,89 % |
| zh (CER) | 18,87 % |

Rendimiento (real-time factor, RTF):

| Plataforma | Backend | RTF |
|---|---|---:|
| Apple M4 Max | cpu | 30,25 |
| Apple M4 Max | metal | 141,10 |
| AMD Ryzen 4750U | cpu | 10,59 |
| AMD Ryzen 4750U | vulkan | 17,13 |

## Requisitos de hardware

- VRAM estimada: entre 0,5 GB (Q4_K_M) y 2,6 GB (F32) para los pesos; el consumo real depende del backend y del buffer de audio.
- GPU recomendadas: cualquier GPU consumer moderna con soporte Metal o Vulkan; en Apple M4 Max el backend Metal alcanza RTF 141,10 y el CPU RTF 30,25.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y en CPU de portatiles (Ryzen 4750U con RTF 10,59 en CPU y 17,13 en Vulkan).
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli`), compilado con CMake; requiere audio de entrada a 16 kHz mono WAV (convertible con ffmpeg).
- Latencia y throughput: en streaming, chunk de 1120 ms; RTF superior a 1 en todas las plataformas medidas indica transcripcion mas rapida que tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Nemotron-3.5-asr-streaming-0.6b (este) | 0,638 B | offline 1,12 s; streaming configurable | 32 locales | OpenMDW-1.1 | GGUF |
| Whisper large-v3 | no disponible en la informacion | 30 s | ~99 idiomas | MIT (upstream) | safetensors, GGUF |
| Parakeet / FastConformer de NVIDIA (otros tamanos) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos directos con estos modelos en la informacion proporcionada; los unicos datos de referencia son la comparacion contra la implementacion NeMo del mismo modelo (WER 7,99 % en FLEURS en, 3,03 % en LibriSpeech test-clean).

## Limitaciones y advertencias

- Modelo ASR puro: no soporta generacion de texto general, razonamiento, codigo, tool calling ni agentes.
- No soporta traduccion entre idiomas (`translate: false`).
- El tokenizador reconoce 40 idiomas, pero solo 32 estan soportados de fabrica; los 8 restantes estan en estado adaptation-ready y requieren fine-tuning.
- Riesgo de alucinacion en audio con ruido, acentos no cubiertos o solapamiento de hablantes; el WER degrada notablemente en idiomas como estonio (31,84 %), hungaro (32,12 %) y danes (28,51 %).
- La licencia OpenMDW-1.1 hereda del modelo base; es necesario revisar sus terminos para uso comercial.
- La conversion GGUF es de un tercero (ghostwriter-app) y no de NVIDIA; el repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria amplia.
- Requiere audio de entrada a 16 kHz mono WAV; es necesario convertir otros formatos con ffmpeg.
- La ventana de atencion offline es de 1,12 s; audios muy largos deben procesarse por fragmentos o en modo streaming.
- Los datos de benchmarks por idioma solo estan disponibles para Q8_0 en la mayoria de idiomas; para otras cuantizaciones solo hay datos de en y LibriSpeech.

## Enlaces

- Hugging Face (esta conversion): https://huggingface.co/ghostwriter-app/nemotron-3.5-asr-streaming-0.6b-gguf
- Modelo base en Hugging Face: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Commit upstream del modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b/commit/24b151a
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validacion en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/909e94e
- Documentacion del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/nemotron-3.5-asr-streaming-0.6b.md
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Paper FastConformer (arxiv:2305.05084): https://arxiv.org/abs/2305.05084
- Paper relacionado (arxiv:2312.17279): https://arxiv.org/abs/2312.17279
