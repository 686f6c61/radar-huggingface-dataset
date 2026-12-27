# extraplus/ZONOS3-Small

## Resumen

ZONOS3-Small es un modelo omni de audio y lenguaje desarrollado por Zyphra, publicado como pesos abiertos bajo licencia Apache 2.0. Se trata de un Mixture-of-Experts (MoE) con 61.000 millones de parametros totales y 3.900 millones activos, construido sobre un backbone hibrido de 48 capas que combina Gated DeltaNet con atencion global y acoplado al codec Zyphra Audio Codec 1 (ZAC 1), de 15 fps, 10 codebooks y 44,1 kHz.

El modelo unifica en una sola red tres tareas que habitualmente requieren sistemas separados: sintesis de voz (TTS), reconocimiento automatico del habla (ASR) y comprension general de audio (Omni), ademas de generacion de sonido, continuacion de audio y traduccion de voz a 195 idiomas destino. Cubre mas de 100 idiomas hablados, clonacion de voz zero-shot y diseno de voz mediante descripcion en lenguaje natural.

Su relevancia ahora reside en que un modelo de 3.900 millones de parametros activos con licencia permisiva compite con pipelines especializados que antes exigian varios modelos independientes, y lo hace con control del formato de salida por prompt de sistema. La model card recomienda ZONOS3-Mini y sus runtimes WebGPU/GGML para navegadores, moviles y portatiles, reservando ZONOS3-Small para despliegue en servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido Gated DeltaNet + atencion global (48 capas), 61B totales / 3,9B activos |
| Parametros totales | 61.000 millones |
| Parametros activos | 3.900 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye pesos GGUF ademas de safetensors) |
| Idiomas soportados | Mas de 100 idiomas hablados y 195 idiomas destino de traduccion; el tag de idiomas lista ~130 codigos ISO |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

Nota: el recuento de parametros del hub aparece marcado como no verificado; las cifras 61B/3,9B proceden de la model card. El tamano del repositorio se registra como 499,4 GB, cifra coherente con pesos safetensors a precision completa, pero desde el hub no se desglosa por archivo.

## Arquitectura y entrenamiento

El backbone es un transformer hibrido de 48 capas: capas de Gated DeltaNet (atencion lineal con estado recurrente) alternadas o combinadas con atencion global, configurado como MoE latente. El encoder/decoder de audio es el Zyphra Audio Codec 1 (ZAC 1), un codec de 15 fotogramas por segundo, 10 codebooks y frecuencia de muestreo de 44,1 kHz. Tanto la generacion (TTS) como la comprension (ASR, Omni) operan sobre ese mismo espacio de tokens discretos de audio, lo que permite un modelo any-to-any sin torres separadas de audio.

El entrenamiento se apoyo en dos datasets publicados por Zyphra: ZONOS3-dataset (audio de habla y etiquetas de ASR) y ZONOS3-Omni-Atlas (etiquetas de tareas conversacionales). La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del corpus ni la presencia de fases de RLHF o DPO, por lo que estos datos deben considerarse no disponibles. Como innovacion destacable, el control de estilo, entorno, etiquetas no verbales, pausas temporizadas y turnos de multiples hablantes se realiza mediante etiquetas inline y system prompt en lenguaje natural, en lugar de condicionamiento acustico separado.

## Capacidades

- Text-to-speech controlable: clonacion de voz zero-shot desde una o varias referencias (hasta 240 segundos en total, con o sin transcripcion).
- Voice design: generacion de voces a partir de una descripcion escrita (por ejemplo, estilo susurrado, distancia al microfono, acento).
- Control de entrega y entorno acustico mediante system prompt o campo `instructions`.
- Etiquetas inline en lenguaje natural para eventos no verbales (`[laughs]`, `[dog barking in the background]`, `[clears throat and pauses]`), con 65 eventos canonicos y pausas temporizadas `[pause:x]`.
- Dialogos multi-hablante y escenas completas con etiquetas `[speaker:1]`, `[speaker:2]`, cada una con su propia referencia o descripcion de personaje.
- ASR controlable por prompt: transcripcion limpia, turnos de hablante, marcado de cambio de idioma, fichas estructuradas en YAML/JSON o ASR descriptivo con emocion, respiraciones y ruido de fondo.
- Traduccion de voz a 195 idiomas destino.
- Comprension de audio abierta (Omni): preguntas abiertas y descripciones libres de eventos, hablantes y entorno de grabacion.
- Salidas estructuradas y uso de herramientas de audio en el formato OpenAI tool use.
- Generacion de paisajes sonoros no verbales, continuacion de clips de audio y generacion musical.
- Cobertura multilingue amplia: mas de 100 idiomas de habla y 195 de traduccion.

## Casos de uso

- Audiolibro y locucion automatizada: el modelo acepta hasta 240 segundos de referencia de voz para clonar el timbre de un locutor y controlar la entrega con el system prompt; las etiquetas `[pause:x]` y `[Laughter]` permiten dirigir respiraciones y pausas sin edicion posterior.
- Doblaje multilingue: con 195 idiomas destino de traduccion y ASR integrado, un mismo pipeline transcribe la pista original, traduce y resintetiza la voz conservando el timbre del hablante.
- Accesibilidad y lectura de contenido: transcripcion de audio con fichas estructuradas en JSON o YAML, lo que permite indexar reuniones y podcasts con campos de hablante, emocion y ruido de fondo.
- Analisis forense y de calidad de audio: el modo Omni describe entorno de grabacion, eventos, hablantes y emociones en texto libre, util en revision editorial o inspeccion de archivo.
- Produccion de podcasts y escenas radiofonicas: las etiquetas `[speaker:1]`, `[speaker:2]` con descripciones por personaje permiten generar dialogos completos con voces distintas y efectos de sonido de fondo en una sola pasada.
- Asistente de voz para agentes conversacionales: el soporte de tool use en formato OpenAI permite encadenar transcripcion, llamada a herramientas y respuesta hablada dentro de un bucle de agente.
- Generacion de paisajes sonoros para videojuegos y multimedia: permite crear ambientes no verbales y continuar clips existentes como capa de efectos.
- Evaluacion de modelos de voz: al publicar datasets de entrenamiento y etiquetas (ZONOS3-dataset, ZONOS3-Omni-Atlas), el modelo sirve como linea base reproducible para investigacion en TTS/ASR multilingue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card y los metadatos del hub no incluyen tablas comparativas de WER, MOS, MMLU ni metricas equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La model card no publica cifras de VRAM; el repositorio ocupa 499,4 GB, compatible con pesos a precision completa, pero no se desglosa el tamano por archivo ni el presupuesto de inferencia.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible. La model card indica expresamente que para navegadores, moviles y portatiles se recomienda ZONOS3-Mini con sus runtimes WebGPU y GGML, no ZONOS3-Small.
- Opciones de despliegue: motor nativo `zonos3-serve` del repositorio github.com/Zyphra/ZONOS3-Small, que incluye libreria Python y UI Studio; pesos GGUF disponibles en el repo; API alojada en Zyphra Inference Cloud. La compatibilidad con vLLM, llama.cpp, Ollama o TGI no se documenta.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| ZONOS3-Small | 61B totales / 3,9B activos | no disponible | MoE audio-lenguaje omni (TTS + ASR + Omni) | Apache 2.0 |
| ZONOS3-Mini (mismo autor) | no disponible | no disponible | Mismo enfoque omni, orientado a dispositivo (WebGPU/GGML) | no disponible |
| ZONOS / ZONOS2 (Zyphra, generacion anterior) | no disponible | no disponible | TTS | no disponible |
| Alternativas de ASR/TTS opensource comparables | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo identifica con detalle a ZONOS3-Small y menciona ZONOS3-Mini. No hay datos de parametros, contexto ni rendimiento de terceros comparables, por lo que el resto de la comparativa queda como no disponible.

## Limitaciones y advertencias

- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; el modelo se entrena con conjuntos de habla multilingues amplios y hereda potencialmente sesgos de idioma, acento y genero.
- Alucinacion: el modo Omni y el ASR descriptivo generan texto libre sobre eventos, hablantes y emociones; no se publican tasas de error, por lo que las descripciones deben verificarse en contextos criticos.
- Contexto e idioma: la longitud de contexto no esta publicada; la cobertura se declara en "mas de 100" idiomas de habla y 195 de traduccion, sin listado de calidad por idioma.
- Clonacion de voz: la capacidad de clonar voces a partir de referencias de audio exige consentimiento del hablante y puede entrar en conflicto con normativa de proteccion de datos y derechos de imagen; la licencia Apache 2.0 no exime de esas obligaciones.
- Licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion, pero no incluye garantias.
- Metadatos no verificados: el recuento de parametros del hub figura como no verificado y las cifras de 61B/3,9B proceden de la model card.
- Produccion: el despliegue en dispositivo no esta contemplado para esta variante; el motor de inferencia recomendado es `zonos3-serve` y la model card no documenta soporte para servidores de inferencia de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/extraplus/ZONOS3-Small
- Blog de lanzamiento: https://www.zyphra.com/our-work/zonos3-small
- Repositorio GitHub (motor de inferencia, libreria Python y Studio UI): https://github.com/Zyphra/ZONOS3-Small
- API alojada (Zyphra Inference Cloud): https://platform.zyphra.com/
- Dataset de habla y etiquetas ASR: https://huggingface.co/datasets/Zyphra/ZONOS3-dataset
- Dataset de etiquetas de tareas conversacionales: https://huggingface.co/datasets/Zyphra/ZONOS3-Omni-Atlas
- Discord de Zyphra: https://discord.gg/gTW9JwST8q
