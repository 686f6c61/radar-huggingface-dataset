# alphaedge-ai/multilingual-e5-small-spa-32768

## Resumen

multilingual-e5-small-spa-32768 es un modelo de embeddings de frases (sentence-similarity) derivado de intfloat/multilingual-e5-small mediante la técnica de *trimming* de vocabulario, especializado para el idioma español. Lo publica el usuario alphaedge-ai y reduce el vocabulario original de 250.037 tokens a 32.768, lo que se traduce en una disminución del 86,89% en el tamaño del vocabulario y del 70,91% en el número total de parámetros: de 117.653.760 a 34.222.464. El resultado es un modelo de 0,1 GB de repositorio, pensado para ocupar mucha menos memoria en producción.

El modelo mantiene la arquitectura BERT subyacente del E5 original y se distribuye en formato safetensors con la librería sentence-transformers, además de ser compatible con text-embeddings-inference y endpoints. Su propósito es generar embeddings de consultas y documentos en español para búsqueda semántica, RAG y similitud de frases, conservando un comportamiento similar al modelo original pero con una huella de memoria drásticamente menor.

Es relevante ahora porque el *trimming* permite desplegar embeddings multilingües en entornos con recursos limitados (CPU, GPUs de gama baja, edge) sin renunciar a la calidad en el idioma objetivo. La contrapartida es que el modelo pierde competencia en otros idiomas al haberse eliminado los tokens poco frecuentes en español. La licencia es MIT, lo que facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), derivado de intfloat/multilingual-e5-small |
| Parámetros totales | 34.222.464 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; compatible con text-embeddings-inference) |
| Idiomas soportados | español (es); el resto de idiomas del original quedan degradados por la reducción de vocabulario |
| Licencia | MIT |
| Formato de pesos | safetensors (librería sentence-transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer tipo BERT heredado de intfloat/multilingual-e5-small, un modelo de embeddings multilingüe descrito en el informe técnico *Multilingual E5 Text Embeddings* (arXiv:2402.05672). La modificación principal no es arquitectónica sino de vocabulario: se aplica la técnica de *trimming* descrita en el blog de Hugging Face, que elimina los tokens del vocabulario original poco utilizados en español y reajusta las matrices de embedding y de salida al nuevo tamaño de 32.768 tokens.

El proceso de selección de tokens se basa en el minado de 200.000 textos del dataset lbourdois/fineweb-2-trimming, del que se extraen los tokens más frecuentes en español para conservarlos en el vocabulario reducido. No se documenta en la información disponible un reentrenamiento completo ni fases de RLHF/DPO; el modelo se presenta como una versión "recortada" que debería comportarse de forma similar al original en español. La reducción de parámetros (70,91%) proviene casi íntegramente de las matrices de embedding, que en BERT dominan el recuento total en vocabularios grandes.

## Capacidades

- Generación de embeddings de frases y documentos para similitud semántica y ranking.
- Codificación diferenciada de consultas y documentos mediante `encode_query` y `encode_document`, tal como expone la model card.
- Búsqueda semántica y recuperación de información (retrieval) en español.
- Soporte para pipelines de RAG (retrieval-augmented generation) como componente de recuperación.
- Cálculo de similitudes vectoriales para clustering y deduplicación de textos.
- Compatibilidad con text-embeddings-inference y endpoints de Hugging Face.
- Capacidades multilingües limitadas: el modelo está optimizado para español y puede degradarse en otros idiomas.
- No soporta tool calling, agentes ni generación de texto: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica en español: indexar documentos con `encode_document` y consultar con `encode_query` para recuperar los fragmentos más relevantes por similitud coseno, aprovechando la reducción de memoria para índices vectoriales grandes.
- RAG sobre corpus en español: usar el modelo como recuperador en pipelines de generación aumentada, donde su bajo consumo permite ejecutarlo en la misma máquina que el modelo generador o en contenedores ligeros.
- Deduplicación de contenidos: calcular embeddings de artículos o registros y agrupar por similitud para eliminar duplicados en bases de datos editoriales en español.
- Clasificación y clustering de textos: agrupar tickets de soporte, reseñas o noticias por temática usando los embeddings como features de entrada a un clasificador ligero.
- Motor de recomendación de contenidos: representar ítems y perfiles de usuario en el mismo espacio vectorial para sugerir artículos, productos o documentos afines.
- Despliegue en edge o CPU: al tener 34 millones de parámetros y un repositorio de 0,1 GB, puede ejecutarse en servidores sin GPU o en dispositivos con memoria limitada para búsqueda local en aplicaciones de escritorio o móviles.
- Filtrado previo en pipelines multilingües: usar la versión recortada para el subconjunto en español y derivar otros idiomas al modelo original completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta métricas de tamaño (vocabulario y parámetros) y no incluye evaluaciones de MTEB, recuperación ni similitud.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 34,2 millones de parámetros; en fp16 o int8 el consumo baja aún más y puede residir en CPU.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090); también tarjetas de datacenter (A100, H100) para alto throughput en batch.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de memoria libre; también funciona en CPU.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (TEI), endpoints de Hugging Face; no se documenta soporte GGUF ni llama.cpp en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada; el tamaño reducido sugiere latencias bajas en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/multilingual-e5-small-spa-32768 | 34,2 M | 32.768 | español | MIT | no disponible |
| intfloat/multilingual-e5-small (original) | 117,7 M | 250.037 | multilingüe | MIT | no disponible |
| intfloat/multilingual-e5-base | no disponible en la información | no disponible | multilingüe | MIT | no disponible |

La comparación directa es con su modelo base: el recortado reduce parámetros un 70,91% y vocabulario un 86,89%, a cambio de perder cobertura en idiomas distintos del español. Frente a alternativas monolingües en español de mayor tamaño, la ventaja es el menor consumo de memoria; la desventaja es la ausencia de benchmarks publicados que permitan cuantificar la pérdida de calidad.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en español, por lo que el rendimiento en otros idiomas puede degradarse notablemente respecto al modelo original.
- No hay benchmarks publicados que validen la calidad de los embeddings tras el *trimming*; conviene evaluar en el dominio concreto antes de producción.
- Riesgo de sesgos heredados del corpus fineweb-2 y del modelo base multilingüe; no se documentan análisis de sesgo.
- La longitud máxima de contexto no se especifica en la información disponible; debe consultarse la configuración del modelo base.
- Licencia MIT: permite uso comercial, pero se recomienda conservar la atribución y revisar las condiciones del modelo base y del dataset de minado.
- Al ser un modelo de embeddings, no genera texto ni razona; no debe emplearse para tareas generativas.
- El número de descargas (34) y likes (1) es bajo, lo que sugiere poca validación comunitaria; tratar como modelo experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/multilingual-e5-small-spa-32768
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Multilingual E5: https://arxiv.org/abs/2402.05672
