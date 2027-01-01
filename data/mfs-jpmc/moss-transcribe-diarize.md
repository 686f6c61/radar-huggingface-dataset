# mfs-jpmc/MOSS-Transcribe-Diarize

## Resumen
MOSS-Transcribe-Diarize 0.9B es un modelo de comprension de audio de extremo a extremo desarrollado por el equipo OpenMOSS (repositorio publicado por mfs-jpmc en Hugging Face) orientado a transcripcion de audio de formato largo con diarizacion de hablantes, marcas de tiempo y conciencia de eventos acusticos. Resuelve un problema clasico de los pipelines de ASR: la necesidad de encadenar un sistema de reconocimiento de voz y otro de diarizacion por separado. El modelo realiza ambas tareas de forma conjunta en una sola pasada, generando transcripciones con etiquetas anonimas de hablante como `[S01]` y `[S02]`, ademas de timestamps.

Con 0,9B de parametros y un repositorio de 1,3 GB, el modelo esta pensado para grabaciones reales de reunion, llamadas, podcasts, entrevistas, clases y videos. Soporta inferencia en una sola pasada sobre audios de hasta 90 minutos, mas de 50 idiomas segun la model card, y prompting con hotwords personalizados para terminologia de dominio. Es relevante ahora porque gano el primer puesto en el 2nd MLC-SLM Challenge en INTERSPEECH 2026, abarcando 14 idiomas, y porque su licencia Apache 2.0 facilita el uso comercial y la integracion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal audio-texto (custom code de Transformers) |
| Parametros totales | 0,9B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como ventana de tokens; soporta audios de hasta 90 minutos en una sola pasada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh en los metadatos de Hugging Face; la model card indica transcripcion y diarizacion en mas de 50 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 1,3 GB con libreria transformers y custom code) |

## Arquitectura y entrenamiento
El modelo es un sistema de comprension de audio multimodal de 0,9B de parametros que combina entrada de audio con generacion de texto estructurado. La model card no detalla la arquitectura interna mas alla de indicar que requiere custom code de Transformers (`trust_remote_code=True`) y que el repositorio incluye una figura de arquitectura. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable es la inferencia conjunta de transcripcion y diarizacion en una sola pasada, con salida de marcas de tiempo y etiquetas de hablante consistentes, evitando el encadenamiento de sistemas separados. Incluye ademas capacidad de prompting para instrucciones de transcripcion personalizadas, hotwords y anotaciones de eventos acusticos.

## Capacidades
- Transcripcion de audio de formato largo en una sola pasada, hasta 90 minutos.
- Diarizacion de hablantes con etiquetas anonimas `[S01]`, `[S02]`, etc.
- Generacion de marcas de tiempo alineadas con el texto.
- Anotaciones de eventos acusticos para enriquecer la salida.
- Prompting personalizable con instrucciones y hotwords de dominio.
- Soporte multilingue segun la model card (mas de 50 idiomas; metadatos en y zh).
- Entrada de audio o video.
- Capacidad de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidad de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso
- Actas de reunion: el modelo transcribe y diariza reuniones largas en una sola pasada, generando un registro con hablantes `[S01]`, `[S02]` y timestamps aprovechable para resumenes o busqueda.
- Atencion al cliente y call centers: procesa llamadas grabadas de multiples participantes y produce transcripciones etiquetadas por hablante, utiles para control de calidad y analisis de conversaciones.
- Podcasts e interviews: convierte episodios de formato largo en texto estructurado y distribuible, con segmentacion por intervenciones y tiempos.
- Subtitulado de video: la salida con marcas de tiempo y etiquetas de hablante se puede transformar directamente en subtitulos o en una interfaz de transcripcion web (la model card menciona una Subtitle Web App).
- Documentacion de clases y conferencias: transcribe grabaciones academicas con varios oradores, facilitando el acceso a contenidos y la generacion de apuntes.
- Pipelines de analitica de audio: la anotacion de eventos acusticos permite enriquecer sistemas downstream con informacion sobre que ocurrio, quien hablo y cuando.
- Transcripcion con vocabulario de dominio: el hotword prompting ayuda en ambitos tecnicos, medicos o legales donde la terminologia especifica es clave.

## Benchmarks y rendimiento
La model card publica resultados en CER, cpCER y Delta-cp (menor es mejor) sobre AISHELL-4, Alimeeting, Podcast y Movies:

| Modelo | AISHELL-4 CER / cpCER / Δcp | Alimeeting CER / cpCER / Δcp | Podcast CER / cpCER / Δcp | Movies CER / cpCER / Δcp |
|---|---|---|---|---|
| Doubao | 18.18 / 27.86 / 9.68 | 25.25 / 37.57 / 12.31 | 7.93 / 10.54 / 2.61 | 9.94 / 30.88 / 20.94 |
| ElevenLabs | 19.58 / 37.95 / 18.36 | 25.70 / 36.69 / 10.99 | 8.50 / 11.34 / 2.85 | 11.49 / 17.85 / 6.37 |
| GPT-4o | - / - / - | - / - / - | - / - / - | 14.37 / 23.67 / 9.31 |
| Gemini 2.5 Pro | 42.70 / 53.42 / 10.72 | 27.43 / 41.64 / 14.21 | 7.38 / 10.23 / 2.85 | 15.46 / 24.15 / 8.69 |
| Gemini 3 Pro | 22.75 / 27.43 / 4.68 | 26.75 / 32.84 / 6.09 | - / - / - | 8.62 / 14.73 / 6.11 |
| VIBEVOICE ASR | 21.40 / 24.99 / 3.59 | 27.40 / 29.33 / 1.93 | 27.94 / 48.30 / 20.36 | 14.59 / 42.54 / 27.94 |
| MOSS Transcribe Diarize 0.9B | 14.84 / 15.83 / 0.99 | 24.86 / 22.17 / -2.69 | 5.97 / 7.37 / 1.40 | (no disponible completo en el extracto) |

Segun el extracto disponible, el modelo obtiene los mejores valores en AISHELL-4, Alimeeting y Podcast frente a los sistemas comparados, y en Movies se muestra parcialmente truncado. En Global Markets, la model card reporta el primer puesto en el 2nd MLC-SLM Challenge (INTERSPEECH 2026).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 0,9B de parametros, el peso en precision completa es aproximadamente 1,8 GB en fp16.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: plausible por el tamano del modelo, pero no confirmada en la model card.
- Opciones de despliegue: transformers con `trust_remote_code=True`, vLLM y SGLang (la model card incluye una seccion para servir con ambos). No se menciona llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Diarizacion conjunta | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Transcribe-Diarize 0.9B | 0,9B | mas de 50 (metadatos en/zh) | Si, en una pasada | Apache 2.0 | Hugging Face |
| VIBEVOICE ASR | no disponible | no disponible | No indicada | no disponible | Comparado en benchmark |
| Doubao | no disponible | no disponible | No indicada | no disponible | Comparado en benchmark |
| ElevenLabs | no disponible | no disponible | No indicada | no disponible | Comparado en benchmark |
| Gemini 2.5/3 Pro | no disponible | no disponible | No indicada | Propietaria | API cerrada |

Los modelos Doubao, ElevenLabs, GPT-4o y Gemini se incluyen como referencias de benchmark en la model card, sin detalle de parametros ni licencia para uso abierto.

## Limitaciones y advertencias
- Los metadatos de Hugging Face solo declaran en y zh, aunque la model card afirma mas de 50 idiomas; conviene verificar el rendimiento real por idioma antes de produccion.
- La evaluacion publicada se centra en cuatro conjuntos de prueba; el comportamiento en dominios muy especializados o audio degradado no esta documentado.
- Requiere `trust_remote_code=True` con codigo remoto de Transformers, lo que implica revisar el codigo antes de ejecutarlo en produccion.
- Riesgo de alucinacion y errores en nombres propios y terminologia tecnica sin uso de hotwords no cuantificado en la informacion disponible.
- No se detallan sesgos conocidos del modelo.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales del autor.

## Enlaces
- Hugging Face: https://huggingface.co/mfs-jpmc/MOSS-Transcribe-Diarize
- Repositorio oficial referenciado: https://github.com/OpenMOSS/MOSS-Transcribe-Diarize
- Modelo en Hugging Face del equipo: https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize
- Paper: https://arxiv.org/abs/2601.01554
- Competicion: https://www.nexdata.ai/competition/mlc-slm
