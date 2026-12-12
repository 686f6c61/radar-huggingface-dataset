# LocalGpu/Qwen3-VL-Embedding-2B-torchao-INT8

## Resumen

LocalGpu/Qwen3-VL-Embedding-2B-torchao-INT8 es una exportación cuantizada a INT8 del modelo Qwen/Qwen3-VL-Embedding-2B, un modelo de embeddings multimodales (texto e imagen) de la familia Qwen3-VL desarrollada por Alibaba. Esta versión concreta la publica el usuario LocalGpu y aplica cuantización de solo pesos (weight-only) INT8 mediante TorchAO sobre las capas lineales del cuerpo del modelo, manteniendo en coma flotante los embeddings, las normalizaciones, las convoluciones 3D y la cabeza de salida del reranker.

El modelo resuelve tareas de representación vectorial: genera embeddings densos para texto e imágenes que se emplean en búsqueda semántica, recuperación de información multimodal, clustering y reranking. Con 2.129.170.432 parámetros totales y un repositorio de 2,5 GB, está pensado para entornos con recursos limitados donde cargar los pesos BF16 originales resulta caro en memoria.

La relevancia de esta ficha radica en que es una variante de cuantización de producción: no requiere código Python remoto ni conversión BF16 a INT8 en el arranque, y expone un fichero de auditoría (`localgpu_quantization.json`) con la fuente fijada, la auditoría de capas y las versiones del productor. Está bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia Qwen3-VL (visión + lenguaje), orientado a embeddings |
| Parametros totales | 2.129.170.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 weight-only (TorchAO) en capas lineales del cuerpo; embeddings, norms, Conv3D y cabeza de reranker en coma flotante |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (sin código Python remoto) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-Embedding-2B, un transformer multimodal que combina un codificador visual con un modelo de lenguaje de la familia Qwen3-VL y produce representaciones vectoriales tanto de texto como de imágenes. Esta exportación no reentrena el modelo: parte de los pesos BF16 oficiales y aplica cuantización de solo pesos INT8 con TorchAO a las capas lineales del cuerpo, incluyendo las del codificador visual y los proyectores. Permanecen en coma flotante las capas de embeddings, las normalizaciones, las convoluciones 3D y la cabeza de salida del reranker.

En inferencia, el autor indica que en CPU se ejecutan operaciones en FP32 y en GPU en BF16, mientras que los pesos lineales se almacenan en INT8. La exportación está pensada para ser persistente: no hay conversión BF16 a INT8 en el arranque ni código Python remoto, y se incluye un fichero `localgpu_quantization.json` con la fuente fijada, la auditoría de capas y las versiones del productor. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de embeddings densos para texto, utilizables en búsqueda semántica y recuperación.
- Generación de embeddings para imágenes, lo que habilita recuperación multimodal (texto-imagen e imagen-imagen).
- Reranking de candidatos mediante la cabeza de salida conservada en coma flotante.
- Representación vectorial para clustering, deduplicación y clasificación por similitud.
- Ejecución en CPU con operaciones FP32 y en GPU con BF16.
- Carga sin código remoto: solo safetensors, apto para entornos restringidos.
- Soporte de tool calling, agentes o modo thinking: no disponible (es un modelo de embeddings, no generativo).

## Casos de uso

- Búsqueda semántica multimodal en catálogos de producto: indexar descripciones e imágenes de artículos y recuperar por consulta en lenguaje natural, aprovechando que el modelo genera embeddings en el mismo espacio para ambas modalidades.
- Motor de recuperación en sistemas RAG: generar embeddings de fragmentos de documentos y de la consulta del usuario para alimentar un pipeline de recuperación aumentada, con la ventaja de que los pesos INT8 reducen la memoria frente a la versión BF16.
- Reranking de resultados de búsqueda: usar la cabeza de reranker conservada en coma flotante para reordenar los candidatos recuperados por un índice vectorial aproximado.
- Moderación de contenido visual: comparar embeddings de imágenes entrantes contra un conjunto de referencia para detectar duplicados o contenido similar.
- Deduplicación de datasets multimodales: calcular embeddings de imágenes y textos de un corpus para agrupar elementos casi idénticos antes del entrenamiento.
- Despliegue en hardware modesto: al mantener los pesos lineales en INT8 y no requerir conversión en el arranque, es adecuado para servicios de embeddings en CPU o en GPU de gama media con latencia predecible.
- Clasificación y etiquetado zero-shot: usar la similitud entre embeddings de texto e imagen para asignar etiquetas sin entrenamiento adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un informe separado de comparación BF16/FP32/INT8, pero no incluye cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia, el repositorio ocupa 2,5 GB en safetensors INT8; la inferencia en GPU usa BF16 para las operaciones en coma flotante, por lo que el pico de memoria puede superar el tamaño de los pesos.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar que quepa en GPU de consumo con al menos 8-12 GB de VRAM, pero el autor no lo confirma.
- Cabe en GPU de consumo: probablemente sí en modelos con 8 GB o más, sujeto a verificación con el informe de comparación del autor.
- Opciones de despliegue: el autor indica el uso del adaptador LocalGPU VL; no se documentan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LocalGpu/Qwen3-VL-Embedding-2B-torchao-INT8 | 2.129.170.432 | no disponible | INT8 weight-only (TorchAO) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-Embedding-2B (base) | 2.129.170.432 | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Otras variantes de embeddings multimodales de 2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte explícitamente de que una serialización correcta no garantiza la calidad ni el funcionamiento en todo el hardware; recomienda consultar el informe de comparación BF16/FP32/INT8 antes de habilitar esta variante en un catálogo.
- Al ser un modelo de embeddings y no generativo, no produce texto libre ni razonamiento; no debe emplearse para tareas de generación.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos de esta variante; al ser un modelo de representación, el riesgo principal es la similitud espuria entre elementos.
- No se especifican los idiomas soportados, por lo que el rendimiento multilingüe no está garantizado.
- La cuantización INT8 puede degradar ligeramente la calidad de los embeddings frente a BF16; no hay cifras publicadas que cuantifiquen esa pérdida.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-VL-Embedding-2B.
- El repositorio tiene pocas descargas (38) y ningún like, por lo que su validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LocalGpu/Qwen3-VL-Embedding-2B-torchao-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-Embedding-2B
- Fichero de auditoría de cuantización: `localgpu_quantization.json` (incluido en el repositorio)
- Paper, blog o repositorio adicional: no disponible en la información proporcionada.
