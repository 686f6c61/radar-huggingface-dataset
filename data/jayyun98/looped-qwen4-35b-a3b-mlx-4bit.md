# jayyun98/Looped-Qwen4-35B-A3B-MLX-4bit

## Resumen

Looped-Qwen4-35B-A3B-MLX-4bit es una variante experimental de Qwen4-35B-A3B adaptada para Apple Silicon mediante MLX y cuantizada a 4 bits. La desarrolla el usuario jayyun98 y su innovación principal no reside en un reentrenamiento, sino en una modificación del grafo de ejecución: las capas 12 a 27 (índices basados en cero) se ejecutan dos veces, compartiendo pesos pero manteniendo cachés independientes, mientras que el resto de capas se ejecuta una sola vez.

El modelo parte de los pesos originales de Qwen/Qwen4-35B-A3B (licencia Apache 2.0) y de la conversión a 4 bits para MLX publicada por mlx-community. La superposición (overlay) de dos pasadas no fue entrenada ni ajustada: es un artefacto de inferencia que modifica el recorrido de las activaciones a través de las capas recurrentes. El paquete incluye la base de 31,26 GB en el directorio `base/`, el overlay y un runner propio (`run.py`) que lee la base local sin descargar un segundo modelo.

Se trata de un artefacto de investigación con cero descargas y cero likes en el momento de redactar esta ficha. Su relevancia es acotada: demuestra una técnica de profundidad recurrente sobre un MoE de 35B parámetros totales y 3B activos, pero solo es ejecutable en Apple Silicon mediante el runner incluido, y no es compatible con motores de inferencia estándar como vLLM o SGLang sin portar el bucle y la gestión de caché.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con profundidad recurrente (capas 12-27 ejecutadas dos veces) |
| Parametros totales | 35B (heredados de Qwen4-35B-A3B) |
| Parametros activos | 3B (heredados de Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); el overlay compartido permite bases de 3 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos y overlay); MIT (codigo del runner) |
| Formato de pesos | safetensors (MLX), overlay en `adapter.safetensors` |

## Arquitectura y entrenamiento

La base es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token, según la nomenclatura A3B del modelo original de Qwen. Sobre esa base, el autor aplica una modificación de profundidad recurrente: las capas 12 a 27 se ejecutan dos veces con pesos compartidos y cachés KV independientes por pasada. El resto de capas mantiene una ejecución única. El resultado es un grafo más profundo en la zona media de la red sin incrementar el número de parámetros.

No hay entrenamiento adicional. El overlay no fue ajustado (fine-tuned) y los pesos son los de la conversión a 4 bits de mlx-community, que a su vez deriva de los pesos originales Apache 2.0 de Qwen. La única validación reportada es un piloto pequeño de 4 bits: MBPP 12/16 en ambos modos (una y dos pasadas) y GSM8K 13/16 con una pasada frente a 14/16 con dos pasadas. En ambas tareas, el modo de dos pasadas tardó más. No se documentan datos de entrenamiento, composición del dataset ni técnicas de alineación como RLHF o DPO, ya que el autor no entrena el modelo.

## Capacidades

- Generación de texto autoregresiva mediante el runner `run.py` en Apple Silicon.
- Razonamiento aritmético básico, con un piloto que muestra una mejora marginal en GSM8K al usar dos pasadas (14/16 frente a 13/16).
- Generación de código evaluada en MBPP, sin mejora observada entre una y dos pasadas (12/16 en ambos casos).
- Modo de esfuerzo de razonamiento configurable mediante el flag `--reasoning-effort` (on/off).
- Comparación directa con el modelo base mediante `--passes 1`.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo en la información disponible.

## Casos de uso

- Investigación sobre profundidad recurrente: el modelo sirve para estudiar cómo afecta repetir un bloque de capas a la calidad de las respuestas en tareas de razonamiento, comparando directamente `--passes 1` frente a `--passes 2` sobre la misma base.
- Experimentación en Apple Silicon: desarrolladores con Mac de memoria unificada pueden ejecutar un MoE de 35B en 4 bits sin GPU dedicada, usando el runner incluido y el stack MLX.
- Evaluación de técnicas de ahorro de parámetros: el enfoque de reutilizar pesos en capas intermedias permite explorar si se obtiene más capacidad efectiva sin aumentar el tamaño del modelo.
- Pruebas de aritmética y código a pequeña escala: el piloto de MBPP y GSM8K permite reproducir la comparación entre una y dos pasadas en un conjunto controlado de 16 ejemplos por tarea.
- Docencia y demostraciones: el paquete autocontenido (base, overlay y runner) facilita mostrar en un portátil cómo se modifica el grafo de un transformer sin reentrenar.
- Reproducción de resultados: el hash SHA-256 del overlay (`81d4efc1...`) permite verificar la integridad del artefacto antes de ejecutar experimentos.

## Benchmarks y rendimiento

Los únicos datos publicados son el piloto de 4 bits reportado en la model card del overlay compartido. No hay resultados de MMLU, HumanEval ni otros benchmarks estándar.

| Benchmark | Una pasada (stock) | Dos pasadas | Notas |
|---|---|---|---|
| MBPP | 12/16 | 12/16 | Sin mejora; dos pasadas más lentas |
| GSM8K | 13/16 | 14/16 | Mejora de 1 ejemplo; dos pasadas más lentas |

## Requisitos de hardware

- Memoria unificada: se necesita espacio para la base de 31,26 GB más el overhead de generación; el autor validó el paquete en un M5 Pro con 64 GiB.
- GPU: Apple Silicon exclusivamente (MLX). No se documenta soporte para A100, H100 ni RTX 4090.
- Consumer GPU: no aplica en el sentido habitual; el requisito es un Mac con memoria unificada suficiente, no una GPU discreta.
- Despliegue: solo mediante el runner `run.py` incluido. No es ejecutable en vLLM ni SGLang sin portar el bucle recurrente y su gestión de caché.
- Almacenamiento: el repositorio ocupa 31,3 GB; el autor menciona descargas por shards para reducir disco usando el overlay compartido.
- Latencia y throughput: no disponibles; solo se indica cualitativamente que dos pasadas tardan más que una.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen4-35B-A3B-MLX-4bit | 35B totales / 3B activos | no disponible | Apache 2.0 | MLX safetensors | Experimental, 0 descargas |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Oficial de Qwen |
| Qwen4-35B-A3B-4bit-text (mlx-community) | 35B totales / 3B activos | no disponible | Apache 2.0 | MLX safetensors | Conversión comunitaria |

La diferencia frente a las dos alternativas es exclusivamente el bucle de dos pasadas en las capas 12-27; los pesos base son idénticos. No se dispone de datos de rendimiento comparativos más allá del piloto de 16 ejemplos.

## Limitaciones y advertencias

- El overlay no fue entrenado: no hay garantía de que el bucle de dos pasadas mejore el rendimiento de forma general; el piloto solo cubre 16 ejemplos por tarea.
- En el piloto, dos pasadas fueron más lentas en ambas tareas, con una mejora de un solo ejemplo en GSM8K y ninguna en MBPP.
- Solo funciona en Apple Silicon con MLX y el runner incluido; no es portable a vLLM ni SGLang sin una adaptación del bucle y de la caché.
- Cero descargas y cero likes: no hay validación comunitaria ni reportes de uso en producción.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación.
- La licencia Apache 2.0 permite uso comercial de los pesos y el overlay, pero el runner es MIT y el autor no ofrece garantías sobre el comportamiento del bucle.
- El repositorio de 31,3 GB exige planificar el almacenamiento y la memoria unificada antes de la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX-4bit
- Overlay compartido (bases de 3 y 6 bits, descargas por shards): https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conversión a 4 bits de mlx-community: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text/tree/a273992c21ffb7ce7fdfd67c360a6497d5bb364f
