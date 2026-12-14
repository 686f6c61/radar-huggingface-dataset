# changliu8541/Qwen4-35B-A3B-MLX-3bit

## Resumen

Qwen4-35B-A3B-MLX-3bit es una conversión cuantizada en formato MLX del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario changliu8541 para su ejecución en hardware de Apple Silicon. Se trata de un transformer de arquitectura MoE (mixture of experts) con 35 000 millones de parámetros nominales y aproximadamente 3 000 millones de parámetros activos por token, según la nomenclatura A3B del modelo base. La conversión emplea cuantización de precisión mixta que combina pesos de 2, 3 y 4 bits según el componente, con un promedio efectivo de 2,9916 bits por parámetro.

El objetivo del checkpoint es permitir la inferencia local del modelo base en equipos Mac con memoria unificada, manteniendo la torre de visión y la cabeza de predicción multi-token del original. Los cuatro shards de pesos suman 21,25 GB, lo que lo sitúa en el rango de equipos con 32-64 GB de memoria unificada. El autor reporta una perplejidad de 11,43 frente a 12,03 del redondeo estándar de MLX en el mismo tamaño, una mejora del 4,95 % atribuida a un ajuste personalizado de los grupos de cuantización.

La relevancia del modelo radica en que demuestra que es posible ejecutar un MoE de 35B con capacidades multimodales en hardware de consumo Apple, a costa de una pérdida medible de precisión respecto al BF16 original (perplejidad 8,61). Es un artefacto de conversión, no un modelo entrenado desde cero, y su calidad depende enteramente del modelo base y del proceso de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con torre de visión y cabeza de predicción multi-token |
| Parametros totales | 56,82 mil millones almacenados (incluye 20,48 mil millones de embeddings n-gram); nomenclatura nominal del base: 35B-A3B |
| Parametros activos | Aproximadamente 3 mil millones (según nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada (el autor prueba con 32 768 tokens de entrada) |
| Tipos de cuantizacion | Precisión mixta: 2 bits (embeddings n-gram, expertos en capas 2-6, 9-11 y 14), 3 bits (expertos en las otras 31 capas del tronco), 4 bits (proyecciones densas, embeddings de token y cabeza LM), precisión fuente (routers, proyecciones de control y torre de visión); promedio efectivo 2,9916 bits/parámetro |
| Idiomas soportados | No disponibles en la model card; la evaluación cubre inglés, japonés, coreano y código Python |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (4 shards, 21,25 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que activa aproximadamente 3000 millones de parámetros por token sobre un total nominal de 35 000 millones. Incluye una torre de visión para entrada multimodal y una cabeza de predicción multi-token, ambas preservadas en esta conversión. El checkpoint almacena 56,82 mil millones de parámetros, de los cuales 20,48 mil millones corresponden a embeddings n-gram, lo que explica la diferencia entre el tamaño nominal y el almacenado.

No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la documentación proporcionada. Respecto al proceso de cuantización, el autor aplicó calibración con 4096 posiciones de token procedentes de código y prosa, midió el efecto de distintas precisiones sobre las salidas de los expertos, ajustó grupos afines por mínimos cuadrados iterativos, ponderó los canales de los expertos enrutados según sus activaciones de entrada y corrigió las normas de fila. Todas estas operaciones se realizan en tiempo de conversión. El resultado es un artefacto MLX que requiere una build de MLX-LM con soporte para `qwen4_moe` (probado con MLX 0.32.5 y el commit 9e1accb de MLX-LM).

## Capacidades

- Generación de texto conversacional multi-turno mediante plantilla de chat.
- Razonamiento con modo thinking por defecto (etiquetas think), recomendado para tareas que requieren cadena de razonamiento.
- Generación de código en Python y código mixto, evaluada en el conjunto de perplejidad del autor.
- Capacidades multimodales de visión, ya que la torre de visión se conserva a precisión fuente (aunque el autor advierte que las muestras de texto no establecen la calidad de imagen).
- Predicción multi-token mediante la cabeza conservada del modelo base.
- Soporte multilingüe parcial verificado en la evaluación: inglés, japonés y coreano, además de código.
- No se documenta soporte explícito de tool calling o function calling en la información proporcionada.
- No se documenta comportamiento agéntico ni multi-step reasoning más allá del modo thinking.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint permite ejecutar un MoE de 35B en un equipo Apple Silicon con 64 GiB (pico medido de 21,03 GB de memoria MLX), lo que habilita prototipado y experimentación sin GPU dedicada.
- Asistencia de programación en local: el modelo genera código Python y código mixto, y su perplejidad en código está dentro del conjunto de evaluación del autor; útil para autocompletado y explicación de fragmentos en entornos de desarrollo sin conexión.
- Procesamiento de documentos con imágenes: al conservar la torre de visión, puede emplearse para extracción de información de capturas, diagramas o documentos escaneados, aunque la calidad visual no está validada por el autor.
- Razonamiento numérico y resolución de problemas: el modo thinking por defecto y la cabeza multi-token permiten abordar preguntas de matemáticas y lógica paso a paso, con la advertencia de revisar la salida.
- Experimentación con decodificación especulativa: el checkpoint se ha probado con un draft BF16 separado (DFlash2) y verificación adaptativa, alcanzando 115,5-163,6 tokens generados por segundo según runtime; útil para investigar aceleración de inferencia en Apple Silicon.
- Traducción y generación multilingüe limitada: la evaluación cubre inglés, japonés y coreano, por lo que puede usarse en tareas de generación en esos idiomas, con la cautela de que la perplejidad en prosa inglesa y coreana fue peor con el ajuste personalizado.
- Investigación sobre cuantización: el checkpoint y su configuración documentada sirven como caso de estudio de cuantización de precisión mixta en MoE, con asignación por capas y grupos de tamaño variable.

## Benchmarks y rendimiento

El autor publica métricas de perplejidad y precisión de siguiente token sobre 12 288 predicciones nuevas (Python, código mixto, inglés, japonés, coreano y fuente de MLX-LM). Menor perplejidad es mejor.

| Modelo | Perplejidad | Siguiente token correcto | Coincidencia con BF16 |
|---|---:|---:|---:|
| BF16 original | 8,61 | 60,25 % | 100 % |
| Conversión 4-bit anterior | 10,12 | 58,38 % | 77,30 % |
| Redondeo estándar MLX a este tamaño | 12,03 | 55,86 % | 69,10 % |
| **Este checkpoint** | **11,43** | **56,20 %** | **71,31 %** |

El ajuste personalizado redujo la perplejidad un 4,95 % frente al redondeo estándar. La prosa en inglés y coreano tuvo peor perplejidad con el ajuste personalizado, y la conversión 4-bit anterior retuvo más precisión global.

Rendimiento de decodificación especulativa con draft BF16 separado (32 768 tokens de entrada, 128 generados, una petición):

| Runtime | Chunk de entrada | Tokens/s de prompt | Tokens/s generados | Pico de proceso |
|---|---:|---:|---:|---:|
| oMLX 0.8.6rc2 | 2048 | 1479,0 | 115,5 | 24,85 GB |
| Runner MLX local separado | 256 | 1045,1 | 163,6 | 24,72 GB |

Longitud de aceptación greedy agrupada: 3,437 (4826 tokens de salida, 1404 pasos de verificación, 14 llamadas). No se midió la velocidad de MLX-LM sin aceleración.

## Requisitos de hardware

- Memoria: pico medido de 21,03 GB de memoria MLX en una generación corta con MLX-LM estándar sobre un M4 Max de 64 GiB. El autor no probó un Mac físico de 32 GB.
- GPU recomendadas: hardware Apple Silicon con memoria unificada; el único equipo documentado es un M4 Max de 64 GiB. No se dispone de datos para GPUs NVIDIA.
- ¿Cabe en GPU de consumo? No aplica en el sentido tradicional; requiere Mac con memoria unificada suficiente. Un equipo de 32 GB no fue validado.
- Despliegue: MLX-LM (build con soporte `qwen4_moe`, probado con MLX 0.32.5 y commit 9e1accb), oMLX 0.8.6rc2, y runners MLX locales. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan el formato MLX.
- Latencia y throughput: con decodificación especulativa y draft separado, 115,5-163,6 tokens/s generados y 1045-1479 tokens/s de prompt según runtime y tamaño de chunk. Sin aceleración no se midió.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (misma eval.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B-A3B nominal | No disponible | 8,61 | Apache 2.0 | Hugging Face |
| Este checkpoint (MLX 3-bit) | 56,82B almacenados, ~3B activos | No disponible | 11,43 | Apache 2.0 | Hugging Face |
| Conversión 4-bit anterior (mismo autor) | No disponible | No disponible | 10,12 | Apache 2.0 | Referenciada en la model card |
| Redondeo estándar MLX a este tamaño | No disponible | No disponible | 12,03 | No aplica | Referencia de comparación |

No se dispone de datos de benchmarks estándar (MMLU, HumanEval, GSM8K) ni de comparación con otros modelos MoE de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de precisión respecto al BF16 original: perplejidad 11,43 frente a 8,61, con solo un 71,31 % de coincidencia en el token top respecto a BF16.
- La conversión 4-bit anterior del mismo autor retiene más precisión global (perplejidad 10,12), por lo que este checkpoint prioriza tamaño sobre calidad.
- La prosa en inglés y coreano empeora con el ajuste personalizado frente al redondeo estándar.
- Las muestras de texto no establecen la calidad de imagen, el razonamiento de contexto largo ni el rendimiento en tool use; no hay validación de estas capacidades.
- El autor advierte revisar el código generado antes de usarlo.
- No se probó en un Mac físico de 32 GB; el requisito real de memoria en ese hardware es desconocido.
- El rendimiento de decodificación especulativa depende del draft, del tamaño de chunk y de la aceptación; las cifras corresponden a un único run con una petición concurrente.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la documentación.
- Sesgos del modelo base no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el artefacto de cuantización.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/changliu8541/Qwen4-35B-A3B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Configuración de cuantización: https://huggingface.co/changliu8541/Qwen4-35B-A3B-MLX-3bit/blob/main/config.json
- Commit de MLX-LM con soporte qwen4_moe: https://github.com/ml-explore/mlx-lm/commit/9e1accb772d078c8702a5173b0ba4dfc3d50d030
- Draft BF16 DFlash2 para decodificación especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
