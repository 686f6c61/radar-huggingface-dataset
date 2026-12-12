# LocalGpu/Qwen3-VL-Reranker-2B-torchao-INT8

## Resumen

Qwen3-VL-Reranker-2B-torchao-INT8 es una cuantización INT8 del modelo de reranking multimodal Qwen3-VL-Reranker-2B, publicado por el usuario LocalGpu. El modelo original lo desarrolla el equipo Qwen de Alibaba, y esta variante aplica cuantización de solo pesos (weight-only) con TorchAO sobre las capas lineales del cuerpo del transformer, incluyendo el codificador visual y los proyectores, mientras que los embeddings, las normalizaciones, la convolución 3D y la cabeza de salida del reranker permanecen en coma flotante.

El propósito del modelo es el reranking multimodal: dada una consulta y un conjunto de candidatos (pares texto-imagen o texto-texto), el modelo puntúa la relevancia de cada candidato para reordenarlos. Es relevante porque permite desplegar un reranker de 2.129 millones de parámetros en entornos con memoria limitada sin recurrir a conversión en tiempo de arranque, ya que los pesos INT8 vienen serializados de origen.

La ficha se basa únicamente en la información disponible en el repositorio de Hugging Face y en la model card. No se han publicado datos de benchmarks, idiomas soportados ni detalles del dataset de entrenamiento en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (codificador visual + cuerpo lingüístico + cabeza de reranking) |
| Parámetros totales | 2.129.170.432 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 weight-only (TorchAO) en capas lineales; embeddings, norms, Conv3D y cabeza de salida en coma flotante |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (INT8, sin código Python remoto) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-Reranker-2B es un transformer multimodal de la familia Qwen3-VL que incorpora un codificador visual, proyectores hacia el espacio del modelo lingüístico y una cabeza de salida específica para reranking. Esta variante cuantizada mantiene la arquitectura intacta y solo modifica la representación numérica de los pesos: las capas lineales del cuerpo (incluido el codificador visual y los proyectores) se almacenan en INT8 con TorchAO en modo weight-only, mientras que los embeddings, las capas de normalización, la convolución 3D y la cabeza de reranking se conservan en coma flotante.

La inferencia en CPU se realiza con operaciones en FP32 y la inferencia en GPU con BF16, según la model card. La exportación se hizo de forma explícita desde los pesos oficiales BF16, de modo que no hay conversión BF16 a INT8 en el arranque. El repositorio incluye un archivo `localgpu_quantization.json` con la fuente fijada, la auditoría de capas y las versiones del productor. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reranking multimodal: puntuación de relevancia de candidatos texto e imagen respecto a una consulta.
- Procesamiento de entradas que combinan texto e imagen gracias al codificador visual del modelo base.
- Salida de puntuaciones de relevancia mediante la cabeza de reranking dedicada.
- Inferencia en CPU (FP32) y en GPU (BF16) según la model card.
- Carga mediante safetensors sin ejecución de código Python remoto.
- Capacidades de generación de texto, tool calling o agentes: no disponibles en esta variante, orientada a reranking.

## Casos de uso

- Reranking en pipelines RAG multimodales: tras una recuperación inicial con un modelo de embeddings, este reranker reordena los documentos e imágenes candidatos según su relevancia para la consulta, mejorando la precisión del contexto entregado al generador.
- Búsqueda visual en catálogos de producto: dada una consulta textual, reordenar imágenes de productos recuperadas por un índice vectorial para colocar primero los resultados más pertinentes.
- Moderación y filtrado de contenido: puntuar la relevancia de pares consulta-documento para descartar resultados poco relacionados antes de pasarlos a etapas posteriores.
- Sistemas de preguntas y respuestas sobre documentación técnica con capturas o diagramas: el modelo puede puntuar fragmentos mixtos texto-imagen y priorizar los que responden mejor a la consulta.
- Despliegue en hardware con memoria limitada: al estar cuantizado a INT8 con pesos serializados, permite ejecutar un reranker de 2.129 millones de parámetros en entornos donde el modelo BF16 no cabría con holgura.
- Evaluación offline de sistemas de recuperación: usar las puntuaciones del reranker como señal para medir y comparar la calidad de distintos índices o estrategias de recuperación.
- Prototipado en CPU: la inferencia en FP32 sobre CPU permite validar pipelines de reranking sin GPU dedicada, aunque con mayor latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona un informe separado de comparación BF16/FP32/INT8, pero no se incluyen sus cifras en el repositorio consultado.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 2,5 GB, por lo que la inferencia en GPU requiere aproximadamente 2,5-3 GB para los pesos INT8, más memoria para activaciones y buffers.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para el modelo cuantizado; para mayor throughput se recomiendan GPUs de datacenter como A100 o H100, aunque no se han publicado cifras de rendimiento.
- GPU de consumo: cabe en GPUs de consumo con 6 GB o más de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090).
- Despliegue: la model card indica el uso del adaptador LocalGPU VL; requiere soporte de TorchAO para las capas INT8. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-Reranker-2B-torchao-INT8 (este) | 2.129 M | no disponible | INT8 weight-only (TorchAO) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-Reranker-2B (base) | 2.129 M | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Otros rerankers multimodales de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte explícitamente de que una serialización correcta no garantiza la calidad ni el funcionamiento en hardware concreto; debe consultarse el informe de comparación BF16/FP32/INT8 antes de habilitar la variante en producción.
- La cuantización INT8 puede introducir degradación en las puntuaciones de relevancia respecto al modelo BF16 original; no se han publicado métricas que cuantifiquen esta pérdida.
- El modelo está orientado a reranking, no a generación libre de texto; no debe emplearse como modelo generativo.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos de esta variante.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3-VL-Reranker-2B.
- El repositorio tiene muy pocas descargas (35) y ningún like, lo que sugiere una validación comunitaria escasa.
- Requiere soporte de TorchAO y del adaptador LocalGPU VL; no se documenta compatibilidad con otros runtimes de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LocalGpu/Qwen3-VL-Reranker-2B-torchao-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-Reranker-2B
