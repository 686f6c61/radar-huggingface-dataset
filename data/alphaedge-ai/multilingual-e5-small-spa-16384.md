# alphaedge-ai/multilingual-e5-small-spa-16384

## Resumen

multilingual-e5-small-spa-16384 es un modelo de embeddings de frases (sentence transformer) derivado de intfloat/multilingual-e5-small, especializado en castellano mediante la técnica de *trimming* de vocabulario. Lo publica el usuario alphaedge-ai y reduce el vocabulario original de 250.037 tokens a 16.384, lo que recorta el número de parámetros de 117.653.760 a 27.931.008 (un 76,26% menos) y el peso del repositorio hasta unos 0,1 GB. La licencia es MIT.

El modelo resuelve el problema del coste de memoria y almacenamiento de los modelos de embeddings multilingües cuando solo se necesita un idioma: al eliminar los tokens poco frecuentes en castellano, mantiene la arquitectura BERT original pero con una matriz de embeddings mucho más pequeña. Es relevante para despliegues de búsqueda semántica y RAG en español donde el espacio en disco, la RAM o la latencia de carga importan, y donde no se requiere cubrir otros idiomas.

La ficha se basa en la model card del autor y en los metadatos del Hub; no se han publicado resultados de benchmarks específicos para esta variante trimmed, por lo que el rendimiento debe validarse empíricamente antes de usarla en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), sentence-transformers |
| Parámetros totales | 27.931.008 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base E5-small admite típicamente 512 tokens, no confirmado en la model card) |
| Tipos de cuantización | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | español (es) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de intfloat/multilingual-e5-small, un encoder BERT de la familia E5 orientado a embeddings de frases con entrenamiento contrastivo multilingüe. Sobre esa base se aplica *trimming* de vocabulario: se minan 200.000 textos en español del dataset lbourdois/fineweb-2-trimming para identificar los tokens realmente usados y se conservan solo 16.384 entradas del vocabulario original (un 93,44% de reducción). El resto de la arquitectura (capas, dimensiones ocultas, cabezas de atención) se mantiene intacta; lo que cambia es la matriz de embeddings y la capa de salida, que se recortan a las filas correspondientes a los tokens conservados.

No se documenta un reentrenamiento adicional ni ajuste fino tras el trimming: la model card indica que el modelo debería comportarse de forma similar al original en español, con menor huella de memoria. No se especifican número de tokens de entrenamiento, composición del dataset de preentrenamiento original ni si hubo RLHF/DPO (el modelo base E5 se entrena con objetivos contrastivos, no con RLHF). La innovación técnica destacable es precisamente el trimming de vocabulario como método de compresión específico por idioma.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación de información en español.
- Codificación separada de consultas y documentos mediante `encode_query` y `encode_document`, tal como exige la familia E5.
- Búsqueda semántica y ranking por similitud coseno entre consultas y fragmentos.
- Adecuado para pipelines de RAG (retrieval-augmented generation) en castellano.
- No soporta tool calling ni function calling: es un modelo de embeddings, no generativo.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada: la model card advierte que puede no funcionar bien en idiomas distintos del español porque se eliminaron tokens poco frecuentes en él.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Búsqueda semántica en corpus en español: indexar documentos con `encode_document` y consultar con `encode_query`; el tamaño reducido permite mantener el índice y el modelo en el mismo servidor sin gran coste de RAM.
- RAG sobre documentación interna en castellano: generar embeddings de fragmentos para recuperarlos antes de pasarlos a un LLM generativo; la ventana de contexto del encoder (típicamente 512 tokens) obliga a trocear los documentos.
- Deduplicación y clustering de textos en español: comparar embeddings para agrupar noticias, tickets o reseñas similares; el modelo es lo bastante pequeño para procesar lotes grandes en CPU.
- Motor de recomendación basado en contenido: calcular similitud entre descripciones de productos o artículos y el perfil del usuario en español.
- Clasificación zero-shot por similitud: comparar el embedding de un texto con el de etiquetas descriptivas para asignar categorías sin entrenamiento supervisado.
- Filtrado de spam o moderación ligera: medir similitud con patrones conocidos de contenido no deseado en castellano.
- Despliegue en entornos con recursos limitados: al ocupar unos 0,1 GB, cabe en contenedores pequeños, funciones serverless o dispositivos edge donde el modelo original multilingüe no sería viable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de compresión (vocabulario y parámetros) y afirma que el rendimiento debería ser similar al original en español, sin cifras de MMLU, MTEB ni tareas de recuperación.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (27,9 M de parámetros); en la práctica cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para lotes grandes, cualquier GPU moderna (RTX 3060 o superior, A100, H100) acelera el proceso pero no es necesaria.
- Cabe en GPU consumer: sí, en todas las RTX y en GPUs integradas con suficiente RAM compartida.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (TEI, etiqueta `text-embeddings-inference` en el Hub), endpoints compatibles, y exportación a ONNX si se necesita.
- Latencia y throughput: no disponibles en la información proporcionada. El tamaño reducido sugiere latencias bajas en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/multilingual-e5-small-spa-16384 | 27,9 M | 16.384 | español | MIT | no disponible |
| intfloat/multilingual-e5-small (base) | 117,7 M | 250.037 | multilingüe | MIT | no disponible |
| intfloat/multilingual-e5-base | no disponible en la información | no disponible | multilingüe | MIT | no disponible |

La comparación se limita al modelo base y a la variante base de la familia E5, ya que no se dispone de datos de rendimiento de alternativas específicas por idioma en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre español: la model card advierte explícitamente que puede no funcionar bien en otros idiomas tras el trimming.
- Rendimiento no verificado: no hay benchmarks publicados; la afirmación de comportamiento similar al original es una expectativa del autor, no un resultado medido.
- Riesgo de degradación en dominios con vocabulario técnico o poco frecuente, ya que el vocabulario se recortó a partir de 200.000 textos de FineWeb-2 y puede no cubrir jerga especializada.
- Contexto limitado (típicamente 512 tokens en la familia E5-small, no confirmado): los documentos largos deben trocearse.
- No es un modelo generativo: no puede usarse para chat, tool calling ni razonamiento; solo produce embeddings.
- Licencia MIT: permite uso comercial, pero conviene conservar la atribución y revisar las condiciones del modelo base y del dataset de minería.
- Descargas y adopción muy bajas (36 descargas, 0 likes en el momento de la consulta): poca validación comunitaria.
- Alucinación: no aplica en sentido generativo, pero la similitud semántica puede devolver fragmentos irrelevantes si el corpus o el troceado no son adecuados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/multilingual-e5-small-spa-16384
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Multilingual E5: https://arxiv.org/abs/2402.05672
