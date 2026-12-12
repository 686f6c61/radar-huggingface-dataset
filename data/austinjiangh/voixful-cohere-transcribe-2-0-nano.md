# AustinJiangH/voixful-cohere-transcribe-2.0-nano

## Resumen

Voixful Cohere Transcribe 2.0 Nano es una conversión del modelo de reconocimiento automático del habla (ASR) `CohereLabs/cohere-transcribe-2.0-nano` de Cohere / Cohere Labs (450M de parámetros, publicado el 7 de diciembre de 2026) al formato `.aimodel` de Core AI de Apple, optimizado para ejecutarse en Apple Silicon. Lo mantiene el usuario AustinJiangH como parte del paquete Swift Voixful (backend `cohere2`, módulo `VoixfulCohereTranscribe2`). No es un modelo nuevo: es una reexpresión de pesos y operaciones del checkpoint original para aprovechar las operaciones fusionadas de Core AI.

La build v2 incluye un encoder reconstruido con pesos int8 (una escala por cada 32 canales de entrada), un decoder en fp16 que emite 8 tokens por dispatch de GPU y cabezas de marcas temporales a nivel de palabra (timestamps). Sustituye a la primera build de 8 bits palettizada del repositorio. Resuelve el problema de transcribir audio multilingüe (14 idiomas) con marcas temporales por palabra en hardware Apple, con una latencia muy baja: 56 ms para un clip de 10 s y 96 ms para uno de 25,7 s en un M5 Pro.

El modelo base es un ASR multilingüe con soporte de code-switching (cambio de idioma dentro del audio), detección automática de idioma y modo de transcripción `clean` (elimina muletillas y repeticiones) o `verbatim`. La licencia es Apache 2.0 tanto para el original como para esta derivada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo ASR encoder-decoder (transformer) con encoder de ventanas mel y decoder autorregresivo greedy; cabezas CTC de alineamiento para timestamps |
| Parametros totales | 450M (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 5, 8, 12, 18, 26 y 35 s (encoder); pasadas de unos 30 s en modo long-form |
| Tipos de cuantizacion | Encoder int8 (una escala por 32 canales de entrada), decoder fp16, cabezas de timestamps 8-bit palettized |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aimodel` de Core AI (MLIR bytecode `main.mlirb`, `decoder.aimodel/`, `timestamps.aimodel/`); JSON de geometria y tokens; mel filterbank float32 LE |
| Tamano del repo | 1,1 GB (asset `.aimodel` de 610 MB: main 451 MB + decoder 146 MB + timestamps 13 MB) |
| Pipeline | automatic-speech-recognition |
| Fecha de publicacion | 2026-12-08 (creado), 2026-12-09 (actualizado) |

## Arquitectura y entrenamiento

El modelo es un sistema ASR encoder-decoder. El encoder procesa ventanas de log-mel de 5, 8, 12, 18, 26 y 35 segundos y produce las claves y valores (K/V) de cross-attention para cada capa del decoder, además de dos salidas intermedias para las cabezas de timestamps. El decoder es autorregresivo greedy: la build v2 emite 8 tokens por dispatch de GPU (`prefill_p6k8` procesa los 6 tokens de prompt en una pasada y luego 8 pasos greedy; `decode_k8` hace 8 pasos por llamada). Se mantiene `step_cohere2` (un paso greedy) por compatibilidad con versiones antiguas de Voixful.

La conversión usa las herramientas `coreai-torch` / `coreai-opt` de Apple, que no imponen reclamación de licencia sobre la salida. Los pesos del encoder se cuantizan a int8 con una escala por cada 32 canales de entrada; el decoder queda en fp16 y las cabezas de timestamps en 8-bit palettized. No se incluye `fp8_scales.safetensors`. El host calcula las características log-mel exactamente como el `CohereAsrFeatureExtractor` original, pero sin el dither de 1e-5 (es decir, como NeMo). No se dispone de información sobre el dataset de entrenamiento del modelo base (número de tokens, composición, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Reconocimiento automático del habla multilingüe en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Detección automática de idioma por pasada (cada fragmento de unos 30 s en long-form, cada refresco en vivo); el modelo no informa del idioma detectado.
- Code-switching: cambio de idioma dentro de una misma grabación, con limitaciones cuando el cambio ocurre dentro de una misma ventana.
- Marcas temporales a nivel de palabra (opt-in) mediante alineamiento forzado CTC refinado por una cabeza de fronteras; chino y japonés se temporizan token a token.
- Modos de transcripción `clean` (por defecto, elimina muletillas y repeticiones) y `verbatim` (mediante `VOIXFUL_COHERE2_MODE=verbatim`).
- Salida en formatos SRT y VTT (`--format srt|vtt`) y rangos de tiempo de audio en la API Swift (`.audioTimeRange`).
- Transcripción de archivos y dictado en vivo (live partials).
- No se documenta soporte de tool calling, agentes, visión ni audio de entrada más allá del propio ASR.

## Casos de uso

- Subtitulado automático de vídeo: el modelo genera transcripciones con marcas temporales por palabra y salida SRT/VTT, adecuado para pipelines de subtitulado en macOS con latencia de decenas de milisegundos por clip.
- Generación de capítulos de vídeo: la transcripción con timestamps permite detectar cortes temáticos y alimentar herramientas de capítulos automáticos (como las que generan listas de capítulos a partir de una transcripción).
- Dictado en vivo en aplicaciones macOS: con `Locale.autoDetect` o idioma explícito, la latencia de 56 ms para 10 s de audio y el bajo consumo de memoria (0,82 GB de pico) permiten refrescos parciales en tiempo real.
- Transcripción de reuniones multilingües: gracias a las pasadas de unos 30 s en long-form y al soporte de 14 idiomas, se puede transcribir una reunión donde cada participante habla en su idioma, siempre que cada idioma se mantenga durante un tramo.
- Procesamiento por lotes de archivos de audio en Apple Silicon: el asset autocontenido y la carga de funciones por ventana (0,30 s, ocultable con prewarm) permiten procesar colecciones de audio sin dependencias de red.
- Accesibilidad y documentación: transcripción de notas de voz y contenido audiovisual con marcas temporales para indexación y búsqueda dentro de la app.
- Análisis de contenido en idiomas menos cubiertos: el soporte de árabe, griego, vietnamita o polaco amplía la cobertura frente a modelos solo ingleses.

## Benchmarks y rendimiento

Precisión frente al modelo original (transformers fp32), en clips de test del upstream (2 clips FLEURS × 14 idiomas más un fixture en inglés), decodificación greedy con idioma dado y modo `clean`:

| Metrica | Resultado |
|---|---|
| Transcripciones idénticas token a token | 28/29 |
| Única diferencia | chino "。" decodificado como "，" |
| WER medio (Open ASR Leaderboard, checkpoint upstream) | 5,77 % (9-set) |

Error de marcas temporales frente a `align_word_timestamps` del upstream, en los mismos clips:

| Metrica | Inicio / fin de palabra (mediana / p95 / máximo) |
|---|---|
| Error | 0 / 5 / 370 ms |
| Dentro de 40 ms | 99 % (japonés 92 %) |
| Coste adicional | ~5 ms en clip de 5 s, 15 ms en clip de 25 s |

Rendimiento en M5 Pro (macOS 27, GPU vía Core AI), pasada en caliente, mediana de 15 ejecuciones, frente a `mlx-audio` 0.6.10 (bf16):

| Metrica | Este asset | mlx-audio |
|---|---|---|
| Clip de 10 s, total | 56 ms | 60 ms |
| Clip de 25,7 s, total | 96 ms | 104 ms |
| Encoder (10 s / 25,7 s) | 12 / 17 ms | no disponible |
| Decoder por token | 1,2 ms | no disponible |
| Memoria pico | 0,82 GB | no disponible |
| Carga de función por ventana y proceso | 0,30 s | no disponible |
| Primera ejecución (especialización) | ~11 s | no disponible |

Detección automática frente a idioma explícito (tasa de error mixta):

| Escenario | Auto | Explícito |
|---|---|---|
| Frases cortas de 1-3,5 s | 0,50 | 0,09 |
| Cambios intra-frase de 3-5 s | 0,41 | 0,25 |
| Dos frases de ~10 s en idiomas distintos | 0,28 | 0,26 |
| Clips de ≥10 s en un solo idioma | igual | igual |

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con Core AI (el autor reporta M5 Pro con macOS 27); no se documenta soporte en GPU NVIDIA ni en CPU x86.
- Memoria: pico de 0,82 GB durante la inferencia; el asset ocupa 610 MB en disco.
- Cabe en cualquier Mac con Apple Silicon; no requiere GPU dedicada.
- Despliegue: paquete Swift Voixful (backend `cohere2`), con CLI (`voixful transcribe --timestamps`, `--format srt|vtt`). No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI, al ser un formato propietario de Core AI.
- Latencia: 56 ms para 10 s de audio y 96 ms para 25,7 s en M5 Pro; decoder a 1,2 ms por token.
- Arranque: 0,30 s de carga de función por ventana y proceso (ocultable con prewarm); unos 11 s la primera ejecución por especialización.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Voixful Cohere Transcribe 2.0 Nano (este) | 450M | 14 | `.aimodel` Core AI, Apple Silicon | Apache 2.0 | Timestamps por palabra, 56-96 ms por clip en M5 Pro |
| CohereLabs/cohere-transcribe-2.0-nano (upstream) | 450M | 14 | transformers (fp32) | Apache 2.0 | Referencia de precisión; sin optimización para Apple Silicon |
| mlx-audio 0.6.10 (bf16) | no disponible | no disponible | MLX, Apple Silicon | no disponible | 60-104 ms por clip en M5 Pro; sin timestamps documentados en la comparación |

No se dispone de datos de benchmarks de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- Un cambio de idioma dentro de una misma pasada de ~30 s puede perder una frase completa; el comportamiento es idéntico al upstream. En una grabación de 81 s en→de→ja→fr→zh, el modelo solo conservó la frase en alemán del primer fragmento (inglés y japonés descartados en lote; en vivo también se perdió parte del francés).
- La detección automática de idioma es claramente peor que indicar el idioma explícito en audio corto: 0,50 frente a 0,09 de error en frases de 1-3,5 s. Se recomienda idioma explícito siempre que se conozca.
- El modelo no informa del idioma que ha detectado.
- Un locale fuera de los 14 idiomas (por ejemplo, `ru-RU`) cae en autodetección en lugar de fallar; el cantonés (`yue`) se mapea al único token chino (entrenado en mandarín).
- Las marcas temporales están pensadas para transcripción de archivos; el dictado en vivo no las soporta (la model card se corta en este punto).
- El modo `clean` elimina muletillas y repeticiones por defecto; para transcripción literal hay que activar `verbatim`.
- La build v2 sustituye a la primera build de 8 bits palettizada del repositorio; versiones antiguas de Voixful siguen cargando el asset anterior.
- Licencia Apache 2.0: se permite uso comercial, pero debe conservarse la atribución a Cohere / Cohere Labs y una copia de la licencia al redistribuir.
- No se documentan sesgos específicos ni tasas de alucinación; como todo ASR, puede producir transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no cubiertos.

## Enlaces

- Hugging Face: https://huggingface.co/AustinJiangH/voixful-cohere-transcribe-2.0-nano
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Cohere: https://cohere.com
- Cohere Labs: https://cohere.com/research
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Herramienta de capítulos de vídeo (resultado de búsqueda): https://calmclip.video/generate-video-chapters
