# AMAImediacom/MOSS-Transcribe-Diarize-0.9B-MLX-fp16

## Resumen
MOSS-Transcribe-Diarize 0.9B es un modelo de comprension de audio de extremo a extremo desarrollado por OpenMOSS, orientado a transcripcion de audio de formato largo con multiples hablantes, diarizacion (segmentacion por hablante), marcas temporales y reconocimiento de eventos acusticos. Este repositorio concreto es una conversion a MLX en fp16 publicada por AMAImediacom (organizacion vinculada a la plataforma NOESIS de doblaje multilingue) el 29 de diciembre de 2026.

El modelo resuelve el problema de obtener, en una sola pasada, una transcripcion etiquetada por hablante (etiquetas anonimas como `[S01]`, `[S02]`) con marcas temporales a partir de un unico fichero de audio o video. Segun la model card, soporta mas de 50 idiomas y grabaciones de hasta 90 minutos, con prompting de hotwords para terminos especificos de dominio.

Es relevante porque combina ASR con marcas temporales y diarizacion en un modelo de 0,9B de parametros (908.513.280 pesos completos segun metadatos del Hub) y licencia Apache 2.0, lo que permite despliegue local con huella de memoria reducida y sin dependencia de APIs de terceros.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (descrito como modelo multimodal audio-texto; la model card no detalla el esqueleto interno, probablemente encoder acustico + decoder de texto) |
| Parametros totales | 908.513.280 (aprox. 0,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible; la model card indica inferencia en una sola pasada sobre audio de hasta 90 minutos |
| Tipos de cuantizacion | no disponible; este repositorio se distribuye en fp16 (MLX) |
| Idiomas soportados | La model card afirma mas de 50 idiomas; los codigos documentados en el README y en las etiquetas incluyen en, sr, hr, bs, sh, zh, cs, ar, ja, vi, es, uk, pt, nl, ko, fr, tl, fil, de, da, hi, ro, it, fi, pl, tr, sv, ru, el, hu, no, th, mk, id, he, ur, yue. Las etiquetas del Hub solo listan en y zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (conversion MLX, fp16, 1,8 GB de repositorio) |

## Arquitectura y entrenamiento
La model card describe MOSS-Transcribe-Diarize 0.9B como un modelo de comprension de audio de extremo a extremo para transcripcion multihablante de formato largo, diarizacion, marcas temporales y conciencia de eventos acusticos. No se detallan en la informacion disponible el tipo de backbone (transformer, híbrido, etc.), la composicion del dataset ni el uso de RLHF o DPO.

Se mencionan dos innovaciones funcionales: inferencia en una sola pasada sobre grabaciones de hasta 90 minutos y prompting de hotwords para terminos especificos de dominio. Tampoco hay datos sobre el numero de tokens de entrenamiento ni sobre la arquitectura de atencion empleada.

## Capacidades
- Transcripcion automatica de voz (ASR) multilingue.
- Diarizacion de hablantes con etiquetas anonimas (`[S01]`, `[S02]`, etc.).
- Marcas temporales (timestamp-asr) en la transcripcion generada.
- Procesamiento de audio de formato largo: hasta 90 minutos en una sola pasada.
- Reconocimiento de eventos acusticos (acoustic event awareness).
- Prompting de hotwords para vocabulario especifico de dominio.
- Entrada de audio o video: la model card indica que dado un fichero de audio o video genera una transcripcion completa.
- Mas de 50 idiomas segun la model card (con 15 idiomas con mas datos de entrenamiento: zh, en, es, fr, pt, ja, ko, ru, it, de, tl, th, tr, ur, vi).
- Compatibilidad con `transformers` (requiere `custom_code`), pipeline `audio-text-to-text`.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso en la informacion disponible.

## Casos de uso
- Generacion de subtitulos y transcripciones con hablante identificado para videos de formato largo: el modelo produce en una sola pasada la transcripcion con marcas temporales y etiquetas `[S01]`/`[S02]`, lo que permite generar ficheros SRT o VTT con atribucion de hablante sin pipelines separados de ASR y diarizacion.
- Doblaje automatizado y flujos de localizacion: el repositorio se publica como parte de una plataforma de doblaje multilingue; la combinacion de transcripcion, marcas temporales y soporte de decenas de idiomas facilita la alineacion de guiones y la reasignacion de turnos de habla.
- Actas y notas de reuniones: para reuniones de hasta 90 minutos con varios participantes, el modelo entrega una transcripcion estructurada por hablante en una unica llamada, reduciendo la latencia frente a segmentacion manual o motores separados.
- Analisis de grabaciones de atencion al cliente o llamadas: la diarizacion permite distinguir agente y cliente, y las marcas temporales permiten localizar fragmentos; las hotwords sirven para nombres de producto o terminologia interna.
- Investigacion en habla y evaluacion de sistemas: al ser Apache 2.0 y de 0,9B, sirve como baseline o componente en estudios de ASR multilingue y diarizacion sobre hardware modesto.
- Generacion de transcripciones en ingesta documental y podcasts: el procesado de audio largo en una sola pasada simplifica el pipeline de indexacion y busqueda textual sobre contenido hablado.
- Traduccion y adaptacion de contenido multilingue: combinando la transcripcion por turnos con un modelo de traduccion, se pueden generar versiones localizadas conservando la estructura de hablantes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Este repositorio concreto son pesos MLX en fp16 de 908.513.280 parametros, con un tamano de repo de 1,8 GB; la VRAM estimada para inferencia en fp16 ronda los 2-3 GB solo de pesos, mas memoria para el estado del modelo y la entrada de audio de hasta 90 minutos (no disponemos de mediciones exactas).
- La ejecucion MLX esta pensada para Apple Silicon (M1/M2/M3/M4); no se indica compatibilidad con CUDA en este repositorio.
- En una GPU de consumo: un modelo de 0,9B en fp16 (o en formatos reducidos si existieran) es compatible con GPUs de 6-8 GB como la RTX 3060 Laptop 6GB citada por el autor en la model card como hardware local, siempre que se use un formato compatible (por ejemplo, convertido a otros runtimes).
- Opciones de despliegue: la model card declara `transformers` con `custom_code`, pipeline `audio-text-to-text`; para MLX se usaria el runtime MLX. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponible. Como referencia cualitativa, el modelo esta disenado para una sola pasada sobre hasta 90 minutos de audio.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto / audio | Diarizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Transcribe-Diarize 0.9B (este, MLX fp16) | ~0,9B | hasta 90 min en una pasada | Si | Apache 2.0 | Hugging Face (AMAImediacom), original en OpenMOSS-Team |
| Whisper (referencia comunitaria) | 0,744B / 1,55B | ventanas de 30 s | No nativa (requiere pipeline externo) | MIT / Apache 2.0 segun variante | amplia |
| Otros ASR multilingues con diarizacion | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con Whisper se incluye solo como referencia de categoria; en la informacion proporcionada no hay datos de rendimiento que permitan comparar resultados.

## Limitaciones y advertencias
- La model card afirma mas de 50 idiomas, pero no publica una lista exhaustiva; las etiquetas del Hub solo declaran en y zh, por lo que conviene verificar el soporte efectivo por idioma antes de confiar en el para produccion.
- Es una conversion MLX de un tercero (AMAImediacom); puede diferir del modelo original OpenMOSS en fidelidad numerica o en comportamiento.
- Requiere `custom_code` en `transformers`, lo que implica revisar el codigo remoto antes de ejecutarlo en entornos de produccion.
- La model card incluye avisos y llamadas a donaciones ajenas al modelo; no afectan tecnicamente pero conviene ignorarlos a efectos de evaluacion.
- Riesgo de alucinacion en ASR: como cualquier modelo generativo, puede inventar texto en segmentos con ruido, silencios prolongados o solapamiento de hablantes; no se aportan tasas de error.
- Riesgo en diarizacion con muchos hablantes o voces similares; las etiquetas `[S01]`, `[S02]` son anonimas y no persistentes entre audios.
- No se documentan sesgos conocidos ni evaluaciones por lengua; el rendimiento probablemente sea desigual entre los 15 idiomas con mas datos y el resto.
- La latencia y el comportamiento sobre audios de 90 minutos en hardware de consumo no estan medidos en la informacion disponible.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar las condiciones del modelo original y de la conversion antes de integrarlo en productos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/AMAImediacom/MOSS-Transcribe-Diarize-0.9B-MLX-fp16
- Modelo original (OpenMOSS-Team): https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize
- Repositorio GitHub de OpenMOSS: https://github.com/OpenMOSS/MOSS-Transcribe-Diarize
- Articulo arXiv: https://arxiv.org/abs/2601.01554
- Documentacion de la API de transcripcion de MOSS: https://platform.moss.cn/en/docs/reference/transcriptions
- GitHub issue #8 sobre idiomas: https://github.com/OpenMOSS/MOSS-Transcribe-Diarize/issues/8
- Plataforma NOESIS/AMAImedia: https://www.amaimedia.com
- Perfil del autor en X: https://x.com/AMAImediacom
- Perfil del autor en LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
