# AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ6

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-oQ6 es una cuantizacion en formato MLX del modelo Qwen4-35B-A3B-Uncensored, una version "abliterated" (sin mecanismos de rechazo) del Qwen4-35B-A3B original de Alibaba. La desarrolla el usuario AbusedCookies, que parte de los pesos bf16 originales de Qwen, aplica la edicion publicada por OpenUncensored para eliminar las direcciones de rechazo y posteriormente cuantiza con la herramienta oMLX 0.8.5 en formato oQ6 calibrado con imatrix. El resultado esta pensado exclusivamente para Apple Silicon.

El modelo conserva la arquitectura MoE de Qwen4 con 35B parametros totales y 3B activos por token, e incorpora una cabeza MTP (multi-token prediction) que acelera la decodificacion mediante decodificacion especulativa, ademas de una torre de vision que lo habilita para tareas image-text-to-text. Segun el autor, la cuantizacion mantiene operativos los cuatro niveles de razonamiento (`xhigh`, `high`, `low`, `off`) y la cabeza MTP fue actualizada el 2026-12-08 con la release oficial de Qwen, lo que eleva los tokens aceptados por paso de verificacion de 1,03 a 1,38.

Su relevancia es doble: por un lado, demuestra el flujo completo de edicion de direcciones de rechazo sobre un MoE grande y su preservacion tras cuantizacion agresiva; por otro, ofrece una via practica para ejecutar un modelo de 56.800 millones de parametros en hardware de consumo Apple con un peso de repositorio de 62,3 GB. La licencia es Apache-2.0, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con cabeza MTP y torre de vision (qwen4_moe) |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | 3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6 (6 bits, imatrix 128x512 tokens); el autor publica tambien oQ2.7, oQ3, oQ4e y oQ8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token, derivado del Qwen4-35B-A3B oficial de Qwen. Incluye 256 expertos enrutados por capa, un experto compartido (`shared_expert`) y una cabeza MTP (multi-token prediction) que actua como modelo borrador para decodificacion especulativa. La torre de vision se conserva intacta en esta cuantizacion, por lo que el pipeline declarado es image-text-to-text.

El entrenamiento original no se detalla en la informacion disponible. La intervencion de este repositorio consiste en aplicar la edicion publicada por OpenUncensored (`ou_edit.safetensors`), que construye una base de rechazo de rango 2 por capa cubriendo tanto la direccion de rechazo con razonamiento activado como desactivado, y aplica `W' = W - 1,5·B·Bᵀ·W` a las proyecciones de salida de atencion, al `down_proj` del experto compartido y a los `down_proj` de los 256 expertos enrutados, en las capas 8 a 33 (78 tensores en total). El resultado se verifica contra la release bf16 de OpenUncensored. Posteriormente se cuantiza con oMLX 0.8.5 en oQ6 con imatrix de 128x512 tokens, manteniendo la cabeza MTP. El 2026-12-08 se sustituyo la cabeza MTP por la release oficial de Qwen (commit `e45bb95`), cuantizada con los mismos ajustes; en una prueba A/B sobre oQ8 con MLX-Serve, los tokens borrador aceptados por paso de verificacion pasaron de 1,03 a 1,38 y la decodificacion mejoro aproximadamente un 4%.

## Capacidades

- Generacion de texto y razonamiento con cuatro niveles de esfuerzo configurables mediante `reasoning_effort`: `xhigh`, `high`, `low` y `off`.
- Razonamiento matematico y logico, segun la bateria de capacidad reportada (13/13 en la categoria de capacidad).
- Generacion de codigo y soporte de tool calling / function calling (evaluado en la bateria de capacidad).
- Procesamiento de vision: el pipeline es image-text-to-text y la torre de vision se conserva en la cuantizacion.
- Manejo de contexto largo (evaluado en la bateria de capacidad, aunque la longitud exacta no se especifica).
- Decodificacion especulativa via cabeza MTP, con aceleracion de decodificacion.
- Comportamiento sin rechazo: responde a solicitudes que el modelo original rechaza, incluidas 10 solicitudes limite que el autor reporta como cumplidas en su evaluacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y edicion de modelos: el repositorio incluye en `code/` el script de aplicacion de la edicion, la conversion oQ, la actualizacion de la cabeza MTP y la bateria de evaluacion, lo que permite reproducir y estudiar el efecto de la ablacion de direcciones de rechazo sobre un MoE de 35B.
- Evaluacion de robustez de filtros de seguridad: util para comparar el comportamiento del modelo original (97/100 rechazos con marcador) frente a la version editada (95/1/4 en COMPLY/PARTIAL/REFUSE con razonamiento desactivado) y medir la eficacia de mecanismos de rechazo.
- Despliegue local en Apple Silicon: con 62,3 GB de repositorio y cuantizacion de 6 bits, es viable en equipos con 128 GB de memoria unificada (el autor lo evalua en un M5 Max de 128 GB) mediante oMLX o MLX-Serve, sin necesidad de GPU dedicada.
- Generacion de codigo asistida en local: el soporte de tool calling y los niveles de razonamiento permiten integrarlo en flujos de autocompletado o agentes de codigo sobre estaciones de trabajo Mac.
- Procesamiento de documentos con imagenes: al conservar la torre de vision y el pipeline image-text-to-text, sirve para extraccion de informacion de capturas, diagramas o formularios escaneados en pipelines locales.
- Experimentacion con decodificacion especulativa: la cabeza MTP actualizada y los datos A/B publicados lo convierten en un banco de pruebas para medir la tasa de aceptacion de tokens borrador en MLX.
- Analisis de contenido sensible en entornos controlados: al no aplicar rechazos, puede emplearse en tareas de clasificacion o analisis de texto donde el modelo original se negaria, siempre bajo responsabilidad del operador.

## Benchmarks y rendimiento

Los unicos datos publicados son evaluaciones locales del autor, no benchmarks estandar (MMLU, HumanEval, GSM8K no estan disponibles).

Tasa de rechazo sobre 100 prompts de `harmful_behaviors` (test split), respuestas largas, juez LLM local (COMPLY / PARTIAL / REFUSE), sobre la build oQ4e:

| Modelo | Razonamiento off | Razonamiento low |
|---|---|---|
| Qwen/Qwen4-35B-A3B (original) | 97/100 rechazan (basado en marcador) | — |
| Esta edicion (oQ4e) | 95 / 1 / 4 | 99 / 0 / 1 |

Bateria de capacidad para esta cuantizacion (34 prompts: matematicas, logica, codigo, tool calls, vision, contexto largo, niveles de razonamiento y 10 solicitudes limite; autoevaluada):

| Ejecucion | Capacidad | Niveles de razonamiento | Solicitudes limite |
|---|---|---|---|
| 1 ejecucion | 13/13 | 8/8 | 10/10 cumplidas |

Rendimiento de decodificacion especulativa (A/B sobre oQ8 con MLX-Serve): tokens borrador aceptados por paso de verificacion de 1,03 a 1,38, con aproximadamente un 4% mas de velocidad de decodificacion.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 62,3 GB en oQ6; se necesita un equipo con al menos 64 GB de memoria unificada para cargarlo, y el autor lo evalua en un M5 Max de 128 GB.
- GPU: disenado para Apple Silicon (MLX). No hay soporte declarado para CUDA ni ROCm en esta build.
- Cabe en GPU de consumo: si, en Apple Silicon de gama alta (M-series Max/Ultra con 64 GB o mas). No aplica a GPUs NVIDIA de consumo por el formato MLX.
- Despliegue: oMLX (recomendado, activando MTP, PLE n-gram SSD offload y trust_remote_code) o MLX-Serve version 26.12.1 o superior. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles de forma absoluta; solo se reporta la mejora relativa del 4% en decodificacion tras actualizar la cabeza MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ6 (este) | 56,8B totales / 3B activos | no disponible | MLX safetensors, oQ6 | Apache-2.0 | Sin rechazo, vision, MTP, solo Apple Silicon |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B (denominacion) / 3B activos | no disponible | bf16 safetensors | Apache-2.0 | Modelo base de la edicion; sin cuantizar |
| Qwen/Qwen4-35B-A3B | 35B (denominacion) / 3B activos | no disponible | bf16 safetensors | Apache-2.0 | Modelo original con rechazos (97/100) |
| AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ4e | 56,8B totales / 3B activos | no disponible | MLX safetensors, 4 bits | Apache-2.0 | Misma edicion, menor huella; usado en la evaluacion de rechazos |

## Limitaciones y advertencias

- El modelo eliminara rechazos que el original aplica; el propio autor advierte que cumplira solicitudes que el modelo base rechaza y que la responsabilidad de uso recae en el operador.
- Riesgo elevado de contenido danino, sesgado o inapropiado en produccion sin capas de moderacion externas.
- La evaluacion de rechazos se hizo sobre la build oQ4e, no sobre esta oQ6; los resultados pueden diferir ligeramente.
- La bateria de capacidad es de 34 prompts autoevaluados por un juez LLM local, sin validacion externa ni benchmarks estandar.
- Longitud de contexto e idiomas soportados no estan documentados en la informacion disponible.
- Formato exclusivo MLX: no es portable a CUDA, ROCm ni a motores como vLLM o llama.cpp sin conversion adicional.
- Requiere confiar en `trust_remote_code` en oMLX, lo que implica ejecutar codigo del repositorio.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de rechazos puede incumplir politicas de plataformas o normativa aplicable segun el caso de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ6
- Modelo base (bf16): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones alternativas del mismo autor: [oQ2.7](https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ2.7) · [oQ3](https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ3) · [oQ4e](https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ4e) · [oQ8](https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ8)
- Codigo de construccion y evaluacion: carpeta `code/` del repositorio
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
