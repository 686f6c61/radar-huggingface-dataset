# lopozz/splade-bert-base-italian-xxl-uncased

## Resumen

splade-bert-base-italian-xxl-uncased es un codificador disperso (sparse encoder) de tipo SPLADE, asimétrico e "inference-free", desarrollado por el usuario lopozz y publicado en Hugging Face. Se construye a partir del modelo base dbmdz/bert-base-italian-xxl-uncased, un BERT en italiano sin distinción de mayúsculas, y se entrena con la librería sentence-transformers. Su función no es generar texto, sino transformar frases y párrafos en vectores dispersos de 31102 dimensiones para búsqueda semántica y recuperación de información.

La innovación principal es la arquitectura asimétrica "inference-free": las consultas se codifican mediante un embedding estático congelable (SparseStaticEmbedding) que no requiere pasar por el transformer, mientras que los documentos sí se procesan con el transformer BERT completo y una capa de pooling SPLADE. Esto reduce drásticamente el coste computacional en el lado de la consulta, que es el que se ejecuta con mayor frecuencia en un sistema de búsqueda, manteniendo la calidad de recuperación.

El modelo está especializado en italiano y se ha entrenado sobre el dataset unicamp-dl/mmarco (versión italiana de MS MARCO), con 532751 muestras y una combinación de pérdidas SpladeLoss, SparseMultipleNegativesRankingLoss y FlopsLoss. Es relevante para equipos que necesitan un motor de búsqueda léxico-semántico en italiano con latencia de consulta mínima y compatibilidad con índices invertidos, sin depender de un cross-encoder pesado en tiempo de inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SparseEncoder asimétrico (BERT base para documentos + SparseStaticEmbedding para consultas), pooling SPLADE con max y ReLU |
| Parámetros totales | no disponible (modelo base BERT base, ~110 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | italiano (it) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0.4 GB) |

## Arquitectura y entrenamiento

El modelo implementa un SparseEncoder con enrutamiento por tipo de entrada. La ruta de documento aplica un transformer BERTForMaskedLM sobre el texto y después una capa SpladePooling con estrategia max y activación ReLU, que proyecta la salida a un espacio disperso de 31102 dimensiones (el tamaño del vocabulario del tokenizador). La ruta de consulta utiliza un SparseStaticEmbedding de la misma dimensionalidad, entrenable pero sin transformer, lo que elimina el coste de forward pass en el lado de la query. La similitud se calcula por producto escalar entre vectores dispersos.

El entrenamiento se realizó sobre el dataset unicamp-dl/mmarco, con 532751 muestras en formato de tuplas pregunta-respuesta, y combina tres funciones de pérdida: SpladeLoss para imponer dispersión, SparseMultipleNegativesRankingLoss para el aprendizaje contrastivo con negativos en lote y FlopsLoss para penalizar el coste computacional de la representación. El resultado es una representación extremadamente dispersa: la consulta activa solo 9,72 dimensiones de media (ratio de dispersión 0,9997) y el documento activa 213,89 dimensiones (ratio 0,9931), con un coste medio de FLOPs de 1,057.

## Capacidades

- Recuperación de información dispersa (sparse retrieval) en italiano mediante producto escalar entre vectores dispersos.
- Búsqueda semántica y léxica combinada: la representación SPLADE pondera términos del vocabulario, lo que permite indexación con estructuras invertidas.
- Codificación asimétrica: consultas con embedding estático de coste casi nulo y documentos con transformer completo.
- Extracción de características (feature-extraction) para frases y párrafos de hasta 512 tokens.
- Compatibilidad con la librería sentence-transformers mediante la clase SparseEncoder.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo puramente de representación.
- Capacidad multilingüe limitada al italiano; no se declaran otros idiomas.
- No dispone de modo de razonamiento (thinking) ni capacidades de visión o audio.

## Casos de uso

- Motor de búsqueda documental en italiano: el modelo indexa un corpus como vectores dispersos de 31102 dimensiones y responde consultas con un embedding estático, lo que permite desplegar la búsqueda con latencia de microsegundos en el lado de la query y mantener la calidad semántica en el lado del documento.
- Búsqueda en bases de conocimiento internas: empresas con documentación en italiano pueden construir un índice invertido sobre las dimensiones activas (unas 214 por documento) y recuperar pasajes relevantes sin necesidad de GPUs en el servicio de consulta.
- Sistemas de preguntas y respuestas (QA) sobre corpus italianos: el modelo se entrenó con tuplas de QA de mmarco, por lo que es adecuado para recuperar el pasaje que responde a una pregunta formulada en italiano antes de pasarlo a un modelo generativo.
- Atención al cliente con base de FAQs: se indexan las respuestas existentes y se recuperan las más similares a la consulta del usuario, con la ventaja de que la codificación de la consulta no requiere GPU ni transformer.
- Filtrado y deduplicación de contenido: la representación dispersa permite comparar documentos por producto escalar para detectar duplicados o near-duplicates en corpus italianos grandes.
- Recuperación aumentada en pipelines RAG: como primera etapa de retrieval en un sistema RAG en italiano, alimentando un reranker o un LLM generativo con los pasajes recuperados, gracias a su bajo coste de consulta.
- Búsqueda federada o en dispositivos con recursos limitados: al no requerir transformer en la ruta de consulta, puede integrarse en aplicaciones cliente que solo envían el vector disperso al servidor de índice.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre el dataset mmarco (tarea sparse-information-retrieval). No están verificados de forma independiente.

| Métrica | Valor |
|---|---|
| Dot Accuracy@10 | 0,8327 |
| Dot Precision@10 | 0,0878 |
| Dot Recall@10 | 0,8270 |
| Dot NDCG@10 | 0,7107 |
| Dot MRR@10 | 0,6771 |
| Dot MAP@10 | 0,6709 |
| Query active dims | 9,72 |
| Query sparsity ratio | 0,99969 |
| Corpus active dims | 213,89 |
| Corpus sparsity ratio | 0,99312 |
| Avg FLOPs | 1,057 |

No se han publicado en la información disponible resultados comparativos con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base BERT tiene aproximadamente 110 M de parámetros; en fp32 ocupa alrededor de 0,44 GB y en fp16 unos 0,22 GB. El repositorio completo es de 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para la ruta de documento. Para indexación por lotes a gran escala se recomiendan A100, H100 o RTX 4090 por su throughput.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para la ruta de consulta, que no usa transformer.
- Opciones de despliegue: sentence-transformers (SparseEncoder) para inferencia; el índice disperso puede servirse con motores de búsqueda invertida compatibles con vectores dispersos. No se declara soporte explícito de vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles de forma explícita; el diseño inference-free implica que la codificación de consultas es prácticamente instantánea al no ejecutar el transformer, mientras que la codificación de documentos requiere un forward pass de BERT base por documento.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|---|
| lopozz/splade-bert-base-italian-xxl-uncased | SPLADE asimétrico inference-free | ~110 M (BERT base) | 512 | Italiano | apache-2.0 | Consulta sin transformer; 31102 dimensiones dispersas |
| splade-bert-base-italian-xxl-uncased (variantes SPLADE estándar) | SPLADE simétrico | ~110 M | 512 | Italiano | según variante | Requiere transformer también en consulta |
| Modelos densos sentence-transformers en italiano (p. ej. paraphrase-multilingual) | Bi-encoder denso | variable | 512 | Multilingüe | variable | Vectores densos, sin índice invertido |

No se dispone en la información proporcionada de resultados de benchmarks de los modelos comparables para establecer una comparación cuantitativa directa.

## Limitaciones y advertencias

- Especializado exclusivamente en italiano: su rendimiento en otros idiomas no está garantizado ni evaluado.
- No es un modelo generativo: no puede producir texto, responder preguntas directamente ni ejecutar tool calling; solo genera representaciones.
- Longitud máxima de 512 tokens: documentos más largos deben dividirse en pasajes, lo que puede perder contexto en la recuperación.
- Riesgo de sesgos heredados del corpus mmarco y del modelo base BERT italiano, que pueden reflejar sesgos presentes en los datos de entrenamiento.
- Los benchmarks declarados no están verificados de forma independiente (verified: false en todos los casos); deben tomarse como referencia del autor.
- El ratio de dispersión extremo de la consulta (9,72 dimensiones activas de media) puede limitar la cobertura semántica en consultas ambiguas o muy cortas.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base dbmdz/bert-base-italian-xxl-uncased y del dataset mmarco.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.
- Para producción se recomienda evaluar el modelo sobre el corpus real antes de desplegarlo, dado que las métricas publicadas corresponden a un único dataset.

## Enlaces

- Hugging Face: https://huggingface.co/lopozz/splade-bert-base-italian-xxl-uncased
- Modelo base: https://huggingface.co/dbmdz/bert-base-italian-xxl-uncased
- Documentación de Sentence Transformers: https://sbert.net
- Documentación de Sparse Encoder: https://www.sbert.net/docs/sparse_encoder/usage/usage.html
- Repositorio de Sentence Transformers: https://github.com/huggingface/sentence-transformers
- Sparse Encoders en Hugging Face: https://huggingface.co/models?library=sentence-transformers&other=sparse-encoder
- Paper SPLADE (arxiv:2108.13897): https://arxiv.org/abs/2108.13897
- Paper Sentence-BERT (arxiv:1908.10084): https://arxiv.org/abs/1908.10084
- Paper mmarco (arxiv:2205.04733): https://arxiv.org/abs/2205.04733
- Paper SimCSE (arxiv:1807.03748): https://arxiv.org/abs/1807.03748
- Paper SPLADE v2 (arxiv:2004.05665): https://arxiv.org/abs/2004.05665
