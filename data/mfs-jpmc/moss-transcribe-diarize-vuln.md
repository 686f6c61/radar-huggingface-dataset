# mfs-jpmc/MOSS-Transcribe-Diarize-vuln

## Resumen

MOSS-Transcribe-Diarize 0.9B es un modelo de comprensión de audio de extremo a extremo desarrollado por el equipo OpenMOSS, orientado a transcripción de audio y vídeo de formato largo con diarización de hablantes, marcas temporales y detección de eventos acústicos. A diferencia de los pipelines tradicionales que encadenan un sistema ASR y un sistema de diarización independientes, este modelo realiza ambas tareas de forma conjunta en una sola pasada, generando transcripciones alineadas temporalmente con etiquetas anónimas de hablante del tipo `[S01]`, `[S02]`, etc.

El modelo tiene aproximadamente 0.9B de parámetros y está disenado para grabaciones de hasta 90 minutos en una sola inferencia, con soporte declarado de más de 50 idiomas y prompting con hotwords para términos específicos de dominio. Su pipeline en Hugging Face es `audio-text-to-text` y emplea código remoto personalizado (`trust_remote_code=True`) con la librería Transformers.

Es relevante ahora porque ha ganado el primer puesto en el 2nd MLC-SLM Challenge en INTERSPEECH 2026, una competición que abarca 14 idiomas, y porque ofrece una alternativa open source con licencia Apache 2.0 a sistemas propietarios como GPT-4o, Gemini 2.5/3 Pro, Doubao o ElevenLabs en tareas de transcripción y diarización de audio largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; modelo multimodal audio-texto con código remoto personalizado de Transformers (tags: `moss`, `custom_code`, `multimodal`) |
| Parametros totales | 0.9B (aproximadamente) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en tokens; soporta audio de hasta 90 minutos en una sola pasada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) y chino (`zh`) declarados en la model card; la descripción menciona soporte de transcripción y diarización en más de 50 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible explícitamente; repositorio de 1.3 GB compatible con Transformers y con despliegue mediante vLLM y SGLang |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de indicar que se trata de un modelo multimodal de audio a texto de 0.9B de parámetros que requiere código remoto personalizado para cargarse con Transformers. El modelo combina en una única pasada la transcripción de voz (ASR) y la diarización de hablantes, produciendo texto con marcas temporales y etiquetas de hablante consistentes. También puede emitir anotaciones de eventos acústicos y admite instrucciones de transcripción personalizadas y hotwords.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas como decodificación especulativa o atención lineal. Sí se indica que la inferencia de una sola pasada cubre grabaciones de hasta 90 minutos y que el modelo está pensado para reuniones, llamadas, pódcasts, entrevistas, clases y vídeos.

## Capacidades

- Transcripción de audio y vídeo de formato largo con marcas temporales.
- Diarización de hablantes integrada en la misma pasada, con etiquetas anónimas `[S01]`, `[S02]`, etc.
- Generación promptable: instrucciones de transcripción personalizadas, hotwords para términos de dominio y anotaciones de eventos acústicos.
- Procesamiento de grabaciones multi-hablante de hasta 90 minutos en una única inferencia.
- Soporte multilingüe: inglés y chino declarados en la model card y más de 50 idiomas mencionados en la descripción.
- Salida estructurada de transcripción consciente del hablante, adecuada para sistemas posteriores.
- No se indica soporte de tool calling, function calling, agentes, visión ni modo de razonamiento explícito.

## Casos de uso

- Actas de reuniones: el modelo transcribe y separa hablantes en una sola pasada, con marcas temporales, lo que permite generar actas estructuradas por interviniente sin encadenar un ASR y un diarizador independientes.
- Pódcasts y entrevistas largas: al soportar hasta 90 minutos de audio por inferencia, se pueden transcribir episodios completos con etiquetas de hablante y tiempos para publicar transcripciones navegables.
- Subtitulado y accesibilidad de vídeo: la salida con timestamps y hablantes facilita la generación de subtítulos y la integración en una aplicación web de subtítulos, que la model card menciona como uso previsto.
- Análisis de llamadas de atención al cliente: la diarización y las anotaciones de eventos acústicos permiten separar agente y cliente y localizar momentos relevantes en grabaciones de call center.
- Documentación de clases y conferencias: grabaciones de aula o sala con varios participantes se convierten en texto estructurado por hablante para apuntes o búsqueda posterior.
- Enriquecimiento de archivos audiovisuales: el etiquetado de hablantes y eventos acústicos sirve como entrada para indexación, búsqueda semántica o análisis de contenido en plataformas de medios.
- Transcripción de dominio específico con hotwords: en ámbitos con terminología propia (técnica, médica, jurídica) el prompting con hotwords permite mejorar el reconocimiento de términos sin reentrenar el modelo.

## Benchmarks y rendimiento

La model card publica métricas de CER (Character Error Rate), cpCER (concatenated minimum-permutation CER) y Δcp, donde valores más bajos son mejores, en cuatro conjuntos: AISHELL-4, Alimeeting, Podcast y Movies. Los resultados de MOSS Transcribe Diarize 0.9B se muestran junto a Doubao, ElevenLabs, GPT-4o, Gemini 2.5 Pro, Gemini 3 Pro y VIBEVOICE ASR. Un guion indica resultado no disponible.

| Modelo | AISHELL-4 CER↓ | AISHELL-4 cpCER↓ | AISHELL-4 Δcp↓ | Alimeeting CER↓ | Alimeeting cpCER↓ | Alimeeting Δcp↓ | Podcast CER↓ | Podcast cpCER↓ | Podcast Δcp↓ | Movies CER↓ | Movies cpCER↓ | Movies Δcp↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Doubao | 18.18 | 27.86 | 9.68 | 25.25 | 37.57 | 12.31 | 7.93 | 10.54 | 2.61 | 9.94 | 30.88 | 20.94 |
| ElevenLabs | 19.58 | 37.95 | 18.36 | 25.70 | 36.69 | 10.99 | 8.50 | 11.34 | 2.85 | 11.49 | 17.85 | 6.37 |
| GPT-4o | - | - | - | - | - | - | - | - | - | 14.37 | 23.67 | 9.31 |
| Gemini 2.5 Pro | 42.70 | 53.42 | 10.72 | 27.43 | 41.64 | 14.21 | 7.38 | 10.23 | 2.85 | 15.46 | 24.15 | 8.69 |
| Gemini 3 Pro | 22.75 | 27.43 | 4.68 | 26.75 | 32.84 | 6.09 | - | - | - | 8.62 | 14.73 | 6.11 |
| VIBEVOICE ASR | 21.40 | 24.99 | 3.59 | 27.40 | 29.33 | 1.93 | 27.94 | 48.30 | 20.36 | 14.59 | 42.54 | 27.94 |
| MOSS Transcribe Diarize 0.9B | 14.84 | 15.83 | 0.99 | 24.86 | 22.17 | -2.69 | 5.97 | 7.37 | 1.40 | no disponible en la tabla | no disponible en la tabla | no disponible en la tabla |

En la model card, el resultado de MOSS en la columna Δcp de Podcast aparece resaltado en negrita como mejor valor, mientras que sus resultados en AISHELL-4 y Alimeeting aparecen subrayados. La tabla de la model card no incluye valores de MOSS para el conjunto Movies en el extracto disponible, de modo que ese dato se marca como no disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 0.9B de parámetros, el peso en precisión completa o media precisión sería del orden de pocos gigabytes, pero el modelo no publica cifras de VRAM ni cuantizaciones soportadas.
- GPU recomendadas: no disponible. La model card no especifica GPUs concretas.
- Cabeza en GPU de consumo: no confirmado. El tamaño de 0.9B y un repositorio de 1.3 GB sugieren que podría ejecutarse en GPU de consumo, pero no hay datos que lo acrediten.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, vLLM y SGLang, según las secciones de la model card. No se menciona llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El único dato operativo es el soporte de inferencia en una sola pasada para audio de hasta 90 minutos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / duración de audio | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS Transcribe Diarize 0.9B | 0.9B | Hasta 90 min en una pasada | Mejor CER/cpCER en AISHELL-4, Alimeeting y Podcast según la tabla de la model card | Apache 2.0 | Hugging Face (`mfs-jpmc/MOSS-Transcribe-Diarize-vuln`), GitHub OpenMOSS |
| Doubao | No disponible | No disponible | CER 18.18 en AISHELL-4, 7.93 en Podcast | No disponible | Propietario |
| ElevenLabs | No disponible | No disponible | CER 19.58 en AISHELL-4, 8.50 en Podcast | No disponible | Propietario |
| Gemini 3 Pro | No disponible | No disponible | CER 22.75 en AISHELL-4, 8.62 en Movies | No disponible | Propietario |
| VIBEVOICE ASR | No disponible | No disponible | CER 21.40 en AISHELL-4, 27.94 en Podcast | No disponible | No disponible |

La comparativa con sistemas abiertos de diarización y ASR independientes (por ejemplo, combinaciones de Whisper con un sistema de diarización) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card; no se documentan sesgos demográficos, acústicos ni lingüísticos.
- Riesgo de alucinación: no se documenta explícitamente; como modelo generativo de audio a texto, conviene validar las transcripciones en entornos de producción.
- Idiomas: la model card declara inglés y chino en el campo de idiomas, aunque la descripción menciona más de 50 idiomas; no hay detalle sobre el rendimiento por idioma ni sobre el español.
- Licencia: Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribución y aviso de licencia.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; en producción conviene auditar dicho código.
- El repositorio indicado es `mfs-jpmc/MOSS-Transcribe-Diarize-vuln`, con 0 descargas y 0 likes en el momento de la consulta, y el nombre del repositorio incluye el sufijo `vuln`; la model card enlaza al repositorio oficial de OpenMOSS, por lo que conviene verificar la procedencia antes de desplegarlo.
- No se publican datos de cuantización, VRAM, latencia ni throughput, lo que dificulta la planificación de infraestructura.
- La tabla de benchmarks no incluye resultados de MOSS para el conjunto Movies en el extracto disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mfs-jpmc/MOSS-Transcribe-Diarize-vuln
- Repositorio oficial en Hugging Face: https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize
- GitHub: https://github.com/OpenMOSS/MOSS-Transcribe-Diarize
- Paper (arXiv 2601.01554): https://arxiv.org/abs/2601.01554
- Competición 2nd MLC-SLM Challenge: https://www.nexdata.ai/competition/mlc-slm
