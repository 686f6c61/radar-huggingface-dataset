# dots-studio/dots.scribe-fp8

## Resumen

dots.scribe-fp8 es un modelo de reconocimiento automático del habla (ASR) con diarización de hablantes y detección de solapamiento, desarrollado por dots-studio. Está construido como un fine-tuning del modelo base Qwen/Qwen3-Omni-30B-A3B-Instruct, una arquitectura MoE multimodal de Qwen, y se distribuye en formato FP8 para reducir los requisitos de memoria en inferencia.

El problema que aborda es el "efecto cóctel": en reuniones reales con varios hablantes que se interrumpen y hablan a la vez, los sistemas ASR convencionales tienden a descartar el habla solapada. dots.scribe prioriza la detección de solapamiento y devuelve, en un único objeto JSON validado, quién habló, cuándo y qué dijo, con exportadores integrados a RTTM, SRT y VTT.

Es relevante porque reporta un 91,90 % de recall de solapamiento sostenido (`SOR@0.6s`) y un 5,43 % de `DER@0.25s` en el conjunto ciego CHiME-8 NOTSOFAR-1, sin ventanas deslizantes ni diarizadores externos, lo que simplifica sustancialmente los pipelines de transcripción de reuniones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-Omni MoE Thinker (transformer MoE multimodal con entrada de audio) |
| Parametros totales | 31.719.205.488 (~31,7 mil millones) |
| Parametros activos | no disponible en la informacion proporcionada (el nombre del modelo base sugiere ~3B activos, dato no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (checkpoint publicado); existe checkpoint BF16 del mismo modelo |
| Idiomas soportados | chino (zh), ingles (en); la model card menciona tambien cantonés y code-switching en la evaluacion |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; repo de 34,5 GB) |

## Arquitectura y entrenamiento

dots.scribe se construye sobre Qwen3-Omni-30B-A3B-Instruct, un modelo MoE multimodal de Qwen con torre de audio y un "Thinker" de razonamiento. El fine-tuning de dots-studio se orienta a una tarea concreta: transcripcion atribuida por hablante con deteccion explicita de habla concurrente. La innovacion tecnica destacada es TM2S (temporal grounding), que inserta anclas temporales en texto plano (segundos) dentro del tramo de tokens de audio, proporcionando referencias temporales densas a lo largo de ventanas largas sin necesidad de segmentar la entrada.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset de fine-tuning ni si se emplearon tecnicas de RLHF o DPO. La evaluacion se realizo de extremo a extremo, sin ventanas deslizantes ni diarizadores externos, sobre CHiME-8 NOTSOFAR-1 y seis particiones de reuniones bilingues (AMI, AliMeeting, AISHELL-4; 2.359 grabaciones).

## Capacidades

- Reconocimiento automatico del habla con atribucion de hablante (speaker-attributed ASR) en una sola pasada.
- Diarizacion de hablantes integrada en el modelo (sin diarizador externo).
- Deteccion y transcripcion de habla solapada (cross-talk) como segmentos separados con solapamiento temporal.
- Anclaje temporal TM2S: marcas de tiempo en segundos dentro de la secuencia de audio.
- Salida en JSON estricto con contrato validado `{speaker_count, segments[]}`.
- Exportadores integrados a RTTM, SRT y VTT.
- Cobertura multilingue: chino, ingles, cantonés y code-switching en una misma pasada.
- Despliegue unificado en vLLM 0.32.0 (BF16 y FP8 con el mismo launcher); backend Transformers opcional.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Transcripcion de reuniones de consejo o equipos: el modelo devuelve quien hablo, cuando y que dijo en JSON validado, con exportacion directa a SRT/VTT para actas y subtitulos, gracias a su capacidad de diarizacion integrada y anclaje temporal TM2S.
- Actas automaticas de reuniones largas (10+ minutos): el anclaje temporal TM2S permite referencias de tiempo densas sin trocear el audio en ventanas, lo que reduce errores de atribucion en el cambio de turno.
- Analisis de llamadas de atencion al cliente: la deteccion de solapamiento captura interrupciones entre agente y cliente que los ASR clasicos descartan, mejorando la fidelidad de la transcripcion para control de calidad.
- Generacion de subtitulos para contenido audiovisual multilingue: exportacion nativa a SRT y VTT con marcas de hablante, util en videos con code-switching chino-ingles.
- Sistemas de minutas para salas de reunion con microfono unico: el benchmark objetivo es single-channel, por lo que el modelo esta pensado para entornos donde no hay arrays de microfonos.
- Pipelines de compliance y grabacion legal: la salida JSON con contrato estricto y los formatos RTTM facilitan la integracion en sistemas de archivo y auditoria con marcas de tiempo verificables.
- Investigacion en diarizacion y ASR solapado: el checkpoint sirve como referencia end-to-end para comparar metricas `SOR@0.6s`, `DER@0.25s` y `tcp@5s` sin montar un pipeline completo.

## Benchmarks y rendimiento

Evaluacion end-to-end sin ventanas deslizantes ni diarizadores externos, segun la model card:

| Benchmark | Overlap Recall (`SOR@0.6s`, mayor es mejor) | `DER@0.25s` (menor es mejor) | `tcp@5s` (menor es mejor) |
|---|---|---|---|
| CHiME-8 NOTSOFAR-1 (ciego, canal unico, 160 sesiones) | 91,90 % (otros: 19,6 %-85,4 %) | 5,43 % | 23,25 % |
| 6 particiones de reuniones bilingues (AMI, AliMeeting, AISHELL-4; 2.359 clips) | 84,57 % (otros: 17,2 %-63,5 %) | 6,28 % | 14,62 % |

La model card advierte de que los resultados describen la evaluacion original y que el numero de hablantes y las marcas de tiempo pueden variar segun la precision del checkpoint y el runtime; recomienda registrar ambos al comparar.

## Requisitos de hardware

- VRAM estimada: el repo FP8 ocupa 34,5 GB en disco; en inferencia se necesita aproximadamente esa cifra mas overhead de KV cache y buffers, por lo que se recomienda GPU con 40-80 GB de VRAM. El checkpoint BF16 requiere aproximadamente el doble de memoria de pesos.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200; en consumer, no cabe en RTX 4090 (24 GB) en FP8 sin offload a CPU o cuantizacion adicional no publicada.
- Opciones de despliegue: vLLM 0.32.0 (launcher unificado para BF16 y FP8 con TM2S); backend Transformers opcional. Python 3.10-3.14.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Nota: al ser un MoE con parametros activos reducidos, el coste por token es menor que el de un modelo denso de 30B, pero el peso completo debe residir en memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dots.scribe-fp8 | ~31,7B (MoE) | no disponible | ASR + diarizacion + solapamiento end-to-end | Apache 2.0 | Hugging Face (dots-studio) |
| Qwen3-Omni-30B-A3B-Instruct | ~31,7B (MoE) | no disponible | Omni multimodal (modelo base) | no disponible en la informacion | Hugging Face (Qwen) |
| Diarizadores + ASR clasicos (p. ej. pipelines con diarizador externo) | variable | variable | ASR y diarizacion por etapas | variable | variable |

La model card compara dots.scribe frente a "otros modelos end-to-end" en las metricas de solapamiento (19,6 %-85,4 % frente al 91,90 % en CHiME-8 NOTSOFAR-1), pero no identifica los modelos concretos ni sus parametros en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en ASR generativo existe riesgo de transcripciones plausibles pero incorrectas, especialmente en audio ruidoso.
- Limitaciones de contexto: la longitud de contexto no esta publicada; las evaluaciones de formato largo se limitan a grabaciones de 10+ minutos.
- Cobertura de idiomas: declarados zh y en; la model card menciona cantonés y code-switching en la evaluacion, pero no se garantiza su soporte formal.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft; conviene revisar la licencia del modelo base Qwen3-Omni y los terminos de distribucion de pesos derivados.
- Caveat de produccion: el numero de hablantes y las marcas de tiempo pueden variar entre el checkpoint FP8 y el BF16 y segun el runtime; la model card recomienda registrar la precision y el runtime al comparar resultados.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y la model card indica que la pagina de demo y el informe tecnico estan "proximamente"; no hay validacion independiente publicada.
- El modelo esta especializado en ASR con diarizacion; no debe asumirse su calidad en otras tareas del modelo base (razonamiento general, codigo, vision).

## Enlaces

- Hugging Face: https://huggingface.co/dots-studio/dots.scribe-fp8
- Checkpoint BF16: https://huggingface.co/dots-studio/dots.scribe
- Coleccion en Hugging Face: https://huggingface.co/collections/dots-studio/dotsscribe
- Repositorio GitHub: https://github.com/studio-dots-ai/dots.scribe
- Documentacion de uso: https://github.com/studio-dots-ai/dots.scribe/blob/main/docs/USAGE.md
- Sitio de dots studio: https://studio.dots.ai/
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Licencia: https://huggingface.co/dots-studio/dots.scribe-fp8/blob/main/LICENSE
- README en chino: https://huggingface.co/dots-studio/dots.scribe-fp8/blob/main/README_zh.md
