# kjarni-ai/whisper-large-v3

## Resumen

`kjarni-ai/whisper-large-v3` es una réplica sin modificaciones de `openai/whisper-large-v3`, el modelo de reconocimiento automático del habla (ASR) más grande de la familia Whisper de OpenAI. Lo publica el proyecto Kjarni para ejecutarlo localmente desde su librería nativa, sin necesidad de Python, PyTorch, ffmpeg ni CUDA. Los pesos son idénticos byte a byte a los originales de OpenAI en la revisión `06f233fe06e710322aca913c1bc4249a0d71fce1`; solo se han omitido las copias en PyTorch, TensorFlow y Flax, y se ha sustituido la model card.

El modelo tiene 1.543.490.560 parámetros (aproximadamente 1,55 mil millones) y un tamaño de repositorio de 3,1 GB. Realiza transcripción en 99 idiomas y traducción de cualquiera de ellos al inglés. Su relevancia actual radica en que permite integrar ASR de alta precisión en aplicaciones de escritorio, servidores o entornos sin GPU NVIDIA mediante una única librería nativa con bindings para Python, Rust, C#, C++, Go y línea de comandos.

La arquitectura es la de Whisper: un transformer encoder-decoder entrenado para tareas de secuencia a secuencia sobre audio. El modelo se distribuye bajo licencia Apache 2.0 y en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 1.543.490.560 (~1,55 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 segundos; grabaciones de cualquier duración se transcriben por ventanas sucesivas |
| Tipos de cuantizacion | No disponible (el repositorio contiene safetensors; la cuantización depende de la librería de despliegue) |
| Idiomas soportados | 99 idiomas (en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de tipo Whisper, con 128 bins mel como representación de entrada de audio y un token específico para cantonés. La arquitectura procesa el audio en ventanas de 30 segundos y genera texto autorregresivamente. El modelo base es `openai/whisper-large-v3`, entrenado por OpenAI; los detalles de composición del dataset, número de tokens de entrenamiento y si hubo RLHF o DPO no están disponibles en la información proporcionada.

La innovación destacable de esta publicación no está en el modelo (que es idéntico al original) sino en el runtime: la librería Kjarni lee directamente el archivo safetensors y ofrece transcripción offline sin PyTorch, ffmpeg ni CUDA. Soporta aceleración por GPU mediante Vulkan, Metal o DirectX 12, lo que permite usar GPUs de AMD, Intel y Apple además de NVIDIA. Incluye detección automática de idioma a partir de los primeros 30 segundos, marcas de tiempo por palabra, diarización de hablantes (mediante Nemotron 3 Diarization) y salida en SRT y WebVTT.

## Capacidades

- Transcripción de voz a texto en 99 idiomas con detección automática de idioma o fijación manual (`language="de"`).
- Traducción de voz en cualquiera de los 99 idiomas al inglés (`translate=True`).
- Procesamiento de grabaciones de cualquier duración mediante ventanas de 30 segundos.
- Lectura de WAV, MP3, FLAC, Ogg Vorbis, M4A, MP4 y AAC sin ffmpeg.
- Marcas de tiempo por palabra (`word_timestamps=True`).
- Diarización de hablantes (`speakers=True`) con etiquetado de segmentos y palabras.
- Generación de subtítulos en SRT y WebVTT (`--format srt`, `--format vtt`, `result.to_srt()`).
- Ejecución offline sin dependencias de Python, PyTorch, ffmpeg ni CUDA.
- Aceleración por GPU con Vulkan, Metal o DirectX 12 (AMD, Intel, Apple y NVIDIA).
- Integración mediante CLI, Python, Rust, C#, C++23 y Go.

## Casos de uso

- Subtitulado automático de vídeo y audio: el modelo genera SRT y WebVTT directamente desde la CLI o la API, con marcas de tiempo por palabra, lo que permite producir subtítulos sincronizados para plataformas de vídeo sin ffmpeg ni dependencias externas.
- Transcripción de reuniones y entrevistas: con ventanas de 30 segundos y soporte para grabaciones de cualquier duración, puede transcribir reuniones largas y, con `speakers=True`, etiquetar quién habla en cada segmento.
- Atención al cliente y análisis de llamadas: la transcripción en 99 idiomas y la diarización permiten procesar grabaciones de call centers para extraer texto, identificar interlocutores y alimentar sistemas de análisis de calidad.
- Aplicaciones de escritorio offline: al no requerir Python, PyTorch ni CUDA, se puede integrar en aplicaciones nativas en Rust, C#, C++ o Go que transcriban audio localmente sin enviar datos a la nube.
- Traducción de contenido audiovisual al inglés: con `translate=True`, el modelo convierte voz en cualquiera de sus 99 idiomas directamente a texto en inglés, útil para doblaje, documentación o accesibilidad.
- Accesibilidad y dictado: transcripción en tiempo real o diferida de notas de voz y dictados en múltiples idiomas, con detección automática del idioma a partir de los primeros 30 segundos.
- Procesamiento por lotes en servidores sin GPU NVIDIA: la aceleración por Vulkan, Metal o DirectX 12 permite desplegar transcripción en infraestructura con GPUs de AMD, Intel o Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 3,1 GB en safetensors; el consumo real dependerá de la cuantización y del runtime.
- GPU recomendadas: no disponible. La librería Kjarni soporta aceleración por Vulkan, Metal o DirectX 12, por lo que funciona con GPUs de NVIDIA, AMD, Intel y Apple.
- Cabe en GPU consumer: no disponible como dato explícito; el modelo pesa 3,1 GB en safetensors y la ejecución en GPU es opcional (`--gpu` o `device="gpu"`).
- Opciones de despliegue: librería Kjarni (CLI, Python, Rust, C#, C++23, Go). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/whisper-large-v3 | ~1,55 B | Ventanas de 30 s | 99 | Apache 2.0 | Hugging Face, runtime Kjarni |
| openai/whisper-large-v3 | ~1,55 B | Ventanas de 30 s | 99 | Apache 2.0 | Hugging Face, PyTorch/TF/Flax |
| whisper-large-v2 | No disponible | Ventanas de 30 s | No disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a los datos disponibles: este modelo es byte a byte idéntico a `openai/whisper-large-v3` en pesos y configuración, y se diferencia únicamente en el runtime de ejecución (Kjarni frente a PyTorch/TensorFlow/Flax). No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible en la información proporcionada; se trata de un modelo ASR, no de un modelo generativo de texto libre.
- Limitaciones de contexto o idioma: el audio se procesa en ventanas de 30 segundos; la detección automática de idioma se basa en los primeros 30 segundos, por lo que puede fallar en grabaciones con cambios de idioma o audio inicial ambiguo.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución y sin garantías.
- Caveats para producción: el modelo es idéntico al original de OpenAI y no incluye mejoras propias; la calidad depende del runtime Kjarni. La cuantización y el consumo de VRAM no están documentados en la información disponible. La diarización requiere el modelo adicional Nemotron 3 Diarization.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/whisper-large-v3
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Guía de Whisper en Python offline: https://kjarni.ai/blog/speech-to-text-python/
- Documentación de Kjarni: https://kjarni.ai
- Repositorio Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Ejemplos de Kjarni: https://github.com/kjarni-ai/kjarni-examples
- Ejemplo Python speech-to-text: https://github.com/kjarni-ai/kjarni-examples/tree/main/python-speech-to-text
- Modelo de diarización: https://huggingface.co/kjarni-ai/Nemotron-3-Diarization
- Paper Whisper (arXiv:2212.04356): https://arxiv.org/abs/2212.04356
- Muestra jfk.wav de whisper.cpp: https://github.com/ggml-org/whisper.cpp/raw/master/samples/jfk.wav
