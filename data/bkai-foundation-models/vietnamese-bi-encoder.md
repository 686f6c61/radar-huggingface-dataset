# bkai-foundation-models/vietnamese-bi-encoder

## Resumen

Vietnamese Bi-Encoder es un modelo de representación de frases (sentence embedding) especializado en vietnamita, desarrollado por BKAI Foundation Models (Centro de Investigación en IA de la Universidad Politécnica de Hanói). Su función es proyectar frases y párrafos a un espacio vectorial denso de 768 dimensiones, lo que permite tareas de búsqueda semántica, clustering y recuperación de información en vietnamita, un idioma con relativamente pocos recursos en el ecosistema de embeddings.

El modelo parte del backbone preentrenado PhoBERT-base-v2 (aproximadamente 135 millones de parámetros, arquitectura RoBERTa adaptada al vietnamita) y se afina con la librería sentence-transformers usando la pérdida MultipleNegativesRankingLoss. Se entrenó sobre un corpus combinado de MS MARCO traducido al vietnamita, SQuAD v2 traducido y el 80 % del conjunto de entrenamiento del reto Legal Text Retrieval Zalo 2021.

Su relevancia actual radica en que ofrece una alternativa open source (licencia Apache 2.0) con rendimiento medido en recuperación legal en vietnamita: alcanza Acc@1 de 73,28, Acc@10 de 93,59 y MRR@10 de 80,73 sobre el 20 % reservado del conjunto Zalo, superando claramente a Vietnamese-SBERT y a un PhoBERT-base-v2 entrenado solo con MS MARCO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo RoBERTa (PhoBERT-base-v2) + pooling de media (mean pooling) |
| Parametros totales | 134.998.272 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max_seq_length) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; convertible a fp16/int8 con herramientas estandar) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, pytorch (bin), ONNX |
| Dimension del embedding | 768 |
| Funcion de pooling | mean pooling con atencion a la mascara |
| Funcion de perdida | MultipleNegativesRankingLoss (scale 20.0, cos_sim) |
| Preprocesado | requiere segmentacion de palabras en vietnamita antes del tokenizador PhoBERT |

## Arquitectura y entrenamiento

El modelo es un SentenceTransformer compuesto por dos modulos: un Transformer basado en RobertaModel (PhoBERT-base-v2) con max_seq_length de 256 tokens y do_lower_case desactivado, y una capa de Pooling que aplica mean pooling sobre las representaciones contextuales de los tokens, respetando la attention mask. El resultado es un vector denso de 768 dimensiones por frase, adecuado para similitud coseno.

El entrenamiento se realizo con sentence-transformers durante 15 epocas, batch size de 32, optimizador AdamW con learning rate 2e-5, scheduler WarmupLinear con 1000 pasos de calentamiento, weight decay 0.01 y max_grad_norm 1. La perdida empleada es MultipleNegativesRankingLoss con escala 20.0 y similitud coseno, un esquema de contrastive learning con negativos en el lote. El DataLoader tiene 17.584 pasos. El corpus de entrenamiento combina MS MARCO traducido al vietnamita, SQuAD v2 traducido al vietnamita y el 80 % del conjunto de entrenamiento del reto Legal Text Retrieval Zalo 2021; el 20 % restante se reservo para evaluacion. No se documenta en la informacion disponible el uso de RLHF, DPO ni decodificacion especulativa (no aplica a un modelo de embeddings).

## Capacidades

- Generacion de embeddings de frases y parrafos en vietnamita con 768 dimensiones.
- Busqueda semantica y recuperacion de documentos (dense retrieval) en vietnamita.
- Clustering de textos y agrupamiento semantico.
- Deteccion de duplicados y near-duplicate detection.
- Similitud semantica entre pares de frases para ranking y re-ranking.
- Soporte de pipeline sentence-similarity en Hugging Face.
- Exportacion a ONNX para despliegue optimizado.
- Uso mediante sentence-transformers, Transformers con pooling manual o la API de inferencia alojada (que incluye segmentador de palabras integrado).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio: es un encoder de representacion, no un modelo generativo.

## Casos de uso

- Busqueda semantica en corpus legales vietnamitas: el modelo fue afinado con el reto Legal Text Retrieval Zalo 2021 y alcanza MRR@10 de 80,73 en ese dominio, por lo que es adecuado para indexar y recuperar articulos, sentencias y normativa por similitud semantica en lugar de coincidencia lexica.
- Atencion al cliente y FAQ: permite emparejar la consulta del usuario con la respuesta o articulo de ayuda mas cercano en vietnamita, incluso con reformulaciones y sinonimos, usando similitud coseno sobre los embeddings.
- Deduplicacion de contenidos: agrupar noticias, resenas o tickets repetidos calculando distancias entre embeddings y aplicando clustering (por ejemplo, HDBSCAN) sobre los vectores de 768 dimensiones.
- Motor de recomendacion de contenido: representar articulos y perfiles de usuario en el mismo espacio vectorial para sugerir lecturas o productos relacionados por tematica.
- Re-ranking en pipelines de busqueda hibrida: combinar BM25 con un re-ranking denso usando este bi-encoder para mejorar la precision de los primeros resultados en vietnamita.
- Moderacion y clasificacion semantica: agrupar mensajes por tematica y detectar contenido proximo a patrones conocidos mediante similitud con un banco de ejemplos etiquetados.
- Analisis de encuestas y feedback: clusterizar respuestas abiertas en vietnamita para descubrir temas recurrentes sin etiquetado previo.

## Benchmarks y rendimiento

Resultados sobre el 20 % reservado del conjunto de entrenamiento del reto Legal Text Retrieval Zalo 2021 (recuperacion legal en vietnamita):

| Modelo | Datos de entrenamiento | Acc@1 | Acc@10 | Acc@100 | Pre@10 | MRR@10 |
|---|---|---|---|---|---|---|
| Vietnamese-SBERT | no disponible | 32,34 | 52,97 | 89,84 | 7,05 | 45,30 |
| PhoBERT-base-v2 | MS MACRO | 47,81 | 77,19 | 92,34 | 7,72 | 58,37 |
| Vietnamese Bi-Encoder (este modelo) | MS MACRO + SQuAD v2.0 + 80 % Zalo | 73,28 | 93,59 | 98,85 | 9,36 | 80,73 |

No se han publicado otros resultados de benchmarks (por ejemplo MMLU, HumanEval o GSM8K) en la informacion disponible, ya que no son aplicables a un modelo de embeddings.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp32 para los 135 M de parametros, mas overhead de activaciones y batch; en la practica cabe en cualquier GPU consumer con 2 GB o mas.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU para cargas moderadas. Para alto throughput, cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) es mas que suficiente; el cuello de botella sera el tamano del batch y la longitud de secuencia (256 tokens).
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer reciente e incluso en CPU para volumenes bajos.
- Opciones de despliegue: sentence-transformers, Transformers con pooling manual, ONNX Runtime (hay pesos ONNX en el repositorio), integracion en pipelines de busqueda vectorial (FAISS, Qdrant, Milvus, pgvector) y servicios de inferencia tipo Text Embeddings Inference (TEI) de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware, del batch y de si se ejecuta en CPU o GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Enfoque | Rendimiento en Zalo (MRR@10) |
|---|---|---|---|---|---|---|
| Vietnamese Bi-Encoder (este modelo) | 135 M | 256 | 768 | Apache 2.0 | PhoBERT-base-v2 afinado con sentence-transformers | 80,73 |
| Vietnamese-SBERT | no disponible | no disponible | no disponible | no disponible | SBERT para vietnamita | 45,30 |
| PhoBERT-base-v2 (solo MS MARCO) | 135 M | 256 | 768 | no disponible | PhoBERT-base-v2 afinado | 58,37 |

Las alternativas comparadas son las reportadas por el propio autor en la model card; no se dispone de datos de otros modelos de embeddings multilingues (por ejemplo, paraphrase-multilingual-MiniLM) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta vietnamita; no es adecuado para otros idiomas ni para tareas multilingues.
- Requiere segmentacion de palabras en vietnamita antes del tokenizador PhoBERT cuando se usa sentence-transformers o Transformers directamente; la API alojada en Hugging Face incorpora un segmentador propio, pero el uso local no.
- Ventana de contexto limitada a 256 tokens: textos mas largos se truncan, lo que puede degradar la calidad del embedding en documentos extensos.
- Es un modelo de representacion, no generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- Riesgo de sesgo heredado del corpus de entrenamiento (MS MARCO, SQuAD y textos legales vietnamitas), con posible infrarepresentacion de dominios especializados distintos del legal.
- El rendimiento en dominios fuera del legal y de los corpus de entrenamiento no esta documentado; conviene validar con un conjunto propio antes de produccion.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda citar el articulo asociado (arxiv:2403.01616) en trabajos derivados.
- No se documentan en la informacion disponible tasas de alucinacion ni evaluaciones de robustez frente a adversarial inputs.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bkai-foundation-models/vietnamese-bi-encoder
- Paper asociado: https://arxiv.org/abs/2403.01616
- Repositorio PhoBERT (backbone): https://github.com/VinAIResearch/PhoBERT
- Documentacion de sentence-transformers: https://www.SBERT.net
- Vietnamese-SBERT (modelo comparado): https://huggingface.co/keepitreal/vietnamese-sbert
