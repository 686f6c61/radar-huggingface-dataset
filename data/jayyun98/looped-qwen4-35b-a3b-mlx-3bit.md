# jayyun98/Looped-Qwen4-35B-A3B-MLX-3bit

## Resumen

Looped-Qwen4-35B-A3B-MLX-3bit es una distribucion experimental que combina los pesos 3-bit en formato MLX del modelo Qwen4-35B-A3B (un MoE de 35 000 millones de parametros totales con 3 000 millones activos, publicado por Qwen bajo licencia Apache 2.0) con un adaptador que introduce ejecucion recurrente en profundidad: las capas 12 a 27 (indice base cero) se ejecutan dos veces compartiendo pesos pero manteniendo caches independientes. El paquete lo publica el usuario jayyun98 en Hugging Face y esta pensado exclusivamente para generacion de texto en Apple silicon mediante un runner propio en Python.

El modelo base es un transformer con arquitectura Mixture-of-Experts; el overlay recurrente no ha sido ajustado con fine-tuning, sino que actua como un adaptador de inferencia que modifica el grafo de ejecucion. El repositorio ocupa 24,4 GB e incluye los pesos base en `base/`, el adaptador `adapter.safetensors` y el script `run.py`. La validacion publicada se limita a comprobaciones de generacion y coherencia de cache en un Apple M5 Pro con 64 GiB de memoria unificada; no se reportan metricas de precision para esta cuantizacion de 3 bits.

Su relevancia es acotada pero clara: demuestra una tecnica de profundidad recurrente aplicada sobre un MoE grande en hardware de consumo Apple, con un ecosistema de 32 releases paralelos (GGUF, FP8, BF16, 4-bit y 8-bit MLX) y un benchmark comparativo que favorece la variante 4-bit para tareas de codigo y reparacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con ejecucion recurrente en profundidad (capas 12-27 ejecutadas dos veces) |
| Parametros totales | 35B (35 000 millones) |
| Parametros activos | 3B (3 000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit (MLX); existen releases 4-bit, 8-bit MLX, FP8, BF16 y GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos y overlay); runner MIT (`LICENSE-code`) |
| Formato de pesos | MLX safetensors (`adapter.safetensors` + base en `base/`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con capas Mixture-of-Experts del modelo Qwen4-35B-A3B original de Qwen, con 35B parametros totales y 3B activos por token. Sobre ese grafo, el overlay introduce un bucle de profundidad recurrente: las capas 12 a 27 (zero-based) se ejecutan dos veces compartiendo los mismos pesos pero con caches KV independientes por pasada, mientras que el resto de capas se ejecuta una sola vez. El adaptador `adapter.safetensors` (SHA-256 `81d4efc1ccb19b3ae0a81e90e5505fb15d9c0daec1ee3c028dd3942cf7354b42`) no fue entrenado con fine-tuning; es un mecanismo de inferencia que altera el orden de ejecucion.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La innovacion tecnica destacable es precisamente el bucle recurrente: permite aumentar la profundidad efectiva de la red sin anadir parametros, a costa de duplicar el coste computacional de 16 de las capas. El runner admite `--passes 1` para recuperar el comportamiento original sin bucle, y `--reasoning-effort off` para desactivar el modo de razonamiento.

## Capacidades

- Generacion de texto autoregresiva en Apple silicon mediante MLX y el runner `run.py`.
- Razonamiento matematico basico (el ejemplo oficial es `17 × 24`), con control de esfuerzo de razonamiento via `--reasoning-effort`.
- Ejecucion de tareas de codigo y reparacion: en el benchmark emparejado del autor (4-bit), la variante Trained T2 resolvio 16/24 tareas de concurso y 31/32 de reparacion con un limite de 1024 tokens.
- Profundidad recurrente configurable: dos pasadas por defecto en las capas 12-27, o una pasada con `--passes 1`.
- Cache KV independiente por pasada, con verificacion de coherencia entre prefijo cacheado y prefijo completo.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues especificas.

## Casos de uso

- Prototipado de investigacion sobre profundidad recurrente en Apple silicon: el paquete permite comparar directamente `--passes 2` frente a `--passes 1` sobre los mismos pesos 3-bit, aislando el efecto del bucle sin reentrenar.
- Generacion de codigo y reparacion de errores en local: el benchmark del autor muestra 31/32 tareas de reparacion resueltas en la variante 4-bit, lo que lo hace util para asistentes de correccion de codigo en entornos sin GPU NVIDIA.
- Razonamiento matematico de un solo paso: el runner expone `--reasoning-effort` para alternar entre respuestas directas y cadenas de razonamiento en consultas aritmeticas o de logica sencilla.
- Experimentacion con cuantizacion agresiva: el bundle 3-bit sirve para medir la degradacion de calidad frente a los releases 4-bit, 8-bit, FP8 y BF16 del mismo autor, todos disponibles en la misma coleccion.
- Despliegue local en portatiles Apple con memoria unificada: el autor valido la generacion completa en un M5 Pro con 64 GiB, lo que permite ejecutar un MoE de 35B en un equipo de escritorio sin GPU dedicada.
- Evaluacion de caches en inferencia con prefijos largos: el runner verifica la coincidencia entre ejecucion con cache y con prefijo completo, util para studiar tecnicas de prompt caching en arquitecturas recurrentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para esta cuantizacion de 3 bits en la informacion disponible. El autor indica explicitamente que la comprobacion de 3-bit es un chequeo de runtime y que el benchmark emparejado de calidad se realizo sobre la base 4-bit.

Los unicos datos numericos publicados corresponden a la comparativa entre adaptadores sobre la base 4-bit, con un limite de 1024 tokens:

| Modelo / adaptador | Tareas de concurso (de 24) | Tareas de reparacion (de 32) |
|---|---|---|
| Trained T2 (4-bit MLX) | 16/24 | 31/32 |
| Titus v2.2 T3 | 11/24 | 28/32 |

Datos de validacion del bundle 3-bit: en seis comprobaciones sobre la base 3-bit completa, la ejecucion con cache y con prefijo completo coincidio en el siguiente token greedy; el mayor error absoluto medio de logits fue 0,442. Un prompt de dos pasadas supero el umbral de 0,35 MAE cuando cambio la particion de prefill; con la misma particion (45 tokens de prompt y luego 1) una implementacion separada coincidio bit a bit en logits y en los 56 estados de cache.

## Requisitos de hardware

- VRAM/memoria unificada: 24,32 GB solo para los pesos base 3-bit, mas el overhead de generacion y las caches de las dos pasadas. El autor lo valido en un Apple M5 Pro con 64 GiB de memoria unificada.
- GPU recomendadas: exclusivamente Apple silicon (MLX). No hay soporte para GPUs NVIDIA, AMD ni para CPU generica en este paquete concreto.
- Cabe en GPU de consumo: si, en equipos Apple con al menos 32 GiB de memoria unificada (64 GiB recomendado por el autor). No cabe en GPUs consumer NVIDIA de 24 GB porque el formato es MLX.
- Opciones de despliegue: runner propio `run.py` con Python 3.12 y `huggingface-hub==1.33.0`. El autor advierte que la cuantizacion no hace ejecutable el bucle en vLLM ni en SGLang: esos motores necesitarian un port del bucle y de la gestion de caches. Existe un GGUF de 17,43 GB para chat en CPU y releases FP8 y BF16 para NVIDIA, pero son paquetes distintos.
- Latencia y throughput: no disponibles. Solo se documenta que la generacion y las comprobaciones de cache pasaron en el M5 Pro con 64 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen4-35B-A3B-MLX-3bit | 35B totales / 3B activos | no disponible | Sin benchmark publicado para 3-bit | Apache 2.0 (runner MIT) | MLX, Apple silicon |
| Looped-Qwen4-35B-A3B-MLX (4-bit, Trained T2) | 35B totales / 3B activos | no disponible | 16/24 concurso, 31/32 reparacion (limite 1024 tokens) | Apache 2.0 | MLX, Apple silicon |
| Looped-Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | GGUF, 17,43 GB, CPU chat |
| Looped-Qwen4-35B-A3B-FP8 / BF16 | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | NVIDIA (preview) |

El autor mantiene 32 releases en la misma coleccion, con la variante 4-bit MLX (Trained T2) como recomendacion oficial para Apple silicon. La diferencia clave entre releases es la cuantizacion y el motor de ejecucion, no la arquitectura.

## Limitaciones y advertencias

- La cuantizacion de 3 bits no tiene benchmark de precision publicado; el propio autor recomienda la base 4-bit para el ajuste evaluado en el benchmark emparejado.
- En una prueba de dos pasadas, un prompt supero el umbral de 0,35 MAE de error de logits cuando cambio la particion de prefill; el runner esta verificado solo para los casos de smoke documentados.
- El overlay no fue fine-tuned: el bucle recurrente puede degradar la calidad respecto al modelo original y no hay evaluacion sistematica de ese efecto.
- El bucle no es ejecutable en vLLM ni en SGLang sin un port del mecanismo de recurrencia y de la gestion de caches; el despliegue en produccion con esos motores no es posible tal cual.
- Dependencia estricta de Apple silicon y MLX: no hay soporte para GPUs NVIDIA ni CPU en este paquete concreto (existen releases separados para esos entornos).
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de fidelidad ni de sesgos.
- Idiomas soportados no documentados; no hay garantia de comportamiento multilingue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor lo etiqueta como experimental; no hay evidencia de uso en produccion.
- La licencia Apache 2.0 permite uso comercial de los pesos y del overlay, pero el runner tiene licencia MIT y debe verificarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX-3bit
- Paquete MLX 4-bit (recomendado por el autor): https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX
- Guia HOWTO del paquete 4-bit: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX/blob/main/docs/HOWTO.md
- Benchmarks comparativos: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX/blob/main/docs/BENCHMARKS.md
- Comparativa de 32 releases: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX/blob/main/docs/ADAPTER_COMPARISON.md
- GGUF para chat en CPU: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-GGUF
- Preview MLX 8-bit: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX-8bit
- Preview FP8 para NVIDIA: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-FP8
- Preview BF16 para NVIDIA: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-BF16
- Coleccion completa de releases: https://huggingface.co/collections/jayyun98/looped-qwen4-35b-a3b-6b1b2aac0967d060769816f8
- Modelo base original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos 3-bit MLX de mlx-community: https://huggingface.co/mlx-community/Qwen4-35B-A3B-3bit-text/tree/4516e87f30a760cf71d80a71b3f36fbdd866242a
