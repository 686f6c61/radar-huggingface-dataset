# liudev/novel-reranker-gpl-mmbert-v2

## Resumen

novel-reranker-gpl-mmbert-v2 es un modelo cross-encoder de reranking desarrollado por el usuario liudev y publicado en Hugging Face. Se trata de un fine-tuning de jhu-clsp/mmBERT-base, un transformer encoder de tipo ModernBERT, entrenado con la librería sentence-transformers para asignar una puntuación de relevancia a pares de textos (query y documento). Su propósito es reordenar resultados de recuperación semántica en un pipeline de búsqueda en dos fases: primero un retriever eficiente recupera candidatos y después este modelo los reordena con mayor precisión.

El modelo está especializado en el dominio de novelas web de ficción, tal y como evidencian los ejemplos de la model card, con consultas cortas (una media de 12,6 tokens) y pasajes de entre 38 y 189 tokens. Se entrenó sobre un conjunto de 439.905 muestras con columnas query, positive, negative y label, empleando la función de pérdida PreTokenizedMarginMSELoss, orientada a aprender márgenes de relevancia entre pares positivos y negativos.

Con 307,5 millones de parámetros y una longitud máxima de secuencia de 512 tokens, es un modelo compacto que puede desplegarse en hardware modesto y ofrece compatibilidad con text-embeddings-inference. Su relevancia actual radica en que cubre una tarea concreta (reranking de ficción en chino) con un coste computacional bajo y una integración directa en el ecosistema sentence-transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForSequenceClassification (cross-encoder, transformer encoder) |
| Parametros totales | 307.531.009 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | no disponible (los ejemplos de la model card estan en chino) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | jhu-clsp/mmBERT-base |
| Tarea | text-ranking (reranking de pares) |
| Etiquetas de salida | 1 (score de relevancia) |
| Tamano del repositorio | 171,7 GB |
| Descargas | 1036 |
| Likes | 1 |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en ModernBertForSequenceClassification. A diferencia de los bi-encoders, que codifican query y documento por separado, un cross-encoder procesa ambos textos de forma conjunta en una única pasada por el transformer, lo que permite capturar interacciones token a token entre consulta y pasaje a costa de un mayor coste de inferencia por par evaluado. La arquitectura ModernBERT incorpora atención con soporte para secuencias largas y una implementación optimizada del encoder, aunque en este caso la longitud máxima se limita a 512 tokens.

El entrenamiento se realizó con la librería sentence-transformers sobre un dataset de 439.905 muestras con estructura de tripletas (query, positive, negative) y una etiqueta numérica de margen. La función de pérdida PreTokenizedMarginMSELoss entrena al modelo para que reproduzca los márgenes de relevancia observados entre el par positivo y el negativo, en lugar de una clasificación binaria directa. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO, algo esperable en un modelo de ranking y no de generación.

## Capacidades

- Reranking de pares query-documento: asigna una puntuación escalar de relevancia a cada par, permitiendo reordenar una lista de candidatos recuperados previamente.
- Búsqueda semántica en dos fases: se integra como segunda etapa tras un retriever (bi-encoder o búsqueda léxica) para mejorar la precisión del ranking final.
- Puntuación por lotes: la API predict acepta listas de pares y devuelve un vector de scores; la API rank ordena un corpus respecto a una query.
- Dominio especializado en ficción: los ejemplos de la model card muestran consultas y pasajes de novelas web en chino, lo que sugiere un ajuste fino orientado a ese género.
- Integración con sentence-transformers y text-embeddings-inference: compatible con los flujos estándar de la librería y con el servidor de inferencia de Hugging Face.
- Capacidades multilingües: no confirmadas en la información disponible; el modelo base mmBERT es multilingüe, pero el fine-tuning parece centrado en chino.
- Tool calling, agentes, visión, audio o modo de razonamiento: no disponibles; es un modelo de ranking, no generativo.

## Casos de uso

- Búsqueda de novelas por descripción de trama: un usuario describe una escena o arco argumental y el sistema recupera candidatos con un bi-encoder; este cross-encoder reordena los pasajes según su relevancia real, mejorando la precisión frente a la similitud vectorial pura.
- Recomendación de capítulos similares: dado un capítulo leído, se recuperan candidatos por embedding y se reordenan con el cross-encoder para priorizar los más afines temáticamente.
- Moderación y clasificación de contenido de ficción: puntuar pares de consulta y pasaje permite filtrar o etiquetar fragmentos según criterios temáticos definidos como queries.
- Construcción de un motor de búsqueda interno para plataformas de lectura: el modelo se despliega como servicio de reranking detrás de un retriever, con latencia baja gracias a sus 307 millones de parámetros y su ventana de 512 tokens.
- Evaluación de calidad de resúmenes o sinopsis: comparar una sinopsis generada con el pasaje original como par query-documento para medir su alineación semántica.
- Pipelines de recuperación aumentada (RAG) sobre corpus literarios: reordenar fragmentos recuperados antes de pasarlos a un modelo generativo, reduciendo el ruido en el contexto.
- Filtrado de duplicados y near-duplicates: puntuar pares de fragmentos para detectar contenido redundante en una base de datos de novelas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 1,2 GB de pesos (307,5 M de parámetros); en fp16, unos 0,6 GB; en int8, unos 0,3 GB. A ello hay que sumar el overhead de activaciones y del runtime, por lo que en la práctica conviene reservar entre 1 y 2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente. Una RTX 3060 (12 GB), RTX 4060, RTX 4090 o incluso GPUs de gama baja con 4-6 GB pueden ejecutar el modelo sin problema.
- Cabe en GPU consumer: sí, holgadamente, en cualquier GPU con al menos 2-4 GB de VRAM.
- Opciones de despliegue: sentence-transformers (CrossEncoder), text-embeddings-inference (compatible según los tags), ONNX Runtime y servidores propios con PyTorch. No se confirma soporte de llama.cpp u Ollama, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al ser un cross-encoder, el coste escala linealmente con el número de pares a puntuar, por lo que el throughput depende del tamaño de lote y de la longitud de los pasajes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| novel-reranker-gpl-mmbert-v2 | 307,5 M | 512 tokens | Cross-encoder de reranking (ficción, chino) | no disponible | Hugging Face |
| bge-reranker-base | ~278 M | 512 tokens | Cross-encoder de reranking multilingüe | MIT | Hugging Face |
| ms-marco-MiniLM-L-6-v2 | ~22 M | 512 tokens | Cross-encoder de reranking (inglés) | Apache 2.0 | Hugging Face |
| jhu-clsp/mmBERT-base (base) | ~307 M | 8192 tokens (modelo base) | Encoder multilingüe | no disponible | Hugging Face |

La comparativa se basa en características públicas de los modelos alternativos; no se dispone de resultados de benchmarks comparativos para este modelo concreto.

## Limitaciones y advertencias

- Licencia no especificada: la model card no indica licencia, lo que impide confirmar si el uso comercial está permitido. Es imprescindible contactar con el autor antes de un despliegue en producción.
- Idiomas no declarados: aunque el modelo base mmBERT es multilingüe, el fine-tuning parece orientado a chino; el rendimiento en castellano u otros idiomas no está garantizado.
- Dominio restringido: los ejemplos y el dataset apuntan a novelas web de ficción; su comportamiento en otros dominios (documentación técnica, textos legales, atención al cliente) puede degradarse.
- Ventana de 512 tokens: los documentos más largos deben truncarse o dividirse, lo que puede perder información relevante en pasajes extensos.
- Riesgo de sesgo: al entrenarse sobre un corpus de ficción sin documentación sobre su composición, puede reproducir sesgos de género, culturales o temáticos presentes en las novelas.
- Alucinación: al ser un modelo de ranking y no generativo, no produce texto, pero sus puntuaciones pueden ser poco fiables fuera de la distribución de entrenamiento.
- Falta de documentación: no se detallan datos de entrenamiento, hiperparámetros ni evaluación, lo que dificulta la reproducibilidad y la estimación de su calidad real.
- Repositorio de gran tamaño: 171,7 GB frente a los ~1,2 GB de pesos, probablemente por artefactos de entrenamiento (checkpoints, tensorboard); conviene descargar solo los ficheros necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liudev/novel-reranker-gpl-mmbert-v2
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Documentación de Sentence Transformers: https://sbert.net
- Documentación de Cross Encoder: https://www.sbert.net/docs/cross_encoder/usage/usage.html
- Repositorio de Sentence Transformers: https://github.com/huggingface/sentence-transformers
- Cross Encoders en Hugging Face: https://huggingface.co/models?library=sentence-transformers&other=cross-encoder
- Paper de referencia (Sentence-BERT, arXiv:1908.10084): https://arxiv.org/abs/1908.10084
