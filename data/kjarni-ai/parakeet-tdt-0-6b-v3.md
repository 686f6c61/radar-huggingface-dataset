# kjarni-ai/parakeet-tdt-0.6b-v3

## Resumen

Parakeet TDT 0.6B v3 es un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por NVIDIA y redistribuido por kjarni-ai como paquete listo para ejecutar con la librería nativa Kjarni. Emplea una arquitectura FastConformer con decodificación TDT (Token-and-Duration Transducer) y cuenta con 627.057.286 parámetros, lo que lo sitúa en la gama de 0,6B orientada a inferencia local en CPU sin dependencias de PyTorch, NeMo, Python ni ffmpeg.

El modelo transcribe voz en 25 idiomas europeos (entre ellos español, inglés, francés, alemán, italiano, portugués, ruso y ucraniano) con puntuación, mayúsculas y marcas temporales por palabra. Su relevancia radica en que ofrece una alternativa ligera y rápida a Whisper large-v3-turbo en entornos de CPU: en una prueba con un Intel Core i7-13700 transcribió 1 minuto y 55 segundos de audio en 6,8 segundos (incluida la carga del modelo), frente a 37,6 segundos de Whisper large-v3-turbo.

La distribución está publicada bajo licencia CC-BY-4.0 en el Hub de Hugging Face, con un tamaño de repositorio de 2,5 GB y soporte de despliegue mediante binding nativo en Python, Rust, C#, C++ y Go, así como interfaz de línea de comandos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token-and-Duration Transducer) |
| Parametros totales | 627.057.286 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (transcribe grabaciones de cualquier duración según la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 25: inglés, español, francés, alemán, búlgaro, croata, checo, danés, neerlandés, estonio, finés, griego, húngaro, italiano, letón, lituano, maltés, polaco, portugués, rumano, eslovaco, esloveno, sueco, ruso y ucraniano |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (tamaño del repo: 2,5 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Parakeet TDT de NVIDIA: un codificador FastConformer combinado con un decodificador de tipo transducer que predice simultáneamente tokens y duraciones, lo que permite emitir marcas temporales por palabra directamente desde el paso de decodificación. El modelo base declarado es `nvidia/parakeet-tdt-0.6b-v3`, sobre el que kjarni-ai ha realizado un fine-tuning/redistribución para su integración con la librería Kjarni.

La versión distribuida por kjarni-ai se ha validado frente a la implementación `ParakeetForTDT` de transformers: las características log-mel coinciden, el codificador presenta una diferencia máxima de 3,3e-6 y se obtienen los mismos tokens y duraciones en cada paso de decodificación (en una grabación de 2 minutos ambos producen las mismas 281 palabras). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de RLHF/DPO en la model card proporcionada.

## Capacidades

- Reconocimiento automático del habla en 25 idiomas europeos, con detección automática del idioma aunque no lo reporta explícitamente (el campo de idioma devuelve `und` salvo que se indique uno concreto).
- Generación de transcripciones con puntuación y mayúsculas.
- Marcas temporales por palabra (`word_timestamps=True`), calculadas a partir del fotograma en que el decodificador emite cada token.
- Exportación directa a SRT y WebVTT mediante `--format srt`, `--format vtt` o `result.to_srt()`.
- Diarización de hablantes opcional (`speakers=True`) usando Nemotron 3 Diarization.
- Transcripción en streaming mediante `transcriber.live(...)`.
- Lectura de WAV, MP3, FLAC, Ogg, Opus, M4A, MP4, AAC y WebM sin ffmpeg.
- No soporta traducción ni acepta prompts (la model card recomienda Whisper para esos casos).
- No soporta tool calling ni razonamiento multi-step (es un modelo exclusivamente de ASR).

## Casos de uso

- Subtitulado y transcripción de vídeo: generación de ficheros SRT/VTT con marcas temporales por palabra y puntuación, integrándose en pipelines de postproducción sin necesidad de ffmpeg ni runtime de Python.
- Actas y notas de reuniones: transcripción de grabaciones de cualquier duración con identificación de hablantes mediante diarización, útil para separar intervenciones en reuniones multiparte.
- Atención al cliente telefónica: procesamiento de llamadas grabadas en varios idiomas europeos con marcas temporales que permiten indexar segmentos concretos para control de calidad.
- Sistemas de accesibilidad en tiempo real: transcripción en streaming con `transcriber.live(...)` para subtitulado en directo de conferencias o clases, ejecutándose en CPU sin GPU dedicada.
- Búsqueda y archivado de audio: conversión masiva de archivos de audio a texto indexable en 25 idiomas, aprovechando el rendimiento en CPU (6,8 s para ~2 minutos de audio en un i7-13700).
- Aplicaciones de escritorio y embebidas: integración vía bindings nativos en C++, Rust, C# o Go, sin dependencias de Python, para productos que necesiten ASR local sin conexión a la nube.
- Investigación y evaluación comparativa: caso de uso como referencia para comparar resultados WER frente a Whisper y Qwen3-ASR en un mismo framework (Kjarni) con normalización uniforme.

## Benchmarks y rendimiento

Resultados de WER (word error rate) sobre FLEURS, 200 clips por idioma, con el idioma indicado al modelo y normalización estándar de Whisper, todos ejecutados a través de Kjarni:

| Idioma | Parakeet TDT 0.6B v3 | Qwen3-ASR 0.6B | Whisper large-v3-turbo | Whisper small |
|---|---|---|---|---|
| Inglés | 6,4 | 5,8 | 6,3 | 9,9 |
| Francés | 6,9 | 9,7 | 7,2 | 15,8 |
| Alemán | 7,6 | 9,0 | 6,9 | 13,1 |
| Español | 5,2 | 6,4 | 4,7 | 7,4 |
| Danés | 20,1 | 39,3 | 15,1 | 38,7 |
| Sueco | 17,7 | 36,7 | 11,0 | 25,5 |
| Finés | 15,5 | 50,7 | 10,8 | 29,8 |
| Checo | 14,5 | 47,3 | 14,5 | 44,2 |

En rendimiento de inferencia, en un Intel Core i7-13700 se transcribió una grabación de 1 minuto 55 segundos en 6,8 segundos (carga del modelo incluida), frente a 37,6 segundos con whisper-large-v3-turbo.

## Requisitos de hardware

- El modelo ocupa aproximadamente 2,4 GB en disco e incluye todos los pesos en safetensors.
- La model card indica que en Kjarni el modelo se ejecuta en CPU; el flag `--gpu` todavía no está soportado para este modelo.
- VRAM estimada: no aplica en el modo actual (CPU); no se proporcionan requisitos de VRAM para inferencia en GPU.
- Rendimiento medido: 1 minuto 55 segundos de audio transcritos en 6,8 segundos en un Intel Core i7-13700, incluyendo la carga del modelo.
- Opciones de despliegue: librería nativa Kjarni (0.9.5 o superior) con bindings en Python, Rust, C#, C++ y Go, además de CLI (`kjarni transcribe -m parakeet`). No se mencionan opciones vLLM, llama.cpp, Ollama o TGI.
- La descarga del modelo se produce automáticamente en el primer uso.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | WER español (FLEURS) | Disponibilidad |
|---|---|---|---|---|---|
| Parakeet TDT 0.6B v3 (Kjarni) | 627 millones | 25 europeos | CC-BY-4.0 | 5,2 | Hugging Face (kjarni-ai) |
| Qwen3-ASR 0.6B | 0,6B | No disponible | No disponible | 6,4 | Ejecutado vía Kjarni en la comparativa |
| Whisper large-v3-turbo | No disponible en la información facilitada | Multilingüe (amplio) | No disponible | 4,7 | Referencia ampliamente usada |
| Whisper small | No disponible en la información facilitada | Multilingüe | No disponible | 7,4 | Referencia ampliamente usada |

La comparativa arroja ventajas de Parakeet TDT 0.6B v3 sobre Qwen3-ASR 0.6B en todos los idiomas listados (especialmente en danés, finés y checo, donde la diferencia supera los 20 puntos de WER), mientras que Whisper large-v3-turbo obtiene WER inferiores en la mayoría de idiomas pero con un tiempo de ejecución notablemente superior en CPU (37,6 s frente a 6,8 s para ~2 minutos de audio). Frente a Whisper small, Parakeet es consistentemente mejor en todos los idiomas evaluados.

## Limitaciones y advertencias

- El modelo no traduce: solo transcribe en el idioma hablado. Para traducción hay que usar Whisper u otro modelo.
- No acepta prompts de texto, por lo que no se puede guiar el vocabulario ni el contexto.
- No informa del idioma detectado: el campo `language` devuelve `und` salvo que se especifique manualmente; un idioma fuera de la lista de 25 es rechazado.
- No soporta GPU en la versión de Kjarni actual (`--gpu` no está habilitado), lo que limita el rendimiento en entornos con GPU disponibles.
- Rendimiento notablemente inferior en idiomas nórdicos y eslavos (danés 20,1; sueco 17,7; finés 15,5; checo 14,5 de WER) frente a inglés, francés, alemán y español (5-8 de WER).
- La model card no documenta sesgos demográficos ni comportamiento en audio con ruido, acentos marcados, solapamiento de hablantes o música de fondo.
- No se dispone de información sobre cuantización ni sobre el proceso de entrenamiento (tokens, dataset, RLHF/DPO), lo que limita la evaluación reproductiva.
- La licencia CC-BY-4.0 exige atribución en usos derivados y comerciales; no impone restricciones adicionales más allá de la atribución, pero conviene revisar los términos del modelo base de NVIDIA (`nvidia/parakeet-tdt-0.6b-v3`) por si existen cláusulas adicionales no recogidas en la información proporcionada.
- El repositorio tiene solo 45 descargas y 0 likes en el momento de redactar esta ficha, lo que implica una validación de la comunidad todavía limitada.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/parakeet-tdt-0.6b-v3
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Sitio de Kjarni: https://kjarni.ai
- Repositorio GitHub: https://github.com/kjarni-ai/kjarni
- Instalación y pasos por plataforma: https://github.com/kjarni-ai/kjarni#install
- Releases (headers y librerías para C++): https://github.com/kjarni-ai/kjarni/releases/latest
- Repositorio de benchmarks: https://github.com/kjarni-ai/kjarni/blob/main/bench/SPEECH_WER.md
- Blog comparativa: https://kjarni.ai/blog/whisper-vs-parakeet/
- Blog guía en Python: https://kjarni.ai/blog/parakeet-python-without-nemo/
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Modelo diarización: https://huggingface.co/kjarni-ai/Nemotron-3-Diarization
- Binding Go: https://github.com/kjarni-ai/kjarni-go
- Audio de ejemplo: https://github.com/ggml-org/whisper.cpp/raw/master/samples/jfk.wav
