# ElizabethMwangi/whisper-large-v3_finetuned_rwandan_english_nonstandard_speech_v1.0

## Resumen

El modelo `ElizabethMwangi/whisper-large-v3_finetuned_rwandan_english_nonstandard_speech_v1.0` es un ajuste fino de `openai/whisper-large-v3` especializado en reconocimiento automatico del habla (ASR) para ingles rwandes con habla no estandar, es decir, personas con alteraciones del habla asociadas a distintas severidades y etiologias. Lo desarrolla ElizabethMwangi en el marco de la iniciativa CDLI, cuyo objetivo es que la tecnologia del habla funcione para poblaciones habitualmente desatendidas por los sistemas ASR convencionales.

El problema que aborda es concreto: los modelos ASR genericos degradan su precision de forma severa cuando el habla se aparta de los patrones estandar. Segun la model card, el modelo base sin adaptar obtiene un WER corpus-level de 0,75 sobre el conjunto de test, mientras que la version ajustada baja a 0,24, una mejora relativa del 69%. En la metrica de WER promediada por enunciado, la mejora es del 40% (de 0,42 a 0,25).

Arquitectura transformer encoder-decoder de tipo Whisper, con 1.543.490.560 parametros totales (unos 1,54 mil millones) y pesos en safetensors. El repositorio ocupa 6,2 GB. Se ha ajustado la totalidad de los parametros (encoder, decoder y proyeccion de salida) con SpecAugment activado. La licencia es CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | 1.543.490.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de audio de 30 segundos por segmento (estandar Whisper); no disponible un contexto en tokens declarado |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | ingles (`en`); el ajuste se orienta a ingles rwandes con habla no estandar |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3`, un transformer encoder-decoder con 1,54 mil millones de parametros que procesa audio en ventanas de 30 segundos y genera transcripciones de forma autorregresiva. El ajuste fino cubre todos los parametros del modelo, incluidos encoder, decoder y proyeccion de salida, y se aplico SpecAugment como tecnica de aumento de datos para mejorar la robustez frente a variabilidad acustica.

El entrenamiento utiliza el split *train* del dataset `cdli/rwandan_english_nonstandard_speech_v1.0`, que recoge muestras de habla de personas con alteraciones del habla de distintas severidades y etiologias. La seleccion del mejor checkpoint se hizo sobre el split *dev*. La evaluacion se realizo sobre el split *test*, excluyendo enunciados de mas de 30 segundos, con un total de 1115 ejemplos y 9 hablantes. La decodificacion se configuro con `language=en`, `task=transcribe`, busqueda greedy (`num_beams=1`, `do_sample=False`). No se detalla en la informacion disponible el numero de tokens de audio ni si hubo etapas de RLHF o DPO.

## Capacidades

- Transcripcion de voz a texto en ingles, con especializacion en habla no estandar (alteraciones leves, moderadas y severas).
- Reconocimiento robusto en condiciones de habla degradada: la mejora relativa se mantiene en los tres grupos de severidad (36% en leve, 45% en moderado, 41% en severo, medidos como WER promediado por enunciado).
- Procesamiento de enunciados de hasta 30 segundos por segmento, segun el diseno estandar de Whisper.
- Decodificacion greedy determinista, adecuada para pipelines de transcripcion por lotes.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, razonamiento multi-paso, vision, audio generativo ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles en la practica: el ajuste fino se ha realizado exclusivamente sobre ingles rwandes.

## Casos de uso

- Subtitulado y transcripcion de entrevistas con hablantes de ingles rwandes con alteraciones del habla: el ajuste reduce el WER de 0,75 a 0,24 en corpus, lo que hace viable transcribir material que con el modelo base resultaria inutilizable.
- Documentacion clinica y logopedica: permite transcribir sesiones o muestras de habla de pacientes con distintas severidades, con un WER promediado por enunciado de 0,20 en casos leves y 0,31 en casos severos, util para seguimiento longitudinal.
- Accesibilidad en servicios publicos: integracion en sistemas de atencion o ventanilla para usuarios cuya habla no es reconocida por ASR comerciales, reduciendo la dependencia de intermediarios.
- Investigacion en tecnologias del habla inclusivas: sirve como checkpoint de referencia para comparar estrategias de adaptacion a habla no estandar sobre una base Whisper large-v3.
- Generacion de transcripciones para corpus linguisticos: el modelo permite crear transcripciones iniciales que luego se corrigen manualmente, reduciendo el coste de anotacion en proyectos de datos de habla atipica.
- Evaluacion de accesibilidad de asistentes de voz: se puede emplear como componente ASR en pruebas de usabilidad con hablantes de ingles rwandes para medir la cobertura real de un producto.
- Prototipado en entornos con `transformers`: al publicarse en formato safetensors y ser compatible con endpoints, se integra directamente en pipelines existentes de Hugging Face sin conversion adicional.

## Benchmarks y rendimiento

Resultados sobre el split *test* del dataset (1115 ejemplos, 9 hablantes), texto normalizado con `BasicTextNormalizer` de Whisper:

| Modelo | WER estandar (corpus) | WER promediado por enunciado |
|---|---|---|
| Adaptado (este modelo) | 0,24 | 0,25 |
| No adaptado (`openai/whisper-large-v3`) | 0,75 | 0,42 |
| Mejora relativa | 69% | 40% |

Desglose por severidad de la alteracion (WER promediado por enunciado, agregado por hablante y luego por grupo):

| Severidad | Hablantes | Enunciados | WER no adaptado | WER adaptado | Mejora relativa |
|---|---|---|---|---|---|
| Leve | 3 | 369 | 0,31 | 0,20 | 36% |
| Moderado | 3 | 357 | 0,39 | 0,21 | 45% |
| Severo | 3 | 389 | 0,53 | 0,31 | 41% |

Desglose por hablante (WER promediado por enunciado):

| Hablante | Severidad | Enunciados | WER no adaptado | WER adaptado | Mejora relativa |
|---|---|---|---|---|---|
| RW016 | Leve | 131 | 0,37 | 0,24 | 36% |
| RW021 | Leve | 112 | 0,24 | 0,18 | 25% |
| RW024 | Leve | 126 | 0,32 | 0,18 | 44% |
| RW002 | Moderado | 97 | 0,48 | 0,21 | 56% |
| RW013 | Moderado | 145 | 0,31 | 0,21 | 32% |
| RW023 | Moderado | 115 | 0,36 | 0,21 | 42% |
| RW011 | Severo | 63 | 0,42 | 0,25 | 40% |
| RW014 | Severo | 175 | 0,52 | 0,32 | 39% |
| RW031 | Severo | 151 | 0,64 | 0,37 | 42% |

No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 6,2 GB solo para pesos, mas memoria de activaciones y buffers de audio; en la practica se recomienda al menos 8-10 GB.
- En fp16/bf16: alrededor de 3,1 GB para pesos, con un consumo total tipico de 5-6 GB, lo que permite ejecucion en GPUs de consumo.
- GPU recomendadas: A100, H100 o L40S para despliegues de alto throughput; RTX 4090, RTX 3090, RTX 4080 o RTX 4070 Ti para inferencia individual.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16; con cuantizacion a 8 bits o inferior cabria en GPUs de 4-6 GB, aunque no se documentan cuantizaciones publicadas para este checkpoint.
- Opciones de despliegue: `transformers` (libreria declarada), endpoints compatibles de Hugging Face, y por herencia de Whisper large-v3 es convertible a otros runtimes ASR, aunque no se confirma en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER en este test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Whisper large-v3 ajustado) | 1,54 mil millones | 30 s por segmento | 0,24 (corpus) | CC BY-SA 4.0 | Hugging Face, 22 descargas |
| `openai/whisper-large-v3` (base sin adaptar) | 1,54 mil millones | 30 s por segmento | 0,75 (corpus) | MIT (modelo original de OpenAI) | Hugging Face, ampliamente disponible |
| Otros modelos CDLI de habla no estandar | no disponible | no disponible | no disponible | no disponible | Hugging Face (organizacion `cdli`) |

La comparacion directa con otros ajustes de CDLI no puede completarse porque la informacion proporcionada no incluye sus especificaciones ni resultados. El dato mas relevante es la diferencia frente al modelo base, que cuantifica el efecto del ajuste fino sobre el mismo conjunto de evaluacion.

## Limitaciones y advertencias

- El modelo esta especializado en ingles rwandes con habla no estandar; su rendimiento en ingles general o en otros idiomas puede degradarse respecto al modelo base, y no se documenta en la informacion disponible.
- La evaluacion se apoya en un conjunto pequeno: 9 hablantes y 1115 enunciados. La variabilidad entre hablantes es alta (mejoras relativas de entre 25% y 56%), por lo que el rendimiento en hablantes nuevos puede diferir.
- La etiologia de la mayoria de los hablantes figura como "Unknown" o "Unkown" en la model card, lo que impide analizar el comportamiento por causa de la alteracion.
- El WER promediado por enunciado no es una tasa de error real y no es directamente comparable con WER publicados de otros sistemas; para comparaciones externas debe usarse el WER corpus-level de 0,24.
- Se excluyeron los enunciados de mas de 30 segundos, por lo que el comportamiento en audio largo no esta evaluado.
- Riesgo de alucinacion y de transcripciones plausibles pero incorrectas, inherente a los modelos Whisper, especialmente en audio con ruido o habla muy degradada; se recomienda revision humana en contextos clinicos o legales.
- La licencia CC BY-SA 4.0 permite uso comercial pero exige atribucion y que las obras derivadas se distribuyan bajo la misma licencia, lo que puede condicionar la integracion en productos propietarios.
- No se documentan sesgos especificos ni evaluaciones de robustez frente a ruido ambiental, acentos distintos del rwandes o cambios de dominio.
- El modelo tiene un volumen de uso muy bajo (22 descargas, 0 likes) y no consta validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ElizabethMwangi/whisper-large-v3_finetuned_rwandan_english_nonstandard_speech_v1.0
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Dataset de ajuste fino: https://huggingface.co/datasets/cdli/rwandan_english_nonstandard_speech_v1.0
- Organizacion CDLI en Hugging Face: https://huggingface.co/cdli
