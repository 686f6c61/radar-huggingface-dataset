# kjarni-ai/whisper-large-v3

## Resumen

Whisper large-v3 es el modelo de reconocimiento automático de voz (ASR) más grande y preciso de la familia Whisper desarrollada por OpenAI. Este repositorio concreto (`kjarni-ai/whisper-large-v3`) es un rehosting sin modificaciones de los pesos originales de `openai/whisper-large-v3`, empaquetado para su uso con la librería nativa Kjarni, que permite ejecutar el modelo localmente sin necesidad de Python, PyTorch, ffmpeg ni CUDA. El modelo base se publicó originalmente bajo licencia Apache 2.0.

El modelo resuelve dos tareas fundamentales: transcripción de voz a texto en 99 idiomas y traducción de voz de cualquiera de esos idiomas al inglés. Con 1.543 millones de parámetros, 128 bins mel y un token específico para cantonés, large-v3 representa la iteración más madura de la arquitectura encoder-decoder de Whisper, publicada en el paper "Robust Speech Recognition via Large-Scale Weak Supervision" (arXiv:2212.04356).

La relevancia de este repositorio radica en su enfoque de despliegue: los ficheros de pesos y configuración son idénticos byte a byte a los de OpenAI en la revisión `06f233fe`, pero se distribuyen únicamente en formato safetensors y con una librería que abstrae las dependencias pesadas, facilitando la integración en aplicaciones de escritorio y servidor en múltiples lenguajes (Python, Rust, C#, C++, Go) y con aceleración GPU vía Vulkan, Metal o DirectX 12.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parámetros totales | 1.543.490.560 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de audio de 30 segundos (procesamiento por segmentos) |
| Tipos de cuantización | no disponible (el repo distribuye safetensors sin cuantizar) |
| Idiomas soportados | 99 idiomas (en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Whisper large-v3 emplea una arquitectura transformer encoder-decoder diseñada específicamente para voz. El encoder procesa espectrogramas mel de 128 bins (frente a los 80 de versiones anteriores) y el decoder genera tokens de texto de forma autorregresiva. El modelo consume audio en ventanas de 30 segundos, lo que permite transcribir grabaciones de cualquier duración mediante segmentación sucesiva. La inclusión de 128 bins mel y un token dedicado a cantonés son las principales diferencias respecto a large-v2.

El entrenamiento original de Whisper se basa en supervisión débil a gran escala sobre 680.000 horas de audio multilingüe y multitarea recopiladas de internet, combinando tareas de transcripción, traducción al inglés y predicción de marcas temporales. No se documenta en la información disponible el uso de RLHF o DPO. Este repositorio concreto no modifica ni reentrena el modelo: todos los ficheros (model.safetensors, config.json, generation_config.json, preprocessor_config.json, tokenizer.json, tokenizer_config.json, vocab.json, merges.txt, added_tokens.json, special_tokens_map.json y normalizer.json) son idénticos byte a byte a los de OpenAI.

## Capacidades

- Transcripción de voz a texto en 99 idiomas, con detección automática del idioma a partir de los primeros 30 segundos de audio o fijación manual mediante el parámetro `language`.
- Traducción de voz de cualquiera de los 99 idiomas al inglés mediante `translate=True` o `--translate`.
- Generación de marcas temporales a nivel de palabra con `word_timestamps=True`.
- Diarización de hablantes con `speakers=True`, apoyada en el modelo Nemotron 3 Diarization, que etiqueta quién pronuncia cada segmento y palabra.
- Exportación de subtítulos en formato SRT y WebVTT (`--format srt`, `--format vtt`, `result.to_srt()`).
- Lectura directa de WAV, MP3, FLAC, Ogg Vorbis, M4A, MP4 y AAC sin ffmpeg.
- Procesamiento de grabaciones de cualquier duración mediante ventanas de 30 segundos.
- Ejecución en GPU mediante Vulkan, Metal o DirectX 12, compatible con GPUs AMD, Intel, Apple y NVIDIA sin CUDA.
- API nativa en Python, Rust, C#, C++23 y Go, además de interfaz de línea de comandos.
- No soporta tool calling ni razonamiento multi-paso: es un modelo exclusivamente de ASR.

## Casos de uso

- Transcripción de reuniones y actas: el modelo procesa audio de cualquier duración en ventanas de 30 segundos y genera marcas temporales por palabra, lo que permite construir actas con referencias precisas a cada intervención. La diarización integrada identifica a los participantes.
- Generación de subtítulos para vídeo: con salida directa en SRT y WebVTT, se integra en pipelines de publicación de contenido para crear subtítulos en 99 idiomas y traducirlos al inglés sin herramientas externas.
- Atención al cliente y centros de llamadas: la transcripción multilingüe con etiquetado de hablantes permite analizar conversaciones grabadas, extraer métricas y auditar calidad sin depender de servicios en la nube.
- Aplicaciones de escritorio offline: al no requerir Python, PyTorch ni CUDA, el modelo puede embeberse en aplicaciones nativas en Rust, C#, C++ o Go que transcriban audio localmente en equipos sin GPU dedicada o con GPUs integradas.
- Investigación lingüística y documentación de lenguas minoritarias: la cobertura de 99 idiomas, incluidos galés, maorí, hawaiano, occitano y sánscrito, permite transcribir y archivar grabaciones de campo en contextos con recursos limitados.
- Accesibilidad y dictado por voz: integración en herramientas de escritorio para dictado en tiempo real o transcripción de notas de voz, aprovechando la lectura nativa de formatos de audio comunes sin ffmpeg.
- Archivística y digitalización de medios: transcripción masiva de archivos de audio y vídeo históricos con traducción al inglés para hacerlos indexables y buscables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de este repositorio no incluye métricas de WER, MMLU, HumanEval ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- Tamaño del repositorio: 3,1 GB, que corresponde al peso de los safetensors sin cuantizar.
- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 1.543 millones de parámetros en fp32, los pesos ocupan aproximadamente 6,2 GB; en fp16, unos 3,1 GB. Estas cifras son estimaciones a partir del número de parámetros y no datos publicados por el autor.
- GPU recomendadas: el modelo puede ejecutarse con aceleración Vulkan, Metal o DirectX 12, por lo que funciona en GPUs NVIDIA, AMD, Intel y Apple. No requiere CUDA.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con 6-8 GB de VRAM o más en fp16, aunque el autor no publica requisitos mínimos.
- Opciones de despliegue: librería Kjarni (Python, Rust, C#, C++23, Go), CLI `kjarni transcribe`, y binarios precompilados desde el repositorio de releases. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kjarni-ai/whisper-large-v3 | 1.543 M | ventanas de 30 s | 99 | Apache 2.0 | safetensors |
| openai/whisper-large-v3 | 1.543 M | ventanas de 30 s | 99 | Apache 2.0 | safetensors, PyTorch, TF, Flax |
| openai/whisper-large-v2 | no disponible en la información | ventanas de 30 s | 99 | Apache 2.0 | múltiples |
| openai/whisper-medium | no disponible en la información | ventanas de 30 s | 99 | Apache 2.0 | múltiples |

La diferencia práctica entre este repositorio y `openai/whisper-large-v3` es el empaquetado: pesos idénticos, pero sin copias PyTorch, TensorFlow ni Flax, y con una librería nativa que elimina dependencias de Python, PyTorch, ffmpeg y CUDA. Frente a large-v2 y medium, large-v3 añade 128 bins mel y token de cantonés, aunque no se dispone de cifras de WER comparativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo hereda los sesgos de los datos de entrenamiento de Whisper, recopilados de internet, lo que puede afectar a la precisión en determinados acentos, dialectos o registros.
- Riesgo de alucinación en audio con ruido, silencios prolongados o habla muy degradada; Whisper puede generar texto plausible pero inexistente en esos tramos.
- La detección automática de idioma se basa en los primeros 30 segundos, por lo que audios con cambio de idioma o inicio ambiguo pueden clasificarse erróneamente.
- El procesamiento es por ventanas de 30 segundos, lo que puede introducir cortes en palabras si no se gestiona adecuadamente la segmentación.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de las obligaciones de atribución y aviso de licencia.
- Este repositorio no incluye las copias PyTorch, TensorFlow ni Flax de los pesos, por lo que no es directamente utilizable con frameworks que esperen esos formatos.
- La librería Kjarni es necesaria para ejecutar el modelo tal como se distribuye; no se documenta compatibilidad con otros runtimes en la información disponible.
- No se publican requisitos mínimos de hardware ni métricas de rendimiento, lo que dificulta el dimensionamiento previo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/whisper-large-v3
- Modelo base original: https://huggingface.co/openai/whisper-large-v3
- Repositorio de Whisper en GitHub: https://github.com/openai/whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Sitio de Kjarni: https://kjarni.ai
- Repositorio de Kjarni en GitHub: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Ejemplos de Kjarni: https://github.com/kjarni-ai/kjarni-examples
- Ejemplo Python de speech-to-text: https://github.com/kjarni-ai/kjarni-examples/tree/main/python-speech-to-text
- Modelo de diarización Nemotron 3: https://huggingface.co/kjarni-ai/Nemotron-3-Diarization
- Muestra de audio jfk.wav de whisper.cpp: https://github.com/ggml-org/whisper.cpp/raw/master/samples/jfk.wav
