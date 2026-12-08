# AustinJiangH/voixful-cohere-transcribe-2.0-nano

## Resumen

Voixful Cohere Transcribe 2.0 Nano es una conversión del checkpoint CohereLabs/cohere-transcribe-2.0-nano (450M parámetros, publicado por Cohere Labs el 7 de diciembre de 2026) al formato `.aimodel` de Core AI de Apple, optimizado para ejecución en Apple Silicon mediante el Neural Engine. La conversión, realizada por AustinJiangH, aplica palettización k-means de 8 bits sobre encoder y decoder, reduciendo el artefacto a 429 MB y permitiendo inferencia local con un factor de tiempo real de 0,02-0,04 en un M5 Pro. Es el backend `cohere2` del paquete Swift Voixful.

El modelo resuelve reconocimiento automático de voz multilingüe (14 idiomas) con soporte de code-switching intra-enunciado, pensado para transcripción en dispositivo sin conexión. Frente al checkpoint original en transformers fp32, la conversión mantiene paridad casi exacta: 25 de 29 transcripciones idénticas a nivel de token y un WER medio de 0,23 % respecto al upstream. El WER (CER para zh/ja/ko) frente a referencias humanas es del 10,12 %, ligeramente mejor que el 10,35 % del original.

Su relevancia actual radica en llevar un ASR multilingüe de calidad a hardware de consumo Apple con un consumo de memoria de 0,94 GB de pico, sin GPU dedicada ni servicios en la nube. No incluye la cabeza de alineación (timestamps por palabra) ni el fichero `fp8_scales.safetensors`, por lo que la salida es texto plano sin marcas temporales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Cohere Transcribe 2) convertido a Core AI; funciones `encode_800`, `encode_1600`, `encode_3500` y `step_cohere2` |
| Parámetros totales | 450M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas mel de 8, 16 y 35 s; chunks de hasta 35 s con 512 posiciones de decoder |
| Tipos de cuantización | palettización k-means de 8 bits (encoder y decoder); sin fp8 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aimodel` (Core AI de Apple); 429 MB; incluye `main.mlirb`, `main.hash`, `metadata.json`, `cohere2.json`, `tokens.json`, `mel_filters.f32` |

## Arquitectura y entrenamiento

El modelo subyacente es Cohere Transcribe 2 Nano, un encoder-decoder de 450M parámetros orientado a ASR multilingüe. La conversión reexpresa los pesos como funciones Core AI: tres funciones de encoder (`encode_800`, `encode_1600`, `encode_3500`) que procesan ventanas mel de 8, 16 y 35 segundos y generan las claves/valores de cross-attention para cada capa del decoder, y una función `step_cohere2` que ejecuta un paso de decoder greedy con la caché K/V como estado. La palettización k-means de 8 bits se aplica a encoder y decoder.

El host calcula las características log-mel con el mismo `CohereAsrFeatureExtractor` del upstream, omitiendo el dither de 1e-5 (como hace NeMo), y usa el banco de filtros mel slaney de 128 × 257 incluido en `mel_filters.f32`. La conversión empleó `coreai-torch` y `coreai-opt` de Apple. No se dispone de información sobre el dataset de entrenamiento original (número de tokens, composición, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Reconocimiento automático de voz en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Detección automática de idioma por chunk de 35 s, con posibilidad de cambio de idioma dentro de un mismo enunciado (code-switching).
- Decodificación greedy con prompt de idioma explícito o modo `auto`.
- Dos modos de transcripción: `clean` (elimina muletillas y repeticiones, por defecto) y `verbatim` (seleccionable con `VOIXFUL_COHERE2_MODE=verbatim`).
- Procesamiento de audio largo mediante división en chunks de hasta 35 s, cortando en el punto más silencioso cerca de cada frontera de 31,5 s.
- Inferencia en dispositivo en Apple Silicon con encoder y decoder en el Neural Engine.
- No soporta tool calling, function calling, agentes ni otras capacidades de texto generativo: es exclusivamente ASR.

## Casos de uso

- Transcripción local en macOS/iOS: integrar el paquete Swift Voixful con backend `cohere2` para dictado y notas de voz sin enviar audio a la nube, con 0,94 GB de pico de memoria y factor de tiempo real de 0,02-0,04.
- Subtitulado y transcripción de reuniones multilingües: el modo `auto` permite procesar grabaciones donde los hablantes alternan idiomas entre chunks, útil en equipos internacionales.
- Asistentes de voz en dispositivos Apple: con latencia de 227 ms para un clip de 5,5 s y 5,2 ms por token de decoder, es viable para parciales en vivo si se fija el idioma explícitamente.
- Procesamiento por lotes de archivos de audio: la ventana de 35 s y la división automática en silencios permiten transcribir podcasts o entrevistas largas de forma desatendida en un Mac.
- Aplicaciones de accesibilidad: dictado en tiempo real y transcripción de conversaciones en 14 idiomas en hardware de consumo, sin dependencia de conectividad.
- Análisis de contenido audiovisual: extracción de transcripciones para indexación o búsqueda en archivos de vídeo, aceptando la ausencia de timestamps por palabra.

## Benchmarks y rendimiento

Paridad con el upstream (transformers fp32) y calidad frente a referencias humanas, según la model card:

| Métrica | Valor |
|---|---|
| Transcripciones idénticas a nivel de token (25/29 clips) | 25/29 |
| WER medio vs upstream | 0,23 % |
| WER (CER para zh/ja/ko) vs referencias humanas | 10,12 % (upstream: 10,35 %) |
| Open ASR Leaderboard (checkpoint upstream), WER medio 9-set | 5,77 % |

Rendimiento en M5 Pro (macOS 27, encoder y decoder en Neural Engine):

| Métrica | Valor |
|---|---|
| Pasada en caliente, clip de 5,5 s | 227 ms (decoder 5,2 ms/token) |
| Factor de tiempo real | 0,04 (5,5 s) – 0,02 (25-68 s) |
| Memoria pico | 0,94 GB |
| Carga de funciones por proceso | 0,25 s |
| Primera ejecución (especialización) | 6,0 s |

Tasa de error mixta, modo `auto` frente a idioma explícito: frases cortas de 1-3,5 s, 0,50 vs 0,09; cambios intra-frase de 3-5 s, 0,41 vs 0,25; dos frases de ~10 s en idiomas distintos, 0,28 vs 0,26; clips de un solo idioma de ≥10 s, iguales.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 0,94 GB de pico en inferencia (artefacto de 429 MB).
- Hardware objetivo: Apple Silicon con Neural Engine (medido en M5 Pro, macOS 27); no se documentan otros chips.
- No requiere GPU dedicada; se ejecuta en memoria unificada del SoC Apple.
- Despliegue: formato Core AI `.aimodel` mediante el paquete Swift Voixful (backend `cohere2`); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 227 ms para 5,5 s de audio en caliente; 6,0 s en la primera ejecución por especialización; 0,25 s de carga de funciones por proceso (ocultable con prewarm).
- Throughput: factor de tiempo real de 0,02-0,04, es decir, entre 25 y 50 veces más rápido que tiempo real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/ventana | Idiomas | Licencia | Formato/plataforma |
|---|---|---|---|---|---|
| Voixful Cohere Transcribe 2.0 Nano (este) | 450M | chunks de 35 s | 14 | Apache 2.0 | `.aimodel`, Apple Silicon |
| CohereLabs/cohere-transcribe-2.0-nano (upstream) | 450M | chunks de 35 s | 14 | Apache 2.0 | safetensors, transformers |
| Whisper large-v3 | no disponible en la información | no disponible | no disponible | no disponible | no disponible |
| Otros ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de datos contrastados del checkpoint upstream; para el resto de alternativas no hay información en la documentación proporcionada.

## Limitaciones y advertencias

- Sin timestamps por palabra: la cabeza de alineación no se convirtió.
- Solo decodificación greedy, con 512 posiciones de decoder por chunk de ≤35 s.
- El audio largo se corta en el punto más silencioso cerca de cada frontera de 31,5 s; una palabra a caballo entre dos cortes en habla continua puede quedar corrupta.
- El modelo no informa del idioma detectado en modo `auto`.
- En una pasada de ~20 s a veces transcribe solo una de dos frases en idiomas distintos (el upstream se comporta igual).
- El modo `auto` empeora notablemente en audio corto (<4 s): usar idioma explícito para parciales en vivo y comandos breves.
- No incluye `fp8_scales.safetensors`; la palettización de 8 bits puede introducir desviaciones menores frente al fp32 (25/29 transcripciones idénticas).
- Dependencia de plataforma: requiere Apple Silicon y Core AI; no es portable a CUDA ni CPU genérica.
- Licencia Apache 2.0 permite uso comercial, pero exige mantener la atribución a Cohere y Cohere Labs y conservar una copia de la licencia al redistribuir.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AustinJiangH/voixful-cohere-transcribe-2.0-nano
- Checkpoint upstream: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Cohere: https://cohere.com
- Cohere Labs: https://cohere.com/research
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paquete Swift Voixful: no disponible (no se proporciona URL)
- Paper, blog o demo adicionales: no disponible
