# alphaedge-ai/multilingual-e5-large-instruct-ast-32768

## Resumen

`multilingual-e5-large-instruct-ast-32768` es un modelo de embeddings de frases (sentence-similarity) publicado por alphaedge-ai. Se trata de una version "trimmed" (podada en vocabulario) del modelo `intfloat/multilingual-e5-large-instruct` de Microsoft, especializada para el idioma asturiano. La poda reduce el vocabulario de 250.037 a 32.768 tokens (un 86,89% menos) y el numero de parametros de 559.890.432 a 337.442.816 (un 39,73% menos), manteniendo la arquitectura original XLM-RoBERTa.

El modelo resuelve el problema del sobredimensionamiento de vocabulario en modelos multilingues cuando solo se necesita un idioma o un conjunto reducido. Al eliminar los tokens poco frecuentes en asturiano, el modelo ocupa menos memoria (repo de 0,7 GB) y puede desplegarse en entornos con recursos limitados sin renunciar a la calidad de representacion semantica para ese idioma.

Es relevante para proyectos de recuperacion de informacion, busqueda semantica o clustering de documentos en asturiano, un idioma de bajos recursos. Su licencia MIT y su compatibilidad con `sentence-transformers` y `text-embeddings-inference` facilitan su integracion en produccion. No obstante, al estar podado, su rendimiento en otros idiomas puede degradarse notablemente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder) |
| Parametros totales | 337.442.816 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de sentence-transformers) |
| Idiomas soportados | asturiano (ast) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base `intfloat/multilingual-e5-large-instruct` es un encoder XLM-RoBERTa de tipo "large" entrenado con tecnicas de contraste y datos multilingues, segun el informe tecnico arXiv:2402.05672. La version aqui descrita no ha sido reentrenada desde cero: se ha aplicado la tecnica de trimming descrita en el blog de Hugging Face, que consiste en seleccionar un subconjunto del vocabulario original y recortar las matrices de embeddings y de salida en consecuencia.

El proceso de minado utilizo 63.347 textos del dataset `lbourdois/fineweb-2-trimming` para determinar que tokens del vocabulario son relevantes en asturiano. Los tokens no utilizados se eliminan, reduciendo el vocabulario a 32.768 entradas. No se dispone de informacion sobre el numero de tokens de entrenamiento adicional, el uso de RLHF/DPO ni innovaciones como decodificacion especulativa; el modelo es un encoder de embeddings, no un generador autoregresivo.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion de informacion.
- Codificacion diferenciada de consultas (`encode_query`) y documentos (`encode_document`), heredada del formato instructivo del modelo base.
- Busqueda semantica y ranking de documentos en asturiano.
- Clustering y deduplicacion de textos en asturiano.
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al asturiano; el rendimiento en otros idiomas puede degradarse por la poda de vocabulario.
- Capacidades especiales: no disponible (sin vision, audio ni modo thinking).

## Casos de uso

- Busqueda semantica en corpus asturianos: indexar documentos en asturiano y recuperar los mas relevantes ante una consulta, usando `encode_query` y `encode_document` para generar embeddings y calcular similitudes.
- Sistemas de preguntas y respuestas sobre documentacion: integrar el modelo como retriever en un pipeline RAG para textos en asturiano, aprovechando su bajo footprint de 0,7 GB.
- Deduplicacion de articulos o registros: calcular embeddings de cada texto y agrupar por similitud coseno para eliminar duplicados en bases de datos en asturiano.
- Clasificacion tematica no supervisada: generar embeddings de un corpus y aplicar clustering (k-means, HDBSCAN) para descubrir topicos en contenidos asturianos.
- Moderacion o filtrado de contenido: comparar la similitud de mensajes entrantes con embeddings de referencia de contenido permitido o prohibido.
- Despliegue en entornos con recursos limitados: al tener 337 millones de parametros y un repo de 0,7 GB, puede servirse en CPUs o GPUs modestas mediante `text-embeddings-inference` o `sentence-transformers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en precision completa (fp32) para los pesos; en fp16 alrededor de 0,35 GB, mas memoria para activaciones y batch.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` (tag `text-embeddings-inference`), y servidores compatibles con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/multilingual-e5-large-instruct-ast-32768 | 337.442.816 | no disponible | ast | MIT | Hugging Face |
| intfloat/multilingual-e5-large-instruct | 559.890.432 | no disponible | multilingue | MIT | Hugging Face |
| intfloat/multilingual-e5-large | no disponible | no disponible | multilingue | MIT | Hugging Face |
| intfloat/multilingual-e5-base | no disponible | no disponible | multilingue | MIT | Hugging Face |

La comparativa se limita a la familia E5 de intfloat, ya que no se dispone de datos de benchmarks ni de otros modelos podados para asturiano en la informacion proporcionada.

## Limitaciones y advertencias

- La poda de vocabulario elimina tokens no frecuentes en asturiano; el rendimiento en otros idiomas puede ser deficiente o directamente erroneo.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes poco fiables en dominios muy alejados del corpus de minado.
- Limitaciones de contexto: no se especifica la longitud maxima de secuencia; el modelo base XLM-RoBERTa suele limitarse a 512 tokens, pero este dato no esta confirmado en la informacion disponible.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion; no obstante, conviene revisar la licencia del modelo base y del dataset de minado.
- Caveat para produccion: el modelo tiene muy pocas descargas (7) y ningun "like", por lo que su validacion comunitaria es practicamente nula; se recomienda evaluar su calidad en el dominio concreto antes de desplegarlo.
- Al ser un modelo de embeddings, no genera texto ni soporta razonamiento multi-paso ni tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/multilingual-e5-large-instruct-ast-32768
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large-instruct
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Multilingual E5: https://arxiv.org/abs/2402.05672
