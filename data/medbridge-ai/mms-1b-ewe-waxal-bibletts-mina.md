# medbridge-ai/mms-1b-ewe-waxal-bibletts-mina

## Resumen

El modelo `medbridge-ai/mms-1b-ewe-waxal-bibletts-mina` es un adaptador de reconocimiento automatico del habla (ASR) para la lengua ewe (codigo ISO `ee`, hablada en Ghana, Togo y Benin). Se construye sobre la arquitectura wav2vec2 del modelo base MMS-1B-all de Meta (Massively Multilingual Speech), al que se le ha anadido un adaptador especifico para ewe afinado sobre una combinacion de tres corpus: Nuƒo WAXAL, BibleTTS y Common Voice en la variante Mina del ewe.

El modelo resuelve un problema concreto: la transcripcion de audio en una lengua de bajos recursos para la que los sistemas ASR comerciales ofrecen cobertura escasa o nula. Con 964,7 millones de parametros, se posiciona como un modelo de tamano medio que puede desplegarse en infraestructura de una sola GPU y que prioriza la especializacion linguistica frente a la cobertura multilingue generica.

Es relevante en el contexto actual de preservacion y digitalizacion de lenguas africanas, donde los adaptadores ligeros sobre modelos multilingues grandes permiten obtener resultados utilizables con presupuestos de entrenamiento reducidos. El autor reporta un WER del 47,66 % en crudo y del 46,27 % sin puntuacion sobre un conjunto de test fijo de 1.443 enunciados, con particion entre hablantes vistos y no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (adaptador sobre MMS-1B-all) |
| Parametros totales | 964.719.031 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada dependiente del preprocesado de wav2vec2) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ewe (`ee`) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura wav2vec2, un transformer convolucional con extractor de caracteristicas CNN seguido de un codificador transformer que opera sobre representaciones de audio autosupervisadas. Parte del checkpoint MMS-1B-all, que incorpora adaptadores por lengua sobre un tronco compartido; en este caso se ha afinado el adaptador correspondiente al ewe. El tamano del repositorio (3,9 GB) es coherente con un checkpoint de aproximadamente mil millones de parametros en precision de 32 bits.

El afinamiento combina tres fuentes de datos: Nuƒo WAXAL (corpus de referencia del autor, enlazado como `medbridge-ai/Nufo`), BibleTTS (lecturas biblicas, habituales en ASR de bajos recursos por su alineacion limpia texto-audio) y Common Voice en la variante Mina del ewe. La evaluacion se realiza sobre un conjunto de test fijo de 1.443 enunciados procedente de WAXAL (`test_full`), dividido en `test_seen` (37 hablantes vistos durante el entrenamiento) y `test_unseen` (18 hablantes estrictamente disjuntos). No se detalla en la informacion disponible el numero de tokens de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos o decodificacion con modelo de lenguaje.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en lengua ewe.
- Transcripcion de audio con y sin puntuacion: el autor reporta metricas separadas para salida cruda y salida sin puntuacion.
- Evaluacion especifica de generalizacion a hablantes no vistos (particion speaker-disjoint).
- Especializacion en la variante Mina del ewe, segun la composicion del corpus de entrenamiento.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo generativo de texto).
- No se documentan capacidades multimodales mas alla del audio de entrada.
- No se documenta capacidad multilingue: el modelo esta etiquetado unicamente para `ee`.

## Casos de uso

- Transcripcion de archivo sonoro en ewe: digitalizacion de grabaciones de campo, entrevistas o material radiofonico en Ghana, Togo y Benin, aprovechando que el modelo esta afinado sobre corpus reales de la lengua.
- Subtitulado y documentacion linguistica: generacion de transcripciones para corpus de investigacion en linguistica, con la advertencia de que el WER cercano al 47 % exige revision humana posterior.
- Preservacion de patrimonio oral: conversion a texto de lecturas biblicas y material religioso similar al de BibleTTS, dominio en el que el modelo ha sido entrenado y donde cabe esperar un rendimiento superior al promedio.
- Asistentes de voz para servicios publicos locales: entrada de voz en ewe para formularios o consultas, siempre que se acepte una tasa de error alta y se disene la interfaz con confirmacion por parte del usuario.
- Evaluacion comparativa de ASR de bajos recursos: el protocolo fijo de 1.443 enunciados con particion seen/unseen sirve como referencia reproducible para comparar adaptadores de ewe.
- Investigacion en adaptadores multilingues: el modelo es un ejemplo practico de afinamiento de un adaptador MMS sobre un tronco congelado, util para estudiar transferencia entre lenguas relacionadas.
- Preprocesado de pipelines de datos: transcripcion masiva de audio para indexacion o busqueda aproximada, donde los errores se compensan con recuperacion difusa.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas globales del autor sobre el conjunto de test fijo:

| Metrica | Valor |
|---|---|
| WER (crudo) | 47,66 % |
| WER (sin puntuacion) | 46,27 % |
| Conjunto de evaluacion | 1.443 enunciados WAXAL (`test_full`) |
| Particion | `test_seen` (37 hablantes), `test_unseen` (18 hablantes) |

No se han publicado resultados desglosados por particion ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 4 GB solo para pesos, mas activaciones y buffers de audio; en la practica, entre 5 y 6 GB.
- En fp16/bf16: aproximadamente 2 GB para pesos, con un total estimado de 3 a 4 GB.
- GPU recomendadas: A100, H100 o L40S para lotes grandes; RTX 4090, RTX 3090, RTX A5000 o superiores para inferencia interactiva.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 2060 Super y superiores), siempre que se use media precision.
- Opciones de despliegue: transformers con pipeline de `automatic-speech-recognition`, vLLM no aplica (no es un modelo generativo de texto), TGI no aplica; llama.cpp no soporta wav2vec2 de forma nativa; alternativas habituales son ONNX Runtime, TorchScript o servicios propios con `transformers`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medbridge-ai/mms-1b-ewe-waxal-bibletts-mina | 964,7 M | audio wav2vec2 | ewe | no disponible | Hugging Face |
| facebook/mms-1b-all | ~965 M | audio wav2vec2 | 1.100+ lenguas | CC-BY-NC 4.0 (segun el modelo base) | Hugging Face |
| facebook/mms-1b-fl102 | ~965 M | audio wav2vec2 | 102 lenguas | CC-BY-NC 4.0 (segun el modelo base) | Hugging Face |
| whisper-large-v3 | ~1.550 M | audio 30 s | 99 lenguas (ewe no cubierto de forma explicita) | MIT (segun OpenAI) | Hugging Face, OpenAI API |

La licencia del adaptador no esta declarada; dado que deriva de MMS-1B-all, conviene verificar las condiciones del modelo base antes de un uso comercial. No se dispone de comparaciones de WER entre estos modelos en ewe dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Tasa de error elevada: un WER del 46-47 % implica que casi la mitad de las palabras se transcriben de forma incorrecta; el modelo no es apto para produccion sin revision humana o sin un modelo de lenguaje de rescoring.
- Sesgo de dominio: el entrenamiento se concentra en BibleTTS y WAXAL, por lo que el rendimiento en audio conversacional espontaneo, ruidoso o con acentos distintos puede degradarse de forma significativa.
- Sesgo de hablante: la particion `test_seen` incluye hablantes presentes en entrenamiento, lo que puede inflar la metrica global; el rendimiento en hablantes nuevos es presumiblemente inferior.
- Cobertura linguistica limitada a ewe (y en particular a la variante Mina segun el corpus); no se debe esperar transferencia a lenguas vecinas como twi, ga o fon.
- Licencia no declarada: la ausencia de licencia explicita impide asumir permisos de uso comercial; hay que contactar con el autor o consultar la licencia del modelo base MMS.
- Sin datos de cuantizacion: no se han publicado conversiones a GGUF, ONNX ni int8, lo que limita el despliegue en entornos de muy bajos recursos.
- Riesgo de alucinacion en ASR: en segmentos de silencio o ruido, los modelos wav2vec2 pueden generar texto espurio; se recomienda umbral de confianza y deteccion de actividad vocal.
- Sin garantias de mantenimiento: el repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que sugiere ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/medbridge-ai/mms-1b-ewe-waxal-bibletts-mina
- Dataset de referencia: https://huggingface.co/medbridge-ai/Nufo
- Modelo base MMS-1B-all: https://huggingface.co/facebook/mms-1b-all
- Repositorio MMS de Meta: https://github.com/facebookresearch/fairseq/tree/main/examples/mms
- Paper de MMS (Prats et al., 2023): https://arxiv.org/abs/2305.13516
- Paper de wav2vec 2.0 (Baevski et al., 2020): https://arxiv.org/abs/2006.11477
