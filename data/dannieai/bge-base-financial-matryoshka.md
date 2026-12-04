# DannieAI/bge-base-financial-matryoshka

## Resumen

DannieAI/bge-base-financial-matryoshka es un modelo de embeddings de frases (sentence-transformers) especializado en recuperación de información sobre documentos financieros. Se obtiene mediante fine-tuning de BAAI/bge-base-en-v1.5, un transformer BERT de 109.482.240 parámetros, sobre un conjunto de datos de 6.300 ejemplos orientado a pares pregunta-respuesta extraídos de informes financieros (Form 10-K, estados contables y similares). El modelo lo publica el usuario DannieAI bajo licencia Apache 2.0 y está pensado para tareas de búsqueda semántica y question answering sobre corpus financieros en inglés.

La innovación principal es el uso de Matryoshka Representation Learning (MRL), que entrena el embedding para que sea truncable: las primeras dimensiones del vector concentran la información más relevante, de modo que se puede reducir la dimensionalidad de 768 a 512, 256 o 128 con una pérdida de rendimiento mínima. Esto permite equilibrar coste de almacenamiento y precisión en sistemas de recuperación a gran escala.

El modelo es relevante para equipos que construyen pipelines RAG (retrieval-augmented generation) sobre documentación financiera, donde la terminología específica (partidas contables, notas a los estados financieros, referencias a ítems de formularios SEC) hace que los embeddings genéricos rindan por debajo de lo deseable. Con 768 dimensiones y una licencia permisiva, es un componente ligero y desplegable en infraestructura modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (encoder), fine-tuned desde BAAI/bge-base-en-v1.5 |
| Parametros totales | 109.482.240 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en FP32/FP16; admite cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder BERT base (12 capas, 768 dimensiones ocultas, 109,5 M de parámetros) inicializado desde BAAI/bge-base-en-v1.5. Sobre esa base se aplica un fine-tuning con SentenceTransformers combinando dos funciones de pérdida: MatryoshkaLoss, que entrena representaciones anidadas de dimensionalidad decreciente (768, 512, 256, 128...) para permitir truncamiento del vector, y MultipleNegativesRankingLoss, la pérdida contrastiva estándar para pares positivos con negativos en el batch.

El conjunto de entrenamiento consta de 6.300 ejemplos, según los metadatos de la model card, con pares del tipo pregunta-respuesta construidos a partir de fragmentos de informes financieros (Form 10-K, estados financieros consolidados, notas contables). No se documenta en la información disponible el número total de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo de embeddings). La innovación técnica destacable es el uso de MRL, que convierte al modelo en un embedding de dimensionalidad variable sin reentrenamiento.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación densa (dense retrieval).
- Codificación de pares pregunta-pasaje para búsqueda semántica sobre documentos financieros.
- Embeddings truncables (Matryoshka): vectores de 768, 512, 256 o 128 dimensiones con degradación controlada.
- Extracción de características (feature-extraction) para clasificación, clustering y deduplicación de textos.
- Especialización en terminología financiera: partidas contables, referencias a ítems de formularios SEC, notas a los estados financieros.
- Compatible con text-embeddings-inference y con el ecosistema sentence-transformers.
- No soporta tool calling, agentes, visión ni audio: es un modelo de representación, no generativo.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Recuperación aumentada (RAG) sobre informes 10-K: indexar los fragmentos de los informes y usar el modelo para recuperar los pasajes relevantes ante una pregunta del analista, aprovechando el fine-tuning sobre terminología contable.
- Búsqueda semántica en bases de conocimiento financiero: localizar notas a los estados financieros, políticas contables o descripciones de riesgos a partir de consultas en lenguaje natural.
- Deduplicación y clustering de fragmentos de informes: agrupar pasajes con contenido equivalente de distintos ejercicios o empresas usando similitud coseno.
- Sistemas de question answering extractivo sobre documentación regulatoria: combinar el retriever con un LLM generador para responder preguntas sobre cifras y hechos concretos.
- Enrutado de consultas en asistentes financieros: clasificar la intención o el área temática de una consulta comparando su embedding con prototipos predefinidos.
- Indexación con vectores truncados para reducir coste: usar la variante de 256 o 128 dimensiones en un índice vectorial de gran volumen cuando el presupuesto de memoria es limitado, aceptando la pérdida de precisión documentada.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (information retrieval, no verificados):

| Metrica | dim 768 | dim 512 |
|---|---|---|
| Cosine Accuracy@1 | 0,6771 | 0,6643 |
| Cosine Accuracy@3 | 0,8286 | 0,8243 |
| Cosine Accuracy@5 | 0,8657 | 0,8586 |
| Cosine Accuracy@10 | 0,9057 | 0,9071 |
| Cosine Precision@1 | 0,6771 | 0,6643 |
| Cosine Precision@3 | 0,2762 | 0,2748 |
| Cosine Precision@5 | 0,1731 | 0,1717 |
| Cosine Precision@10 | 0,0906 | 0,0907 |
| Cosine Recall@1 | 0,6771 | 0,6643 |
| Cosine Recall@3 | 0,8286 | 0,8243 |
| Cosine Recall@5 | 0,8657 | 0,8586 |
| Cosine Recall@10 | 0,9057 | 0,9071 |
| Cosine NDCG@10 | 0,7965 | 0,7896 |
| Cosine MRR@10 | 0,7610 | 0,7515 |
| Cosine MAP@100 | 0,7650 | 0,7552 |

El truncamiento a 512 dimensiones supone una pérdida de entre 1 y 2 puntos porcentuales en las métricas principales, lo que confirma el comportamiento esperado de MRL. No se han publicado en la información disponible resultados para dimensiones inferiores (256, 128) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 (109,5 M de parámetros, ~0,44 GB de pesos) y aproximadamente 0,25 GB en FP16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 y T4.
- Cabe holgadamente en GPU de consumo y también en CPU para lotes moderados.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (TGI), vLLM (soporte de embeddings), FastAPI con ONNX Runtime, y cuantización a INT8 para CPU.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU (miles de frases por segundo en lotes), pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Dimensiones | Contexto | Licencia | Especializacion |
|---|---|---|---|---|---|
| DannieAI/bge-base-financial-matryoshka | 109,5 M | 768 (truncable) | no disponible | Apache 2.0 | Financiera, ingles |
| BAAI/bge-base-en-v1.5 | 109,5 M | 768 | 512 tokens | MIT | General, ingles |
| BAAI/bge-large-en-v1.5 | 335 M | 1024 | 512 tokens | MIT | General, ingles |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 384 | 256 tokens | Apache 2.0 | General, ingles |

La ventaja frente a bge-base-en-v1.5 es la especialización financiera y el soporte de truncamiento MRL; la desventaja es que no se dispone de comparaciones directas publicadas frente a la base. Frente a bge-large-en-v1.5, este modelo es tres veces más pequeño y más barato de servir, a costa de menor capacidad de representación general. No se dispone de datos para comparar el rendimiento en benchmarks con estas alternativas.

## Limitaciones y advertencias

- Solo soporta inglés; las consultas o documentos en castellano u otros idiomas no están cubiertos.
- Entrenado sobre 6.300 ejemplos, un volumen reducido que puede limitar la generalización a dominios financieros distintos del corpus de entrenamiento (por ejemplo, informes de mercados no estadounidenses).
- Riesgo de alucinación no aplica directamente (no genera texto), pero el retriever puede devolver pasajes semánticamente próximos pero factualmente irrelevantes; conviene validar con un reranker.
- Los benchmarks son declarados por el autor y no están verificados (verified: false en el model-index); deben tomarse con cautela.
- No se documenta la longitud máxima de secuencia soportada; el modelo base bge-base-en-v1.5 usa 512 tokens, pero no se confirma en esta ficha.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las condiciones del modelo base y de los datos de entrenamiento, no detalladas en la información disponible.
- El modelo tiene 25 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción en producción ni de mantenimiento a largo plazo.
- Para producción, conviene evaluar el modelo sobre el corpus concreto del usuario antes de adoptarlo, dado el escaso volumen de datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/DannieAI/bge-base-financial-matryoshka
- Modelo base: https://huggingface.co/BAAI/bge-base-en-v1.5
- Paper de Sentence-BERT (arXiv:1908.10084): https://arxiv.org/abs/1908.10084
- Paper de Matryoshka Representation Learning (arXiv:2205.13147): https://arxiv.org/abs/2205.13147
- Paper de MultipleNegativesRankingLoss / SimCSE (arXiv:1807.03748): https://arxiv.org/abs/1807.03748
- Documentación de sentence-transformers: https://www.sbert.net/
