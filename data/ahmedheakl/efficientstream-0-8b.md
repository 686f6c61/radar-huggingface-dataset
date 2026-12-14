# ahmedheakl/EfficientStream-0.8B

## Resumen

EfficientStream-0.8B es un modelo de lenguaje y vision especializado en la comprension de video en streaming en tiempo real, desarrollado por Ahmed Heakl y colaboradores (con la participacion de Fahad Shahbaz Khan y Salman Khan, entre otros). Se construye mediante fine-tuning sobre Qwen3.5-0.8B y su proposito es procesar flujos de video continuos manteniendo la latencia baja, la memoria del contexto pasado y la capacidad de responder de forma proactiva solo cuando ocurre un evento relevante.

El modelo aborda un problema concreto: los grandes modelos de video tradicionales reconstruyen el contexto en cada fotograma y no estan disenados para consumir video en directo durante periodos largos en dispositivos con recursos limitados. EfficientStream resuelve esto mediante cache de contexto, almacenamiento unico de cada fragmento de video y un entrenamiento orientado a emitir una respuesta por evento. La variante de 0.8B es la pensada para telefono: segun el autor, en un iPhone 17 Pro transmite video en directo durante una hora consumiendo el 8 % de la bateria, con un tiempo hasta el primer token de 0,12 s.

Con 852.985.920 parametros, licencia MIT y un tamano de repositorio de 1,7 GB, es un modelo ligero y desplegable en hardware de consumo, lo que lo hace relevante para aplicaciones de asistencia visual en movilidad, vigilancia ligera o accesibilidad en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base Qwen3.5-0.8B) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de despliegue con vLLM `--max-model-len 32768`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se puede cuantizar con herramientas estandar, pero el autor no publica variantes) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

EfficientStream-0.8B parte de Qwen3.5-0.8B, un transformer multimodal que acepta entradas de imagen y texto y, en este caso, se extiende a video-text-to-text. El modelo incorpora un diseno de streaming que cachea el contexto en lugar de reconstruirlo en cada paso, almacena cada fragmento de video una sola vez y emplea una memoria KV que puede residir en disco. El entrenamiento esta orientado a la respuesta proactiva: el modelo aprende a emitir una unica respuesta por evento detectado, en lugar de generar texto de forma continua.

El pipeline declarado es `video-text-to-text` y la libreria es `transformers` (se requiere version >= 5.14 junto con `torchcodec` y `accelerate`). El autor no detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es el bucle de streaming en vivo (contexto cacheado, memoria KV en disco y alertas proactivas), implementado en el repositorio de codigo y no en el checkpoint en si.

## Capacidades

- Comprension de video en streaming en tiempo real, con procesamiento de fotogramas a un fps configurable.
- Respuesta proactiva: emite una respuesta cuando detecta un evento, sin necesidad de pregunta explicita.
- Memoria de contexto a largo plazo: recuerda lo visto tiempo atras gracias al cache de contexto y la memoria KV.
- Generacion de texto y respuesta a preguntas sobre el contenido del video.
- Procesamiento de video completo (offline) mediante `AutoModelForImageTextToText` o servidor vLLM compatible con la API de OpenAI.
- Entrada multimodal imagen-texto y video-texto.
- Capacidad de ejecucion en dispositivos moviles (iPhone 17 Pro segun el autor) y en GPU de servidor.
- Soporte de integracion con vLLM >= 0.19.1 para servir el modelo con la API de OpenAI.
- No se documentan capacidades de tool calling, function calling, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Asistencia visual en movilidad: el modelo puede procesar la camara del telefono en directo y describir o alertar sobre lo que ocurre, gracias a su bajo consumo (8 % de bateria por hora en un iPhone 17 Pro) y su TTFT de 0,12 s.
- Accesibilidad para personas con discapacidad visual: narracion proactiva de eventos relevantes del entorno captado por la camara, emitendo una respuesta por evento en lugar de un flujo continuo de texto.
- Vigilancia ligera y deteccion de eventos: analisis de un flujo de camara para identificar situaciones concretas y generar alertas, apoyandose en la memoria de contexto para no repetir avisos ya emitidos.
- Analisis de video offline en pipelines: uso del checkpoint con Transformers o vLLM para responder preguntas sobre clips completos (`fps=1`), integrable en procesos batch de revision de contenido.
- Asistencia en directo para formacion o soporte remoto: el modelo puede seguir una sesion de video y responder preguntas sobre lo mostrado, con capacidad de recordar fragmentos anteriores de la sesion.
- Robotica y agentes embebidos: al ser un modelo de 0,8B desplegable en hardware limitado, puede integrarse en sistemas que necesitan percepcion visual continua con latencia baja (0,85 s de latencia media por respuesta en AMD MI210).
- Moderacion de streams en vivo: deteccion proactiva de eventos en emisiones y generacion de avisos puntuales, con la ventaja de que el modelo solo habla cuando debe.

## Benchmarks y rendimiento

Percepcion y memoria (precision, %):

| Modelo | OVO-Bench | StreamingBench | StreamBench | ODV-Bench | TwinPast | Media |
|---|---|---|---|---|---|---|
| EfficientStream-4B | 72,6 | 87,3 | 55,6 | 76,5 | 60,0 | 70,4 |
| EfficientStream-2B | 66,5 | 84,1 | 54,8 | 64,5 | 57,3 | 65,4 |
| EfficientStream-0.8B | 63,4 | 79,8 | 53,3 | 55,3 | 53,6 | 61,1 |
| OneStreamer-4B | 72,2 | 86,8 | 51,9 | 71,3 | 55,4 | 67,5 |

Respuesta proactiva (%) y latencia:

| Modelo | OVO-Timing | OmniMMI-PA | ProactiveVQA | LiveProBench | Media | Latencia (s) |
|---|---|---|---|---|---|---|
| EfficientStream-4B | 47,6 | 61,5 | 46,1 | 61,7 | 54,2 | 1,64 |
| EfficientStream-2B | 35,4 | 60,0 | 43,3 | 50,1 | 47,2 | 0,97 |
| EfficientStream-0.8B | 26,4 | 50,0 | 40,0 | 44,2 | 40,2 | 0,85 |
| OneStreamer-4B | 40,1 | 49,5 | 47,5 | 58,9 | 49,0 | 9,02 |

La latencia se mide desde la pregunta hasta el final de la respuesta en una AMD MI210. Las tablas completas estan en el paper.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB en safetensors a precision completa (tamano del repositorio); en cuantizacion de 8 bits o 4 bits cabria en torno a 1 GB o menos, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM para el checkpoint sin cuantizar; el autor reporta mediciones en AMD MI210 y ejecucion en iPhone 17 Pro.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores, dado el reducido tamano del modelo.
- Opciones de despliegue: Transformers (>= 5.14 con torchcodec y accelerate), vLLM (>= 0.19.1) con soporte de la API de OpenAI, y el bucle de streaming en vivo del repositorio de codigo (carga desde `$ES_MODELS/efficientstream-0.8b`).
- Latencia y throughput: TTFT de 0,12 s y 0,85 s de latencia media por respuesta en AMD MI210; consumo del 8 % de bateria por hora de streaming en iPhone 17 Pro. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media benchmarks (percepcion / proactiva) | Latencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EfficientStream-0.8B | 0,85B | 32.768 | 61,1 / 40,2 | 0,85 s | MIT | Hugging Face |
| EfficientStream-2B | ~2B | no disponible | 65,4 / 47,2 | 0,97 s | MIT (segun familia) | Hugging Face |
| EfficientStream-4B | ~4B | no disponible | 70,4 / 54,2 | 1,64 s | MIT (segun familia) | Hugging Face |
| OneStreamer-4B | 4B | no disponible | 67,5 / 49,0 | 9,02 s | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo es la variante mas pequena de la familia y obtiene los peores resultados en todos los benchmarks frente a las versiones 2B y 4B; en tareas de timing proactivo (OVO-Timing, 26,4 %) la brecha es notable.
- No se documentan los idiomas soportados; el comportamiento multilingue es incierto y probablemente herede las limitaciones de Qwen3.5-0.8B.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano, especialmente en descripciones de escenas ambiguas o con poca luz.
- El rendimiento en streaming en vivo depende del bucle de codigo del repositorio, no solo del checkpoint; usarlo con Transformers o vLLM procesa clips completos, no el modo proactivo.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-0.8B.
- Los benchmarks se han medido en AMD MI210 y en un iPhone 17 Pro; el rendimiento en otras plataformas puede variar.
- No hay informacion publica sobre sesgos, composicion del dataset de entrenamiento ni procesos de alineacion (RLHF/DPO).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedheakl/EfficientStream-0.8B
- Paper en Hugging Face: https://huggingface.co/papers/2612.17232
- arXiv: https://arxiv.org/abs/2612.17232
- Codigo: https://github.com/ahmedheakl/EfficientStream
- Pagina del proyecto: https://ahmedheakl.github.io/EfficientStream/
- Variante 2B: https://huggingface.co/ahmedheakl/EfficientStream-2B
- Variante 4B: https://huggingface.co/ahmedheakl/EfficientStream-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
