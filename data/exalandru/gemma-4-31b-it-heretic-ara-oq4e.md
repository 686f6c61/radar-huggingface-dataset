# exalandru/Gemma-4-31B-IT-Heretic-ARA-oQ4e

## Resumen

Gemma-4-31B-IT-Heretic-ARA-oQ4e es una cuantización de 4 bits del modelo trohrbaugh/gemma-4-31b-it-heretic-ara, que a su vez es una versión de Gemma 4 31B IT de Google con los rechazos (refusals) eliminados mediante la tecnica Arbitrary-Rank Ablation de Heretic. El modelo base es un transformer denso de 31.273 millones de parametros con capacidades de vision, una ventana de contexto de 256K tokens y licencia Apache 2.0.

La cuantizacion la ha realizado el autor exalandru con el cuantizador oMLX v0.8.6rc1 en formato oQ4e (precision mixta calibrada con imatrix sobre el dataset oqe_code_multilingual, 128 muestras de 512 tokens). El resultado ocupa 19.6 GB en disco y conserva tanto la torre de vision como la plantilla de chat originales. Esta pensado para ejecutarse en Apple Silicon mediante la libreria MLX y la aplicacion oMLX.

Su relevancia actual reside en tres factores: reduce un modelo de 31B a un tamano manejable en hardware de consumo de gama alta (Mac con memoria unificada amplia), mantiene la modalidad vision-lenguaje y ofrece decodificacion especulativa con drafters DFlash que aceleran la generacion hasta 2,4 veces. La contrapartida es que se trata de un modelo "abliterated" (sin rechazos), lo que plantea consideraciones eticas y de seguridad importantes para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con torre de vision (vision-language) |
| Parametros totales | 31.273.088.876 (31,27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens (segun model card del base) |
| Tipos de cuantizacion | oQ4e (4-bit affine, grupo 64, precision mixta 4/5/6 bits); existen versiones oQ6e y oQ8e del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de Gemma 4; enlace a licencia de Google) |
| Formato de pesos | safetensors (MLX); 19,6 GB en disco (18,2 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 31,27B parametros con una torre de vision de 0,58B parametros que procesa imagenes y las proyecta al espacio del modelo de lenguaje. La cuantizacion oQ4e aplica precision mixta: el MLP (20,81B parametros) y la atencion (8,48B) se almacenan principalmente en 4 bits affine con grupo 64, mientras que los embeddings de tokens (cabeza de salida atada, 1,41B) suben a 5 bits y la torre de vision se mantiene en BF16 (proyeccion en 4 bits). El paso de imatrix elevo a 5 o 6 bits los pesos mas sensibles: los embeddings, la proyeccion de salida de atencion (o_proj) de 42 de las 60 capas y la down_proj del MLP de 37 de las 60 capas. El resultado promedia 5,00 bits por peso.

El modelo base original fue modificado con Heretic v1.2.0+custom mediante Arbitrary-Rank Ablation sobre las capas 2 a 60, una tecnica que elimina la direccion de rechazo en el espacio de activaciones sin reentrenar. Segun la model card del modelo upstream, medido en pesos BF16, los rechazos ante 100 prompts daninos caen de 98/100 a 5/100 con una divergencia KL de solo 0,012 respecto al original. No se han vuelto a medir los rechazos sobre esta cuantizacion. No se dispone de informacion sobre el dataset de entrenamiento original de Gemma 4 (numero de tokens, composicion, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 256K tokens.
- Razonamiento y matematicas, con modo "thinking" activable mediante etiquetas think en el system prompt (desactivado por defecto).
- Comprension de imagenes (image-text-to-text): la torre de vision se conserva intacta en BF16, por lo que mantiene las capacidades multimodales del modelo base.
- Generacion de codigo, con calibracion imatrix realizada sobre un dataset de codigo multilingue.
- Capacidades multilingues: no se detallan idiomas concretos en la informacion disponible.
- Decodificacion especulativa compatible con drafters DFlash (BF16, 8-bit, 6-bit y 4-bit) y con el drafter asistente de Google (VLM MTP).
- Comportamiento sin rechazos (abliterated): no aplica las politicas de rechazo del modelo original de Google.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo esta empaquetado en formato MLX y se carga directamente desde la aplicacion oMLX, lo que permite ejecutar un modelo de 31B con vision en un Mac con memoria unificada suficiente (M3 Ultra o superior con 32 GB o mas). Es adecuado para desarrolladores que quieren un asistente local potente sin depender de la nube.
- Analisis de documentos e imagenes: gracias a la torre de vision conservada en BF16, el modelo puede describir capturas, diagramas o documentos escaneados junto con texto, integrable en flujos de extraccion de informacion.
- Generacion de codigo asistida: la calibracion imatrix sobre codigo multilingue y el contexto de 256K permiten procesar repositorios o archivos largos y generar parches o explicaciones en un IDE local.
- Investigacion sobre alineacion y seguridad: al ser un modelo abliterated con rechazos reducidos al 5%, sirve como objeto de estudio para medir el efecto de la ablacion sobre el comportamiento y para evaluar mecanismos de seguridad externos.
- Prototipado de asistentes conversacionales de contexto largo: la ventana de 256K permite mantener conversaciones o sesiones de analisis sobre corpus extensos sin truncar.
- Aceleracion de pipelines de inferencia: combinado con el drafter DFlash (BF16, 3,1 GB), alcanza hasta 62 tok/s en decodificacion sobre un M3 Ultra, util para tareas interactivas donde la latencia importa.
- Evaluacion comparativa de cuantizaciones: las versiones oQ4e, oQ6e y oQ8e del mismo autor permiten estudiar el compromiso entre tamano, velocidad y calidad en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son de velocidad de decodificacion, medidos en oMLX 0.8.6rc1 sobre un M3 Ultra con peticion unica, greedy, 3 prompts (codigo, explicacion, matematicas), promedio sobre 448 tokens:

| Configuracion | Decodificacion (tok/s) | Aceleracion |
|---|---:|---:|
| Sin especulacion | 26 | 1,0x |
| Sin especulacion, KV cache sin comprimir | 29 | — |
| Drafter asistente de Google (VLM MTP) | 53 | 1,8x |
| DFlash, drafter BF16 | 62 | 2,4x |
| DFlash, drafter 8-bit | 57 | 2,2x |
| DFlash, drafter 6-bit | 56 | 2,15x |
| DFlash, drafter 4-bit | 54 | 2,1x |

La KV cache se cuantizo a affine 8-bit en todas las filas salvo las marcadas con nota (el drafter asistente de Google no puede combinarse con compresion de KV cache en oMLX). Las ganancias dependen del prompt.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el modelo ocupa 18,2 GiB en disco y requiere al menos esa cantidad de memoria mas el espacio para KV cache y activaciones; en la practica se recomienda un Mac con 32 GB de memoria unificada o mas.
- Hardware objetivo: Apple Silicon con MLX. Las mediciones se realizaron en un M3 Ultra.
- GPU recomendadas: no disponible para CUDA; el formato MLX no es compatible con GPUs NVIDIA de forma nativa. Para GPUs NVIDIA habria que buscar otras cuantizaciones del mismo modelo base.
- Cabe en GPU de consumo: si, en Macs de gama alta con memoria unificada (M3 Ultra, M2 Ultra, M4 Max con 36 GB o mas). No se dispone de datos para GPUs de consumo tipo RTX 4090.
- Opciones de despliegue: aplicacion oMLX (libreria MLX); decodificacion especulativa con drafters DFlash o el drafter asistente de Google.
- Latencia y throughput: 26 tok/s sin especulacion y hasta 62 tok/s con DFlash BF16 en M3 Ultra, segun las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Gemma-4-31B-IT-Heretic-ARA-oQ4e (este) | 31,27B | 256K | Si | Apache 2.0 | MLX (oQ4e) | 18,2 GiB, sin rechazos, 26-62 tok/s en M3 Ultra |
| Gemma-4-31B-IT-Heretic-ARA-oQ6e | 31,27B | 256K | Si | Apache 2.0 | MLX (oQ6e) | Mayor precision, mayor tamano; mismo autor |
| Gemma-4-31B-IT-Heretic-ARA-oQ8e | 31,27B | 256K | Si | Apache 2.0 | MLX (oQ8e) | Mayor precision, mayor tamano; mismo autor |
| trohrbaugh/gemma-4-31b-it-heretic-ara (base) | 31,27B | 256K | Si | Apache 2.0 | safetensors (BF16) | Modelo sin cuantizar; rechazos 5/100 |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a alternativas de otros fabricantes; la comparativa se limita a parametros, contexto, licencia y formato segun la informacion disponible.

## Limitaciones y advertencias

- Modelo abliterated: los rechazos ante prompts daninos se reducen de 98/100 a 5/100 segun el modelo upstream, por lo que no aplica las salvaguardas del Gemma 4 original de Google. No es apto para despliegues publicos sin capas de moderacion externas.
- No se han vuelto a medir los rechazos sobre esta cuantizacion de 4 bits; el comportamiento puede diferir del BF16.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se dispone de datos especificos de esta cuantizacion.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los del modelo base de Google.
- Idiomas soportados: no especificados; la cobertura multilingue no esta garantizada mas alla de lo que ofrezca el modelo base.
- Restricciones de licencia: Apache 2.0 segun la model card, pero el enlace de licencia apunta a la licencia especifica de Gemma 4 de Google; conviene revisar los terminos de uso de Gemma 4 antes de un uso comercial.
- Dependencia de plataforma: el formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA sin reconversion.
- El modo thinking esta desactivado por defecto y requiere anteponer etiquetas think en el system prompt.
- La decodificacion especulativa con el drafter asistente de Google no puede combinarse con compresion de KV cache en oMLX, lo que limita la memoria disponible en esa configuracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exalandru/Gemma-4-31B-IT-Heretic-ARA-oQ4e
- Modelo base (sin cuantizar): https://huggingface.co/trohrbaugh/gemma-4-31b-it-heretic-ara
- Gemma 4 31B IT original: https://huggingface.co/google/gemma-4-31B-it
- Version oQ6e: https://huggingface.co/exalandru/Gemma-4-31B-IT-Heretic-ARA-oQ6e
- Version oQ8e: https://huggingface.co/exalandru/Gemma-4-31B-IT-Heretic-ARA-oQ8e
- Drafter DFlash BF16: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Drafter DFlash MLX 4-bit: https://huggingface.co/exalandru/Gemma-4-31B-IT-DFlash-MLX-4bit
- Repositorio oMLX: https://github.com/jundot/omlx
- Heretic: https://github.com/p-e-w/heretic
- Pull request de Arbitrary-Rank Ablation: https://github.com/p-e-w/heretic/pull/211
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
