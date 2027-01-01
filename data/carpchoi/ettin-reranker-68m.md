# CarpChoi/ettin-reranker-68m

## Resumen

CarpChoi/ettin-reranker-68m es un modelo cross-encoder de reordenamiento (reranker) para recuperacion de informacion, desarrollado por CarpChoi sobre el encoder Ettin de 68 millones de parametros de JHU CLSP (jhu-clsp/ettin-encoder-68m). Su funcion es reordenar una lista de candidatos recuperados en una primera fase (por ejemplo, con BM25) asignando una puntuacion de relevancia a cada par consulta-documento, lo que lo convierte en la segunda etapa clasica de un pipeline de busqueda o RAG.

Con 68.407.809 parametros completos y una arquitectura ModernBERT (encoder bidireccional con soporte de contexto largo), el modelo se distribuye en formatos sentence-transformers, ONNX y safetensors, con una variante cuantizada a int8. La model card destaca caracteristicas como probabilidades calibradas, seguimiento de instrucciones, soporte de contexto largo y evaluacion en MTEB, FollowIR, CoREB, HUME y NanoBEIR.

Su relevancia actual radica en que un reranker de este tamano puede desplegarse en hardware modesto (incluso CPU o GPU consumer) mientras mejora de forma sustancial la precision de sistemas de recuperacion en produccion, donde la latencia de la segunda etapa es critica. El modelo esta publicado bajo licencia Apache 2.0 y soporta unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder, encoder bidireccional) |
| Parametros totales | 68.407.809 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card indica soporte de contexto largo, sin cifra concreta) |
| Tipos de cuantizacion | int8 (variante ONNX cuantizada); safetensors en precision completa |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en la familia ModernBERT, construido a partir del checkpoint base jhu-clsp/ettin-encoder-68m de JHU CLSP. A diferencia de los bi-encoders (que generan embeddings independientes de consulta y documento), un cross-encoder procesa conjuntamente la consulta y el documento, lo que permite capturar interacciones token a token y produce puntuaciones de relevancia mas precisas a costa de mayor coste computacional por par.

La model card etiqueta el modelo con capacidades de "calibrated-probabilities", "instruction-following" y "long-context", lo que indica que el entrenamiento incluyo datos y objetivos orientados a producir probabilidades de relevancia calibradas, asi como a seguir instrucciones para tareas de reordenamiento condicionado por instrucciones (evaluado en FollowIR y CoREB). No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas de RLHF o DPO.

## Capacidades

- Reordenamiento (reranking) de pares consulta-documento con puntuaciones de relevancia.
- Probabilidades calibradas, utiles para umbrales de relevancia en produccion.
- Seguimiento de instrucciones en tareas de reordenamiento (evaluado en FollowIR, CoREB y HUME).
- Soporte de contexto largo (sin cifra concreta publicada).
- Funcionamiento como segunda etapa en pipelines de recuperacion de dos fases (BM25 o bi-encoder seguido de reranker).
- Inferencia eficiente mediante ONNX e int8, ademas de sentence-transformers.
- Compatibilidad con text-embeddings-inference (TEI) y endpoints del Hub.
- Capacidades multilingues: no disponible (solo ingles).

## Casos de uso

- Motor de busqueda corporativo: reordenar los 100 mejores candidatos devueltos por BM25 para mejorar el NDCG@10 final en busquedas internas de documentos, con coste marginal bajo por su tamano de 68M.
- RAG (generacion aumentada por recuperacion): refinar los fragmentos recuperados antes de pasarlos a un LLM, reduciendo el ruido en el contexto y mejorando la fidelidad de las respuestas.
- Busqueda en soporte tecnico: reordenar respuestas de foros y documentacion (el modelo evalua bien en dominios como AskUbuntu o StackOverflow en MTEB) para localizar la solucion mas relevante.
- Filtrado de duplicados y preguntas similares: usar las puntuaciones calibradas para detectar consultas o documentos redundantes en bases de conocimiento.
- Recuperacion sensible a instrucciones: aplicar filtros en lenguaje natural (por ejemplo, "solo documentos de 2024") mediante las capacidades de instruction-following evaluadas en FollowIR y CoREB.
- Despliegue en infraestructura limitada: servir como reranker en CPU o GPU consumer gracias a las variantes ONNX/int8, integrandolo en entornos con presupuesto de latencia y memoria reducido.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el model-index del Hub.

### NanoBEIR-en (media macro de 13 benchmarks)

| Metrica | Valor |
|---|---|
| Mean NDCG@10 (BM25 R@100 -> Top-10) | 0.6564 |
| Mean MRR@10 | 0.7154 |
| Mean MAP | 0.5768 |

### NDCG@10 por dataset de NanoBEIR-en

| Dataset | NDCG@10 |
|---|---|
| NanoClimateFEVER | 0.3679 |
| NanoDBPedia | 0.7060 |
| NanoFEVER | 0.9365 |
| NanoFiQA2018 | 0.5402 |
| NanoHotpotQA | 0.8994 |
| NanoMSMARCO | 0.6450 |
| NanoNFCorpus | 0.3496 |
| NanoNQ | 0.7045 |
| NanoQuoraRetrieval | 0.9729 |
| NanoSCIDOCS | 0.3960 |
| NanoArguAna | 0.6254 |
| NanoSciFact | 0.8186 |
| NanoTouche2020 | 0.5711 |

### MTEB Reranking e Instruction Reranking

| Dataset | Metrica | Valor |
|---|---|---|
| AskUbuntuDupQuestions | MAP@1000 | 0.6155 |
| SciDocsRR | MAP@1000 | 0.7841 |
| StackOverflowDupQuestions | MAP@1000 | 0.5342 |
| NevIR | Paired Accuracy | 0.3015 |
| BuiltBenchReranking | MAP@1000 | 0.7221 |
| ColDeRReranking | NDCG@10 | 0.2463 |
| ERESSReranking | NDCG@5 | 0.8028 |
| Core17InstructionRetrieval | p-MRR (FollowIR) | 0.0053 |
| News21InstructionRetrieval | p-MRR (FollowIR) | 0.0109 |
| Robust04InstructionRetrieval | p-MRR (FollowIR) | -0.0211 |
| HUMECore17InstructionReranking | MAP@1000 | 0.9753 |
| HUMENews21InstructionReranking | MAP@1000 | 0.9973 |

No se han publicado en la informacion disponible resultados para MMLU, HumanEval, GSM8K ni otros benchmarks generativos, ya que el modelo es un reranker y no un generador.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 300 MB en fp32 para los 68M parametros, y del orden de 70-140 MB en int8 (estimaciones teoricas a partir del numero de parametros; sin cifras oficiales).
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o GPU consumer de gama media queda sobredimensionada para este modelo.
- Cabe en CPU y en cualquier GPU consumer, incluso en dispositivos con poca memoria, gracias a las variantes ONNX e int8.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (TEI), ONNX Runtime, y los endpoints compatibles del Hub. No se indica soporte explicito de vLLM o llama.cpp en la informacion disponible.
- Latencia y throughput estimados: no disponibles (no publicados en la model card).

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada para modelos reranker de tamano equivalente (por ejemplo, cross-encoders basados en MiniLM o modelos de la familia bge-reranker), por lo que la comparativa detallada no esta disponible. A nivel estructural, la diferencia principal de este modelo es su base ModernBERT con soporte de contexto largo, cuantizacion int8 y capacidades de instruction-following, frente a cross-encoders mas convencionales.

| Aspecto | ettin-reranker-68m | Alternativas de tamano similar |
|---|---|---|
| Parametros | 68M | no disponible |
| Contexto | largo (sin cifra) | no disponible |
| Licencia | Apache 2.0 | no disponible |
| Formatos | safetensors, ONNX, int8 | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para recuperacion en castellano ni otros idiomas.
- Los resultados de benchmarks son declarados por el autor y no estan verificados; deben tratarse con cautela.
- El rendimiento en reordenamiento condicionado por instrucciones (FollowIR p-MRR) es muy bajo, cercano a cero o ligeramente negativo en algunos datasets (Core17, News21, Robust04), lo que sugiere que el seguimiento de instrucciones no debe considerarse fiable en produccion.
- Como cross-encoder, el coste de inferencia escala con el numero de pares consulta-documento; requiere una primera fase de recuperacion para limitar candidatos.
- Riesgo de alucinacion no aplica a la generacion de texto, pero si puede producir puntuaciones de relevancia erroneas en dominio muy especializado.
- No se dispone de informacion sobre sesgos del modelo ni sobre la composicion del dataset de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y cumplimiento de las condiciones de la licencia.
- La longevidad y el mantenimiento del modelo no estan garantizados (100 descargas, 1 "me gusta" en el momento de la consulta); conviene evaluar el soporte antes de adoptarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CarpChoi/ettin-reranker-68m
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
