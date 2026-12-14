# LocalGpu/Qwen3-VL-Embedding-8B-torchao-INT8-vision-BF16

## Resumen

Qwen3-VL-Embedding-8B-torchao-INT8-vision-BF16 es una cuantización del modelo de embeddings multimodales Qwen/Qwen3-VL-Embedding-8B, publicada por el usuario LocalGpu. El modelo original lo desarrolla el equipo Qwen de Alibaba, y esta versión aplica cuantización INT8 de solo pesos (weight-only, versión 2 de TorchAO) exclusivamente a las capas lineales del codificador de lenguaje, mientras que el codificador visual completo, el merger principal y los proyectores DeepStack se mantienen en BF16 nativo. El resultado es un checkpoint de aproximadamente 8.147 millones de parámetros con un tamaño de repositorio de 9,4 GB.

El modelo resuelve la tarea de generación de embeddings multimodales (texto e imagen) para búsqueda semántica, recuperación aumentada y clasificación. Su relevancia radica en que reduce el peso de memoria del codificador de lenguaje sin degradar la torre visual, lo que permite desplegar un modelo de embeddings de 8B en GPUs con menos VRAM que la versión BF16 completa.

La arquitectura subyacente es Qwen3-VL, un transformer multimodal con torre de visión y codificador de lenguaje; el contexto y los idiomas no se detallan en la información disponible. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (torre de visión + codificador de lenguaje) |
| Parametros totales | 8.147.595.504 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 weight-only (TorchAO v2) en capas lineales del language model; BF16 nativo en visión, merger y proyectores DeepStack |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 9,4 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-Embedding-8B es un transformer multimodal que combina un codificador visual con un codificador de lenguaje y proyectores DeepStack para alinear representaciones entre modalidades. Esta versión cuantizada conserva la torre visual íntegra en BF16, así como el merger principal y los proyectores DeepStack, y aplica cuantización INT8 de solo pesos (TorchAO versión 2) únicamente a las capas lineales del modelo de lenguaje. Según la model card, no se realiza cuantización en el arranque de la inferencia: los pesos se generan tensor por tensor desde los SafeTensors oficiales fijados y se recargan de forma independiente para verificación.

La model card indica que la auditoría de componentes y la huella exacta de los parámetros de visión antes de la exportación y tras la recarga están en el archivo localgpu_quantization.json. La inferencia en CPU con operaciones en coma flotante puede usar FP32, mientras que en GPU las operaciones en coma flotante usan BF16. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de embeddings multimodales para texto e imagen, orientados a tareas de recuperación y similitud semántica.
- Codificación visual en BF16 nativo, preservando la precisión de la torre de visión.
- Representaciones alineadas entre modalidades mediante proyectores DeepStack.
- Uso como modelo de embeddings para búsqueda semántica y sistemas RAG.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, audio): no disponibles en la información proporcionada.

## Casos de uso

- Búsqueda semántica de documentos: el modelo genera embeddings de texto que permiten indexar y recuperar pasajes por similitud, aprovechando la cuantización INT8 para reducir la VRAM del codificador de lenguaje en el servidor de indexación.
- Búsqueda multimodal imagen-texto: al conservar la torre visual en BF16, permite consultar un catálogo de imágenes mediante descripciones textuales sin degradar la calidad de la codificación visual.
- Recuperación aumentada (RAG): se usa como codificador de consultas y de fragmentos de documentos en un pipeline RAG, con el codificador de lenguaje cuantizado para abaratar el coste por consulta en producción.
- Clasificación y deduplicación de contenido: los embeddings permiten agrupar documentos o imágenes similares y detectar duplicados en grandes corpus, con menor huella de memoria que la versión BF16.
- Moderación de contenido asistida por similitud: comparar embeddings de publicaciones con embeddings de referencia de contenido no deseado para priorizar revisiones, manteniendo la torre visual a precisión completa.
- Sistemas de recomendación basados en contenido: generar embeddings de ítems (texto e imagen) para calcular afinidad con el perfil del usuario, desplegando el modelo en GPUs de gama media gracias a la cuantización INT8 del language model.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte explícitamente de que los resultados de evaluación y comparación son independientes y de que la preservación de los pesos de visión no garantiza rankings sin pérdida, OCR perfecto ni un porcentaje universal de pérdida de precisión.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 9,4 GB, por lo que la carga completa de pesos requiere al menos unos 10 GB de VRAM, más memoria para activaciones y el contexto.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría en GPUs con 16 GB o más de VRAM, aunque no se confirma en la model card.
- ¿Cabe en GPU de consumo? Probablemente en modelos con 16 GB o más (por ejemplo, RTX 4080/4090), aunque no se especifica en la información disponible.
- Opciones de despliegue: no disponibles en la información proporcionada; la cuantización TorchAO requiere el stack de PyTorch con soporte TorchAO.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-VL-Embedding-8B-torchao-INT8-vision-BF16 | 8.147.595.504 | no disponible | Apache 2.0 | Hugging Face (LocalGpu) |
| Qwen/Qwen3-VL-Embedding-8B (base) | 8.147.595.504 | no disponible | Apache 2.0 | Hugging Face (Qwen) |
| Otras alternativas de embeddings multimodales | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado en la información proporcionada.

## Limitaciones y advertencias

- La cuantización INT8 del codificador de lenguaje puede introducir pérdida de precisión en las representaciones de texto; la model card no cuantifica esa pérdida.
- La preservación de los pesos de visión no garantiza rankings sin pérdida ni OCR perfecto, según advierte el autor.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no disponible; al ser un modelo de embeddings, el riesgo se traslada a la calidad de la recuperación.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0, que permite uso comercial con las obligaciones habituales de atribución y aviso.
- Requiere el adaptador LocalGPU correspondiente y el stack TorchAO; no se garantiza compatibilidad con otros runners sin conversión.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/LocalGpu/Qwen3-VL-Embedding-8B-torchao-INT8-vision-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-Embedding-8B
