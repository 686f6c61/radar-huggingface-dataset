# kjarni-ai/whisper-small

## Resumen

`kjarni-ai/whisper-small` es un reempaquetado sin modificaciones de `openai/whisper-small`, el modelo de reconocimiento automático del habla (ASR) de OpenAI, publicado por kjarni-ai para su uso con la librería nativa Kjarni. El modelo resuelve transcripción de voz a texto en 99 idiomas de forma totalmente offline, sin necesidad de runtime de Python, PyTorch, ffmpeg ni CUDA.

La arquitectura es la de Whisper original: un transformer encoder-decoder entrenado sobre pares audio-texto, con 241.734.912 parámetros y pesos en formato safetensors. El repositorio ocupa aproximadamente 1,0 GB y el modelo pesa unos 970 MB, descargándose en el primer uso.

Su relevancia actual radica en la distribución: permite ejecutar ASR multilingüe de calidad razonable en entornos sin dependencias pesadas, con bindings nativos para Python, Rust, C#, C++ y Go, y aceleración por GPU vía Vulkan, Metal o DirectX 12 (incluyendo GPU de AMD, Intel y Apple, no solo NVIDIA). La licencia Apache 2.0 facilita su integración comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parámetros totales | 241.734.912 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 segundos (procesamiento por segmentos) |
| Tipos de cuantización | no disponible (pesos safetensors; el runtime Kjarni puede aplicar cuantización, no especificada) |
| Idiomas soportados | 99 idiomas, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es exactamente `openai/whisper-small` sin cambios en pesos ni arquitectura. Whisper emplea un transformer encoder-decoder: el encoder procesa espectrogramas Mel de audio en ventanas de 30 segundos y el decoder genera tokens de texto de forma autorregresiva. El modelo soporta detección automática de idioma a partir de los primeros 30 segundos de audio, o fijado explícito mediante el parámetro `language`.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, número de tokens, composición ni si se aplicó RLHF o DPO. La model card referencia el paper arXiv:2212.04356 (Radford et al., 2022) como base técnica. La innovación destacable de este repositorio no está en el modelo sino en el runtime: Kjarni ejecuta la inferencia de forma nativa sin PyTorch ni ffmpeg, con soporte de GPU mediante Vulkan, Metal y DirectX 12, y añade funcionalidades como timestamps por palabra, diarización de hablantes (con Nemotron 3 Diarization) y salida en SRT y WebVTT.

## Capacidades

- Transcripción de voz a texto en 99 idiomas, con detección automática de idioma o fijado manual.
- Traducción de voz a inglés desde cualquiera de los idiomas soportados (`translate=True` o `--translate`).
- Procesamiento de grabaciones de cualquier duración mediante segmentación en ventanas de 30 segundos.
- Lectura nativa de WAV, MP3, FLAC, Ogg Vorbis, M4A, MP4 y AAC sin ffmpeg.
- Timestamps por palabra (`word_timestamps=True`).
- Diarización de hablantes (`speakers=True`), etiquetando quién dice cada segmento y palabra.
- Exportación a SRT y WebVTT (`--format srt`, `--format vtt`, `result.to_srt()`).
- Ejecución en GPU sin CUDA: Vulkan, Metal o DirectX 12 (NVIDIA, AMD, Intel y Apple).
- API nativa en Python, Rust, C#, C++23 y Go, además de CLI.
- Funcionamiento completamente offline tras la descarga inicial.

## Casos de uso

- Subtitulado automático de vídeo y audio: el modelo genera archivos SRT y WebVTT con timestamps por palabra, adecuado para pipelines de publicación de contenido en múltiples idiomas sin depender de servicios en la nube.
- Transcripción de reuniones y llamadas: con segmentación en ventanas de 30 segundos y diarización de hablantes, permite obtener actas con atribución de intervenciones en entornos corporativos con requisitos de privacidad (procesamiento local).
- Atención al cliente basada en voz: integración en aplicaciones de escritorio o servidores sin Python para convertir consultas de voz en texto antes de pasarlas a un sistema de tickets o chatbot, con soporte de 99 idiomas.
- Indexación y búsqueda de archivos de audio: transcripción masiva offline de grabaciones de podcast, entrevistas o archivos históricos para construir índices de texto buscables.
- Accesibilidad en aplicaciones: generación de subtítulos en tiempo casi real para vídeos y videollamadas en aplicaciones nativas (Rust, C++, C# o Go) sin añadir dependencias de Python o PyTorch.
- Traducción de contenido hablado a inglés: uso de `translate=True` para convertir discurso en cualquiera de los 99 idiomas a texto en inglés, útil en flujos de documentación o análisis de contenido extranjero.
- Procesamiento en el borde (edge): despliegue en dispositivos con GPU integrada (Intel, AMD, Apple) gracias al backend Vulkan/Metal/DirectX 12 sin CUDA, para asistentes de voz locales en kioscos o dispositivos empotrados.
- Anotación de datasets de voz: generación de transcripciones y timestamps por palabra en pipelines de investigación, con ejecución local para cumplir con restricciones de datos.

## Benchmarks y rendimiento

Word error rate (%) en FLEURS, 200 clips por idioma, con el idioma indicado al modelo y normalización estándar de Whisper, todo ejecutado a través de Kjarni:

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

Una celda vacía en la fuente indica un idioma que el modelo no acepta. La metodología completa está en `bench/SPEECH_WER.md` del repositorio Kjarni. No se han publicado datos de velocidad o throughput en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa unos 970 MB en safetensors; en inferencia con precisión nativa se estima en torno a 1-2 GB de memoria, aunque no se especifica en la documentación disponible.
- GPU recomendadas: no se indican modelos concretos en la información proporcionada. El soporte GPU es genérico mediante Vulkan, Metal o DirectX 12, lo que cubre GPU NVIDIA, AMD, Intel y Apple.
- Cabe en GPU consumer: sí, por tamaño (menos de 1 GB de pesos) es apto para GPU de gama media y baja, aunque no se detallan modelos concretos.
- Opciones de despliegue: runtime nativo Kjarni (CLI, Python, Rust, C#, C++23, Go). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | Licencia | WER medio (FLEURS, idiomas comunes) | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/whisper-small | 241,7 M | Ventanas de 30 s | Apache 2.0 | 9,9 (en), 7,4 (es), 13,1 (de), 15,8 (fr) | Hugging Face + runtime Kjarni |
| Whisper large-v3-turbo | no disponible | Ventanas de 30 s | no disponible | 6,3 (en), 4,7 (es), 6,9 (de), 7,2 (fr) | runtime Kjarni |
| Parakeet TDT 0.6B v3 | 0,6 B | no disponible | no disponible | 6,4 (en), 5,2 (es), 7,6 (de), 6,9 (fr) | runtime Kjarni |
| Qwen3-ASR 0.6B | 0,6 B | no disponible | no disponible | 5,8 (en), 6,4 (es), 9,0 (de), 9,7 (fr) | runtime Kjarni |

En los idiomas de alto recurso (inglés, español, alemán, francés), whisper-small obtiene WER entre 7,4 y 15,8 puntos, claramente por detrás de whisper-large-v3-turbo, Parakeet y Qwen3-ASR, a cambio de un tamaño menor. En idiomas de menor recurso (danés, sueco, finés, checo, islandés), la brecha es muy amplia: whisper-small alcanza 79,3 en islandés frente a 23,0 de large-v3-turbo. Parakeet y Qwen3-ASR no cubren varios de esos idiomas.

## Limitaciones y advertencias

- Precisión inferior a modelos más grandes: el WER en inglés (9,9) y en idiomas europeos es notablemente peor que el de whisper-large-v3-turbo, Parakeet o Qwen3-ASR; el modelo es adecuado para aplicaciones donde el coste computacional o el tamaño importan más que la calidad máxima.
- Rendimiento muy degradado en idiomas de baja representación: 79,3 de WER en islandés, 44,2 en checo, 38,7 en danés. No es recomendable para transcripción de calidad en esos idiomas.
- Riesgo de alucinación en audio: como todos los modelos Whisper, puede generar texto inventado ante silencios, ruido o audio musical; no se documenta en la ficha un mecanismo de mitigación.
- Sesgos: no se documentan sesgos específicos en la información disponible, pero al ser un modelo de OpenAI sin modificaciones, hereda los sesgos del entrenamiento original.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, siempre que se respeten las condiciones de atribución de la licencia.
- Dependencia del runtime Kjarni: aunque los pesos son safetensors y el modelo base es estándar, las funcionalidades descritas (diarización, timestamps, backend GPU sin CUDA) dependen de la librería Kjarni; no se documenta compatibilidad con otros runtimes.
- Ventana de audio de 30 segundos: los audios largos se procesan por segmentos, lo que puede introducir cortes en palabras o pérdida de contexto entre ventanas.
- No se dispone de información sobre cuantización, latencia ni throughput, lo que dificulta la planificación de capacidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/whisper-small
- Modelo base: https://huggingface.co/openai/whisper-small
- Paper Whisper (arXiv:2212.04356): https://arxiv.org/abs/2212.04356
- Guía de uso: https://kjarni.ai/blog/speech-to-text-python/
- Documentación Kjarni: https://kjarni.ai
- Comparativa Whisper vs Parakeet vs Qwen3-ASR: https://kjarni.ai/blog/whisper-vs-parakeet/
- Metodología de benchmarks: https://github.com/kjarni-ai/kjarni/blob/main/bench/SPEECH_WER.md
- Repositorio Kjarni: https://github.com/kjarni-ai/kjarni
- Ejemplos: https://github.com/kjarni-ai/kjarni-examples
- Diarización Nemotron 3: https://huggingface.co/kjarni-ai/Nemotron-3-Diarization
- Muestra de audio jfk.wav: https://github.com/ggml-org/whisper.cpp/raw/master/samples/jfk.wav
