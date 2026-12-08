# kjarni-ai/whisper-large-v3-turbo

## Resumen

whisper-large-v3-turbo es un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por OpenAI y redistribuido por kjarni-ai como un artefacto listo para ejecutarse en la librería nativa Kjarni. Se trata de la variante turbo de Whisper large-v3, en la que el decodificador se reduce de 32 a 4 capas y se reentrena por fine-tuning, lo que rebaja el total a 808.878.080 parámetros manteniendo una precisión cercana a la de large-v3 a varias veces su velocidad. El modelo transcribe audio en 99 idiomas y resuelve el problema de la transcripción local sin depender de Python, PyTorch, ffmpeg ni CUDA.

La relevancia de esta ficha concreta no está en el modelo (que es idéntico byte a byte al original de OpenAI en su revisión `41f01f3fe87f28c78e2fbf8b568835947dd65ed9`), sino en el empaquetado: kjarni-ai aloja únicamente los pesos en safetensors junto con los ficheros de configuración y tokenizador, eliminando las copias en PyTorch, TensorFlow y Flax. Esto permite invocarlo desde CLI, Python, Rust, C#, C++23 y Go a través de una única librería nativa.

El contexto de uso es la transcripción offline en producción: ficheros de audio de cualquier duración procesados en ventanas de 30 segundos, salida en texto, SRT y WebVTT, marcas de tiempo por palabra y diarización de hablantes opcional mediante un modelo auxiliar. Todo ello con licencia MIT y un peso de repositorio de 1,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper); decodificador reducido a 4 capas |
| Parametros totales | 808.878.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de 30 segundos (procesamiento por segmentos) |
| Tipos de cuantizacion | no disponible (el repo solo distribuye safetensors sin cuantizar) |
| Idiomas soportados | 99 idiomas, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

Whisper es un transformer encoder-decoder entrenado para ASR supervisado a gran escala sobre pares audio-transcripción multilingües. La variante large-v3-turbo parte de large-v3 y recorta el decodificador de 32 a 4 capas, seguido de un fine-tuning que recupera buena parte de la precisión perdida. El resultado son 808.878.080 parámetros con una latencia de decodificación muy inferior a la de large-v3, lo que la hace apta para transcripción de volumen alto en CPU o GPU de gama media.

La innovación principal respecto a large-v3 es, por tanto, la poda del decodificador con recuperación por fine-tuning. El modelo detecta el idioma a partir de los primeros 30 segundos de audio si no se fija manualmente, y procesa grabaciones de cualquier longitud en ventanas de 30 segundos. Esta redistribución no modifica el modelo: los pesos y ficheros de configuración son idénticos a los de OpenAI. La capa de ingeniería añadida por kjarni-ai es la librería de inferencia, que evita el runtime de Python y lee directamente safetensors, con soporte de aceleración por Vulkan, Metal o DirectX 12 en lugar de CUDA.

## Capacidades

- Transcripción de voz a texto en 99 idiomas, con detección automática de idioma en los primeros 30 segundos o fijado explícito mediante `language`.
- Procesamiento de audio de cualquier duración en ventanas de 30 segundos.
- Lectura de WAV, MP3, FLAC, Ogg Vorbis, M4A, MP4 y AAC sin ffmpeg.
- Marcas de tiempo por palabra mediante `word_timestamps=True`.
- Diarización de hablantes mediante `speakers=True`, apoyada en Nemotron 3 Diarization.
- Salida en texto plano, SRT (`--format srt`, `result.to_srt()`) y WebVTT (`--format vtt`).
- Ejecución en GPU mediante Vulkan, Metal o DirectX 12, compatible con AMD, Intel, Apple y NVIDIA sin CUDA.
- Invocación desde CLI, Python, Rust, C#, C++23 y Go a través de la librería Kjarni.
- No realiza traducción al inglés: la model card indica que responde en el idioma original y que para traducción debe usarse whisper-large-v3 o whisper-small.

## Casos de uso

- Subtitulado automático de vídeo: el modelo genera SRT y WebVTT directamente desde la CLI o desde las librerías, con marcas de tiempo por palabra, lo que permite publicar subtítulos sincronizados sin herramientas externas.
- Transcripción de reuniones y entrevistas: la diarización de hablantes etiqueta quién dice cada segmento y palabra, útil para actas y análisis posteriores de conversaciones multi-participante.
- Archivado y búsqueda de audio: transcripción por lotes de grabaciones largas en ventanas de 30 segundos para indexar contenido hablado y hacerlo consultable.
- Aplicaciones de escritorio offline: al no requerir Python, PyTorch ni ffmpeg, el modelo se integra en aplicaciones nativas en Rust, C#, C++ o Go que deban funcionar sin conexión y sin dependencias pesadas.
- Transcripción en hardware no NVIDIA: el soporte de Vulkan, Metal y DirectX 12 permite desplegar en equipos con GPU AMD, Intel o Apple, ampliando los escenarios frente a soluciones dependientes de CUDA.
- Accesibilidad en tiempo real: la baja latencia derivada del decodificador de 4 capas lo hace adecuado para generar subtítulos en directo en herramientas de accesibilidad.
- Procesamiento de audio multilingüe: con 99 idiomas y detección automática, sirve para centralizar la transcripción de contenidos en distintos idiomas en un único pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 808.878.080 parámetros en safetensors el peso es de aproximadamente 1,6 GB, por lo que la huella en memoria es reducida.
- GPU recomendadas: no se especifican modelos concretos; la model card indica compatibilidad con GPU NVIDIA, AMD, Intel y Apple mediante Vulkan, Metal o DirectX 12.
- Cabe en GPU de consumo: sí, por el tamaño reducido del modelo, aunque no se detallan modelos concretos.
- Opciones de despliegue: librería Kjarni (CLI, Python, Rust, C#, C++23, Go); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la model card solo afirma que es varias veces más rápido que large-v3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-turbo (kjarni-ai) | 808.878.080 | ventanas de 30 s | 99 | MIT | Hugging Face, librería Kjarni |
| openai/whisper-large-v3-turbo | no disponible en la informacion | ventanas de 30 s | 99 | MIT | Hugging Face (pesos originales en PyTorch, TensorFlow y Flax) |
| openai/whisper-large-v3 | no disponible en la informacion | ventanas de 30 s | 99 | MIT | Hugging Face; admite traducción al inglés |
| openai/whisper-small | no disponible en la informacion | ventanas de 30 s | 99 | MIT | Hugging Face; admite traducción al inglés |

La comparativa se limita a lo indicado en la model card: large-v3-turbo iguala aproximadamente la precisión de large-v3 con mayor velocidad, y tanto large-v3 como small soportan traducción al inglés, capacidad que turbo no ofrece.

## Limitaciones y advertencias

- El modelo no traduce al inglés: ante una petición de traducción responde en el idioma original, según advierte la model card. Para traducción deben usarse whisper-large-v3 o whisper-small.
- No se han publicado datos de sesgo, tasas de alucinación ni evaluaciones de robustez en la información disponible.
- La detección automática de idioma se basa solo en los primeros 30 segundos, lo que puede fallar en audios con cambios de idioma o habla tardía.
- El procesamiento en ventanas de 30 segundos puede introducir cortes en palabras o frases a caballo entre ventanas si no se gestionan adecuadamente.
- La licencia MIT permite uso comercial, pero no se detallan garantías ni condiciones adicionales más allá de las del modelo original de OpenAI.
- La redistribución solo incluye safetensors; no se ofrecen copias en PyTorch, TensorFlow ni Flax, lo que limita su uso fuera del ecosistema Kjarni.
- No se especifican requisitos de VRAM, latencia ni throughput concretos, lo que dificulta el dimensionamiento previo en producción.
- El repositorio tiene un volumen de descargas muy bajo (50) y ningún like, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/whisper-large-v3-turbo
- Modelo base original: https://huggingface.co/openai/whisper-large-v3-turbo
- Modelo auxiliar de diarización: https://huggingface.co/kjarni-ai/Nemotron-3-Diarization
- Documentación de Kjarni: https://kjarni.ai
- Repositorio Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Ejemplos de Kjarni: https://github.com/kjarni-ai/kjarni-examples
- Ejemplo Python de voz a texto: https://github.com/kjarni-ai/kjarni-examples/tree/main/python-speech-to-text
- Repositorio whisper.cpp (audio de muestra jfk.wav): https://github.com/ggml-org/whisper.cpp
- Paper de referencia arXiv:2212.04356
