# alphaedge-ai/Qwen3-Embedding-ast-32768

## Resumen

Qwen3-Embedding-ast-32768 es una variante podada (trimmed) del modelo de embeddings Qwen/Qwen3-Embedding-0.6B, publicada por alphaedge-ai y optimizada especificamente para el idioma asturiano (codigo `ast`). La poda se ha realizado mediante reduccion del vocabulario: se ha pasado de 151.669 tokens a 32.768 tokens, lo que reduce el numero de parametros en un 20,44% (de 595.776.512 a 474.021.888) y disminuye de forma notable la huella de memoria.

El modelo se distribuye en formato safetensors y se usa con la libreria sentence-transformers, con pipeline `sentence-similarity`. Es relevante porque permite desplegar un encoder de embeddings de calidad en entornos con recursos limitados para un idioma de bajos recursos como el asturiano, a cambio de sacrificar cobertura de otros idiomas.

La seleccion del vocabulario se hizo a partir de 63.347 textos del dataset lbourdois/fineweb-2-trimming. La licencia es Apache 2.0 y el modelo base es Qwen/Qwen3-Embedding-0.6B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de Qwen3-Embedding-0.6B) |
| Parametros totales | 474.021.888 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior via herramientas externas) |
| Idiomas soportados | asturiano (`ast`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-Embedding-0.6B original, un transformer encoder disenado para generar representaciones vectoriales de texto. Sobre esa base se aplica la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming": se reduce el vocabulario del tokenizador de 151.669 a 32.768 tokens, eliminando aquellos poco frecuentes en asturiano, y se recortan en consecuencia las filas de la matriz de embeddings de entrada. El resultado es una reduccion del 78,40% en tamano de vocabulario y del 20,44% en parametros totales.

La seleccion de tokens se realizo con 63.347 textos procedentes del dataset lbourdois/fineweb-2-trimming. No se dispone de informacion sobre el proceso de entrenamiento adicional, datos de ajuste fino, RLHF/DPO ni innovaciones tecnicas propias mas alla de la poda del vocabulario. El modelo base Qwen3-Embedding se describe en el paper arXiv:2506.05176.

## Capacidades

- Generacion de embeddings de texto para tareas de similitud semantica y recuperacion (pipeline `sentence-similarity`).
- API de sentence-transformers con metodos `encode_query`, `encode_document` y `similarity`, orientada a busqueda y ranking.
- Soporte de inferencia mediante text-embeddings-inference y endpoints compatibles.
- Capacidad multilingue limitada: el vocabulario se ha recortado para asturiano, por lo que el rendimiento en otros idiomas puede degradarse.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento (es un modelo de embeddings, no generativo).

## Casos de uso

- Busqueda semantica en corpus en asturiano: indexar documentos y recuperar los mas relevantes mediante similitud coseno entre embeddings de consulta y de documento, aprovechando la reduccion de memoria del modelo podado.
- Clasificacion y clustering de textos en asturiano: generar embeddings de un conjunto de documentos y agruparlos o clasificarlos con tecnicas sencillas (k-means, SVM) para analisis de contenido.
- Sistemas RAG de bajo coste para contenido en asturiano: usar el modelo como encoder en un pipeline de recuperacion aumentada, con un footprint menor que el modelo original de 0,6B parametros.
- Deduplicacion de contenidos: comparar embeddings de articulos o registros para detectar duplicados o casi duplicados en un corpus asturiano.
- Recomendacion de contenido: calcular similitudes entre documentos y perfiles de usuario para sugerir articulos o entradas relacionadas.
- Deteccion de temas y moderacion: representar textos y detectar patrones o agrupaciones tematicas en foros o comentarios en asturiano.
- Servicios de embeddings en produccion con recursos limitados: desplegar el modelo en una GPU consumer o incluso en CPU para cargas moderadas, gracias a los 474 millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 474 millones de parametros en FP32 se situaria en torno a 1,9 GB, y en FP16 alrededor de 0,95 GB (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: no especificadas; por tamano puede ejecutarse en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM libre.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference y endpoints compatibles; no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/Qwen3-Embedding-ast-32768 | 474.021.888 | no disponible | ast | Apache 2.0 | Version podada del original, vocabulario de 32.768 tokens |
| Qwen/Qwen3-Embedding-0.6B | 595.776.512 | no disponible | multilingue | Apache 2.0 | Modelo base sin podar, vocabulario de 151.669 tokens |
| Otros modelos de embeddings | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

## Limitaciones y advertencias

- El recorte de vocabulario puede degradar el rendimiento en idiomas distintos del asturiano, ya que se eliminaron tokens poco frecuentes en la seleccion.
- No se han publicado benchmarks que validen el rendimiento tras la poda; la model card indica que "deberia" comportarse de forma similar al original, sin garantia empirica.
- Riesgo de alucinacion: no aplica directamente al ser un modelo de embeddings, pero los vectores generados no deben interpretarse como contenido factual.
- La longitud de contexto no esta documentada en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar el cumplimiento de atribucion y las condiciones del modelo base.
- El modelo tiene muy pocas descargas y likes (7 y 0 respectivamente), lo que sugiere poca validacion por parte de la comunidad.
- No se especifican tipos de cuantizacion ni formatos alternativos a safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/Qwen3-Embedding-ast-32768
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Qwen3 Embedding: https://arxiv.org/abs/2506.05176
