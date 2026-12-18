# kjarni-ai/whisper-small

## Resumen

`kjarni-ai/whisper-small` es una réplica sin modificaciones de `openai/whisper-small`, el modelo de reconocimiento automático del habla de 244 millones de parámetros de la familia Whisper de OpenAI. Lo publica el proyecto Kjarni para ejecutarlo localmente desde su propia biblioteca nativa, sin necesidad de Python, PyTorch, ffmpeg ni CUDA. El modelo resuelve transcripción de voz a texto en 99 idiomas y traducción de cualquiera de ellos al inglés.

La relevancia de esta ficha radica en que el checkpoint es idéntico byte a byte al original de OpenAI (revisión `973afd24965f72e36ca33b3055d56a652f456b4d`), pero se distribuye únicamente en formato safetensors y con una model card propia orientada al ecosistema Kjarni. Es el modelo por defecto de esa biblioteca y el más pequeño de la familia Whisper que mantiene calidad aceptable en la mayoría de idiomas.

Arquitectura transformer encoder-decoder con 241.734.912 parámetros, ventana de audio de 30 segundos procesada en ventanas sucesivas para grabaciones de cualquier duración, y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento; grabaciones de cualquier duración procesadas en ventanas sucesivas |
| Tipos de cuantizacion | no disponible (el repo distribuye safetensors en precisión original; la cuantización depende del runtime) |
| Idiomas soportados | 99 idiomas, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors); se omiten las copias PyTorch, TensorFlow y Flax |

## Arquitectura y entrenamiento

Whisper-small emplea la arquitectura estándar de la familia Whisper: un encoder transformer que procesa espectrogramas mel de 30 segundos y un decoder autorregresivo que genera tokens de texto, con tokens especiales para idioma, tarea (transcripción o traducción) y marcas de tiempo. El modelo tiene 244 millones de parámetros y se entrenó sobre audio débilmente supervisado a gran escala procedente de internet, con 680.000 horas de audio etiquetado según la documentación original de Whisper.

Esta réplica no introduce cambios en el modelo: `model.safetensors`, `config.json`, `generation_config.json`, `preprocessor_config.json`, `tokenizer.json`, `tokenizer_config.json`, `vocab.json`, `merges.txt`, `added_tokens.json`, `special_tokens_map.json` y `normalizer.json` son idénticos byte a byte a los de `openai/whisper-small`. La única diferencia es la model card y la omisión de las copias en otros formatos. No se dispone de información sobre detalles de RLHF, DPO o composición exacta del dataset en la información proporcionada.

## Capacidades

- Transcripción de voz a texto en 99 idiomas, con detección automática del idioma a partir de los primeros 30 segundos o fijado manual mediante el parámetro `language`.
- Traducción de voz en cualquiera de los 99 idiomas al inglés mediante `translate=True` o `--translate`.
- Procesamiento de grabaciones de cualquier duración mediante segmentación en ventanas de 30 segundos.
- Lectura de WAV, MP3, FLAC, Ogg Vorbis, M4A, MP4 y AAC sin ffmpeg.
- Marcas de tiempo por palabra mediante `word_timestamps=True`.
- Diarización de hablantes mediante `speakers=True`, que etiqueta quién pronuncia cada segmento y palabra usando Nemotron 3 Diarization.
- Generación de subtítulos en formatos SRT y WebVTT (`--format srt`, `--format vtt` o `result.to_srt()`).
- Ejecución en GPU mediante Vulkan, Metal o DirectX 12, con soporte para GPU AMD, Intel, Apple y NVIDIA sin CUDA.
- API disponible en línea de comandos, Python, Rust, C# (con `dotnet add package Kjarni`), C++23 y Go.

## Casos de uso

- Subtitulado automático de vídeo y audio: el modelo genera SRT y WebVTT directamente desde la línea de comandos con `--format srt`, lo que permite integrarlo en pipelines de publicación de contenido sin dependencias externas de ffmpeg.
- Transcripción offline en aplicaciones de escritorio: al ejecutarse con la biblioteca nativa Kjarni sin Python ni CUDA, es adecuado para herramientas de escritorio en Windows, macOS y Linux que necesiten dictado o transcripción sin conexión.
- Actas y notas de reuniones: la segmentación en ventanas de 30 segundos permite procesar reuniones de cualquier duración, y la diarización con `speakers=True` etiqueta quién habla en cada segmento.
- Traducción de contenido audiovisual al inglés: con `translate=True`, cualquier grabación en uno de los 99 idiomas se convierte en transcripción en inglés, útil para archivos y catálogos multilingües.
- Atención al cliente y análisis de llamadas: la transcripción con marcas de tiempo por palabra facilita la búsqueda y el análisis de conversaciones grabadas en centros de contacto.
- Accesibilidad: generación de subtítulos para vídeos educativos o institucionales en múltiples idiomas, con detección automática del idioma de origen.
- Procesamiento por lotes en servidores sin GPU NVIDIA: al usar Vulkan, Metal o DirectX 12, puede desplegarse en infraestructura con GPU AMD, Intel o Apple, o incluso en CPU, para transcripción masiva de archivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo pesa aproximadamente 970 MB en safetensors; el consumo en memoria depende del runtime y de la precisión empleada.
- GPU recomendadas: no se especifican modelos concretos. La biblioteca Kjarni soporta GPU AMD, Intel, Apple y NVIDIA mediante Vulkan, Metal o DirectX 12, sin CUDA.
- Compatibilidad con GPU de consumo: el tamaño de ~970 MB sugiere que cabe en GPU de consumo, pero no se proporcionan cifras de VRAM ni modelos concretos en la información disponible.
- Opciones de despliegue: biblioteca Kjarni (CLI, Python, Rust, C#, C++23, Go) con ejecución en CPU o GPU mediante `--gpu` o `device="gpu"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/whisper-small | 241.734.912 | Ventana de audio de 30 s | 99 | Apache 2.0 | Hugging Face, runtime Kjarni |
| openai/whisper-small | 241.734.912 | Ventana de audio de 30 s | 99 | Apache 2.0 | Hugging Face, pesos en safetensors, PyTorch, TensorFlow y Flax |
| openai/whisper-base | no disponible en la información | Ventana de audio de 30 s | 99 | Apache 2.0 | Hugging Face |
| openai/whisper-medium | no disponible en la información | Ventana de audio de 30 s | 99 | Apache 2.0 | Hugging Face |

La diferencia principal frente a `openai/whisper-small` es el formato de distribución y el runtime: esta réplica omite las copias en PyTorch, TensorFlow y Flax y se orienta a la biblioteca Kjarni. Los pesos son idénticos. Los datos de `whisper-base` y `whisper-medium` no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Al ser una réplica sin modificaciones, hereda todas las limitaciones del Whisper original de OpenAI, incluida la tendencia conocida a alucinar texto en segmentos con silencio o ruido.
- La detección automática de idioma se basa en los primeros 30 segundos; en grabaciones con cambios de idioma o audio deficiente puede fallar, por lo que conviene fijar `language` manualmente.
- La ventana de procesamiento es de 30 segundos; grabaciones más largas se segmentan, lo que puede introducir cortes en palabras o frases.
- No se dispone de información sobre sesgos específicos en la documentación proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de la biblioteca Kjarni y del modelo de diarización Nemotron 3 Diarization si se usa `speakers=True`.
- No se han publicado benchmarks en la información disponible, por lo que no es posible verificar el rendimiento frente a otras alternativas.
- La model card sustituye a la de OpenAI; para detalles sobre el entrenamiento y las limitaciones originales conviene consultar la documentación de `openai/whisper-small`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/whisper-small
- Modelo base: https://huggingface.co/openai/whisper-small
- Guía de Whisper en Python offline: https://kjarni.ai/blog/speech-to-text-python/
- Documentación de Kjarni: https://kjarni.ai
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Ejemplos de Kjarni: https://github.com/kjarni-ai/kjarni-examples
- Ejemplo Python de transcripción: https://github.com/kjarni-ai/kjarni-examples/tree/main/python-speech-to-text
- Paquete Go: https://github.com/kjarni-ai/kjarni-go
- Muestra de audio jfk.wav: https://github.com/ggml-org/whisper.cpp/raw/master/samples/jfk.wav
- Modelo de diarización: https://huggingface.co/kjarni-ai/Nemotron-3-Diarization
- Paper de Whisper: arxiv:2212.04356
