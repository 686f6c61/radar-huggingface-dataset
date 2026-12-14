# alphaedge-ai/granite-embedding-107m-spa-16384

## Resumen

`granite-embedding-107m-spa-16384` es un modelo de embeddings de frases especializado en castellano, publicado por `alphaedge-ai` y derivado de `ibm-granite/granite-embedding-107m-multilingual` mediante la técnica de *trimming* de vocabulario. La operación reduce el vocabulario original de 250.002 tokens a 16.384 tokens, lo que elimina el 93,45% de las entradas y reduce el número de parámetros de 106.994.304 a 17.284.992 (un 83,84% menos). El resultado es un encoder XLM-RoBERTa muy compacto (unos 0,1 GB en el repositorio) pensado para búsqueda semántica y recuperación de información en español.

El modelo mantiene la arquitectura y los pesos del encoder original de IBM Granite Embedding, pero con la matriz de embeddings y la cabeza de salida recortadas a los tokens más relevantes para el español, seleccionados a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. La motivación es clara: en producción, el coste de memoria y el tiempo de inferencia de un modelo de embeddings dependen en gran medida del tamaño del vocabulario, y para un despliegue monolingüe en español no tiene sentido cargar 250.000 entradas.

Su relevancia actual radica en que permite ejecutar búsqueda semántica y RAG en español sobre hardware muy modesto (incluso CPU), con una huella de memoria mínima y compatibilidad con `sentence-transformers` y `text-embeddings-inference`. La licencia Apache 2.0 facilita el uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer) |
| Parametros totales | 17.284.992 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no indicada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar de transformers) |
| Idiomas soportados | es (español) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder XLM-RoBERTa heredado de `ibm-granite/granite-embedding-107m-multilingual`. No se ha reentrenado: la modificación consiste en el recorte (*trimming*) del vocabulario y de las matrices asociadas (embeddings de tokens y proyección de salida) para quedarse con 16.384 tokens representativos del español. Los tokens conservados se seleccionaron minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, que actúa como corpus de referencia para estimar la frecuencia y utilidad de cada token en castellano.

No se dispone de información sobre el proceso de entrenamiento original (número de tokens, composición del dataset, uso de RLHF/DPO), más allá de la referencia al paper *Granite Embedding Models* (arXiv:2502.20204). El modelo base de IBM es un modelo de embeddings entrenado para similitud semántica multilingüe; esta versión conserva esos pesos y solo altera el vocabulario, por lo que se espera un rendimiento similar al original en español, con posible degradación en otros idiomas.

## Capacidades

- Generación de embeddings de frases y documentos para similitud semántica.
- Búsqueda semántica y recuperación de información (retrieval) en español.
- Soporte de `encode_query` y `encode_document` mediante `sentence-transformers`.
- Compatible con `text-embeddings-inference` y endpoints compatibles del Hub.
- Capacidades multilingües limitadas: el vocabulario recortado está optimizado para español; otros idiomas pueden degradarse.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un encoder, no un modelo generativo).
- No soporta visión ni audio.

## Casos de uso

- Búsqueda semántica en español: indexar un corpus de documentos en castellano y recuperar los pasajes más relevantes para una consulta, usando `encode_document` para el índice y `encode_query` para la consulta.
- RAG (retrieval-augmented generation) en español: actuar como recuperador en un pipeline que alimente a un LLM generativo, con una huella de memoria mínima que permite ejecutarlo junto al generador en la misma máquina.
- Deduplicación y clustering de textos: calcular embeddings de grandes volúmenes de textos en español y agrupar por similitud para eliminar duplicados o clasificar temáticamente.
- Moderación y filtrado de contenido: comparar la similitud de mensajes de usuario con listas de referencia de contenido prohibido o spam.
- Sistemas de recomendación basados en contenido: representar artículos, productos o noticias en español y recomendar ítems similares por embedding.
- Búsqueda en bases de conocimiento internas: desplegar un motor de búsqueda semántica sobre documentación corporativa en castellano en CPU o GPU de gama baja, gracias al reducido tamaño del modelo (0,1 GB).
- Clasificación zero-shot por similitud: asignar etiquetas comparando el embedding del texto con embeddings de descripciones de categorías.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (17,3 M de parámetros); en la práctica cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria (RTX 3060, RTX 4090, A100, H100); no requiere GPU dedicada.
- Cabe en consumer GPU y en CPU: sí, es uno de sus principales atractivos.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference`, `transformers`, y servidores compatibles con endpoints del Hub.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el tamaño reducido sugiere latencias muy bajas y alto throughput en lotes, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| granite-embedding-107m-spa-16384 | 17,3 M | no disponible | es | Apache 2.0 | Hugging Face |
| ibm-granite/granite-embedding-107m-multilingual (base) | 107,0 M | no disponible | multilingüe | Apache 2.0 | Hugging Face |
| Modelos de embeddings multilingües de tamaño similar | no disponible | no disponible | multilingüe | variable | Hugging Face |

La comparación directa más relevante es con su modelo base: este último conserva el vocabulario completo de 250.002 tokens y 107 M de parámetros, lo que lo hace más versátil en multilingüe pero con una huella de memoria unas seis veces mayor.

## Limitaciones y advertencias

- El vocabulario recortado está optimizado para español; el rendimiento en otros idiomas puede degradarse notablemente.
- No se han publicado benchmarks que cuantifiquen la pérdida de calidad respecto al modelo base; conviene evaluar en el dominio concreto antes de producción.
- Riesgo de sesgos heredados del corpus de entrenamiento original de IBM Granite y del corpus de minado (`fineweb-2-trimming`).
- Al ser un modelo de embeddings, no genera texto y no puede alucinar en el sentido generativo, pero sí puede producir rankings erróneos por similitud superficial.
- La longitud de contexto no está documentada en la model card; debe verificarse en la configuración del tokenizer antes de usarlo con documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset de minado.
- El repositorio tiene 0 likes y fue creado en 2026; es un modelo reciente con poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/granite-embedding-107m-spa-16384
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Granite Embedding Models: https://arxiv.org/abs/2502.20204
