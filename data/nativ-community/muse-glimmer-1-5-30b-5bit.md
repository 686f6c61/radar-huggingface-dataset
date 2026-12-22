# nativ-community/Muse-Glimmer-1.5-30B-5bit

## Resumen

Muse Glimmer 1.5 30B 5-bit es una cuantización de 5 bits en formato MLX del modelo multimodal Muse Glimmer 1.5 30B de Meta, publicada por la comunidad nativ-community. Acepta entradas de texto, imagen y vídeo y genera texto, por lo que cubre tareas de image-text-to-text y video-text-to-text. La cuantización se ha realizado con MLX-VLM mediante redondeo al vecino más cercano y está pensada para ejecutarse en Apple silicon.

El repositorio ocupa 23,00 GB repartidos en cinco shards de pesos. Las proyecciones del modelo de lenguaje, los embeddings de tokens y la cabeza de salida están en 5 bits afín con grupos de 64, mientras que el codificador visual, el adaptador, la proyección y las normalizaciones se mantienen en BF16. La licencia es Apache 2.0, con una política de uso adicional (Muse Glimmer Usage Policy) incluida en el repositorio.

Su relevancia práctica es que permite ejecutar un modelo multimodal de 30B parámetros en equipos Apple con memoria unificada, algo inviable con el checkpoint BF16 original. Además, admite decodificación especulativa opcional con un modelo asistente BF16 de 5,54 GB, así como un parámetro de esfuerzo de razonamiento (`reasoning-effort`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con codificador visual y modelo de lenguaje; detalles de la arquitectura base no disponibles) |
| Parametros totales | 30B (según nombre del modelo; recuento de parámetros no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5-bit affine con grupos de 64 (proyecciones del LM, embeddings y cabeza de salida); BF16 para codificador visual, adaptador, proyección y normalizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con Muse Glimmer Usage Policy adicional) |
| Formato de pesos | safetensors (MLX), 5 shards, 23,00 GB en total |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base en la información proporcionada: se sabe que es multimodal (texto, imagen y vídeo como entrada; texto como salida) y que combina un codificador visual con un modelo de lenguaje, pero no se especifica si el LM es un transformer denso, MoE o híbrido, ni el número de capas, cabezas o dimensión de los estados ocultos.

Tampoco hay información sobre el entrenamiento del modelo base: número de tokens, composición del dataset, fases de ajuste (RLHF, DPO u otras) ni innovaciones técnicas. Lo único documentado es el proceso de cuantización: nativ-community convirtió el checkpoint BF16 de Meta con MLX-VLM usando cuantización round-to-nearest a 5 bits afín con grupos de 64, dejando el codificador visual y las capas asociadas en BF16. El modelo soporta decodificación especulativa con un asistente BF16 separado (Muse-Glimmer-1.5-30B-assistant-BF16) y un parámetro `reasoning-effort` en la generación.

## Capacidades

- Generación de texto a partir de prompts de texto.
- Comprensión de imágenes (image-text-to-text): responder preguntas sobre una imagen pasada con `--image`.
- Comprensión de vídeo (video-text-to-text): responder preguntas sobre un clip pasado con `--video`.
- Generación de código: el ejemplo de la model card pide una función Python.
- Modo de razonamiento configurable mediante `--reasoning-effort` (por ejemplo, `low`).
- Decodificación especulativa opcional con un modelo asistente BF16 que propone tokens y el modelo de 30B los verifica.
- Conversación multi-turno (etiqueta `conversational`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no especificados).

## Casos de uso

- Asistente de código en local para desarrolladores con Mac: generar funciones o fragmentos (como el ejemplo de la model card, encontrar el primer duplicado en una lista) sin enviar código a servicios externos, ejecutando el modelo con MLX-VLM en Apple silicon.
- Análisis de capturas y diagramas técnicos: pasar una imagen de una interfaz, un diagrama de arquitectura o un gráfico y pedir explicaciones o extracción de información, aprovechando la entrada image-text-to-text.
- Revisión de clips de vídeo: resumir o responder preguntas sobre un clip corto (por ejemplo, una grabación de una demo o de una reunión) usando la entrada video-text-to-text.
- Prototipado de aplicaciones multimodales en Mac: integrar el modelo mediante `mlx_vlm` en scripts o herramientas internas para validar flujos de pregunta-respuesta sobre imagen y vídeo antes de pasar a producción.
- Generación asistida con razonamiento controlado: usar `reasoning-effort low` para tareas rápidas y subirlo en tareas que requieran más pasos de razonamiento, ajustando el coste computacional.
- Aceleración de inferencia interactiva con decodificación especulativa: en peticiones individuales, cargar el asistente BF16 (5,54 GB adicionales) para que proponga tokens y el modelo de 30B los verifique, comparando latencia con y sin asistente según la carga.
- Procesamiento por lotes de documentos con imágenes: extraer texto o responder preguntas sobre lotes de imágenes en un flujo offline, teniendo en cuenta que en lotes grandes o prompts largos el modelo objetivo sin asistente puede ser más rápido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria para pesos: 23,00 GB en cinco shards (5-bit affine para el LM; BF16 para el codificador visual y capas asociadas). La memoria en tiempo de ejecución depende además de la longitud de contexto, el tamaño de lote y las entradas visuales.
- Decodificación especulativa: añade 5,54 GB de pesos si se carga el asistente BF16.
- Plataforma objetivo: Apple silicon con MLX-VLM (>= 0.8.6). No se documenta soporte para CUDA ni para GPUs NVIDIA en la información disponible.
- GPU recomendadas: no disponible. Al ser un formato MLX, el despliegue natural es en Macs con memoria unificada; no se especifican modelos concretos de Apple silicon ni de NVIDIA.
- ¿Cabe en GPU de consumo? No disponible para GPUs de consumo tipo RTX; en Apple silicon, los 23 GB de pesos exigen equipos con memoria unificada suficiente para pesos más contexto y entradas visuales.
- Opciones de despliegue: MLX-VLM (`python -m mlx_vlm generate`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles. La model card recomienda comparar con y sin asistente según la carga, señalando que en lotes grandes o prompts largos el modelo objetivo solo puede ser más rápido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Formato / plataforma |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B 5-bit (este) | 30B (no verificado) | no disponible | Texto, imagen, vídeo → texto | Apache 2.0 + Usage Policy | MLX safetensors, Apple silicon |
| Muse Glimmer 1.5 30B (BF16, Meta) | 30B (no verificado) | no disponible | Texto, imagen, vídeo → texto | no disponible en la información | BF16, checkpoint original |
| Muse Glimmer 1.5 30B assistant BF16 | no disponible | no disponible | Asistente de decodificación especulativa | no disponible en la información | BF16, MLX (5,54 GB) |

No se dispone de datos de benchmarks ni de especificaciones de contexto para comparar el rendimiento frente a alternativas de otros proveedores; la comparativa se limita a las variantes del mismo modelo publicadas por nativ-community y Meta.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; la model card remite a la del modelo original de Meta para limitaciones.
- Riesgo de alucinación: no cuantificado en la información disponible; como modelo generativo de texto, es un riesgo a evaluar en producción.
- Idiomas soportados: no especificados, por lo que no se puede garantizar cobertura multilingüe.
- Longitud de contexto: no disponible; la memoria en ejecución crece con el contexto, el lote y las entradas visuales.
- Licencia: Apache 2.0, pero el repositorio incluye además la Muse Glimmer Usage Policy, que debe revisarse antes de uso comercial.
- Restricción de plataforma: el formato es MLX y la librería es mlx-vlm; no hay indicios de soporte para CUDA, vLLM o llama.cpp en este repositorio.
- Cuantización: el LM está en 5 bits afín con grupos de 64, lo que puede degradar la calidad frente al checkpoint BF16 original; no se publican evaluaciones de la versión cuantizada.
- Recuento de parámetros no verificado: el tamaño de 30B proviene del nombre del modelo; no se debe inferir VRAM a partir de él.
- Decodificación especulativa: el asistente añade 5,54 GB y no siempre acelera; en lotes grandes o prompts largos el modelo objetivo solo puede ser más rápido.
- Repositorio con muy poca tracción (28 descargas, 0 likes en el momento de la consulta): conviene validar su reproducibilidad antes de adoptarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nativ-community/Muse-Glimmer-1.5-30B-5bit
- Modelo base (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint BF16 de origen (árbol de ficheros): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Asistente BF16 para decodificación especulativa: https://huggingface.co/nativ-community/Muse-Glimmer-1.5-30B-assistant-BF16
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/nativ-community/muse-glimmer-15-6b29afffafedf26f492ec2dc
- Sitio de Nativ: https://runnativ.ai/
