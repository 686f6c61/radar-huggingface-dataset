# mervinpraison/minilm-reranker-bioasq

## Resumen

MiniLM reranker for biomedical RAG (BioASQ) es un modelo cross-encoder de reordenación (reranking) desarrollado por mervinpraison, pensado para la segunda etapa de un pipeline de generación aumentada por recuperación (RAG) en el dominio biomédico. Parte del modelo base `cross-encoder/ms-marco-MiniLM-L6-v2` y se ha afinado sobre el conjunto de datos BioASQ con la herramienta PraisonAI Train 0.2.13, en una única GPU NVIDIA DGX Spark.

El modelo resuelve el problema de ordenar correctamente los pasajes recuperados por un modelo de embeddings: recibe una consulta y un pasaje y devuelve una puntuación de relevancia, lo que permite reordenar el top 20 de candidatos y mejorar la precisión del contexto que finalmente consume un LLM generador. Con 22,7 millones de parámetros y una ventana de 512 tokens por par consulta-pasaje, es un componente ligero y desplegable en entornos modestos.

Su relevancia actual radica en que demuestra un flujo de entrenamiento reproducible de rerankers especializados de dominio con muy pocos recursos: 498 segundos de entrenamiento y una mejora medible sobre el modelo base (NDCG@10 de 0,635 frente a 0,624) en una evaluación realista sobre 500 preguntas BioASQ no vistas. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (cross-encoder para ranking de pares consulta-pasaje) |
| Parametros totales | 22.713.601 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por par consulta + pasaje (max_seq_length) |
| Tipos de cuantizacion | no disponible (pesos safetensors en FP32/FP16; compatible con cuantización estándar de sentence-transformers, no documentada por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un cross-encoder basado en la arquitectura BERT de tipo MiniLM, derivado de `cross-encoder/ms-marco-MiniLM-L6-v2`. A diferencia de un bi-encoder, procesa conjuntamente la consulta y el pasaje en una sola pasada y produce una puntuación de relevancia, lo que permite capturar interacciones token a token entre ambos textos a costa de no poder precalcular representaciones.

El ajuste fino se realizó con PraisonAI Train 0.2.13 (tarea `reranker`) sobre 4.219 preguntas de entrenamiento de BioASQ, reservando 500 preguntas para test (semilla 42). El conjunto resultante contiene 80.215 filas con el formato `{"query", "passage", "label"}`: cada pasaje relevante se etiqueta como 1 y se añaden 10 negativos duros (resultados del top-40 del recuperador que no son relevantes) etiquetados como 0. La configuración emplea `max_seq_length` de 512, batch de 32, una época, learning rate de 2,0e-5, warmup del 10 %, pérdida BCE y un 10 % de datos para evaluación. El entrenamiento completo tardó 498 segundos en una NVIDIA DGX Spark, con una pérdida final de 0,409. El autor señala una innovación metodológica relevante: marcar todos los pasajes relevantes como positivos (en lugar de uno solo) mejora el resultado, ya que la primera aproximación con un único positivo por consulta empeoró el rendimiento (72,2 % de acierto en el primer resultado).

## Capacidades

- Reordenación de pasajes para RAG: puntúa pares (consulta, pasaje) y permite reordenar el top 20 recuperado por un modelo de embeddings.
- Especialización en dominio biomédico: entrenado y evaluado sobre preguntas y pasajes de BioASQ.
- Ranking de texto en inglés: pipeline `text-ranking` con salida de puntuaciones de relevancia.
- Integración con sentence-transformers: uso directo mediante la clase `CrossEncoder`.
- Compatibilidad con Text Embeddings Inference (tag `text-embeddings-inference`) y con endpoints compatibles.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido; su función es exclusivamente la puntuación de relevancia.

## Casos de uso

- RAG biomédico en producción: se coloca como segunda etapa tras un recuperador como `mervinpraison/embeddinggemma-2-bioasq`, reordena los 20 pasajes candidatos y mejora la calidad del contexto entregado al LLM generador; el autor reporta un 75,2 % de acierto en el primer resultado frente al 70,0 % del recuperador solo.
- Búsqueda de literatura científica: dado un conjunto de resúmenes o fragmentos de PubMed, ordena los más relevantes para una pregunta clínica concreta, aprovechando su ajuste sobre el estilo de pregunta de BioASQ.
- Asistentes de soporte a decisiones clínicas: filtra y prioriza fragmentos de guías o artículos antes de que un modelo generativo redacte una respuesta, reduciendo el riesgo de citar pasajes poco pertinentes.
- Sistemas de preguntas y respuestas sobre bases documentales biomédicas: al puntuar cada par consulta-pasaje de forma independiente, permite umbralizar la relevancia y descartar contexto ruidoso.
- Evaluación y depuración de pipelines RAG: sirve como componente de referencia para medir cuánto aporta el reranking frente al recuperador en un dominio concreto, con métricas NDCG@10 y MRR@10 reproducibles.
- Despliegue en entornos con recursos limitados: con 22,7 millones de parámetros y un repositorio de 0,1 GB, puede ejecutarse en CPU o en GPU de consumo para servicios de reordenación de baja latencia.

## Benchmarks y rendimiento

Evaluación sobre 500 preguntas BioASQ no vistas en entrenamiento; para cada una se reordena el top 20 de 40.221 pasajes recuperados por `mervinpraison/embeddinggemma-2-bioasq`. Se contabiliza cada pasaje relevante.

| Orden del top 20 | NDCG@10 | MRR@10 | Primer resultado correcto |
|---|---|---|---|
| Solo modelo de embeddings | 0,589 | 0,762 | 70,0 % |
| Base `ms-marco-MiniLM-L6-v2` | 0,624 | 0,796 | 74,2 % |
| Este modelo | 0,635 | 0,808 | 75,2 % |

El autor advierte que la mayor parte de la mejora proviene de usar un reranker en general y que el ajuste fino añade aproximadamente un punto. El `eval.json` del repositorio corresponde al split de validación interno del entrenador (NDCG@10 de 0,95), que ordena solo pasajes etiquetados con negativos aleatorios y por tanto no es comparable con la evaluación de búsqueda real.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con los pesos en FP32 (22,7 millones de parámetros); en FP16 aproximadamente 45 MB de pesos más overhead de activaciones.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el entrenamiento se realizó en una NVIDIA DGX Spark. Para inferencia basta una GPU de consumo o incluso CPU.
- Cabe en GPU de consumo: sí, en cualquier modelo con 2 GB o más (GTX 1650, RTX 3060, RTX 4090, etc.), y también en CPU para volúmenes moderados.
- Opciones de despliegue: sentence-transformers (`CrossEncoder`), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles; para CPU puede exportarse a ONNX o usarse mediante transformers.
- Latencia y throughput estimados: no disponibles; al procesar pares de hasta 512 tokens, el coste escala linealmente con el número de candidatos a reordenar (20 pares por consulta en el caso evaluado).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | NDCG@10 (BioASQ, top 20) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (minilm-reranker-bioasq) | 22,7 M | 512 tokens por par | 0,635 | Apache 2.0 | Hugging Face |
| `cross-encoder/ms-marco-MiniLM-L6-v2` (base) | 22,7 M | 512 tokens por par | 0,624 | Apache 2.0 | Hugging Face |
| `mervinpraison/embeddinggemma-2-bioasq` (recuperador, no reranker) | no disponible | no disponible | 0,589 | no disponible | Hugging Face |

La comparación se limita a los modelos evaluados en la propia model card; no se dispone de datos de otros rerankers biomédicos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente sobre preguntas biomédicas en inglés (BioASQ); su rendimiento fuera de ese dominio o en otros idiomas no está validado.
- Longitud máxima de 512 tokens por par consulta + pasaje; pasajes más largos deben truncarse, con posible pérdida de información relevante.
- La mejora sobre el modelo base es modesta (aproximadamente un punto de NDCG@10 y de MRR@10); la mayor parte del beneficio proviene de introducir cualquier reranker en el pipeline.
- El `eval.json` del repositorio (NDCG@10 de 0,95) no refleja el rendimiento en búsqueda real y no debe usarse como referencia de producción.
- Riesgo de alucinación no aplicable directamente (no genera texto), pero un reranking deficiente puede degradar la calidad del contexto que consume el LLM generador.
- Sesgos: no documentados por el autor; al derivar de un modelo entrenado con datos MS MARCO, puede heredar sesgos de ese corpus.
- Licencia Apache 2.0, que permite uso comercial; conviene verificar las condiciones de los datos BioASQ utilizados en el entrenamiento si se redistribuye el modelo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mervinpraison/minilm-reranker-bioasq
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2
- Modelo de embeddings asociado: https://huggingface.co/mervinpraison/embeddinggemma-2-bioasq
- Herramienta de entrenamiento PraisonAI Train: https://pypi.org/project/praisonai-train/
- Dataset de entrenamiento: https://huggingface.co/datasets/rag-datasets/rag-mini-bioasq
