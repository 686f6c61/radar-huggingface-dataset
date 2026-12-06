# markmonger/embeddinggemma-2-int8-w8a8

## Resumen

EmbeddingGemma 2 INT8 W8A8 es una cuantización post-entrenamiento del modelo de embeddings `google/embeddinggemma-2`, publicada por el usuario markmonger. El objetivo es ofrecer una versión de 8 bits servible directamente por vLLM sin necesidad de runtimes personalizados, usando el formato estándar compressed-tensors. El checkpoint resultante ocupa 897 MB frente a los 1.489 MB del original en bf16, lo que reduce aproximadamente 590 MB el footprint en disco y en memoria.

El modelo hereda la arquitectura multimodal del base: 24 capas de lenguaje con hidden de 512 proyectado a embeddings de 768 dimensiones, y torres de visión y audio que también han sido cuantizadas a INT8. Está pensado para tareas de feature-extraction y recuperación semántica, con soporte de truncamiento Matryoshka a 128, 256, 512 o 768 dimensiones y una ventana de contexto de 262.144 tokens según la model card heredada.

Su relevancia es práctica: hasta ahora otros paquetes INT8 de esta arquitectura usaban formatos empaquetados que solo sus propios loaders podían leer. Este checkpoint emplea compressed-tensors `int-quantized`, que vLLM interpreta de forma nativa desde la versión 0.33, por lo que puede desplegarse con una imagen `vllm/vllm-openai` estándar. La licencia Apache-2.0 se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings (EmbeddingGemma2Model) con torres de visión y audio |
| Parametros totales | 744.371.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (según model card heredada) |
| Tipos de cuantizacion | INT8 W8A8: pesos INT8 simétricos por canal de salida (estático), activaciones INT8 simétricas por token (dinámicas) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, `int-quantized`) |

## Arquitectura y entrenamiento

La arquitectura base es un transformer de embeddings con 24 capas de lenguaje, hidden de 512 dimensiones proyectado a 768, y salida mean-pooled y normalizada L2. Incluye además torres de visión y audio, lo que la convierte en un modelo multimodal para generación de embeddings. El contexto declarado es de 262.144 tokens y admite truncamiento Matryoshka a 128, 256, 512 y 768 dimensiones.

La cuantización es post-entrenamiento y se aplicó directamente en PyTorch sobre todos los módulos `Linear` del modelo de lenguaje, la torre de visión y la torre de audio. Los pesos usan escala simétrica por canal de salida (amax / 127.5, guardada en fp32 con forma `[out_features, 1]`), mientras que las activaciones se cuantizan dinámicamente por token en tiempo de ejecución. Esto elimina la necesidad de corpus de calibración: el script tarda unos 10 segundos en CPU y produce un checkpoint determinista, byte a byte idéntico desde el bf16. La contrapartida es que no hay corrección de error tipo AWQ o SmoothQuant, por lo que se trata de un W8A8 conservador, no ajustado a la tarea.

## Capacidades

- Generación de embeddings de texto de 768 dimensiones, mean-pooled y normalizados L2.
- Embeddings multimodales: texto, imagen, audio y vídeo, con torres de visión y audio también cuantizadas.
- Truncamiento Matryoshka vía el parámetro `dimensions` (128 / 256 / 512 / 768) en los pooling params.
- Prefijos de prompt recomendados: `task: search result | query: ` para consultas y `title: none | text: ` para documentos.
- Servible como modelo de pooling/embedding en vLLM mediante `--runner pooling --convert embed`.
- Compatible con el endpoint `/v1/embeddings` de la API OpenAI de vLLM.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Búsqueda semántica y RAG: el modelo genera embeddings de consulta y documento con prefijos específicos y permite truncar a 256 o 512 dimensiones para reducir coste de índice sin reentrenar, gracias a Matryoshka.
- Recuperación multimodal: al incluir torres de visión y audio, puede indexar imágenes y audio en el mismo espacio que el texto, útil en buscadores de catálogos con foto y descripción.
- Clasificación y clustering de documentos: los embeddings normalizados sirven como features para kNN o agrupamiento sobre corpus grandes, con la ventaja de un checkpoint INT8 que ocupa menos memoria en el servidor.
- Deduplicación semántica a escala: la preservación exacta del orden de recuperación frente al bf16 (coseno mínimo 0,9981 en el probe de 4 textos) permite sustituir el modelo base en pipelines existentes sin recalibrar umbrales.
- Servicio de embeddings en producción con vLLM: despliegue con una imagen `vllm/vllm-openai:v0.34.0` estándar, sin loader parcheado, sobre GPUs con compute capability sm_75 o superior.
- Filtrado y moderación de contenido: embeddings de texto e imagen para detectar similitud con conjuntos de referencia de contenido no deseado, con contexto largo para documentos completos.
- Sistemas de recomendación basados en similitud: embeddings de ítems (texto e imagen) para recuperación por vecino más cercano en catálogos grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible. La model card solo reporta métricas de fidelidad de la cuantización frente al bf16:

| Conjunto de prueba | Coseno medio | Coseno mínimo |
|---|---|---|
| Frase única | 0,9965 | No disponible |
| Probe de 4 textos | 0,9988 | 0,9981 |

Ejemplo de ordenación en recuperación (consulta frente a 4 documentos candidatos):

| Versión | Similitudes |
|---|---|
| bf16 | 1,0000 / 0,9001 / 0,6053 / 0,5828 |
| INT8 | 0,9993 / 0,9035 / 0,6040 / 0,5884 |

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 897 MB, por lo que la inferencia cabe holgadamente en GPUs de 8 GB o menos, dependiendo de la longitud de secuencia y del batch.
- GPUs recomendadas: cualquier GPU con compute capability sm_75 o superior. Verificado en una NVIDIA RTX 2000 Ada Generation (sm_89). En Ampere y Ada, vLLM resuelve el kernel `CutlassInt8ScaledMMLinearKernel` para el esquema `CompressedTensorsW8A8Int8`.
- Cabe en GPU de consumo: sí, en RTX 2000 Ada, RTX 3060/4060/4090 y similares con sm_75+.
- Opciones de despliegue: vLLM (validado, con `--runner pooling --convert embed`). La carga mediante `transformers` o `sentence-transformers` a través del camino de descompresión de compressed-tensors no ha sido probada según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| markmonger/embeddinggemma-2-int8-w8a8 | 744 M | 262.144 | INT8 W8A8 compressed-tensors | Apache-2.0 | Hugging Face, servible en vLLM |
| google/embeddinggemma-2 (bf16) | 744 M | 262.144 | bf16 | Apache-2.0 | Hugging Face, modelo base |
| Otros paquetes INT8 de la misma arquitectura | 744 M | 262.144 | INT8 en formato empaquetado propietario | Apache-2.0 | Requieren loader propio |

## Limitaciones y advertencias

- Cuantización conservadora sin corrección de error (sin AWQ ni SmoothQuant), por lo que la precisión puede degradarse más que en un PTQ ajustado a la tarea; para máxima fidelidad debe servirse el bf16 base.
- El ahorro de 590 MB es principalmente una ventaja de footprint y ancho de banda, no un desbloqueo de capacidad en GPUs de 16 GB.
- La carga mediante `transformers` o `sentence-transformers` no está validada; solo vLLM ha sido probado.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes engañosas en dominios fuera de distribución.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponible; conviene validar el rendimiento multilingüe antes de usarlo en producción fuera del inglés.
- Es un modelo de embeddings, no generativo: no soporta tool calling, agentes ni razonamiento multi-paso.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/markmonger/embeddinggemma-2-int8-w8a8
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Documentación de vLLM: https://docs.vllm.ai
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
