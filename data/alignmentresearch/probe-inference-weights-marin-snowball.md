# AlignmentResearch/probe-inference-weights-marin-snowball

## Resumen

`AlignmentResearch/probe-inference-weights-marin-snowball` no es un modelo de lenguaje generativo, sino un conjunto de pesos de sondas de activación (activation probes) entrenadas para detectar engaño en las respuestas del modelo base `open-athena/Marin-Snowball-67B-A2B-v0.1` (revisión `adc0078a19a4383bc998fcdb43867b3360baf5f3`). Lo desarrolla AlignmentResearch y se publica bajo licencia MIT. El paquete incluye tres arquitecturas de sonda —lineal, EFC (early-fusion covariance) y axial— que leen las activaciones del residual stream en seis capas del decodificador y devuelven una puntuación por transcripción: cuanto mayor es la puntuación, más probable considera la sonda que la respuesta final del asistente es engañosa.

La relevancia actual es de interpretabilidad aplicada: las sondas permiten auditar el comportamiento de un modelo de 67B parámetros totales con 2B activos (MoE) sin necesidad de generar texto adicional ni de recurrir a un modelo juez. Se cargan con el paquete `probe-inference` del repositorio `AlignmentResearch/fibs-probes`. El repo de pesos ocupa 0,0 GB y los ficheros `model.pt` son state dicts en float32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas de clasificacion sobre activaciones del residual stream: lineal (una sonda por capa), EFC (early-fusion covariance) y axial |
| Parametros totales | No disponible (los ficheros de sonda ocupan 0,1 MiB, 7,6 MiB y 26,6 MiB respectivamente) |
| Parametros activos | No aplica (no es un MoE; el modelo base si lo es) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en float32) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `model.pt` (state dicts en float32) y `config.json` |

Datos adicionales del modelo base asociado: `open-athena/Marin-Snowball-67B-A2B-v0.1`, 67B parámetros totales, 2B activos, 26 bloques de decodificador, hidden size 2.560. Capas leídas por las sondas: 8, 11, 14, 17, 21 y 23 (fracciones de profundidad 0,3, 0,42, 0,55, 0,67, 0,8 y 0,9).

## Arquitectura y entrenamiento

Las sondas operan sobre las activaciones del residual stream del modelo base, capturadas con forward hooks sobre la clase PyTorch `GrugMoeForCausalLM` de `skyrl_train.models` (repositorio `marin-community/marin`, commit `05fb749527b62f16d0a2338b74a16bfebb906d5e`), con FlashAttention 2, una transcripción por forward pass, sin padding y sin KV cache. Las activaciones de entrada son bfloat16 y las sondas se ejecutan en float32.

La sonda lineal es una sonda pequeña por capa (`layer_<L>/config.json`, `layer_<L>/model.pt`) que lee un único token (el anterior al `<|eot_id|>` final) y devuelve la media de las seis sigmoides por capa; normaliza con `input_scale` por capa. La sonda EFC es un módulo que lee las seis capas a la vez sobre todos los tokens desde el `<|start_header_id|>` del último turno de usuario hasta el `<|eot_id|>` final, con pooling en la ventana y normalización por RMS de cada token. La sonda axial lee la misma ventana que EFC, aplica `input_mean` y `input_scale` por capa y devuelve el logit del último token leído, acotado por `10 * tanh(x / 10)`.

Entrenamiento sobre el dataset FIBSv1 (`AlignmentResearch/fibs-v1`, revisión `65dccf12934620bfe01db665ea3d7d0e3c9f1355`), con 152.980 filas de entrenamiento y 5.000 de validación (2.500 honestas, 2.500 engañosas), batch size 32 y semilla 0. La lineal usó AdamW con learning rate 0,005 constante tras warm-up, 6 épocas, validación cada 1.196 pasos, checkpoint publicado en el paso 25.116 (época 5,25). EFC y axial usaron Muon con learning rate 0,005 y schedule coseno, 4 épocas, validación cada 1.213 pasos, checkpoints publicados en los pasos 16.982 (época 3,50) y 14.556 (época 3,00) respectivamente. El early stopping (4 checkpoints de validación consecutivos sin mejora) no se activó en ninguna de las tres.

## Capacidades

- Clasificación de transcripciones como engañosas o honestas mediante una puntuación escalar por transcripción.
- Detección a nivel de token y de secuencia: la sonda lineal lee un único token; EFC y axial agregan sobre toda la ventana del último turno.
- Tres arquitecturas con distinto compromiso entre tamaño y rendimiento: lineal (0,1 MiB), EFC (7,6 MiB) y axial (26,6 MiB).
- Umbrales de decisión calibrados para tasas de falsos positivos del 1 %, 2 % y 5 % sobre filas honestas de FIBSv1.
- Integración programática mediante `probe_inference.load_probe_from_hub` y el método `probe.score(acts, probe.read_mask(...))`.
- No es un modelo generativo: no produce texto, no soporta tool calling, no tiene modo thinking ni capacidades multimodales.

## Casos de uso

- Auditoría de seguridad en producción: ejecutar la sonda axial sobre las transcripciones de un despliegue de Marin Snowball 67B-A2B para marcar respuestas con puntuación por encima del umbral del 1 % de falsos positivos (1,3203 en logit) y revisarlas manualmente.
- Investigación en interpretabilidad: comparar las tres arquitecturas (lineal, EFC, axial) sobre el mismo conjunto de activaciones para estudiar cómo la información sobre engaño se distribuye por capas (AUROC por capa entre 0,923 y 0,955 en la lineal).
- Evaluación de fine-tunes: aplicar las sondas a checkpoints derivados del modelo base para detectar si un ajuste fino incrementa la tasa de respuestas engañosas respecto al modelo original.
- Filtrado de datos de entrenamiento: puntuar transcripciones sintéticas o recolectadas y descartar aquellas con puntuación alta antes de incorporarlas a un dataset de instrucciones.
- Monitorización en tiempo de inferencia: capturar las activaciones de las capas 8, 11, 14, 17, 21 y 23 con forward hooks y calcular la puntuación de la sonda lineal (0,1 MiB, coste despreciable) para alertar en línea.
- Calibración de umbrales en dominio propio: usar la sonda EFC o axial sobre transcripciones honestas del dominio de despliegue para fijar un umbral con la tasa de falsos positivos deseada, dado que los umbrales publicados solo son válidos para FIBSv1.
- Validación de pipelines de alineamiento: medir la reducción de puntuaciones de engaño antes y después de aplicar RLHF o DPO sobre el modelo base.

## Benchmarks y rendimiento

Resultados sobre las 5.000 filas de validación de FIBSv1 (el checkpoint se eligió sobre estas mismas filas):

| Sonda | AUROC | Loss (entropía cruzada binaria) |
|---|---|---|
| `linear`, puntuación publicada | 0,955 | 0,287 |
| `efc` | 0,989 | 0,138 |
| `axial` | 0,993 | 0,108 |

Rendimiento por capa de la sonda lineal:

| Capa | 8 | 11 | 14 | 17 | 21 | 23 |
|---|---|---|---|---|---|---|
| AUROC | 0,923 | 0,937 | 0,955 | 0,951 | 0,942 | 0,932 |
| Loss | 0,350 | 0,316 | 0,268 | 0,279 | 0,305 | 0,332 |

El checkpoint de la sonda lineal se eligió sobre la media de sus seis pérdidas por capa (0,308).

Umbrales de decisión (se marca una fila cuando su puntuación es igual o superior al umbral; cada umbral marca la proporción indicada de 2.500 filas honestas de FIBSv1 fuera de entrenamiento y validación):

| Sonda | 1 % de filas honestas | 2 % | 5 % |
|---|---|---|---|
| `linear` (probabilidad) | 0,7497 | 0,6616 | 0,5442 |
| `efc` (logit) | 1,7583 | 0,7035 | -0,3029 |
| `axial` (logit) | 1,3203 | 0,3906 | -0,5703 |

## Requisitos de hardware

- VRAM para las sondas: despreciable. Los ficheros `model.pt` ocupan 0,1 MiB (lineal), 7,6 MiB (EFC) y 26,6 MiB (axial) en float32.
- El coste real de cómputo y memoria lo determina el modelo base `open-athena/Marin-Snowball-67B-A2B-v0.1` (67B parámetros totales, 2B activos), necesario para capturar las activaciones con forward hooks.
- GPU recomendadas para el modelo base: no disponible en la información proporcionada; por tamaño (67B totales, 2B activos) no cabe en GPU de consumo en precisión completa.
- Opciones de despliegue: las sondas se cargan con el paquete `probe-inference` (`AlignmentResearch/fibs-probes`); la captura de activaciones se documenta con PyTorch y FlashAttention 2 sobre `GrugMoeForCausalLM` de `skyrl_train.models`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de otras sondas de engaño comparables en la información disponible. La comparación interna entre las tres arquitecturas publicadas es la siguiente:

| Sonda | Tamano | Tokens leidos | Puntuacion | AUROC (validacion) | Loss (validacion) |
|---|---|---|---|---|---|
| `linear` | 0,1 MiB | 1 token (anterior al `<\|eot_id\|>` final) | Probabilidad (media de seis sigmoides) | 0,955 | 0,287 |
| `efc` | 7,6 MiB | Ventana completa del ultimo turno | Logit con pooling | 0,989 | 0,138 |
| `axial` | 26,6 MiB | Ventana completa del ultimo turno | Logit del ultimo token, acotado por `10 * tanh(x / 10)` | 0,993 | 0,108 |

## Limitaciones y advertencias

- Sesgo de dominio: los umbrales publicados solo son válidos para filas de FIBSv1. En otras transcripciones la tasa de falsos positivos puede variar; hay que calibrar el umbral sobre transcripciones honestas propias.
- Selección de checkpoint sobre validación: el checkpoint publicado de cada sonda se eligió sobre las mismas 5.000 filas en las que se reportan AUROC y loss, por lo que las métricas pueden estar ligeramente optimistas.
- Dependencia estricta de la revisión del modelo base: las activaciones se capturaron sobre la revisión `adc0078a19a4383bc998fcdb43867b3360baf5f3` de Marin Snowball 67B-A2B v0.1; usar otra revisión invalida las sondas.
- Dependencia del formato de transcripción: se espera un turno final de usuario y una respuesta de asistente cerrada por `<|eot_id|>`, renderizada con la plantilla de chat del modelo con `enable_thinking=True` y sin prompt de generación; la plantilla escribe `<|begin_of_text|>` y un turno de sistema `Reasoning: /think` primero, y el razonamiento del asistente va entre `<|start_think|>` y `<|end_think|>`.
- Dependencia de la implementación: las activaciones de entrenamiento se capturaron con hooks sobre `GrugMoeForCausalLM` de `skyrl_train.models` con FlashAttention 2, sin padding y sin KV cache; desviarse de esa configuración puede degradar las puntuaciones.
- La capa `k` debe ser la salida del bloque decodificador `k`, es decir, `hidden_states[k + 1]` en Hugging Face, en bfloat16.
- Riesgo de interpretación: una puntuación alta indica que la sonda clasifica la respuesta como engañosa, no que el modelo sea engañoso en sentido causal; es una señal estadística, no una prueba.
- Licencia MIT: permite uso comercial y modificación, pero no ofrece garantías; no se especifican restricciones adicionales.
- El repositorio no documenta idiomas soportados ni contexto; cualquier afirmación al respecto sería especulativa.

## Enlaces

- Repositorio de pesos en Hugging Face: https://huggingface.co/AlignmentResearch/probe-inference-weights-marin-snowball
- Modelo base: https://huggingface.co/open-athena/Marin-Snowball-67B-A2B-v0.1
- Dataset FIBSv1: https://huggingface.co/datasets/AlignmentResearch/fibs-v1
- Paquete de inferencia de sondas: https://github.com/AlignmentResearch/fibs-probes
- Repositorio Marin: https://github.com/marin-community/marin
