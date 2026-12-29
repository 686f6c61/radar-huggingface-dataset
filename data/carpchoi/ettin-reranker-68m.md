# CarpChoi/ettin-reranker-68m

## Resumen

CarpChoi/ettin-reranker-68m es un cross-encoder de reordenación (reranker) ultraligero de 68,4 millones de parámetros, desarrollado por el usuario CarpChoi sobre el encoder jhu-clsp/ettin-encoder-68m. Su función es puntuar pares consulta-pasaje para reordenar los resultados de una primera fase de recuperación (por ejemplo, BM25), mejorando la precisión del top-k en sistemas de recuperación de información. Está diseñado para un escenario de dos etapas: recuperar 100 candidatos con BM25 y reordenarlos hasta dejar un top-10.

El modelo emplea arquitectura ModernBERT (encoder transformer con soporte de contexto largo) y está entrenado mediante un currículo de dos etapas con destilación de conocimiento, aprendizaje para reordenación (learning-to-rank), destilación de dos profesores y fusión de pesos (model soup). Soporta hasta 1024 tokens de contexto en inferencia. Su relevancia actual radica en que, con menos de la mitad de parámetros que el profesor de 149,6M (45,7 %), iguala o supera a ese profesor en 7 de los 13 dominios de NanoBEIR-en y obtiene un NDCG@10 medio de 0,6545 en ese conjunto, superando también a cross-encoder/ms-marco-MiniLM-L6-v2 en 11 de 13 dominios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder, encoder transformer) |
| Parametros totales | 68.407.809 (68,4M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens en inferencia (576 en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

La arquitectura es un cross-encoder basado en ModernBERT, inicializado desde jhu-clsp/ettin-encoder-68m. Al ser un cross-encoder, procesa conjuntamente la consulta y el pasaje para producir una puntuación de relevancia, en lugar de generar embeddings independientes. La salida utiliza activación Identity para evitar empates por saturación de la sigmoide en float32.

El entrenamiento se estructura en dos etapas. La etapa 1 consiste en destilación de conocimiento entre arquitecturas con un ensamble de dos profesores calibrados en escala Z (Alibaba-NLP/gte-reranker-modernbert-base y mixedbread-ai/mxbai-rerank-base-v1), usando KL Soft-ListNet multi-temperatura y destilación de márgenes Smooth-L1 ponderada por NDCG sobre todos los pares. La etapa 2 introduce un currículo de QA y contexto largo con recuperación de párrafos completos (s2orc, reddit-title-body, hasta 576 tokens en entrenamiento) y QA de Wikipedia con pool de 20k (natural-questions, paq); adicionalmente se combinaron los modelos mediante model soup en el espacio de pesos (alpha = 1.00) con suavizado EMA. Los datasets listados incluyen msmarco-co-condenser-margin-mse-sym-mnrl-mean-v1, msmarco-bm25, natural-questions, paq, hotpotqa, gooaq, s2orc y reddit-title-body. No se indica el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Puntuación de relevancia consulta-pasaje para reordenación (text-ranking, pipeline text-ranking).
- Integración nativa con sentence-transformers mediante la clase CrossEncoder (método rank).
- Reordenación en dos etapas: pensado para recibir top-100 de BM25 y devolver top-10.
- Soporte de contexto largo (hasta 1024 tokens), aplicable a pasajes, documentos científicos y discusiones.
- Compatible con mteb (evaluado en mteb v2.28.19 en la suite de reranking en inglés).
- Compatible con text-embeddings-inference y endpoints compatible según las etiquetas del Hub.
- Idioma: inglés exclusivamente.
- No dispone de generación de texto, razonamiento conversacional, tool calling, visión ni audio; su única capacidad es la puntuación/reordenación.

## Casos de uso

- Buscadores de documentación técnica: usar BM25 para recuperar 100 candidatos por consulta y reordenar con este modelo hasta top-10; su ventana de 1024 tokens permite incluir fragmentos largos de código y documentación.
- Sistemas de QA sobre Wikipedia y corpus abiertos: adecuado para flujos de recuperación aumentada en inglés, dado su entrenamiento con natural-questions y paq y su rendimiento en NanoNQ (NDCG@10 de 0,7044) y NanoHotpotQA (0,9092).
- Recuperación científica y argumentativa: su etapa 2 entrenada con s2orc y reddit-title-body lo hace apto para reordenar párrafos completos en corpus académicos o foros.
- Deduplicación y detección de preguntas similares: útil para reordenar y agrupar preguntas duplicadas en plataformas técnicas, como avala su rendimiento en AskUbuntuDupQuestions (MAP 0,5856) y StackOverflowDupQuestions (MAP 0,5071).
- Asistente de atención al cliente en inglés: reordenar respuestas candidatas a partir de una base de conocimiento con ventana de 1024 tokens; el bajo coste de 68M parámetros permite atender muchas consultas concurrentes.
- Despliegue en entornos con recursos limitados (edge o CPU): al ser un modelo de 68M parámetros, puede ejecutarse en servidores modestos para reordenación de catálogos de productos o bases de conocimiento interna sin depender de GPU de gama alta.
- Integración en pipelines de búsqueda híbrida (léxica + semántica): reordenar resultados de un retriever semántico o BM25 antes de la generación en sistemas RAG en inglés.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en NanoBEIR-en (13 dominios, macro promedio, BM25 R@100 → Top-10):

| Metrica | Valor |
|---|---|
| Mean NDCG@10 | 0,6545 |
| Mean MRR@10 | 0,7179 |
| Mean MAP | 0,5731 |

Detalle por dominio (NDCG@10):

| Dominio | NDCG@10 |
|---|---|
| NanoClimateFEVER | 0,3463 |
| NanoDBPedia | 0,7047 |
| NanoFEVER | 0,9031 |
| NanoFiQA2018 | 0,5367 |
| NanoHotpotQA | 0,9092 |
| NanoMSMARCO | 0,6551 |
| NanoNFCorpus | 0,3504 |
| NanoNQ | 0,7044 |
| NanoQuoraRetrieval | 0,9349 |
| NanoSCIDOCS | 0,4107 |
| NanoArguAna | 0,6500 |
| NanoSciFact | 0,8118 |
| NanoTouche2020 | 0,5919 |

Suite MTEB English Reranking (mteb v2.28.19, MAP):

| Tarea | MAP |
|---|---|
| AskUbuntuDupQuestions | 0,5856 |
| SciDocsRR | 0,7522 |
| StackOverflowDupQuestions | 0,5071 |
| Promedio de la suite | 0,6150 |

Comparaciones declaradas por el autor: supera a cross-encoder/ms-marco-MiniLM-L6-v2 (0,6217 de NDCG@10 medio en NanoBEIR-en) en 11 de 13 dominios, e iguala o supera al profesor ModernBERT de 149,6M (0,6561) en 7 de 13 dominios usando el 45,7 % de sus parámetros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por tamaño (68,4M parámetros, aproximadamente 0,27 GB en float32 y unos 0,07 GB en int8), cabe con holgura en GPU de consumo.
- GPU recomendadas: cualquiera con al menos 1-2 GB de VRAM para lotes pequeños; válida para RTX 4090, RTX 3090, A100, H100 e incluso GPUs de gama de entrada.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU consumer moderna; también es viable en CPU para volúmenes moderados (latencia no disponible).
- Opciones de despliegue: sentence-transformers (CrossEncoder), mteb, text-embeddings-inference (etiqueta oficial), y otros motores compatibles con safetensors; no se indica soporte de GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (NanoBEIR-en NDCG@10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CarpChoi/ettin-reranker-68m | 68,4M | 1024 | 0,6545 | Apache-2.0 | Hugging Face |
| jhu-clsp/ettin-encoder-68m (base) | 68,4M | no disponible | no disponible (usado como base) | no disponible | Hugging Face |
| Alibaba-NLP/gte-reranker-modernbert-base (profesor) | 149,6M | no disponible | 0,6561 | no disponible | Hugging Face |
| cross-encoder/ms-marco-MiniLM-L6-v2 | no disponible en la ficha | no disponible en la ficha | 0,6217 | no disponible | Hugging Face |

Nota: los valores de los modelos comparados provienen de las afirmaciones de la model card del autor; no se incluyen otros benchmarks de esos modelos por no estar disponibles en la información proporcionada.

## Limitaciones y advertencias

- Idioma único: entrenado y evaluado solo en inglés; su uso en castellano u otros idiomas no está soportado ni validado.
- Todos los resultados de benchmarks están declarados como no verificados (verified: false) por el autor; conviene reproducirlos antes de tomar decisiones de producción.
- Al ser un cross-encoder, requiere puntuar cada par consulta-pasaje, lo que escala linealmente con el número de candidatos; no es apto como retriever de primera fase sobre corpus grandes.
- En dominios como NanoClimateFEVER (0,3463) y NanoNFCorpus (0,3504) el NDCG@10 es notablemente bajo; rinde peor en consultas de verificación de hechos factuales y en corpus de evaluación de afirmaciones.
- No se documentan sesgos conocidos ni tasas de alucinación (al no generar texto, no alucina, pero puede asignar puntuaciones erróneas de relevancia).
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia; aun así, revisar la licencia del modelo base (jhu-clsp/ettin-encoder-68m), no indicada en la ficha.
- Para producción en flujos RAG, el límite de 1024 tokens obliga a truncar o dividir pasajes muy largos.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/CarpChoi/ettin-reranker-68m
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Profesor 1: https://huggingface.co/Alibaba-NLP/gte-reranker-modernbert-base
- Profesor 2: https://huggingface.co/mixedbread-ai/mxbai-rerank-base-v1
- Modelo comparable: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2
