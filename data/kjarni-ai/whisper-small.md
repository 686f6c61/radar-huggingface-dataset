# kjarni-ai/whisper-small

## Resumen

`kjarni-ai/whisper-small` es un reempaquetado sin modificaciones del modelo `openai/whisper-small`, publicado por el usuario kjarni-ai para su uso dentro de la librería nativa Kjarni. Se trata de un modelo de reconocimiento automático del habla (ASR) de 241.734.912 parámetros, perteneciente a la familia Whisper de OpenAI, que transcribe audio en 99 idiomas y traduce cualquiera de ellos al inglés. El modelo es relevante porque permite ejecutar transcripción multilingüe de forma totalmente local y sin dependencias pesadas: Kjarni no requiere Python, PyTorch, ffmpeg ni CUDA.

La particularidad de esta publicación no reside en el modelo —los pesos son idénticos byte a byte a los del original de OpenAI en la revisión `973afd24965f72e36ca33b3055d56a652f456b4d`— sino en el ecosistema de despliegue que lo acompaña. Kjarni ofrece bindings nativos en Python, Rust, C#, C++23 y Go, además de una interfaz de línea de comandos, y utiliza Vulkan, Metal o DirectX 12 para aceleración por GPU, lo que amplía la compatibilidad a tarjetas AMD, Intel y Apple además de NVIDIA.

Con aproximadamente 970 MB de pesos y una ventana de procesamiento de audio de 30 segundos por segmento, whisper-small es el modelo más pequeño de la familia Whisper que mantiene una calidad de transcripción aceptable en la mayoría de idiomas, lo que lo convierte en la opción por defecto de Kjarni para transcripción local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parámetros totales | 241.734.912 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 segundos por segmento; audio de cualquier duración procesado en ventanas sucesivas |
| Tipos de cuantización | no disponible (el repo distribuye safetensors; la cuantización depende del runtime Kjarni) |
| Idiomas soportados | 99 idiomas, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (se omiten las copias PyTorch, TensorFlow y Flax del original) |

## Arquitectura y entrenamiento

Whisper-small es un transformer encoder-decoder entrenado por OpenAI para ASR multitarea. El encoder procesa espectrogramas mel de 30 segundos y el decoder genera tokens de texto de forma autorregresiva. El modelo realiza simultáneamente detección de idioma, transcripción y traducción al inglés según los tokens de tarea que recibe. La model card de esta publicación no aporta detalles sobre el volumen de datos de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; remite a la model card original de OpenAI y al paper arXiv:2212.04356 para esa información.

La innovación relevante en esta publicación es de infraestructura, no de modelado: el runtime Kjarni ejecuta el modelo de forma nativa sin Python, PyTorch, ffmpeg ni CUDA, lee directamente WAV, MP3, FLAC, Ogg Vorbis, M4A, MP4 y AAC, y usa Vulkan, Metal o DirectX 12 para aceleración por GPU. Además, integra el modelo de diarización Nemotron 3 Diarization para etiquetar hablantes y ofrece marcas de tiempo por palabra y salida en SRT y WebVTT.

## Capacidades

- Transcripción de voz a texto en 99 idiomas, con detección automática de idioma a partir de los primeros 30 segundos o fijación manual mediante el parámetro `language`.
- Traducción de voz en cualquiera de sus idiomas al inglés mediante `translate=True` o `--translate`.
- Marcas de tiempo a nivel de palabra con `word_timestamps=True`.
- Diarización de hablantes con `speakers=True`, apoyada en el modelo Nemotron 3 Diarization, que etiqueta quién pronuncia cada segmento y palabra.
- Generación de subtítulos en formato SRT y WebVTT mediante `--format srt`, `--format vtt` o `result.to_srt()`.
- Procesamiento de audio de cualquier duración mediante segmentación en ventanas de 30 segundos.
- Lectura de múltiples formatos de audio sin ffmpeg: WAV, MP3, FLAC, Ogg Vorbis, M4A, MP4 y AAC.
- Ejecución local sin conexión y sin runtime de Python ni PyTorch.
- Aceleración por GPU mediante Vulkan, Metal o DirectX 12, compatible con GPU NVIDIA, AMD, Intel y Apple.
- API nativa en Python, Rust, C#, C++23 y Go, además de interfaz de línea de comandos.

## Casos de uso

- Subtitulado automático de vídeo: el modelo genera SRT y WebVTT con marcas de tiempo por palabra, lo que permite producir subtítulos sincronizados para plataformas de vídeo sin depender de servicios en la nube.
- Transcripción de reuniones y entrevistas: con `speakers=True` y la diarización de Nemotron 3, se obtiene un acta con atribución de intervenciones por hablante, útil para equipos distribuidos.
- Procesamiento por lotes en servidores sin GPU NVIDIA: al usar Vulkan o Metal, se puede desplegar en infraestructura con GPU AMD, Intel o Apple, o incluso en CPU, sin necesidad de CUDA.
- Aplicaciones de escritorio y móviles embebidas: los bindings nativos en Rust, C#, C++23 y Go permiten integrar transcripción local en aplicaciones sin empaquetar un intérprete de Python ni PyTorch.
- Traducción de contenido audiovisual: con `translate=True` se convierte voz en cualquiera de los 99 idiomas al inglés, útil para localizar contenido hacia mercados anglófonos.
- Cumplimiento y privacidad de datos: al ejecutarse totalmente offline, el audio no sale del dispositivo, lo que encaja en entornos sanitarios, legales o corporativos con requisitos de confidencialidad.
- Accesibilidad: generación de transcripciones en tiempo de ejecución para personas con discapacidad auditiva en aplicaciones y webs, con soporte multilingüe amplio.
- Indexación y búsqueda de archivos de audio: transcripción de archivos de audio de cualquier duración para alimentar motores de búsqueda o sistemas de recuperación de información.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta publicación remite a la model card original de OpenAI y al paper arXiv:2212.04356 para datos de evaluación, pero no reproduce cifras concretas.

## Requisitos de hardware

- Tamaño de pesos: aproximadamente 970 MB en safetensors, según la model card.
- VRAM estimada para inferencia: no disponible de forma explícita; con 241,7 millones de parámetros, la huella es modesta y cabe holgadamente en GPU de consumo, aunque la cifra exacta depende del runtime Kjarni y del tipo de cuantización empleado.
- GPU recomendadas: cualquier GPU compatible con Vulkan, Metal o DirectX 12, incluidas NVIDIA, AMD, Intel y Apple; no se requiere CUDA.
- Cabe en GPU de consumo: sí, por el tamaño del modelo; la model card no especifica modelos concretos.
- Opciones de despliegue: runtime nativo Kjarni (CLI, Python, Rust, C#, C++23, Go); la model card no menciona vLLM, llama.cpp, Ollama ni TGI para este reempaquetado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| kjarni-ai/whisper-small | 241,7 M | 99 | apache-2.0 | safetensors | Reempaquetado de openai/whisper-small para runtime Kjarni |
| openai/whisper-small | 241,7 M | 99 | apache-2.0 | safetensors, PyTorch, TF, Flax | Modelo original de OpenAI |
| openai/whisper-base | no disponible en esta información | 99 | apache-2.0 | safetensors, PyTorch, TF, Flax | Variante menor de la familia Whisper |
| openai/whisper-medium | no disponible en esta información | 99 | apache-2.0 | safetensors, PyTorch, TF, Flax | Variante mayor de la familia Whisper |

La model card solo documenta comparaciones dentro de la familia Whisper de forma cualitativa, señalando que whisper-small es el modelo más pequeño que transcribe bien la mayoría de idiomas. No se aportan cifras de rendimiento comparativo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en esta publicación; la model card remite a la de OpenAI, que sí recoge limitaciones de sesgo y robustez del modelo original.
- Riesgo de alucinación: Whisper puede generar texto plausible en segmentos de silencio, ruido o audio de baja calidad; conviene validar la salida en producción.
- Limitaciones de contexto: el modelo procesa audio en ventanas de 30 segundos; la coherencia entre ventanas depende del runtime y puede afectar a la puntuación o a la atribución de hablantes en grabaciones largas.
- Limitaciones de idioma: aunque declara 99 idiomas, la calidad varía notablemente entre ellos; los idiomas con menos datos de entrenamiento pueden presentar tasas de error elevadas.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base original de OpenAI y del runtime Kjarni por separado.
- Dependencia del runtime: este repositorio está pensado para Kjarni; las copias PyTorch, TensorFlow y Flax del original se han omitido, por lo que no es directamente cargable con frameworks estándar sin descargar los pesos originales.
- Estado del repositorio: sin descargas ni likes en el momento de la consulta, lo que sugiere un uso incipiente y poca validación comunitaria.
- Diarización: requiere descargar adicionalmente el modelo Nemotron 3 Diarization, lo que añade peso y complejidad al despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/whisper-small
- Modelo base original: https://huggingface.co/openai/whisper-small
- Repositorio de Whisper: https://github.com/openai/whisper
- Paper: https://arxiv.org/abs/2212.04356
- Documentación de Kjarni: https://kjarni.ai
- Modelo de diarización: https://huggingface.co/kjarni-ai/Nemotron-3-Diarization
- Ejemplos ejecutables: https://github.com/kjarni-ai/kjarni-examples
- Ejemplo Python de voz a texto: https://github.com/kjarni-ai/kjarni-examples/tree/main/python-speech-to-text
- Cliente Go: https://github.com/kjarni-ai/kjarni-go
- Audio de muestra jfk.wav: https://github.com/ggml-org/whisper.cpp/raw/master/samples/jfk.wav
