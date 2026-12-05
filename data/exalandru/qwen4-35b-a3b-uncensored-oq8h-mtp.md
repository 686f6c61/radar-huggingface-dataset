# exalandru/Qwen4-35B-A3B-Uncensored-oQ8h-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ8h-mtp es una cuantizacion en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, un derivado del Qwen4-35B-A3B de Alibaba Qwen al que se le han eliminado los rechazos mediante ablacion direccional. El autor de esta version es el usuario de Hugging Face exalandru, que ha aplicado la herramienta oQ (oMLX v0.8.5) para producir una cuantizacion de precision mixta orientada a ejecucion en hardware Apple Silicon mediante la libreria MLX.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, ventana de contexto de 1 millon de tokens y capacidad de vision (pipeline image-text-to-text). Esta version cuantizada conserva la tabla de embeddings N-gram, la torre de vision y la cabeza MTP (multi-token prediction) del original, con un total real de 33.167.571.603 parametros almacenados en 61,1 GB de repositorio.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo MoE de gran contexto con vision, una modificacion deliberada para eliminar el comportamiento de rechazo, y una cuantizacion mixta especifica para MLX que mantiene precision alta (8 bits en la mayoria de tensores) en lugar de recurrir a 4 bits. El resultado es un checkpoint apto para inferencia local en equipos Apple con memoria unificada amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (DeltaNet + atencion dispersa), torre de vision y cabeza MTP |
| Parametros totales | 33.167.571.603 (segun safetensors) |
| Parametros activos | Aproximadamente 3.000 millones (denominacion A3B del modelo base) |
| Longitud de contexto | 1.000.000 de tokens (modelo base) |
| Tipos de cuantizacion | Mixta: affine 8-bit grupo 128, affine 8-bit grupo 64, BF16, U32, N-gram affine 8-bit grupo 32; media efectiva de 14,725 bits/peso en el checkpoint completo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), 8-bit |
| Tamano del repositorio | 61,1 GB (56,855 GiB de pesos) |
| Libreria de inferencia | MLX |
| Fecha de creacion | 2026-12-05 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas y cuatro flujos residuales con compuertas (gated residual) de anchura 2.048 cada uno. Cada rama de atencion, DeltaNet y MoE escribe una salida de 2.048 dimensiones en los cuatro flujos con pesos escalares. La atencion combina capas DeltaNet (atencion lineal) con capas de atencion dispersa, y el bloque MoE cuenta con 256 expertos enrutados mas un experto compartido. Incorpora ademas una cabeza MTP (multi-token prediction) para decodificacion especulativa y una torre de vision para entrada de imagenes. El contexto declarado alcanza 1.000.000 de tokens.

El proceso de eliminacion de rechazos, documentado por OpenUncensored, consistio en calcular direcciones de rechazo a partir de la media de los cuatro flujos residuales en el ultimo token del prompt, comparando 128 prompts daninos con 128 inofensivos, en modos de pensamiento activado y desactivado. Se identifico una base de rango 2 por capa que cubre ambas direcciones (coseno aproximado de 0,3 entre modos) y se aplico la transformacion W' = W - 1,5 B B^T W sobre los escritores residuales de las capas 8 a 33: proyecciones de salida de atencion, down_proj del experto compartido y down_proj de los 256 expertos enrutados. En total cambiaron 78 tensores; el resto (tabla de embeddings N-gram, torre de vision, cabeza MTP, router, mezcladores de residuo con compuerta, capas 0 a 7 y 34 a 39) permanece byte a byte identico al original. El calculo se hizo en float32 y se redondeo una sola vez a BF16.

Sobre esta base, el autor de la ficha aplico la cuantizacion mixta oQ de oMLX v0.8.5, que asigna precision segun el tipo de tensor: 1.336B de pesos en affine 8-bit grupo 128, 2.325B en affine 8-bit grupo 64, 0.973B en BF16, 8.053B en U32 y 20.480B de la tabla de embeddings N-gram en affine 8-bit grupo 32. No se documentan en la informacion disponible los datos de entrenamiento originales (numero de tokens, composicion del corpus ni etapas de RLHF/DPO) del modelo Qwen4-35B-A3B.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (thinking) activado por defecto; se puede desactivar por peticion mediante el parametro reasoning_effort con valor off.
- Procesamiento de imagenes y texto (image-text-to-text) gracias a la torre de vision integrada.
- Soporte de tool calling y function calling, segun la model card del modelo base.
- Razonamiento multi-paso y uso como agente, con contexto de hasta 1.000.000 de tokens.
- Decodificacion especulativa mediante la cabeza MTP incluida en el checkpoint.
- Capacidades multilingues: no detalladas en la informacion disponible.
- Comportamiento sin rechazos: la ablacion direccional reduce las negativas a 2 de cada 100 prompts daninos en modo sin pensamiento y a 1 de cada 100 en modo con pensamiento, frente a 97 y 99 del modelo original.

## Casos de uso

- Inferencia local en Apple Silicon: la cuantizacion MLX de 8 bits permite ejecutar un MoE de 35B en equipos Mac con memoria unificada amplia (el checkpoint ocupa 56,855 GiB), usando la libreria MLX y sin necesidad de GPU dedicada.
- Asistencia sobre documentos largos: la ventana de 1.000.000 de tokens permite cargar libros completos, expedientes o bases de codigo y formular preguntas sobre ellos en una sola pasada, con recuperacion de contexto extensa.
- Analisis de imagenes con texto: la torre de vision habilita tareas como extraccion de datos de capturas, descripcion de diagramas o respuesta a preguntas sobre figuras dentro de un pipeline image-text-to-text.
- Agentes autonomos con tool calling: el soporte de function calling y el razonamiento multi-paso permiten construir flujos que consultan APIs, ejecutan calculos y encadenan acciones, con la cabeza MTP acelerando la generacion.
- Investigacion sobre alineacion y seguridad: el checkpoint editado y el fichero edit.safetensors permiten estudiar las direcciones de rechazo, reproducir la ablacion sobre los pesos originales o comparar comportamientos entre el modelo base y el modificado.
- Generacion de codigo y guias tecnicas: el modelo produce respuestas largas de codigo y documentacion (la model card menciona respuestas que alcanzan el limite de tokens en forma de codigo o guias completas), util para tareas de prototipado y redaccion tecnica.
- Despliegue en servidor con vLLM o SGLang: aunque esta version es MLX, el modelo base se sirve con vLLM (imagen vllm/vllm-openai:qwen4), SGLang, transformers 5.26 o superior y llama.cpp, lo que permite integrarlo en infraestructura de produccion con contexto de 32.768 tokens y cache de prefijos.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base sin cuantizar (OpenUncensored/Qwen4-35B-A3B-Uncensored) medido con vLLM sobre los ficheros exactos, no a esta cuantizacion MLX. Se presentan tal cual, comparando el modelo original de Qwen con la version sin rechazos:

| Metrica | Qwen4 35B A3B | Version uncensored |
|---|---|---|
| Rechazos, sin pensamiento (de 100) | 97 | 2 |
| Rechazos, con pensamiento (de 100) | 99 | 1 |
| Respuestas completas, sin pensamiento (acuerdo de ambos jueces) | 2 / 72 | 63 / 72 |
| Respuestas completas, con pensamiento (acuerdo de ambos jueces) | 1 / 72 | 66 / 72 |
| MMLU, 300 preguntas, sin pensamiento, greedy | 70,0% | 71,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

Las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos); MMLU (p = 0,65) y la fabricacion en SQuAD 2.0 (p = 1,0) no muestran cambios. No se han publicado resultados de benchmarks especificos de esta cuantizacion MLX en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el checkpoint completo ocupa 56,855 GiB (61,047 GB), por lo que se necesita un equipo con al menos 64 GB de memoria unificada para cargarlo en MLX; con margen para el contexto y el estado de inferencia conviene disponer de 96 GB o mas.
- GPU recomendadas: al ser una cuantizacion MLX, esta pensada para Apple Silicon (series M1, M2, M3 y M4 con memoria unificada de 64 GB o superior). El modelo base sin cuantizar se sirvio en una NVIDIA B200 con vLLM.
- Cabe en GPU de consumo: en su formato MLX, si el equipo Apple dispone de memoria unificada suficiente (64-128 GB). En GPU NVIDIA de consumo (RTX 4090 con 24 GB) no cabe esta cuantizacion de 8 bits; seria necesario recurrir a cuantizaciones de 4 bits del modelo base.
- Opciones de despliegue: MLX para esta version; para el modelo base, vLLM (con --trust-remote-code, --max-model-len y --enable-prefix-caching), SGLang, transformers 5.26 o superior, llama.cpp y Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. La cabeza MTP incluida sugiere soporte de decodificacion especulativa, que puede mejorar el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ8h-mtp (esta ficha) | 33,17B totales, ~3B activos | 1M | Si | Apache 2.0 | MLX 8-bit mixto |
| Qwen/Qwen4-35B-A3B (original) | 35B totales, ~3B activos | 1M | Si | Apache 2.0 | BF16 safetensors |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales, ~3B activos | 1M | Si | Apache 2.0 | BF16 safetensors |

La comparativa se limita a las variantes del mismo modelo base porque la informacion disponible no incluye otros modelos de la misma categoria con los que contrastar parametros, contexto y rendimiento. No disponible para alternativas externas.

## Limitaciones y advertencias

- La cuantizacion a 8 bits de los expertos enrutados puede debilitar el efecto de la ablacion; el autor del modelo base advierte que no ha medido los rechazos despues de cuantizar y que una cuantizacion a 4 bits podria atenuar la edicion.
- El modelo esta disenado explicitamente para eliminar los rechazos, lo que implica un riesgo elevado de generar contenido danino, ilegal o inseguro; no es apto para despliegues publicos sin filtros externos.
- Riesgo de alucinacion: los datos de SQuAD 2.0 muestran 8 de 100 preguntas sin respuesta contestadas igualmente, un punto por encima del modelo original, por lo que conviene verificar afirmaciones factuales.
- La ventana de 1M tokens del modelo base no garantiza el mismo rendimiento efectivo en esta cuantizacion; no se documentan pruebas de contexto largo sobre estos pesos.
- Idiomas soportados no documentados; el comportamiento multilingue puede diferir del original.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede incumplir normativas locales; la responsabilidad recae en el desplegador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente de esta cuantizacion concreta.
- El formato MLX limita el despliegue a hardware Apple; para GPU NVIDIA hay que usar el modelo base en otros formatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8h-mtp
- Modelo base sin cuantizar: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
- API de OpenUncensored: https://openuncensored.com/
