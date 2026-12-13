# LocalGpu/Qwen3-VL-Embedding-2B-torchao-INT8-vision-BF16

## Resumen

Qwen3-VL-Embedding-2B-torchao-INT8-vision-BF16 es una exportación cuantizada del modelo multimodal de embeddings Qwen/Qwen3-VL-Embedding-2B, publicada por el usuario LocalGpu. Se trata de una receta de cuantización híbrida: únicamente las capas lineales del modelo de lenguaje se convierten a INT8 weight-only mediante TorchAO, mientras que todo el codificador visual, sus mergers principales y los mergers DeepStack permanecen en BF16, junto con embeddings, normalizaciones y la cabeza de salida. El resultado es un checkpoint de aproximadamente 2.900 millones de parámetros efectivos con un peso en disco de 2,9 GB.

El modelo base pertenece a la familia Qwen3-VL de Alibaba, orientada a representaciones vectoriales (embeddings) multimodales que combinan texto e imagen en un mismo espacio semántico. Esta variante no genera texto libre, sino vectores densos utilizables para búsqueda semántica, recuperación multimodal y tareas de similitud. La publicación es relevante porque demuestra una estrategia de cuantización parcial que preserva con precisión de bit el encoder visual (verificada mediante huellas SHA-256 antes y después de la cuantización y tras recarga independiente en SafeTensors) mientras reduce el coste de memoria del tramo lingüístico.

La ficha se basa exclusivamente en la información disponible en la model card y en los metadatos de Hugging Face; no se han publicado resultados de benchmarks ni detalles del proceso de entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL) con codificador visual y modelo de lenguaje; cuantizacion selectiva TorchAO |
| Parametros totales | 2.128.678.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 weight-only (TorchAO) en lineales del modelo de lenguaje; BF16 en vision, embeddings, norms y cabeza de salida |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con metadatos torchao) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-Embedding-2B combina un codificador visual con un transformer de lenguaje para producir embeddings conjuntos de imagen y texto. Esta exportación no reentrena el modelo: parte de los pesos oficiales BF16 fijados y aplica una receta de cuantización selectiva. Solo las capas lineales del `language_model` se convierten a INT8 weight-only con TorchAO; el codificador visual completo, su merger principal y todos los mergers DeepStack se mantienen en BF16, igual que los embeddings, las normalizaciones y la cabeza de salida. La model card subraya explícitamente que esta no es la receta anterior de INT8 sobre todas las capas lineales del cuerpo.

El proceso incluye una auditoría de preservación: se calcula la huella SHA-256 de todos los parámetros de visión antes de la cuantización, después de ella y tras una recarga independiente en SafeTensors, y se documenta en `localgpu_quantization.json`. En inferencia, las operaciones en coma flotante sobre CPU pueden promoverse a FP32, mientras que en GPU se usa BF16. No hay conversión a INT8 en el arranque. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de embeddings multimodales: representaciones vectoriales conjuntas de texto e imagen para similitud y recuperación.
- Recuperación multimodal (texto a imagen, imagen a texto, imagen a imagen) mediante espacio semántico compartido.
- Búsqueda semántica y deduplicación sobre corpus mixtos de texto e imágenes.
- Clasificación y agrupamiento (clustering) por similitud de embeddings.
- Cuantización selectiva que preserva el codificador visual en BF16, pensada para mantener la calidad de las representaciones visuales.
- Inferencia en CPU (con promoción a FP32) y en GPU (BF16).
- Soporte de tool calling, agentes y modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Búsqueda semántica multimodal en catálogos de producto: indexar imágenes y descripciones en un mismo espacio vectorial para que una consulta textual recupere tanto fichas como fotos relevantes, aprovechando el codificador visual en BF16.
- Recuperación aumentada (RAG) sobre documentación con figuras: generar embeddings de páginas escaneadas, diagramas y texto para que el sistema de recuperación devuelva fragmentos visuales y textuales coherentes.
- Moderación y deduplicación de contenido visual: comparar embeddings de imágenes para detectar duplicados, near-duplicates o variantes de un mismo contenido en almacenes grandes.
- Clasificación zero-shot de imágenes: usar la similitud entre embeddings de imagen y descripciones textuales de categorías para etiquetar sin entrenamiento adicional.
- Sistemas de recomendación visual: calcular similitud entre el historial de un usuario (imágenes vistas) y el catálogo para ordenar resultados.
- Despliegue en entornos con VRAM limitada: la cuantización INT8 del tramo lingüístico reduce el peso del checkpoint a 2,9 GB, lo que facilita servirlo en GPU de consumo o incluso en CPU para cargas por lotes.
- Evaluación de pipelines de cuantización: sirve como referencia reproducible (con auditoría SHA-256) para medir la pérdida de calidad al cuantizar solo el modelo de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las comparaciones sintéticas pequeñas no garantizan un porcentaje universal de pérdida de precisión ni un OCR perfecto, y que los informes de medición se proporcionan por separado.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 2,9 GB en disco; en GPU, la carga en BF16 de las partes no cuantizadas más los pesos INT8 del tramo lingüístico requiere del orden de 3 a 4 GB de VRAM, más memoria para activaciones y lote.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) para lotes pequeños; A100 o H100 para despliegues de alto throughput.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más, dado el tamaño del checkpoint.
- Opciones de despliegue: al ser un modelo de embeddings y no de generación, no encaja en vLLM, TGI o llama.cpp de forma estándar; el uso previsto es con PyTorch y TorchAO, o con el adaptador de LocalGPU correspondiente a esta receta.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-VL-Embedding-2B (BF16) | 2.128.678.912 | no disponible | apache-2.0 | Hugging Face (Qwen) | Modelo base sin cuantizar; referencia de calidad |
| Esta variante (TorchAO INT8 + vision BF16) | 2.128.678.912 | no disponible | apache-2.0 | Hugging Face (LocalGpu) | Checkpoint de 2,9 GB; lineales del LLM en INT8, visión en BF16 |
| Alternativas de embeddings multimodales de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- La model card advierte que las comparaciones sintéticas pequeñas no garantizan un porcentaje universal de pérdida de precisión ni un OCR perfecto; la calidad debe medirse en el dominio concreto de uso.
- Es un modelo de embeddings, no un generador de texto: no debe esperarse diálogo, razonamiento libre ni tool calling.
- La cuantización INT8 weight-only del tramo lingüístico puede degradar ligeramente la calidad de los embeddings textuales frente al modelo BF16 original.
- No hay información sobre sesgos, idiomas soportados ni longitud de contexto en la información proporcionada.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-VL-Embedding-2B en su repositorio oficial.
- Repositorio con 0 descargas y 0 likes: no hay evidencia comunitaria de validación; tratar como checkpoint experimental.
- Requiere el adaptador de LocalGPU correspondiente a esta receta; el uso con otras herramientas puede no ser directo.

## Enlaces

- Hugging Face: https://huggingface.co/LocalGpu/Qwen3-VL-Embedding-2B-torchao-INT8-vision-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-Embedding-2B
- TorchAO: https://github.com/pytorch/ao
