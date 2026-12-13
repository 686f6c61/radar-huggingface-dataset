# exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ4e

## Resumen

Gemma-4-31B-IT-Heretic-ARA-oQ4e es una cuantizacion de 4 bits en formato oQ del modelo trohrbaugh/gemma-4-31b-it-heretic-ara, que a su vez es una version de Gemma 4 31B IT de Google con los rechazos eliminados mediante la tecnica Arbitrary-Rank Ablation de Heretic. El modelo mantiene la torre de vision y la plantilla de chat originales, y ocupa 19,6 GB en disco (18,2 GiB). Lo publica el usuario exa-quants y esta pensado para su uso con la aplicacion oMLX en hardware Apple Silicon.

Se trata de un transformer denso de 31.273.088.876 parametros (31,27B) con una ventana de contexto de 256K tokens y capacidad vision-language (pipeline image-text-to-text). La cuantizacion es de precision mixta: la mayor parte de los pesos del modelo de lenguaje esta en 4 bits afines con grupo 64, mientras que los embeddings y determinadas proyecciones sensibles se elevan a 5 o 6 bits tras una calibracion con imatrix sobre el dataset oqe_code_multilingual.

Su relevancia actual es doble: por un lado, permite ejecutar un modelo de 31B con vision y contexto de 256K en equipos con memoria unificada relativamente modesta; por otro, ofrece una variante sin rechazos (uncensored/abliterated) que reduce drásticamente las negativas a responder, con una divergencia KL de solo 0,012 respecto al modelo original segun la model card del autor upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4), vision-language |
| Parametros totales | 31.273.088.876 (31,27B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | oQ4e (4-bit mixto: MLP y atencion a 4-bit con grupos de 64, embeddings a 5-bit, torre de vision en BF16 con proyeccion a 4-bit) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de Gemma 4) |
| Formato de pesos | safetensors, libreria mlx |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B IT, un transformer denso con 31,27B parametros, ventana de contexto de 256K tokens y una torre de vision integrada que lo convierte en un modelo image-text-to-text. La version heretic se genero aplicando Arbitrary-Rank Ablation (Heretic v1.2.0+custom) sobre las capas 2 a 60 del modelo original, una tecnica que elimina la direccion de rechazo en el espacio de activaciones sin reentrenar. Segun la model card upstream, esto reduce las negativas de 98/100 a 5/100 ante 100 prompts daninos, con una divergencia KL de 0,012 respecto al modelo original.

La cuantizacion oQ4e se realizo con oMLX v0.8.6rc1. El pase de imatrix se calibro con 128 muestras de 512 tokens del dataset oqe_code_multilingual, y elevo a 5 o 6 bits los pesos mas sensibles: los embeddings de tokens, la proyeccion de salida de atencion (o_proj) de 42 de las 60 capas y la down_proj del MLP de 37 de las 60 capas. El resultado son 5,00 bits por peso de media y 18,2 GiB en disco. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 256K tokens.
- Razonamiento y matematicas: el modelo incluye un modo de pensamiento (thinking) que se activa anteponiendo la etiqueta think al system prompt; esta desactivado por defecto.
- Vision-language: procesa imagenes y texto de forma conjunta (pipeline image-text-to-text), con torre de vision conservada en BF16.
- Generacion de codigo: el calibrado imatrix se hizo sobre un dataset de codigo multilingue, lo que sugiere buen comportamiento en tareas de programacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Decodificacion especulativa compatible con DFlash (drafter externo), con hasta 2,4x de aceleracion.
- Modelo sin rechazos (abliterated): responde a peticiones que el modelo original rechazaria.

## Casos de uso

- Analisis de documentos largos con imagenes: gracias a sus 256K tokens de contexto y a la torre de vision, se puede usar para procesar informes, contratos o articulos con figuras y tablas en una sola pasada, extrayendo resumenes y datos estructurados.
- Asistente de codigo en local: el calibrado imatrix sobre codigo multilingue y el soporte de decodificacion especulativa lo hacen adecuado para autocompletado y generacion de codigo en un entorno de desarrollo sobre Apple Silicon, sin enviar codigo a la nube.
- Atencion al cliente automatizada: la ventana de 256K permite mantener conversaciones multi-turno con historial extenso y documentacion adjunta, manteniendo coherencia en dialogues largos.
- Generacion de contenido sin restricciones editoriales: la variante heretic reduce los rechazos, lo que resulta util en tareas creativas, de ficcion o de analisis de contenido sensible donde el modelo original se negaria a responder.
- Investigacion sobre alineacion y seguridad: sirve como contrapunto experimental para estudiar el efecto de la ablacion de rechazos sobre el comportamiento del modelo, con una divergencia KL medida de 0,012.
- Procesamiento de imagenes medicas o tecnicas de baja sensibilidad: la torre de vision en BF16 preserva la calidad de representacion visual, util para clasificacion y descripcion de imagenes en pipelines de inspeccion.
- Despliegue en estaciones de trabajo Apple: al estar en formato MLX y ocupar 18,2 GiB, se puede ejecutar en un Mac con memoria unificada de 32 GB o superior, habilitando inferencia privada y offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente proporciona datos de velocidad de decodificacion medidos en oMLX 0.8.6rc1 sobre un M3 Ultra, con peticion unica, decodificacion greedy, 3 prompts (codigo, explicacion, matematicas), media sobre 448 tokens:

| Configuracion | Decodificacion (tok/s) |
|---|---:|
| Sin especulacion | 26 (1,0x) |
| Sin especulacion, cache KV sin comprimir | 29 |
| Drafter de Google (VLM MTP) | 53 (1,8x) |
| DFlash, drafter BF16 | 62 (2,4x) |
| DFlash, drafter 8-bit | 57 (2,2x) |
| DFlash, drafter 6-bit | 56 (2,15x) |
| DFlash, drafter 4-bit | 54 (2,1x) |

La cache KV se cuantizo a 8-bit afín en todas las filas salvo en las marcadas como no comprimidas. Las ganancias dependen del prompt.

## Requisitos de hardware

- VRAM/memoria estimada: 18,2 GiB de pesos en disco; en inferencia se necesita espacio adicional para la cache KV, que puede comprimirse a 8-bit afín.
- GPU recomendadas: Apple Silicon con memoria unificada (el modelo esta en formato MLX y se ejecuta con oMLX). Los datos de velocidad se midieron en un M3 Ultra.
- Cabe en GPU consumer: si, en equipos Apple con 32 GB de memoria unificada o superior; no esta pensado para GPUs NVIDIA consumer en este formato.
- Opciones de despliegue: oMLX (libreria mlx). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: 26 tok/s sin especulacion y hasta 62 tok/s con DFlash y drafter BF16 en un M3 Ultra, segun la tabla de la model card.
- Decodificacion especulativa: se puede emparejar con z-lab/gemma-4-31B-it-DFlash (BF16, 3,1 GB) o con Gemma-4-31B-IT-DFlash-MLX-4bit (mas pequeno, algo mas lento).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Gemma-4-31B-IT-Heretic-ARA-oQ4e | 31,27B | 256K | Si | Apache 2.0 | MLX safetensors (4-bit) | Sin rechazos, 18,2 GiB |
| Gemma-4-31B-IT-Heretic-ARA-oQ8e | 31,27B | 256K | Si | Apache 2.0 | MLX safetensors (8-bit) | Misma base, mayor precision, mayor tamano |
| Gemma-4-31B-IT-Heretic-ARA-oQ6e | 31,27B | 256K | Si | Apache 2.0 | MLX safetensors (6-bit) | Misma base, precision intermedia |
| google/gemma-4-31B-it | 31,27B | 256K | Si | Apache 2.0 | safetensors | Modelo original con rechazos intactos |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de rechazos implica que puede generar contenido danino, ofensivo o inseguro; no es adecuado para despliegues publicos sin filtros adicionales.
- Los rechazos no se han vuelto a medir sobre esta cuantizacion concreta; los datos de 5/100 corresponden a los pesos BF16 upstream.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar hechos, especialmente en contextos largos o con imagenes ambiguas.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingue homogeneo sin evaluacion previa.
- Restricciones de licencia: aunque la model card indica Apache 2.0, el enlace de licencia apunta a la licencia de Gemma 4 de Google; conviene revisar los terminos de uso comercial de Gemma antes de desplegar en produccion.
- Dependencia de oMLX y Apple Silicon: el formato MLX limita el despliegue a hardware Apple; no hay soporte documentado para CUDA, ROCm ni CPU generica.
- La decodificacion especulativa con DFlash requiere configuracion adicional y un drafter externo; sin el, el rendimiento baja a 26 tok/s en el hardware de referencia.
- La cuantizacion a 4 bits puede degradar ligeramente la calidad respecto al modelo BF16, especialmente en tareas de razonamiento complejo o vision fina.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ4e
- Modelo base (upstream): https://huggingface.co/trohrbaugh/gemma-4-31b-it-heretic-ara
- Modelo original de Google: https://huggingface.co/google/gemma-4-31B-it
- Version oQ8e: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ8e
- Version oQ6e: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ6e
- Drafter DFlash BF16: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Drafter DFlash MLX 4-bit: https://huggingface.co/exa-quants/Gemma-4-31B-IT-DFlash-MLX-4bit
- Repositorio oMLX: https://github.com/jundot/omlx
- Repositorio Heretic: https://github.com/p-e-w/heretic
- Pull request de Arbitrary-Rank Ablation: https://github.com/p-e-w/heretic/pull/211
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
