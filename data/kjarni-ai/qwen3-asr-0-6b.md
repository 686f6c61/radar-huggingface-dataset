# kjarni-ai/Qwen3-ASR-0.6B

## Resumen

Qwen3-ASR-0.6B es un modelo de reconocimiento automático del habla (ASR) desarrollado por Qwen (Alibaba) y redistribuido sin modificaciones por kjarni-ai como `kjarni-ai/Qwen3-ASR-0.6B`. Convierte audio en texto en 30 idiomas, detecta automáticamente el idioma hablado y funciona íntegramente en local, sin necesidad de Python, PyTorch, vLLM ni CUDA. Su tamaño es reducido (782.426.112 parámetros según los metadatos del Hub) y ocupa unos 1,6 GB en disco.

Su relevancia actual radica en la combinación de un modelo de 0,6B parámetros con soporte multilingüe amplio (incluidos español, catalán no listado, chino, cantonés, hindi, árabe, etc.) y un ecosistema de ejecución nativo en Rust, C++, Python, Go y C# a través de la librería Kjarni, que además soporta GPU vía Vulkan, Metal y DirectX 12 (AMD, Intel, Apple y NVIDIA sin CUDA).

La ficha se centra en la versión distribuida por kjarni-ai, que añade valor al permitir transcripción offline con detección de idioma, segmentación por silencios, subtítulos SRT y soporte opcional de marcas de tiempo por palabra mediante Qwen3-ForcedAligner.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo Qwen3-ASR orientado a speech-to-text; arquitectura interna no detallada en la información proporcionada) |
| Parametros totales | 782.426.112 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los audios largos se procesan en piezas de hasta un minuto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se detallan niveles de cuantización) |
| Idiomas soportados | 30: ar, yue, zh, cs, da, nl, en, fil, fi, fr, de, el, hi, hu, id, it, ja, ko, mk, ms, fa, pl, pt, ro, ru, es, sv, th, tr, vi |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 1.6 GB) |

Metadatos adicionales: pipeline `automatic-speech-recognition`, librería `kjarni`, modelo base `Qwen/Qwen3-ASR-0.6B`, creado el 2026-12-02 y actualizado el 2026-12-23. 150 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna ni sobre el proceso de entrenamiento en la información proporcionada. El modelo es una redistribución sin cambios del modelo base Qwen/Qwen3-ASR-0.6B, por lo que las características arquitectónicas y de entrenamiento son las del original de Qwen, que no se especifican en la model card consultada.

Como innovaciones prácticas de la integración con Kjarni destacan: ejecución nativa sin Python/PyTorch/vLLM/CUDA, soporte de GPU mediante Vulkan, Metal y DirectX 12 (AMD, Intel, Apple y NVIDIA), lectura directa de WAV, MP3, FLAC, Ogg Vorbis, M4A, MP4 y AAC sin ffmpeg, y segmentación automática de grabaciones largas en trozos de hasta un minuto cortados en los puntos de menor silencio. La detección de idioma es nativa y opcionalmente se puede fijar un idioma concreto (`--language`). Para marcas de tiempo por palabra o speakers se delega en Qwen3-ForcedAligner-0.6B (se descarga bajo demanda).

## Capacidades

- Transcripción de voz a texto (speech-to-text) en 30 idiomas, sin traducción automática.
- Detección automática del idioma hablado, con la opción de fijarlo manualmente mediante código de idioma.
- Lectura de formatos de audio y vídeo: WAV, MP3, FLAC, Ogg Vorbis, M4A, MP4 y AAC, sin dependencias como ffmpeg.
- Generación de subtítulos en formato SRT mediante el comando `kjarni transcribe ... --format srt`.
- Segmentación de audios largos en piezas de hasta un minuto, cortadas en los puntos de menor silencio.
- Marcas de tiempo por palabra y diarización opcional (speakers) cuando se combina con Qwen3-ForcedAligner-0.6B; en ese caso la alineación por palabra está disponible para chino, cantonés, inglés, francés, alemán, italiano, portugués, ruso, español y, desde Kjarni 0.9.6, coreano; en otros idiomas los segmentos no llevan palabras.
- Ejecución offline sin Python, PyTorch, vLLM ni CUDA, con bindings en Python, Rust, C# (C++23) y Go, además de CLI.
- Soporte de GPU mediante Vulkan, Metal o DirectX 12 (funciona con AMD, Intel, Apple y NVIDIA sin CUDA).
- No se mencionan capacidades de tool calling, agentes, visión, razonamiento multi-paso ni modo de pensamiento en la información proporcionada.

## Casos de uso

- Transcripción offline de reuniones y llamadas: el modelo detecta idioma y produce transcripciones de audio en WAV/MP3/M4A sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad o sin conectividad.
- Generación automatizada de subtítulos SRT: con `kjarni transcribe -m qwen3-asr-0.6b audio.mp3 --format srt` se obtiene directamente un fichero de subtítulos utilizable en plataformas de vídeo.
- Subtitulación y localización multilingüe de vídeo: al reconocer 30 idiomas con detección automática, permite autogenerar subtítulos en idioma original para series, entrevistas o documentales.
- Anotación de datos para investigación en ASR: útil para transcribir corpus de habla o audios de FLEURS y otros conjuntos, con la posibilidad de fijar el idioma y contrastar con las referencias humanas.
- Integración en aplicaciones de escritorio o móviles nativas: los bindings en Rust, C#, C++ y Go, sin Python ni CUDA, permiten embeber transcripción en software de escritorio multiplataforma (Windows DirectX 12, macOS Metal, Linux Vulkan).
- Procesado por lotes de archivos de audio de larga duración: la segmentación automática de piezas de hasta un minuto con cortes en silencios permite procesar entrevistas, podcasts y audios de investigación sin manipulación manual.
- Transcripción en hardware no NVIDIA: el uso de Vulkan, Metal o DirectX 12 permite acelerar la inferencia en GPUs AMD, Intel o Apple, algo relevante en portátiles Mac y estaciones con GPUs no CUDA.

## Benchmarks y rendimiento

Resultados publicados por kjarni-ai en FLEURS (200 clips por idioma, idioma indicado al modelo y normalización de Whisper), medidos en WER (%):

| Idioma | Parakeet TDT 0.6B v3 | Qwen3-ASR 0.6B | Whisper large-v3-turbo | Whisper small |
|---|---|---|---|---|
| Ingles | 6.4 | 5.8 | 6.3 | 9.9 |
| Frances | 6.9 | 9.7 | 7.2 | 15.8 |
| Aleman | 7.6 | 9.0 | 6.9 | 13.1 |
| Espanol | 5.2 | 6.4 | 4.7 | 7.4 |
| Danes | 20.1 | 39.3 | 15.1 | 38.7 |
| Sueco | 17.7 | 36.7 | 11.0 | 25.5 |
| Noruego | no disponible | no disponible | 10.6 | 26.9 |
| Finlandes | 15.5 | 50.7 | 10.8 | 29.8 |
| Islandes (45 clips) | no disponible | no disponible | 23.0 | 79.3 |
| Checo | 14.5 | 47.3 | 14.5 | 44.2 |

Las celdas vacías en la fuente corresponden a idiomas que el modelo no soporta. Metodología detallada en `bench/SPEECH_WER.md` y comparativa de velocidades en el blog de kjarni.

## Requisitos de hardware

- VRAM estimada: no se publica una cifra explícita; el tamaño del modelo es de 782,4 M de parámetros (1,6 GB en disco). Los requisitos de memoria dependerán de la cuantización y del runtime, datos no disponibles en la información proporcionada.
- GPU recomendadas: la model card cita como ejemplo una NVIDIA RTX A2000, donde un clip de 15 segundos tarda aproximadamente un segundo. Funciona en AMD, Intel y Apple vía Vulkan/Metal/DirectX 12, sin CUDA.
- Rendimiento en CPU: el mismo clip de 15 segundos tarda unos 4 segundos en un Intel Core i7-13700.
- Opciones de despliegue: ecosistema Kjarni (CLI, Python `kjarni`, Rust, C#, C++23, Go); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo en la información disponible.
- Latencia y throughput: solo existe el dato puntual del ejemplo (≈1 s en RTX A2000 y ≈4 s en Core i7-13700 para un clip de 15 segundos, modelo qwen3-asr-0.6b).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / formatos | WER ingles (FLEURS) | WER espanol (FLEURS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-ASR 0.6B (kjarni-ai) | ~782,4 M | Audio por segmentos de hasta 1 min; WAV, MP3, FLAC, Ogg Vorbis, M4A, MP4, AAC | 5.8 % | 6.4 % | Apache-2.0 | Hugging Face + Kjarni |
| Parakeet TDT 0.6B v3 | 0.6 B | Varios idiomas (cobertura limitada en FLEURS según tabla) | 6.4 % | 5.2 % | no disponible en la información | no disponible en la información |
| Whisper large-v3-turbo | no disponible en la información | Amphion/OpenAI; 99 idiomas según fuente original | 6.3 % | 4.7 % | no disponible en la información | no disponible en la información |
| Whisper small | no disponible en la información | Multiidioma | 9.9 % | 7.4 % | no disponible en la información | no disponible en la información |

Los datos de WER proceden de la tabla publicada por kjarni-ai en la model card (FLEURS, 200 clips por idioma, idioma indicado al modelo). En inglés Qwen3-ASR 0.6B aventaja a los tres rivales; en español queda por detrás de Whisper large-v3-turbo y Parakeet TDT 0.6B v3; en danés, sueco, finlandés y checo queda muy por detrás de Whisper large-v3-turbo y Parakeet.

## Limitaciones y advertencias

- El modelo transcribe pero no traduce: no traduce automáticamente el contenido a otro idioma.
- Idiomas europeos de menor recursos (danés, sueco, finlandés, checo) muestran un WER notablemente alto según la tabla publicada; conviene validar la calidad en el idioma objetivo antes de usarlo en producción.
- En noruego e islandés no aparece resultado para Qwen3-ASR en la tabla (idiomas no cubiertos o no medidos en la comparativa).
- Las marcas de tiempo por palabra y la diarización requieren descargar Qwen3-ForcedAligner-0.6B y no están disponibles para todos los idiomas (solo para chino, cantonés, inglés, francés, alemán, italiano, portugués, ruso, español y, desde Kjarni 0.9.6, coreano); en el resto de idiomas los segmentos no llevan palabras.
- Los audios largos se procesan en trozos de hasta un minuto; esto puede suponer una limitación en grabaciones sin silencios claros o con cortes mal alineados.
- No se han publicado datos sobre sesgos, tasas de alucinación ni caracterización de dominios (médico, jurídico, técnico); la información disponible no detalla estos riesgos.
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones del modelo base Qwen/Qwen3-ASR-0.6B y de la librería Kjarni antes de uso comercial.
- La model card no documenta cuantizaciones alternativas ni métodos más allá de safetensors; la ejecución fuera del ecosistema Kjarni no está documentada en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/Qwen3-ASR-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Modelo de alineación forzada: https://huggingface.co/kjarni-ai/Qwen3-ForcedAligner-0.6B
- Guía de Qwen3-ASR en Python sin vLLM ni PyTorch: https://kjarni.ai/blog/qwen3-asr-python-cpu/
- Blog comparativa Whisper vs Parakeet vs Qwen3-ASR: https://kjarni.ai/blog/whisper-vs-parakeet/
- Documentación y web de Kjarni: https://kjarni.ai
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Ejemplos de Kjarni: https://github.com/kjarni-ai/kjarni-examples
- Ejemplo Python de speech-to-text: https://github.com/kjarni-ai/kjarni-examples/tree/main/python-speech-to-text
- Metodología de benchmarks WER: https://github.com/kjarni-ai/kjarni/blob/main/bench/SPEECH_WER.md
- Release con bibliotecas nativas: https://github.com/kjarni-ai/kjarni/releases/latest
- Paquete Go: https://github.com/kjarni-ai/kjarni-go
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Clip de muestra asr_en.wav: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-ASR-Repo/asr_en.wav
