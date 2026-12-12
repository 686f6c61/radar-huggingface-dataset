# AustinJiangH/voixful-cohere-transcribe-2.0

## Resumen

Voixful Cohere Transcribe 2.0 es una conversión del modelo de reconocimiento automático del habla Cohere Transcribe 2.0 (2B parámetros, publicado por Cohere y Cohere Labs el 7 de diciembre de 2026) al formato `.aimodel` de Core AI de Apple, optimizado para ejecución en Apple Silicon. Lo desarrolla el usuario AustinJiangH como artefacto de soporte para el paquete Swift Voixful, que lo consume a través del backend `cohere2`. No se trata de un modelo nuevo entrenado desde cero, sino de una reexpresión de los pesos originales como funciones de Core AI con cuantización selectiva.

La build v2 reconstruye el encoder sobre operaciones fusionadas de Core AI con pesos int8 (una escala por cada 32 canales de entrada), mantiene el decoder en fp16 emitiendo 8 tokens por dispatch de GPU e incorpora las cabezas de marcas de tiempo a nivel de palabra. El resultado es un paquete autocontenido de 2,4 GB que cubre ventanas mel de 5, 8, 12, 18, 26 y 35 segundos y que, según el autor, reproduce de forma token a token las transcripciones del checkpoint original en fp32.

Su relevancia radica en que permite ejecutar un ASR multilingüe de 2B parámetros íntegramente en local sobre Apple Silicon con latencias de 124 ms para clips de 10 segundos y 198 ms para clips de 25,7 segundos, además de ofrecer marcas de tiempo por palabra con un coste adicional de 5 a 15 ms. Cubre 14 idiomas, incluye detección automática de idioma y cambio de código, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (Cohere Transcribe 2), convertido a funciones Core AI `.aimodel` |
| Parametros totales | 2B (modelo base Cohere Transcribe 2.0) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas mel de 5, 8, 12, 18, 26 y 35 s; decoder con 512 posiciones por pasada de hasta 35 s |
| Tipos de cuantizacion | Encoder int8 (una escala por 32 canales de entrada), decoder fp16, cabezas de timestamps con paletizado de 8 bits |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas), más detección automática |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aimodel` (Core AI: `main.mlirb`, `decoder.aimodel`, `timestamps.aimodel`), más `tokens.json`, `mel_filters.f32` y JSON de configuración |

## Arquitectura y entrenamiento

El modelo subyacente es Cohere Transcribe 2.0, un sistema ASR encoder-decoder de 2B parámetros. Esta conversión no reentrena nada: reexpresa los pesos del checkpoint original como funciones de Core AI mediante las herramientas `coreai-torch` y `coreai-opt` de Apple. El encoder se ha reconstruido con operaciones fusionadas y cuantizado a int8 con una escala por cada 32 canales de entrada; el decoder permanece en fp16 y emite 8 tokens codiciosos por dispatch de GPU; las cabezas de marcas de tiempo se paletizan a 8 bits. El fichero `fp8_scales.safetensors` del original no se incluye.

La inferencia replica el procesado de características del `CohereAsrFeatureExtractor` original, con un banco de filtros mel slaney de 128 × 257 en float32, omitiendo el dither de 1e-5 tal como hace NeMo. El encoder expone funciones por ventana (`encode_500` a `encode_3500`) que producen las K/V de cross-attention de cada capa del decoder, además de dos salidas intermedias de bloque para las cabezas de timestamps. La decodificación es exclusivamente codiciosa, con un prompt de 6 tokens y pasos de 8 tokens por llamada (`prefill_p6k8`, `decode_k8`). No se documenta en la información disponible el volumen de tokens de entrenamiento ni la composición del dataset original.

## Capacidades

- Reconocimiento automático del habla multilingüe en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Detección automática de idioma por pasada (cada fragmento de unos 30 s o cada refresco en vivo), sin reportar el idioma detectado.
- Cambio de código (code-switching) entre idiomas, con limitaciones documentadas cuando el cambio ocurre dentro de una misma ventana.
- Marcas de tiempo a nivel de palabra mediante alineamiento forzado CTC refinado por una cabeza de fronteras de palabra, con precisión de 80 ms en CTC y 10 ms en fronteras; en chino y japonés se marca token a token.
- Dos modos de transcripción: `clean` por defecto (elimina muletillas y repeticiones) y `verbatim` (seleccionable con `VOIXFUL_COHERE2_MODE=verbatim`).
- Salida en formatos SRT y VTT a través de la CLI de Voixful.
- Procesamiento de audio largo por fragmentación en ventanas de aproximadamente 30 s.
- Integración con el paquete Swift Voixful mediante el backend `cohere2` y la API `.audioTimeRange`.
- No se documenta soporte de tool calling, agentes, visión ni audio más allá del propio ASR.

## Casos de uso

- Transcripción de reuniones y notas de voz en local: el modelo procesa audio fragmentado en ventanas de hasta 35 s y devuelve transcripciones limpias con marcas de tiempo por palabra, exportables a SRT o VTT, sin enviar datos a la nube.
- Subtitulado automático de vídeo: la generación de marcas de tiempo con error mediano de 0 ms y p95 de 5 ms (99 % dentro de 40 ms) permite producir subtítulos sincronizados directamente desde la CLI con `--format srt|vtt`.
- Dictado en vivo en aplicaciones macOS: la detección automática por refresco y la latencia de decoder de 1,9 a 2,2 ms por token hacen viable la transcripción incremental en apps nativas de Apple Silicon.
- Atención al cliente y análisis de llamadas multilingües: con 14 idiomas y modo `clean`, sirve para transcribir conversaciones en centros de soporte y alimentar sistemas de análisis posteriores.
- Archivado y búsqueda de contenido audiovisual: las marcas de tiempo por palabra permiten indexar grabaciones largas y localizar fragmentos concretos por texto.
- Investigación en ASR y evaluación de cuantización: al mantener paridad token a token con el checkpoint fp32 original (29/29 transcripciones idénticas), es útil como referencia para estudiar el impacto de la cuantización int8 en encoders de voz.
- Aplicaciones de accesibilidad: transcripción local de audio para personas con discapacidad auditiva en entornos donde no se permite el envío de datos a servicios externos.

## Benchmarks y rendimiento

Paridad de precisión con el checkpoint original (clips de prueba del upstream, 2 clips FLEURS × 14 idiomas más un fixture en inglés, decodificación codiciosa con idioma dado, modo `clean`):

| Metrica | Resultado |
|---|---|
| Transcripciones idénticas token a token vs. transformers fp32 | 29/29 |
| WER medio en Open ASR Leaderboard (checkpoint upstream, según model card) | 4,97 % (conjunto de 9) |

Rendimiento medido en M5 Pro con macOS 27, GPU vía Core AI, pasada en caliente, mediana de 15 ejecuciones, frente a `mlx-audio` 0.6.10 (bf16):

| Escenario | Este asset | mlx-audio |
|---|---|---|
| Clip de 10 s, total | 124 ms | 128 ms |
| Clip de 25,7 s, total | 198 ms | 233 ms |
| Encoder (10 s / 25,7 s) | 47 / 75 ms | no disponible |
| Decoder, por token | 1,9–2,2 ms | no disponible |

| Metrica adicional | Valor |
|---|---|
| Memoria pico | 2,75 GB |
| Carga de función por ventana y proceso | 0,83 s (oculta por prewarm en sesión) |
| Primera ejecución (especialización) | unos 30 s |
| Coste de marcas de tiempo | ~5 ms en clip de 5 s, ~15 ms en clip de 25 s |

Precisión de marcas de tiempo frente a `align_word_timestamps` del upstream: error de inicio/fin de palabra (mediana / p95 / máximo) de 0 / 5 / 480 ms, con el 99 % dentro de 40 ms (japonés 94 %).

## Requisitos de hardware

- VRAM o memoria unificada estimada: 2,75 GB de pico en Apple Silicon durante la inferencia.
- Plataforma objetivo: Apple Silicon con Core AI (probado en M5 Pro con macOS 27). No se documenta soporte para GPU NVIDIA ni AMD.
- No cabe en el ecosistema CUDA convencional: el formato `.aimodel` es específico de Core AI de Apple.
- Despliegue mediante el paquete Swift Voixful (backend `cohere2`) y su CLI (`voixful transcribe`), con opciones `--timestamps`, `--format srt|vtt` y `Locale.autoDetect`.
- Latencia: 124 ms para 10 s de audio y 198 ms para 25,7 s; decoder de 1,9 a 2,2 ms por token; encoder de 47 a 75 ms.
- La primera ejecución requiere unos 30 s de especialización; la carga por ventana es de 0,83 s por proceso, mitigable con prewarm.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Formato / plataforma |
|---|---|---|---|---|---|
| Voixful Cohere Transcribe 2.0 (esta ficha) | 2B | ventanas de 5 a 35 s, decoder de 512 posiciones | 14 | Apache 2.0 | `.aimodel` (Core AI, Apple Silicon) |
| CohereLabs/cohere-transcribe-2.0 (upstream) | 2B | ventanas equivalentes | 14 | Apache 2.0 | safetensors / transformers (fp32) |
| mlx-audio 0.6.10 (referencia de rendimiento) | no disponible | no disponible | no disponible | no disponible | MLX (Apple Silicon) |

La comparación con `mlx-audio` se limita a los datos de latencia aportados por el autor (124 ms frente a 128 ms en 10 s; 198 ms frente a 233 ms en 25,7 s). No se dispone de datos de benchmarks comparativos con otros modelos ASR de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Las marcas de tiempo por palabra solo están disponibles para transcripción de ficheros; el dictado en vivo no las devuelve.
- Decodificación exclusivamente codiciosa, sin búsqueda por haz ni muestreo.
- Un cambio de idioma dentro de una misma pasada de unos 30 s puede perder una frase completa; el upstream se comporta igual. En una grabación de 81 s con en→de→ja→fr→zh, el modelo solo conservó la frase en alemán del primer fragmento.
- La detección automática de idioma rinde peor que la especificación explícita: error mixto de 0,22 frente a 0,04 en frases cortas de 1 a 3,5 s, y de 0,35 frente a 0,19 en cambios intra-frase de 3 a 5 s. Se recomienda indicar el idioma cuando se conozca, sobre todo en audio de menos de 4 s.
- El modelo no informa del idioma que ha detectado.
- Un locale fuera de los 14 idiomas (por ejemplo, `ru-RU`) cae a detección automática; el cantonés (`yue`) se mapea al token único de chino, entrenado en mandarín.
- El modo `clean` elimina muletillas y repeticiones por defecto, lo que puede suprimir información relevante en transcripciones literales; para eso existe el modo `verbatim`.
- Al ser una conversión de pesos, hereda los sesgos y el riesgo de alucinación del checkpoint original; no se documentan evaluaciones de sesgo en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero exige conservar la atribución a Cohere y Cohere Labs y una copia de la licencia al redistribuir.
- Dependencia estricta de Apple Silicon y Core AI: no es desplegable en CUDA, ROCm ni CPU convencional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AustinJiangH/voixful-cohere-transcribe-2.0
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Cohere: https://cohere.com
- Cohere Labs: https://cohere.com/research
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
