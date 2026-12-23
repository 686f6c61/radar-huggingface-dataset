# kjarni-ai/whisper-large-v3-turbo

## Resumen

`kjarni-ai/whisper-large-v3-turbo` es una redistribución sin cambios de los pesos de `openai/whisper-large-v3-turbo`, publicada por kjarni-ai para ejecutarse con Kjarni, una librería nativa de transcripción de voz a texto. El modelo resuelve el problema de la transcripción automática multilingüe (ASR) en local, sin necesidad de runtime de Python, PyTorch, ffmpeg ni CUDA, y cubre 99 idiomas desde una única librería.

La relevancia práctica está en el empaquetado: el repositorio ocupa 1,6 GB, se descarga en el primer uso y se invoca como `whisper-large-v3-turbo` desde CLI, Python, Rust, C#, C++ y Go. El modelo subyacente es un transformer encoder-decoder de Whisper con 808.878.080 parámetros (unos 809 millones), la variante "turbo" de large-v3, que reduce el número de capas del decoder respecto a large-v3 manteniendo la calidad de transcripción.

La ficha se centra en el uso de este artefacto concreto dentro del ecosistema Kjarni; los detalles de entrenamiento del modelo original no se documentan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), procesamiento en ventanas de 30 segundos |
| Parametros totales | 808.878.080 (aproximadamente 809 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 segundos; grabaciones de cualquier duración se transcriben por segmentos de 30 s |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 99 idiomas, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | MIT |
| Formato de pesos | safetensors (tamaño del repositorio: 1,6 GB) |

## Arquitectura y entrenamiento

El modelo es `openai/whisper-large-v3-turbo`, un transformer encoder-decoder de reconocimiento automático de voz de la familia Whisper. La variante turbo conserva la arquitectura de large-v3 pero reduce el coste del decoder, lo que se traduce en un modelo de unos 809 millones de parámetros y un repositorio de 1,6 GB. El procesamiento se realiza en ventanas de 30 segundos, de modo que audios más largos se transcriben por tramos consecutivos.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO del modelo original. La model card de este repositorio indica explícitamente que los pesos son los de OpenAI "sin cambios" y que el valor añadido está en el runtime Kjarni: lectura nativa de WAV, MP3, FLAC, Ogg Vorbis, M4A, MP4 y AAC sin ffmpeg, detección automática de idioma a partir de los primeros 30 segundos, marcas de tiempo por palabra (`word_timestamps=True`) y diarización de hablantes mediante Nemotron 3 Diarization.

## Capacidades

- Transcripción de voz a texto en 99 idiomas, con detección automática de idioma en los primeros 30 segundos o fijado manual (`language="de"`, `--language de`).
- Transcripción offline y local, sin Python, PyTorch, ffmpeg ni CUDA.
- Lectura de WAV, MP3, FLAC, Ogg Vorbis, M4A, MP4 y AAC de forma nativa.
- Procesamiento de grabaciones de cualquier duración mediante segmentación en ventanas de 30 segundos.
- Marcas de tiempo por palabra (`word_timestamps=True`).
- Diarización de hablantes (`speakers=True`, `--speakers`) con Nemotron 3 Diarization, etiquetando quién dice cada segmento y palabra.
- Exportación a subtítulos en SRT y WebVTT (`--format srt`, `--format vtt`, `result.to_srt()`).
- Ejecución en GPU mediante Vulkan, Metal o DirectX 12 (`--gpu`, `device="gpu"`), compatible con GPU AMD, Intel, Apple y NVIDIA sin CUDA.
- Integración en CLI, Python, Rust, C#, C++23 y Go.
- No incluye traducción a inglés: la model card indica que para traducir debe usarse `whisper-large-v3` o `whisper-small`.
- No se documentan capacidades de tool calling, agentes, visión ni audio de salida.

## Casos de uso

- Subtitulado automático de vídeo y audio: el modelo genera SRT y WebVTT directamente con `--format srt` o `result.to_srt()`, con marcas de tiempo por palabra, lo que permite producir subtítulos sincronizados sin herramientas adicionales.
- Transcripción de reuniones y entrevistas: las ventanas de 30 segundos permiten procesar grabaciones largas, y la diarización con `speakers=True` etiqueta cada intervención, facilitando actas o resúmenes posteriores.
- Atención al cliente y análisis de llamadas: al ejecutarse en local sin dependencias de Python ni CUDA, puede desplegarse en infraestructura propia para transcribir llamadas y auditar calidad sin enviar audio a terceros.
- Accesibilidad en aplicaciones de escritorio: las integraciones nativas en C#, C++, Rust y Go permiten incorporar transcripción a herramientas de escritorio en Windows, macOS y Linux, incluida la aceleración en GPU mediante DirectX 12, Metal o Vulkan.
- Archivado y búsqueda de contenido audiovisual: la transcripción multilingüe en 99 idiomas permite indexar grabaciones en distintos idiomas y hacerlas consultables por texto.
- Investigación y periodismo con material sensible: el procesamiento offline evita subir grabaciones confidenciales a servicios en la nube, manteniendo el audio en la máquina local.
- Generación de notas en tiempo de ejecución desde la CLI: `kjarni transcribe -m whisper-large-v3-turbo archivo.wav` permite automatizar transcripciones dentro de scripts y pipelines sin preparar un entorno Python.

## Benchmarks y rendimiento

La model card publica el word error rate (%) sobre FLEURS (200 clips por idioma, idioma indicado al modelo, normalización estándar de Whisper, todo ejecutado a través de Kjarni):

| Idioma | Parakeet TDT 0.6B v3 | Qwen3-ASR 0.6B | Whisper large-v3-turbo | Whisper small |
|---|---|---|---|---|
| Inglés | 6,4 | 5,8 | 6,3 | 9,9 |
| Francés | 6,9 | 9,7 | 7,2 | 15,8 |
| Alemán | 7,6 | 9,0 | 6,9 | 13,1 |
| Español | 5,2 | 6,4 | 4,7 | 7,4 |
| Danés | 20,1 | 39,3 | 15,1 | 38,7 |
| Sueco | 17,7 | 36,7 | 11,0 | 25,5 |
| Noruego | no disponible | no disponible | 10,6 | 26,9 |
| Finés | 15,5 | 50,7 | 10,8 | 29,8 |
| Islandés (45 clips) | no disponible | no disponible | 23,0 | 79,3 |
| Checo | 14,5 | 47,3 | 14,5 | 44,2 |

Las celdas vacías en el original corresponden a idiomas que el modelo comparado no admite. La metodología detallada está en `bench/SPEECH_WER.md` del repositorio de Kjarni.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio pesa 1,6 GB, por lo que la inferencia en precisión completa requiere del orden de esa cifra de memoria, y menos con cuantización (no se documentan tipos de cuantización).
- GPU recomendadas: no se especifican modelos concretos. La ejecución en GPU se realiza mediante Vulkan, Metal o DirectX 12, por lo que son compatibles GPU AMD, Intel, Apple y NVIDIA sin CUDA.
- GPU de consumo: la model card no confirma compatibilidad con GPU de consumo concretas; el requisito es que soporten Vulkan, Metal o DirectX 12.
- Opciones de despliegue: librería nativa Kjarni (CLI `kjarni transcribe`, y bindings para Python, Rust, C#, C++23 y Go). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles. La comparativa de velocidades se remite al artículo "Whisper vs Parakeet vs Qwen3-ASR" del blog de Kjarni.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Disponibilidad | Rendimiento FLEURS (WER, selección) |
|---|---|---|---|---|---|
| Whisper large-v3-turbo (este) | 808.878.080 | 99 | MIT | Hugging Face + Kjarni | EN 6,3; ES 4,7; DE 6,9; SV 11,0 |
| Parakeet TDT 0.6B v3 | no disponible | subconjunto (sin noruego ni islandés en la tabla) | no disponible | no disponible | EN 6,4; ES 5,2; DE 7,6; SV 17,7 |
| Qwen3-ASR 0.6B | no disponible | subconjunto (sin noruego ni islandés en la tabla) | no disponible | no disponible | EN 5,8; ES 6,4; DE 9,0; SV 36,7 |
| Whisper small | no disponible | no disponible | no disponible | no disponible | EN 9,9; ES 7,4; DE 13,1; SV 25,5 |

En la tabla publicada, Whisper large-v3-turbo obtiene el mejor WER en español (4,7), alemán (6,9), sueco (11,0), noruego (10,6), finés (10,8) y checo (14,5), mientras que Qwen3-ASR 0.6B lidera en inglés (5,8) y Parakeet TDT 0.6B v3 en español (5,2 frente a 4,7, aunque en realidad el dato de Whisper es menor) y francés (6,9 frente a 7,2). Los datos de parámetros, licencia y disponibilidad de los modelos comparados no están en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se documenta; en modelos Whisper es un riesgo conocido en segmentos con silencio o ruido, pero la ficha no aporta datos propios.
- Idiomas: el rendimiento cae en idiomas de recursos bajos; el islandés alcanza un WER de 23,0 con solo 45 clips, y el noruego, finés, danés, sueco y checo quedan por encima del 10 %.
- Traducción: el modelo transcribe, pero no traduce a inglés; para eso la model card remite a `whisper-large-v3` o `whisper-small`.
- Licencia: MIT, sin restricciones de uso comercial documentadas en la información proporcionada.
- Dependencia del runtime: el artefacto está pensado para Kjarni; usarlo fuera de ese ecosistema requiere cargar los pesos safetensors con otra herramienta, no documentada aquí.
- Detección de idioma: sin `language` explícito, se detecta a partir de los primeros 30 segundos, lo que puede fallar en audios cortos o con varios idiomas.
- No se documentan tipos de cuantización ni requisitos mínimos de hardware verificados.
- El modelo es una redistribución sin cambios de OpenAI; la responsabilidad de calidad y mantenimiento del modelo base recae en el original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/whisper-large-v3-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Web de Kjarni: https://kjarni.ai
- Repositorio Kjarni: https://github.com/kjarni-ai/kjarni
- Instalación de Kjarni: https://github.com/kjarni-ai/kjarni#install
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Ejemplos: https://github.com/kjarni-ai/kjarni-examples
- Ejemplo Python de voz a texto: https://github.com/kjarni-ai/kjarni-examples/tree/main/python-speech-to-text
- Metodología de benchmarks WER: https://github.com/kjarni-ai/kjarni/blob/main/bench/SPEECH_WER.md
- Comparativa Whisper vs Parakeet vs Qwen3-ASR: https://kjarni.ai/blog/whisper-vs-parakeet/
- Diarización Nemotron 3: https://huggingface.co/kjarni-ai/Nemotron-3-Diarization
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Muestra jfk.wav de whisper.cpp: https://github.com/ggml-org/whisper.cpp/raw/master/samples/jfk.wav
- Paper de Whisper: https://arxiv.org/abs/2212.04356
