# Koptev/parakeet-ultra-ggml

## Resumen

parakeet-ultra-ggml es una conversión al formato ggml del modelo de reconocimiento automático del habla (ASR) parakeet-ultra de Moondream, publicado por el usuario Koptev. El modelo subyacente es un post-entrenamiento de nvidia/parakeet-tdt-0.6b-v3, del que hereda arquitectura, tokenizador y convenciones de salida. Esta conversión está pensada para el motor de transcripción OxSay en macOS y para el runtime Parakeet de whisper.cpp, e incluye dos variantes de precisión: q8_0 y f16.

El modelo resuelve el problema de la transcripción de audio multilingüe en local, sin depender de servicios en la nube, con unas 0,6 mil millones de parámetros y soporte para 25 idiomas europeos con detección automática de idioma. La arquitectura es FastConformer-TDT con 24 capas de encoder, dimensión de modelo 1024 y 8 cabezas de atención, más una red de predicción LSTM de dos capas.

La relevancia actual radica en que permite ejecutar un modelo ASR de calidad en hardware de consumo Apple Silicon mediante cuantización de 8 bits (669 MB), con salida que incluye puntuación, mayúsculas y marcas de tiempo a nivel de palabra. No obstante, la evaluación publicada es sintética y limitada, y el modelo solo se ha probado en una máquina con Apple M5 Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT (transducer), 24 capas de encoder, d_model 1024, 8 cabezas, subsampling 8x, red de predicción LSTM de 2 capas (640) |
| Parametros totales | ~0,6 B |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada; el runtime trocea con `--chunk-s`, 30 s por defecto) |
| Tipos de cuantizacion | q8_0 (8 bits, bloques de 32 valores con escala float16) y f16 (float16); tensores pequeños en float32 en ambas |
| Idiomas soportados | 25 idiomas europeos: en, es, fr, de, bg, hr, cs, da, nl, et, fi, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, sv, ru, uk |
| Licencia | CC BY 4.0 |
| Formato de pesos | ggml (.bin) para whisper.cpp / OxSay; no incluye safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo es un FastConformer-TDT (transducer) con 24 capas de encoder, dimensión de modelo 1024, 8 cabezas de atención y subsampling de factor 8. La red de predicción es una LSTM de 2 capas con dimensión 640. El vocabulario es SentencePiece de 8192 tokens más un token blank, y las duraciones TDT son {0, 1, 2, 3, 4}. La entrada es audio mono a 16 kHz; el runtime calcula las características log-mel de 128 bins a partir del filterbank y la ventana almacenados en el propio fichero.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el post-entrenamiento de Moondream. El modelo base es nvidia/parakeet-tdt-0.6b-v3, y esta conversión reproduce byte a byte los ficheros de NVIDIA de ggml-org/parakeet-GGUF según el autor. La conversión usa whisper.cpp en el commit 6e4ab854f67f743900934a703d5603419384c961 y el conversor `convert/` del repositorio (Apache-2.0). Se descartaron builds de precisión mixta porque el loader estándar de Parakeet en ox-stt rechaza ficheros que mezclan tipos.

## Capacidades

- Transcripción de voz a texto con puntuación, mayúsculas y numerales según las convenciones del modelo v3.
- Detección automática de idioma entre 25 idiomas europeos (no se puede fijar manualmente).
- Salida con marcas de tiempo a nivel de palabra generadas por el runtime.
- Soporte de sesgo de decodificación hacia términos concretos mediante `--terms-stdin` y `--boost-alpha`.
- Procesamiento de audio en formato WAV mono a 16 kHz en ox-stt; parakeet-cli también acepta flac, mp3 y ogg.
- No incluye cabeza de actividad de voz (VAD): los seis tensores `vad_head.*` se descartaron en la conversión.
- No soporta diarización de hablantes, traducción ni garantías de latencia en streaming.

## Casos de uso

- Transcripción local en macOS: usar ox-stt con el fichero q8_0 para convertir grabaciones WAV de 16 kHz mono en texto con marcas de tiempo, sin enviar audio a la nube. Adecuado por su tamaño reducido (669 MB) y su ejecución en Apple Silicon.
- Subtitulado de vídeos multilingües: el modelo detecta el idioma automáticamente entre 25 lenguas europeas y genera marcas de tiempo por palabra, lo que facilita la creación de subtítulos en un pipeline de postproducción.
- Dictado y notas de voz: integrar el modelo en una aplicación de escritorio que transcriba dictados cortos en tiempo casi real, aprovechando la cuantización q8_0 para mantener el consumo de memoria bajo.
- Sesgo de vocabulario técnico: en transcripciones de reuniones de desarrollo, usar `--terms-stdin` con identificadores como `isinstance`, `elif` o `enumerate` para mejorar el reconocimiento de términos específicos, aunque el autor advierte que la mejora no cierra del todo la brecha.
- Procesamiento por lotes de archivos de audio: trocear grabaciones largas con `--chunk-s` (30 s por defecto) y transcribir cada segmento, ya que el modelo no incluye VAD propio y el runtime gestiona el corte.
- Prototipado de ASR en investigación: emplear la variante f16 (1,26 GB) cuando se priorice algo más de precisión sobre velocidad, por ejemplo en la evaluación de sistemas de reconocimiento con acento marcado.
- Automatización de actas de reuniones: combinar la salida con marcas de tiempo y el sesgo de términos para generar transcripciones revisables en flujos internos de documentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor menciona una evaluación propia sintética y pequeña: 25 + 20 frases de texto-a-voz de macOS (125 + 20 para la tabla de precisión), sin grabaciones reales ni ruido, con una voz por condición. En esa prueba, la variante f16 es ligeramente más precisa en un proxy de inglés con acento ruso y aproximadamente el doble de lenta que q8_0. También se indica que el modelo v3 transliteró a cirílico 3 de 25 clips del proxy con acento ruso, mientras que ultra lo hizo en 0 de 25.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se probó únicamente en Apple Silicon con Metal (Apple M5 Pro).
- GPU recomendadas: no disponible para GPU dedicadas; el autor no probó otras CPU, GPU ni sistemas operativos.
- ¿Cabe en GPU de consumo? El tamaño de fichero (669 MB en q8_0, 1,26 GB en f16) sugiere que cabría en GPUs con memoria suficiente, pero no hay confirmación empírica.
- Opciones de despliegue: whisper.cpp (runtime Parakeet, commit 6e4ab854f67f743900934a703d5603419384c961) y OxSay `ox-stt`.
- Latencia y throughput: no disponibles; solo se indica que f16 es aproximadamente el doble de lento que q8_0 en la máquina de prueba.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| parakeet-ultra-ggml (esta ficha) | ~0,6 B | 25 europeos | ggml (whisper.cpp) | CC BY 4.0 | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | ~0,6 B | 25 europeos | safetensors (NeMo) | no disponible en la información | Hugging Face (NVIDIA) |
| moondream/parakeet-ultra | ~0,6 B | 25 europeos | no disponible | CC BY 4.0 | Hugging Face (Moondream) |
| ggml-org/parakeet-GGUF | ~0,6 B | 25 europeos | GGUF/ggml | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo se ha construido, ejecutado y medido en un Apple M5 Pro con Metal; no se probó en otras CPU, GPU ni sistemas operativos.
- La cabeza de actividad de voz (VAD) fue descartada: los tensores `vad_head.*` no están en el fichero, por lo que el audio largo debe trocearse con el runtime (`--chunk-s`).
- El preprocesador se asume el de v3 (filterbank y ventana de NVIDIA), ya que Moondream no publica ficheros de extracción de características; el autor lo califica de no probado.
- La evaluación es sintética y pequeña: frases de texto-a-voz de macOS, sin grabaciones reales, sin ruido y una voz por condición.
- El idioma se detecta automáticamente y no se puede fijar; el inglés corto o con acento puede salir transliterado a cirílico.
- El inglés con acento sigue fallando en identificadores cortos (`isinstance`, `elif`, `enumerate`); el sesgo de términos ayuda pero no cierra la brecha.
- Fuera de alcance: diarización de hablantes, traducción, garantías de latencia en streaming y cualquier uso que requiera la cabeza VAD del modelo.
- Licencia CC BY 4.0: permite uso comercial con atribución; los pesos son de Moondream y NVIDIA bajo la misma licencia (ver `NOTICE.md`).
- No se han publicado benchmarks estándar; no debe asumirse un rendimiento comparable al de otros modelos ASR sin evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/Koptev/parakeet-ultra-ggml
- Modelo base: https://huggingface.co/moondream/parakeet-ultra
- Modelo NVIDIA de referencia: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- GGUF de referencia: https://huggingface.co/ggml-org/parakeet-GGUF
- Paper FastConformer: https://arxiv.org/abs/2305.05084
- Paper TDT: https://arxiv.org/abs/2304.06795
- Paper citado (2509.14128): https://arxiv.org/abs/2509.14128
- Paper citado (2505.13404): https://arxiv.org/abs/2505.13404
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
