# kjarni-ai/whisper-large-v3-turbo

## Resumen

whisper-large-v3-turbo para Kjarni es una redistribución sin modificaciones de los pesos de openai/whisper-large-v3-turbo, publicada por kjarni-ai para su uso dentro de la librería nativa Kjarni. El modelo es un sistema de reconocimiento automático del habla (ASR) de OpenAI que transcribe audio en 99 idiomas y que, en esta variante turbo, reduce el decodificador de 32 a 4 capas respecto a large-v3, quedando en 808.878.080 parámetros. El resultado es una precisión cercana a large-v3 con una velocidad de inferencia varias veces superior.

La relevancia de esta ficha concreta no está en el modelo (idéntico byte a byte al original de OpenAI en sus ficheros de pesos y configuración), sino en el empaquetado: Kjarni permite ejecutarlo localmente sin runtime de Python, sin PyTorch, sin ffmpeg y sin CUDA, a través de una única librería nativa con enlaces para Python, Rust, C#, C++, Go y CLI. El repo ocupa 1,6 GB y descarga el modelo en el primer uso.

Arquitectura transformer encoder-decoder de tipo Whisper, licencia MIT heredada de OpenAI, y un contexto de audio procesado en ventanas de 30 segundos que permite transcribir grabaciones de cualquier duración. Es una opción práctica para transcripción offline multilingüe en entornos donde no se quiere arrastrar la pila de dependencias habitual de los frameworks de deep learning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), decodificador reducido a 4 capas |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de audio de 30 segundos por segmento; grabaciones de cualquier duración |
| Tipos de cuantizacion | no disponible (el repo distribuye safetensors sin cuantizar) |
| Idiomas soportados | 99 idiomas (en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

Whisper es un transformer encoder-decoder entrenado para predicción de tokens de transcripción a partir de espectrogramas Mel de audio. La variante large-v3-turbo mantiene el encoder de large-v3 y recorta el decodificador de 32 a 4 capas, seguido de un fine-tuning posterior. Esa reducción del decodificador es la que explica el tamaño de 809 millones de parámetros frente a los 1.550 millones de large-v3, y la que aporta la mayor parte de la ganancia de velocidad con una pérdida de precisión pequeña según la documentación de OpenAI.

Los detalles de composición del dataset de entrenamiento (número de horas, mezcla de idiomas, proporción de audio con y sin etiquetas) no se recogen en la información proporcionada; la model card remite a la model card original de OpenAI y al paper arXiv:2212.04356. No se documenta en esta ficha el uso de RLHF o DPO. La innovación práctica de este empaquetado es de despliegue, no de modelado: inferencia nativa con backend Vulkan, Metal o DirectX 12 (sin CUDA), lectura directa de WAV, MP3, FLAC, Ogg Vorbis, M4A, MP4 y AAC sin ffmpeg, y salida con marcas de tiempo por palabra y diarización de hablantes mediante Nemotron 3 Diarization.

## Capacidades

- Transcripción de voz a texto en 99 idiomas, con detección automática del idioma a partir de los primeros 30 segundos o fijado manual mediante `language`.
- Procesamiento de grabaciones de cualquier duración mediante segmentación en ventanas de 30 segundos.
- Marcas de tiempo a nivel de palabra con `word_timestamps=True`.
- Diarización de hablantes con `speakers=True` (etiqueta quién dice cada segmento y cada palabra), apoyada en Nemotron 3 Diarization.
- Generación de subtítulos en formato SRT y WebVTT (`--format srt`, `--format vtt`, `result.to_srt()`).
- Lectura de audio en WAV, MP3, FLAC, Ogg Vorbis, M4A, MP4 y AAC sin ffmpeg.
- Ejecución en GPU mediante Vulkan, Metal o DirectX 12, con soporte para NVIDIA, AMD, Intel y Apple.
- API multiplataforma: CLI, Python, Rust, C#, C++23 y Go.
- No realiza traducción al inglés: la model card indica explícitamente que para traducción se use whisper-large-v3 o whisper-small.
- No dispone de tool calling, function calling, razonamiento multi-paso ni modalidad de visión o audio generativo; es un modelo puramente ASR.

## Casos de uso

- Transcripción de reuniones y entrevistas: el modelo procesa audio de cualquier duración en ventanas de 30 segundos y puede emitir SRT con marcas de tiempo por palabra, lo que facilita la revisión y la búsqueda dentro de la transcripción.
- Generación de subtítulos para vídeo: con `--format srt` o `--format vtt` se obtienen subtítulos listos para publicar en plataformas, y la diarización permite etiquetar intervenciones en contenido con varios hablantes.
- Subtitulado y transcripción offline en escritorio: al no requerir Python, PyTorch, ffmpeg ni CUDA, encaja en aplicaciones de escritorio distribuidas a usuarios finales que necesitan transcripción local sin subir audio a la nube.
- Actas y notas de reuniones en empresas con requisitos de privacidad: la inferencia local evita el envío de audio confidencial a servicios externos, y el MIT permite integrarlo en productos comerciales.
- Indexación y búsqueda de archivos de audio: la transcripción con timestamps por palabra permite construir índices de texto sobre archivos de audio y vídeo y enlazar cada resultado con su minuto exacto.
- Atención al cliente y centros de contacto: transcripción de llamadas grabadas en múltiples idiomas para análisis de calidad, cumplimiento y extracción de motivos de contacto.
- Accesibilidad: conversión de contenido hablado en texto para personas con discapacidad auditiva, con salida en formatos estándar de subtítulos.
- Investigación en lingüística y corpus: transcripción masiva de grabaciones en cualquiera de los 99 idiomas soportados, con detección automática de idioma cuando el corpus es heterogéneo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card de OpenAI y al paper arXiv:2212.04356 para datos de evaluación, pero no incluye cifras en el material proporcionado, por lo que no se reproducen números no verificados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 808,9 millones de parámetros en safetensors, el peso en precisión original ronda 1,6 GB, por lo que en FP16 se sitúa en torno a 1,6 GB y en cuantizaciones de 8 o 4 bits bajaría aproximadamente a 0,8 GB y 0,4 GB respectivamente (estimación a partir del tamaño de parámetros, no dato publicado).
- GPU recomendadas: la model card no fija modelos concretos; el backend usa Vulkan, Metal o DirectX 12, de modo que sirven GPUs NVIDIA, AMD, Intel y Apple. Para uso intensivo se esperaría hardware de gama alta tipo A100 u H100, pero no hay cifras publicadas.
- Cabe en GPU de consumo: sí, por tamaño de parámetros (menos de 1.000 millones) es esperable que quepa en GPUs de consumo actuales; no se dispone de una lista de modelos validados.
- Opciones de despliegue: librería Kjarni (CLI, Python, Rust, C#, C++23, Go). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información proporcionada; el pipeline de Hugging Face es automatic-speech-recognition.
- Latencia y throughput: no disponibles. La model card afirma velocidad varias veces superior a large-v3 por la reducción del decodificador, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/whisper-large-v3-turbo (esta ficha) | 808.878.080 | ventanas de 30 s | 99 | MIT | Hugging Face, librería Kjarni |
| openai/whisper-large-v3-turbo | 808.878.080 | ventanas de 30 s | 99 | MIT | Hugging Face, referencia byte a byte de este repo |
| openai/whisper-large-v3 | 1.550 millones (según model card de OpenAI) | ventanas de 30 s | 99 | MIT | Hugging Face; soporta traducción al inglés |
| openai/whisper-small | no disponible en la información proporcionada | ventanas de 30 s | multilingüe | MIT | Hugging Face; recomendado por la model card para traducción |

Los datos de rendimiento comparado no están disponibles en la información proporcionada. La diferencia funcional documentada es que large-v3-turbo no traduce al inglés y remite a large-v3 o small para esa tarea, mientras que su ventaja frente a large-v3 es la velocidad por el decodificador reducido.

## Limitaciones y advertencias

- No traduce al inglés: la model card advierte que, ante una petición de traducción, responde en el idioma original; para traducción hay que usar whisper-large-v3 o whisper-small.
- Riesgo de alucinación en audio con ruido, silencios largos o habla solapada; es un comportamiento conocido de la familia Whisper y no se documenta mitigación específica en este empaquetado.
- Sesgos no documentados en la información proporcionada; al ser una redistribución de los pesos de OpenAI, hereda los sesgos del modelo original, que la model card no detalla.
- La detección automática de idioma se basa en los primeros 30 segundos; en grabaciones que empiezan en un idioma distinto al dominante conviene fijar `language` explícitamente.
- El repo solo incluye safetensors; no contiene las copias PyTorch, TensorFlow ni Flax, por lo que no es utilizable con esos frameworks tal cual.
- La licencia MIT permite uso comercial, pero conviene revisar los términos de la model card original de OpenAI para entender el alcance de la redistribución.
- La diarización depende de un modelo adicional (Nemotron 3 Diarization) y añade coste computacional y una dependencia extra.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica escasa validación por parte de la comunidad.
- No se documentan cifras de latencia, throughput ni VRAM real, por lo que el dimensionamiento de producción debe medirse empíricamente.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/whisper-large-v3-turbo
- Modelo base en Hugging Face: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio de Whisper: https://github.com/openai/whisper
- Paper: https://arxiv.org/abs/2212.04356
- Documentación de Kjarni: https://kjarni.ai
- Instalador de Kjarni: https://kjarni.ai/install.sh
- Ejemplos de Kjarni: https://github.com/kjarni-ai/kjarni-examples
- Ejemplo Python de speech-to-text: https://github.com/kjarni-ai/kjarni-examples/tree/main/python-speech-to-text
- Muestra de audio jfk.wav: https://github.com/ggml-org/whisper.cpp/raw/master/samples/jfk.wav
- Modelo de diarización: https://huggingface.co/kjarni-ai/Nemotron-3-Diarization
