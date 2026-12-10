# cdli/whisper-large-v3_finetuned_ghanian_ga_nonstandard_speech_v1.1

## Resumen

El modelo `cdli/whisper-large-v3_finetuned_ghanian_ga_nonstandard_speech_v1.1` es un ajuste fino de Whisper large-v3 orientado al reconocimiento automatico del habla (ASR) de personas con habla no estandar en idioma ga (gaa), una lengua kwa hablada en Ghana. Lo desarrolla la organizacion CDLI (Cuneiform Digital Library Initiative), que mantiene una linea de trabajo para llevar tecnologia de voz a comunidades cuyo habla queda fuera del alcance de los sistemas ASR convencionales. El modelo parte del checkpoint `cdli/whisper-large-v3_finetuned_ghanian_ga_standard_speech_v2.0` y se especializa en habla con alteraciones por distintas etiologias (paralisis cerebral, fisura palatina, trastornos del desarrollo).

Tecnicamente es un transformer encoder-decoder de tipo Whisper con 1.543.490.560 parametros (unos 1,54 mil millones), pesos en safetensors y un repositorio de 6,2 GB. La innovacion principal no esta en la arquitectura, que es la de Whisper large-v3 sin cambios estructurales, sino en el proceso de ajuste fino: se entrenaron todas las capas con SpecAugment y aumentacion de forma de onda (ruido, cambios de volumen y velocidad), y se decodifica usando el ajuste de idioma yoruba (`yo`), el mas proximo a ga entre los que soporta Whisper.

Su relevancia radica en que demuestra una mejora medible sobre el modelo base en habla no estandar: reduce el WER estandar de 0,59 a 0,46 (23% de mejora relativa) sobre 859 enunciados de 4 hablantes. Es un modelo de nicho, con un conjunto de evaluacion pequeno, pensado mas como base para personalizacion por hablante que como sistema ASR generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | 1.543.490.560 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s; enunciados mas largos se excluyen de la evaluacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | ga (gaa); decodificacion con ajuste de idioma `yo` (yoruba) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper large-v3: un encoder de audio y un decoder autorregresivo de tipo transformer, sin modificaciones estructurales respecto al modelo original de OpenAI. El ajuste fino se realizo sobre el checkpoint `cdli/whisper-large-v3_finetuned_ghanian_ga_standard_speech_v2.0`, que a su vez deriva de Whisper large-v3 adaptado a ga estandar. Se entrenaron todas las capas, no solo las superiores.

El entrenamiento utilizo el split *train* del dataset `cdli/ghanian_ga_nonstandard_speech_v1.0`, con el split *dev* para seleccionar el mejor checkpoint. Se aplicaron SpecAugment con ajustes por defecto y aumentacion de forma de onda (ruido anadido, cambios de volumen y de velocidad). Un detalle tecnico relevante es que, pese a que el modelo esta especializado en ga, la decodificacion se fuerza con `language=yo` porque el yoruba es, entre los idiomas que Whisper soporta de forma nativa, el mas cercano a ga. No se documenta el numero de tokens de audio ni la composicion detallada del dataset mas alla de que contiene muestras de hablantes con distintos grados de severidad y etiologias de alteracion del habla.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en ga no estandar, incluyendo habla con alteraciones leves y moderadas.
- Transcripcion de habla asociada a etiologias concretas: trastorno del desarrollo, fisura palatina y paralisis cerebral (las tres presentes en el conjunto de evaluacion).
- Manejo de enunciados de hasta 30 segundos (los mas largos se excluyen del protocolo de evaluacion).
- Robustez parcial ante variaciones acusticas gracias al entrenamiento con aumentacion de ruido, volumen y velocidad.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de modo de razonamiento (thinking mode), vision ni audio mas alla de la transcripcion.
- Capacidad multilingue limitada: el modelo esta ajustado para ga y no se documenta comportamiento fiable en otros idiomas.

## Casos de uso

- Transcripcion de entrevistas clinicas o linguisticas con hablantes de ga con alteraciones del habla: el ajuste fino sobre habla no estandar reduce el WER frente al modelo base, lo que lo hace util para documentar muestras de habla con fines de investigacion o diagnostico asistido.
- Personalizacion por hablante en sistemas de comunicacion asistida: dado que el propio autor senala que el dataset se presta mas a personalizacion que a generalizacion, el modelo sirve como punto de partida para ajustar un reconocedor a un usuario concreto con el que se recojan muestras adicionales.
- Investigacion en ASR inclusivo: sirve como referencia reproducible para estudiar el efecto del ajuste fino sobre habla no estandar, con metricas desglosadas por severidad y etiologia.
- Preservacion y documentacion linguistica del ga: permite transcribir grabaciones de campo de hablantes diversos, ampliando la cobertura mas alla del habla estandar.
- Prototipos de subtitulado o transcripcion en entornos con recursos limitados de habla ga: al ser un modelo de ~1,5 mil millones de parametros, puede desplegarse en infraestructura modesta comparado con modelos ASR de mayor tamano.
- Evaluacion comparativa de tecnicas de aumentacion: el modelo documenta el uso de SpecAugment y aumentacion de forma de onda, por lo que es un caso practico para medir el impacto de estas tecnicas en dominios de habla atipica.

## Benchmarks y rendimiento

Resultados sobre el split *test* de `cdli/ghanian_ga_nonstandard_speech_v1.0` (859 enunciados, 4 hablantes, decodificacion greedy con `language=yo`, `task=transcribe`, `num_beams=1`, `do_sample=False`, texto normalizado con `BasicTextNormalizer`):

| Modelo | WER estandar (corpus) | WER medio por enunciado |
|---|---|---|
| Adaptado (este modelo) | 0,46 | 0,47 |
| No adaptado (modelo base) | 0,59 | 0,60 |
| Mejora relativa | 23% | 22% |

Desglose por severidad de la alteracion (WER medio por enunciado, promediado primero por hablante y luego por grupo):

| Severidad | Hablantes | Enunciados | WER no adaptado | WER adaptado | Mejora rel. |
|---|---|---|---|---|---|
| Leve (mild) | 2 | 443 | 0,44 | 0,33 | 24% |
| Moderada (moderate) | 2 | 416 | 0,76 | 0,62 | 19% |

Desglose por hablante (WER medio por enunciado):

| Speaker ID | Severidad | Etiologia | Enunciados | WER no adaptado | WER adaptado | Mejora rel. |
|---|---|---|---|---|---|---|
| 123 | Leve | Desarrollo | 191 | 0,38 | 0,34 | 10% |
| 800 | Leve | Fisura palatina | 252 | 0,50 | 0,32 | 36% |
| 124 | Moderada | Paralisis cerebral | 184 | 0,86 | 0,67 | 21% |
| 786 | Moderada | Fisura palatina | 232 | 0,67 | 0,56 | 16% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 3-4 GB para los pesos (1,54 mil millones de parametros), mas el coste de activaciones y del buffer de audio; en la practica cabe holgadamente en GPUs de 8 GB.
- En cuantizacion de 8 bits o 4 bits (si se genera con herramientas externas, no documentadas por el autor) el modelo podria ejecutarse en GPUs de 4-6 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas: cualquier GPU consumer moderna con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente; para lotes grandes o servicios concurrentes se recomienda A100 o H100.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas de VRAM.
- Opciones de despliegue: transformers (libreria declarada), y por compatibilidad con Whisper large-v3, tambien vLLM, TGI, llama.cpp (si se convierte a GGUF) u Ollama; el autor no documenta configuraciones especificas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ga no estandar) | 1.543.490.560 | ventanas de 30 s | ga (gaa), decodificado como `yo` | cc-by-sa-4.0 | Hugging Face |
| `cdli/whisper-large-v3_finetuned_ghanian_ga_standard_speech_v2.0` | ~1,54 mil millones (Whisper large-v3) | ventanas de 30 s | ga estandar | no disponible en la informacion | Hugging Face |
| Whisper large-v3 (OpenAI) | ~1,55 mil millones | ventanas de 30 s | multilingue (sin ga nativo) | MIT (modelo original) | Hugging Face / OpenAI |

La comparacion principal es contra el modelo base del que deriva: este ajuste mejora el WER de 0,59 a 0,46 en el mismo conjunto de prueba. Frente a Whisper large-v3 original, la diferencia es que este modelo esta adaptado a ga y a habla atipica, mientras que el original no cubre ga de forma nativa y no esta entrenado con habla no estandar. No se dispone de datos publicados que comparen este modelo con otros sistemas ASR especializados en habla atipica.

## Limitaciones y advertencias

- Generalizacion limitada: el conjunto de prueba tiene solo 4 hablantes y 859 enunciados; el propio autor advierte que el dataset se presta mejor a personalizacion por hablante que a un modelo general de habla no estandar.
- Riesgo de alucinacion: como todo modelo Whisper, puede generar texto no presente en el audio, especialmente en segmentos ruidosos o silenciosos; no se documenta ninguna mitigacion especifica.
- Sesgos de dominio: el modelo solo se ha evaluado en ga y con las etiologias presentes en el dataset (desarrollo, fisura palatina, paralisis cerebral); el comportamiento en otras alteraciones o en hablantes fuera de ese perfil es desconocido.
- Dependencia del ajuste de idioma yoruba: la decodificacion con `language=yo` es una aproximacion; puede introducir sesgos lexicos o errores sistematicos en la transcripcion de ga.
- Limitacion de duracion: los enunciados de mas de 30 segundos quedan fuera del protocolo de evaluacion; el manejo de audio largo requiere segmentacion externa.
- Licencia cc-by-sa-4.0: permite uso comercial, pero impone compartir bajo la misma licencia las obras derivadas y exige atribucion; conviene revisar las implicaciones para productos propietarios.
- Sin datos de latencia ni throughput publicados: no se puede garantizar un rendimiento en produccion sin pruebas propias.
- No es un modelo de proposito general: no soporta generacion de texto, codigo, razonamiento ni tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cdli/whisper-large-v3_finetuned_ghanian_ga_nonstandard_speech_v1.1
- Modelo base (ga estandar): https://huggingface.co/cdli/whisper-large-v3_finetuned_ghanian_ga_standard_speech_v2.0
- Dataset de habla no estandar: https://huggingface.co/datasets/cdli/ghanian_ga_nonstandard_speech_v1.0
- Pagina de CDLI en Hugging Face: https://huggingface.co/cdli
- Cuneiform Digital Library Initiative: https://cdli.earth/
- CDLI en Wikipedia: https://en.wikipedia.org/wiki/Cuneiform_Digital_Library_Initiative
