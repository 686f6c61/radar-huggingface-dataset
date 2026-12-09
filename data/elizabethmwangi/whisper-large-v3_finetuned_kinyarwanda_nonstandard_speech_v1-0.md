# ElizabethMwangi/whisper-large-v3_finetuned_kinyarwanda_nonstandard_speech_v1.0

## Resumen

Whisper large-v3 fine-tuneado para reconocimiento de habla no estandar en kinyarwanda, desarrollado por ElizabethMwangi dentro de la iniciativa CDLI. El modelo parte de `cdli/whisper-large-v3_finetuned_kinyarwanda_standard_speech_v1.0` y se adapta especificamente a personas con habla deteriorada (distintos grados de severidad y etiologias), un colectivo habitualmente desatendido por los sistemas ASR convencionales. Resuelve el problema de la baja precision de Whisper en habla atipica cuando se aplica a una lengua de bajos recursos como el kinyarwanda.

Tecnicamente es un transformer encoder-decoder de tipo Whisper large-v3 con 1.543.490.560 parametros, ventana de audio de 30 segundos por segmento y licencia CC-BY-SA-4.0. Se ha ajustado la totalidad de los parametros (encoder, decoder y proyeccion de salida) con SpecAugment activado. Un detalle relevante es que la decodificacion se realiza con el ajuste de idioma `sw` (suajili), el mas proximo al kinyarwanda entre los que soporta Whisper.

Su relevancia actual reside en que demuestra una mejora medible y sustancial sobre el modelo base en habla no estandar: reduce el WER estandar de 1,00 a 0,72 (28% relativo) y el WER promedio por enunciado de 0,57 a 0,38 (33% relativo) sobre 1169 enunciados de 9 hablantes. Es un caso practico de adaptacion de dominio para accesibilidad linguistica en una lengua africana de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | 1.543.490.560 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento en Whisper) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors) |
| Idiomas soportados | kinyarwanda (`rw`), decodificado con el ajuste de idioma suajili (`sw`) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Whisper large-v3 estandar: encoder-decoder transformer con atencion completa, entrenado originalmente por OpenAI para ASR multilingue y ajustado aqui en dos etapas. La primera etapa corresponde al fine-tune sobre habla estandar de kinyarwanda (`cdli/whisper-large-v3_finetuned_kinyarwanda_standard_speech_v1.0`), y la segunda, objeto de esta ficha, adapta ese checkpoint a habla no estandar. Se ajustaron todos los parametros (encoder, decoder y proyeccion de salida) con SpecAugment habilitado como regularizacion de espectrograma.

El dataset de entrenamiento es `cdli/rwandan_kinyarwanda_nonstandard_speech_v1.0`, con muestras de personas con habla deteriorada de distintas severidades (leve, moderada, severa) y etiologias. Se uso el split *train* para el ajuste y el split *dev* para seleccionar el mejor checkpoint. La evaluacion se hizo sobre el split *test*, excluyendo enunciados de mas de 30 segundos, con 1169 ejemplos de 9 hablantes. La decodificacion emplea `language=sw`, `task=transcribe`, busqueda greedy (`num_beams=1`, `do_sample=False`). No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Reconocimiento automatico de voz (ASR) para kinyarwanda, incluyendo habla no estandar y deteriorada.
- Transcripcion de audio de hasta 30 segundos por segmento, con manejo de audio largo mediante segmentacion.
- Robustez mejorada frente al modelo base en hablantes con severidad leve, moderada y severa.
- Decodificacion configurable via `transformers` con los parametros habituales de Whisper (idioma, tarea, beams, sampling).
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- No se documentan capacidades de traduccion, diarizacion, tool calling, agentes, vision ni audio-vision en la informacion disponible.

## Casos de uso

- Subtitulado y transcripcion de entrevistas con personas con habla deteriorada en kinyarwanda: el modelo reduce el WER promedio por enunciado de 0,57 a 0,38, lo que lo hace viable para generar transcripciones revisables en lugar de descartar el audio.
- Atencion al cliente o servicios publicos en Ruanda: permite transcribir llamadas de usuarios con dificultades del habla, con un 41% de mejora relativa en el grupo de severidad moderada.
- Documentacion clinica y logopedica: transcripcion de sesiones con pacientes para seguimiento de la evolucion del habla, dado que el modelo se ha entrenado con muestras etiquetadas por severidad.
- Investigacion linguistica sobre habla atipica en lenguas bantues: sirve como linea base adaptada frente a la que comparar nuevos fine-tunes, con metricas desglosadas por hablante y severidad.
- Accesibilidad en interfaces de voz: integrar el modelo como backend ASR en aplicaciones de dictado o control por voz para usuarios con habla no estandar.
- Generacion de datos y evaluacion: usar el modelo para pre-anotar corpus de habla no estandar en kinyarwanda y acelerar la creacion de datasets etiquetados.
- Despliegue en pipelines de `transformers` con endpoints compatibles para prototipos de investigacion, dado su tamano de 1,54 mil millones de parametros.

## Benchmarks y rendimiento

Resultados sobre el split *test* (1169 enunciados, 9 hablantes), decodificacion greedy con `language=sw`, texto normalizado con `BasicTextNormalizer` y normalizacion de apostrofos especifica de kinyarwanda.

| Modelo | WER estandar (corpus) | WER promedio por enunciado |
|---|---|---|
| Adaptado (este modelo) | 0,72 | 0,38 |
| No adaptado (modelo base) | 1,00 | 0,57 |
| Mejora relativa | 28% | 33% |

Desglose por severidad (WER promedio por enunciado, promediado primero por hablante y luego por grupo):

| Severidad | Hablantes | Enunciados | WER no adaptado | WER adaptado | Mejora relativa |
|---|---|---|---|---|---|
| Leve | 3 | 414 | 0,55 | 0,42 | 23% |
| Moderada | 3 | 343 | 0,61 | 0,36 | 41% |
| Severa | 3 | 412 | 0,54 | 0,35 | 35% |

Desglose por hablante (WER promedio por enunciado):

| Hablante | Severidad | Etiologia | Enunciados | WER no adaptado | WER adaptado | Mejora relativa |
|---|---|---|---|---|---|---|
| RW016 | Leve | Desconocida | 132 | 0,50 | 0,41 | 18% |
| RW021 | Leve | Desconocida | 165 | 0,46 | 0,34 | 26% |
| RW024 | Leve | Desconocida | 117 | 0,68 | 0,52 | 24% |
| RW002 | Moderada | Desconocida | 123 | 0,66 | 0,42 | 37% |
| RW013 | Moderada | Desconocida | 125 | 0,67 | 0,36 | 47% |
| RW023 | Moderada | Desconocida | 95 | 0,51 | 0,32 | 38% |
| RW011 | Severa | Desconocida | 142 | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

## Requisitos de hardware

- VRAM estimada: en precision fp16 los 1,54 mil millones de parametros ocupan aproximadamente 3,1 GB de pesos; con overhead de activaciones y cache de atencion para audio de 30 s, se recomienda al menos 6-8 GB de VRAM.
- En cuantizacion de 8 bits, los pesos bajan a unos 1,6 GB y el modelo puede ejecutarse en GPUs consumer con 4-6 GB.
- GPUs recomendadas: A100 o H100 para lotes grandes y throughput alto; RTX 4090, RTX 3090 o RTX 4080 para inferencia en produccion moderada; RTX 3060 de 12 GB o superiores para prototipos.
- Cabe en GPUs consumer: si, en modelos con 6 GB o mas de VRAM en fp16, y en GPUs de 4 GB con cuantizacion.
- Opciones de despliegue: `transformers` (libreria declarada), endpoints compatibles, y en general cualquier stack que soporte Whisper large-v3 (vLLM, TGI, faster-whisper, llama.cpp con soporte Whisper). No se confirma compatibilidad explicita con todos ellos en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER (habla no estandar kinyarwanda) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (adaptado) | 1.543.490.560 | 30 s por segmento | 0,72 estandar / 0,38 promedio | cc-by-sa-4.0 | Hugging Face |
| `cdli/whisper-large-v3_finetuned_kinyarwanda_standard_speech_v1.0` | 1.543.490.560 | 30 s por segmento | 1,00 estandar / 0,57 promedio | no disponible en la informacion proporcionada | Hugging Face |
| Whisper large-v3 original (OpenAI) | 1.550 millones aprox. | 30 s por segmento | no disponible | MIT (segun la publicacion original) | Hugging Face, OpenAI |

La comparativa se limita a los modelos referenciados en la model card; no se dispone de datos de otros sistemas ASR adaptados a habla no estandar en kinyarwanda.

## Limitaciones y advertencias

- El WER estandar de 0,72 sigue siendo alto en terminos absolutos: aproximadamente tres de cada cuatro palabras presentan algun error a nivel de corpus, por lo que la salida requiere revision humana en la mayoria de escenarios.
- El WER promedio por enunciado (0,38) no es una tasa de error real y no es directamente comparable con WER publicados de otros sistemas; el propio autor lo advierte.
- La evaluacion se limita a 9 hablantes y 1169 enunciados, con etiologias marcadas como desconocidas en todos los casos: la generalizacion a otras poblaciones y acentos no esta validada.
- Se excluyeron de la evaluacion los enunciados de mas de 30 segundos, de modo que el rendimiento en audio largo no esta medido.
- El modelo decodifica con el ajuste de idioma suajili (`sw`) en lugar de kinyarwanda, lo que puede introducir sesgos ortograficos y lexicos propios del suajili.
- Riesgo de alucinacion textual inherente a Whisper, especialmente en segmentos con ruido o silencio.
- Licencia CC-BY-SA-4.0: permite uso comercial pero impone atribucion y compartir bajo la misma licencia las obras derivadas, lo que puede condicionar su integracion en productos propietarios.
- No se documentan sesgos demograficos mas alla de la composicion del dataset; el desequilibrio por hablante (entre 95 y 165 enunciados) puede afectar al rendimiento por subgrupo.
- No se dispone de informacion sobre cuantizaciones validadas, latencia ni throughput en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ElizabethMwangi/whisper-large-v3_finetuned_kinyarwanda_nonstandard_speech_v1.0
- Modelo base (habla estandar de kinyarwanda): https://huggingface.co/cdli/whisper-large-v3_finetuned_kinyarwanda_standard_speech_v1.0
- Dataset de habla no estandar: https://huggingface.co/datasets/cdli/rwandan_kinyarwanda_nonstandard_speech_v1.0
- Organizacion CDLI en Hugging Face: https://huggingface.co/cdli
