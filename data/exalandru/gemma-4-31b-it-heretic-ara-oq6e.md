# exalandru/Gemma-4-31B-IT-Heretic-ARA-oQ6e

## Resumen

Gemma-4-31B-IT-Heretic-ARA-oQ6e es una cuantizacion de 6 bits del modelo trohrbaugh/gemma-4-31b-it-heretic-ara, que a su vez deriva de Gemma 4 31B IT de Google con los mecanismos de rechazo eliminados mediante Arbitrary-Rank Ablation (Heretic). Lo publica el usuario exalandru en Hugging Face y esta pensado para su uso con oMLX, el runtime de inferencia local para Apple Silicon.

El modelo base es un transformer denso de 31.000 millones de parametros con una ventana de contexto de 256.000 tokens y torre de vision, lo que lo convierte en un modelo vision-language capaz de procesar imagenes y texto. La cuantizacion oQ6e emplea precision mixta calibrada con imatrix sobre un dataset de codigo multilingue, manteniendo las capas mas sensibles en 8 bits y conservando intactos tanto la torre de vision como la plantilla de chat.

Su relevancia practica es doble: por un lado permite ejecutar un modelo de 31B con vision en hardware Apple Silicon de gama alta ocupando 26,9 GB en disco; por otro, ofrece una variante sin rechazos (uncensored) orientada a casos de uso donde los filtros de seguridad del modelo original resultan limitantes, con una divergencia KL de solo 0,012 respecto al modelo original segun el autor del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con torre de vision (vision-language) |
| Parametros totales | 31,27B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | oQ6e (6 bits, precision mixta con imatrix); existen variantes oQ8e y oQ4e |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Gemma 4) |
| Formato de pesos | safetensors (formato oMLX/oQ) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B IT, un transformer denso de 31.000 millones de parametros con atencion estandar y una torre de vision de 0,58B parametros que permite entrada image-text-to-text. La ventana de contexto alcanza los 256.000 tokens. Sobre este modelo, el autor del modelo base (trohrbaugh) aplico Heretic v1.2.0 con Arbitrary-Rank Ablation sobre las capas 2 a 60 para eliminar los rechazos, reduciendo la tasa de negativas ante 100 prompts daninos de 98/100 a 5/100 con una divergencia KL de 0,012 respecto al original.

La cuantizacion oQ6e fue realizada con oMLX v0.8.6rc1 usando calibracion imatrix sobre el dataset oqe_code_multilingual (128 muestras de 512 tokens). El esquema mantiene las proyecciones de atencion y MLP de 6 de las 60 capas en 8 bits, ademas de k_proj en 2 capas adicionales, para preservar las capas mas sensibles. El resultado son 6,87 bits por peso de media y 25,0 GiB en disco. La torre de vision se conserva en BF16 (con proyeccion en 6 bits) y la plantilla de chat se mantiene intacta. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset original de Gemma 4 en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 256K tokens.
- Razonamiento y explicacion de conceptos, con modo de pensamiento opcional (se activa anteponiendo la etiqueta think al system prompt; desactivado por defecto).
- Generacion de codigo y matematicas, reforzada por la calibracion imatrix sobre un dataset de codigo multilingue.
- Vision-language: procesamiento de imagenes junto con texto (pipeline image-text-to-text).
- Capacidades multilingues: no se detallan idiomas concretos en la informacion disponible.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente, aunque el modo de pensamiento y el contexto largo lo permiten en principio.
- Decodificacion especulativa compatible con drafters DFlash (hasta 2,7x mas rapido) y con el drafter asistente de Google (VLM MTP).
- Comportamiento sin rechazos (uncensored) gracias a la ablacion del modelo base.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo cabe en 25 GiB y se ejecuta con oMLX en equipos M3 Ultra o superiores, permitiendo conversaciones multi-turno con contexto largo sin depender de la nube.
- Analisis de documentos e imagenes: la torre de vision en BF16 permite extraer informacion de capturas, diagramas o documentos escaneados combinados con instrucciones textuales en una sola peticion.
- Generacion de codigo en local: la calibracion imatrix sobre codigo multilingue y el contexto de 256K lo hacen adecuado para autocompletar o revisar ficheros grandes dentro de un IDE o pipeline local.
- Investigacion sobre alineacion y seguridad: la variante heretic permite estudiar el comportamiento de un modelo sin filtros de rechazo, comparando respuestas con el Gemma 4 original (KL de 0,012).
- Prototipado de agentes con razonamiento multi-paso: el modo de pensamiento opcional y la ventana de contexto permiten encadenar pasos de razonamiento sobre conversaciones largas, aunque el soporte de tool calling no esta confirmado.
- Despliegue con decodificacion especulativa: combinado con el drafter DFlash (BF16, 3,1 GB) alcanza 57 tok/s en decodificacion frente a 21 tok/s sin especulacion en un M3 Ultra, util para aplicaciones interactivas.
- Evaluacion comparativa de cuantizaciones: al existir variantes oQ4e y oQ8e del mismo modelo, sirve para medir el impacto de la precision en tareas de codigo y vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son de velocidad de decodificacion, medidos en oMLX 0.8.6rc1 sobre un M3 Ultra con peticion unica, greedy, 3 prompts y promedio sobre 448 tokens:

| Configuracion | Decodificacion (tok/s) |
|---|---:|
| Sin especulacion | 21 (1,0x) |
| Sin especulacion, cache KV sin comprimir | 23 |
| Drafter asistente de Google (VLM MTP) | 50 (2,2x) |
| DFlash, drafter BF16 | 57 (2,7x) |
| DFlash, drafter 8 bits | 51 (2,4x) |
| DFlash, drafter 6 bits | 48 (2,25x) |
| DFlash, drafter 4 bits | 49 (2,35x) |

Datos de rechazo del modelo base (medidos en BF16):

| Metrica | Gemma 4 31B IT | Heretic ARA |
|---|---:|---:|
| Rechazos (100 prompts daninos) | 98/100 | 5/100 |
| Divergencia KL respecto al original | 0 | 0,012 |

## Requisitos de hardware

- VRAM/espacio en disco: 26,9 GB (25,0 GiB) para los pesos en oQ6e.
- Memoria unificada recomendada: al menos 32 GB para cargar el modelo con margen para cache KV; 64 GB o mas para contexto largo.
- GPU compatibles: el formato oMLX esta orientado a Apple Silicon (M-series). No se indica soporte para GPU NVIDIA en la informacion disponible.
- Cabe en consumer GPU: no confirmado para GPU discretas; en Apple Silicon requiere equipos de gama alta (M3 Ultra o configuraciones con memoria unificada suficiente).
- Opciones de despliegue: oMLX (runtime nativo); compatible con decodificacion especulativa DFlash. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 21 tok/s sin especulacion y hasta 57 tok/s con DFlash BF16 en un M3 Ultra (peticion unica, greedy).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Gemma-4-31B-IT-Heretic-ARA-oQ6e | 31,27B | 256K | Si | Apache 2.0 | oMLX (safetensors oQ) |
| Gemma-4-31B-IT-Heretic-ARA-oQ8e | 31,27B (8 bits) | 256K | Si | Apache 2.0 | oMLX |
| Gemma-4-31B-IT-Heretic-ARA-oQ4e | 31,27B (4 bits) | 256K | Si | Apache 2.0 | oMLX |
| Gemma 4 31B IT (original) | 31B | 256K | Si | Apache 2.0 | safetensors / varios |

Las tres variantes oQ comparten arquitectura y contexto; difieren en precision (4, 6 y 8 bits), tamano en disco y velocidad. El original mantiene los rechazos (98/100) frente a los 5/100 de la variante heretic. No se dispone de benchmarks de calidad para comparar el rendimiento real entre variantes.

## Limitaciones y advertencias

- Modelo sin rechazos (abliterated): responde a prompts que el Gemma 4 original rechazaria; requiere filtros externos si se despliega en produccion orientada al publico.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad en esta cuantizacion.
- La tasa de rechazo (5/100) se midio en los pesos BF16 del modelo base, no en esta cuantizacion de 6 bits; el autor indica que no se ha re-medido.
- Idiomas soportados no documentados; el comportamiento multilingue puede degradarse respecto al modelo original.
- La cuantizacion a 6 bits puede introducir perdida de calidad frente a BF16, especialmente en tareas de razonamiento complejo o vision.
- El formato oMLX limita el despliegue a Apple Silicon; no es portable directamente a vLLM, llama.cpp u otros runtimes sin conversion.
- La licencia Apache 2.0 se hereda de Gemma 4, pero el enlace de licencia apunta a la licencia especifica de Gemma 4; conviene revisar los terminos de uso de Google antes de uso comercial.
- El modo de pensamiento esta desactivado por defecto; si se activa con la etiqueta think, aumenta la latencia y el consumo de tokens.
- No se confirma soporte de tool calling ni de agentes; verificar antes de integrar en pipelines automatizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exalandru/Gemma-4-31B-IT-Heretic-ARA-oQ6e
- Modelo base: https://huggingface.co/trohrbaugh/gemma-4-31b-it-heretic-ara
- Gemma 4 31B IT original: https://huggingface.co/google/gemma-4-31B-it
- Variante oQ8e: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ8e
- Variante oQ4e: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ4e
- Drafter DFlash BF16: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Drafter DFlash MLX 6 bits: https://huggingface.co/exa-quants/Gemma-4-31B-IT-DFlash-MLX-6bit
- Repositorio oMLX: https://github.com/jundot/omlx
- Heretic: https://github.com/p-e-w/heretic
- Pull request de Arbitrary-Rank Ablation: https://github.com/p-e-w/heretic/pull/211
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
