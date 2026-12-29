# CarpChoi/ettin-reranker-32m

## Resumen

CarpChoi/ettin-reranker-32m es un cross-encoder de reordenamiento (reranker) ultraligero de 32,0 millones de parametros, desarrollado por el usuario CarpChoi sobre el encoder jhu-clsp/ettin-encoder-32m. Su funcion es puntuar pares consulta-documento para reordenar los resultados de una primera fase de recuperacion (tipicamente BM25), un componente habitual en pipelines de busqueda y RAG.

El modelo emplea arquitectura ModernBERT con soporte de contexto largo (hasta 1024 tokens en inferencia) y se entrena mediante destilacion de conocimiento desde un ensamble de dos teachers de mayor tamano, junto con una segunda fase centrada en QA de contexto largo y un "model soup" en el espacio de pesos. Su relevancia actual reside en que ofrece calidad de reordenamiento cercana a modelos 5 veces mayores (149,6M de parametros) con una huella minima, lo que lo hace desplegable en CPU o GPU muy modestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder) como cross-encoder |
| Parametros totales | 32.031.361 (32,0M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (inferencia) / 576 tokens (entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors; cuantizaciones GGUF/ONNX no documentadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (library_name: sentence-transformers) |

## Arquitectura y entrenamiento

Cross-encoder basado en jhu-clsp/ettin-encoder-32m, un encoder ModernBERT de 32M de parametros, afinado con tarea de ranking (pipeline text-ranking). El entrenamiento se organiza en dos etapas de curriculum seguido de un Model Soup en el espacio de pesos.

La etapa 1 realiza destilacion de conocimiento y learning-to-rank con dos teachers de distinta arquitectura (Alibaba-NLP/gte-reranker-modernbert-base y mixedbread-ai/mxbai-rerank-base-v1), calibrados por Z-score, usando Soft-ListNet KL multi-temperatura y una perdida de margen Smooth-L1 ponderada por NDCG. La etapa 2 incorpora un curriculum de contexto largo y QA con pool profundo, empleando los datasets s2orc, reddit-title-body, natural-questions y paq (mas msmarco-bm25, gooaq, hotpotqa y msmarco-co-condenser en el conjunto de tags). Las dos etapas se fusionan con alpha = 0.85, suavizado EMA y una funcion de activacion Identity para evitar ties por saturacion de sigmoid en float32.

## Capacidades

- Puntuacion de relevancia consulta-documento en modo cross-encoder (reranking).
- Reordenamiento de una segunda fase sobre resultados de recuperacion dispersa (por ejemplo BM25 Top-100 a Top-10).
- Manejo de contextos de hasta 1024 tokens para pares parrafo-parrafo.
- Evaluado zero-shot en 13 dominios de NanoBEIR-en y en el conjunto de reranking de MTEB en ingles.
- Compatible con la libreria sentence-transformers (clase CrossEncoder), mteb y text-embeddings-inference.
- No es un modelo generativo: no produce texto ni soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Busqueda web o corporativa en dos fases: tras recuperar 100-200 candidatos con BM25 o un modelo disperso, el reranker puntua cada par consulta-documento en milisegundos y selecciona los mejores 10.
- Reordenamiento en pipelines RAG: dado un conjunto de fragmentos recuperados, el modelo prioriza los mas relevantes antes de pasarlos a un LLM generativo, reduciendo ruido en el contexto.
- Deduplicacion y deteccion de preguntas repetidas: la evaluacion en AskUbuntuDupQuestions (MAP 0,5589) y StackOverflowDupQuestions (MAP 0,4932) lo respalda directamente.
- Busqueda en documentacion tecnica y cientifica: el entrenamiento con s2orc y SciDocsRR (MAP 0,7264) permite reordenar resumenes y articulos.
- Preguntas y respuestas sobre Wikipedia: entrenado con natural-questions y paq, adecuado para reordenar pasajes de un corpus enciclopedico amplio (20k de pool).
- Despliegue en entornos con recursos restringidos: sus 32M de parametros permiten ejecucion en CPU o GPUs integradas, donde los rerankers de cientos de millones de parametros no son viables.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados).

| Conjunto | Metrica | Valor |
|---|---|---|
| NanoBEIR-en (13 dominios) | Mean NDCG@10 | 0,6203 |
| NanoBEIR-en (13 dominios) | Mean MRR@10 | 0,6738 |
| NanoBEIR-en (13 dominios) | Mean MAP | 0,5423 |
| MTEB Reranking (media 3 tareas) | MAP medio | 0,5928 |
| AskUbuntuDupQuestions | MAP | 0,5589 |
| SciDocsRR | MAP | 0,7264 |
| StackOverflowDupQuestions | MAP | 0,4932 |

| Dominio NanoBEIR-en | NDCG@10 |
|---|---|
| NanoClimateFEVER | 0,3334 |
| NanoDBPedia | 0,6425 |
| NanoFEVER | 0,8895 |
| NanoFiQA2018 | 0,4903 |
| NanoHotpotQA | 0,9017 |
| NanoMSMARCO | 0,6475 |
| NanoNFCorpus | 0,3136 |
| NanoNQ | 0,6805 |
| NanoQuoraRetrieval | 0,8897 |
| NanoSCIDOCS | 0,3382 |
| NanoArguAna | 0,5974 |
| NanoSciFact | 0,7876 |
| NanoTouche2020 | 0,5519 |

Segun el autor, el modelo supera a cross-encoder/ms-marco-MiniLM-L6-v2 (0,6217) en 5 de los 13 dominios y empata o supera al teacher ModernBERT de 149,6M (0,6561) en 1 de los 13 dominios, usando el 21,4 % de los parametros del teacher.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,13 GB en fp32 y 0,065 GB en fp16/bf16 solo para pesos; el pico real depende del batch y de la longitud de los pares (hasta 1024 tokens).
- Cabe en cualquier GPU consumer, incluso en GPU integradas y en CPU de sobremesa.
- GPU recomendadas: cualquiera con mas de 1 GB de memoria; A100/H100 no son necesarias y estarian sobredimensionadas.
- Opciones de despliegue: sentence-transformers (CrossEncoder), mteb, text-embeddings-inference y servidores compatibles con endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada; con 32M de parametros se espera ejecucion en el orden de milisegundos por par en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NanoBEIR-en NDCG@10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CarpChoi/ettin-reranker-32m | 32,0M | 1024 | 0,6203 | Apache-2.0 | Hugging Face |
| cross-encoder/ms-marco-MiniLM-L6-v2 | no disponible en la informacion | no disponible | 0,6217 (declarado por el autor) | no disponible | Hugging Face |
| Alibaba-NLP/gte-reranker-modernbert-base | 149,6M (segun el autor) | no disponible | 0,6561 (declarado por el autor) | no disponible | Hugging Face |
| baseline BM25 | no disponible | no disponible | no disponible | — | — |

Nota: los valores de los modelos comparados proceden del propio autor del modelo; no se han verificado de forma independiente. Las cuantizaciones GGUF y otras alternativas ligeras no se han documentado en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evaluacion en castellano u otros idiomas.
- No es un modelo generativo: no responde preguntas ni redacta texto, solo puntua relevancia.
- Riesgo de mal ranking en dominios muy alejados de los datos de entrenamiento; los NDCG@10 mas bajos (NanoNFCorpus 0,3136, NanoClimateFEVER 0,3334, NanoSCIDOCS 0,3382) muestran debilidad en corpus tecnicos y cientificos complejos.
- Los resultados de benchmarks son declarados por el autor y marcados como no verificados.
- La licencia Apache-2.0 permite uso comercial, pero el autor no documenta las licencias de los datasets de entrenamiento, lo que puede ser un caveat para produccion.
- El modelo usa activacion Identity sobre el logit bruto; cualquier post-procesado que espere sigmoid debe aplicarlo externamente.
- Repositorio muy reciente (creado el 2026-12-26) y con 72 descargas; el soporte comunitario y el mantenimiento son incipientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CarpChoi/ettin-reranker-32m
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Teacher 1: https://huggingface.co/Alibaba-NLP/gte-reranker-modernbert-base
- Teacher 2: https://huggingface.co/mixedbread-ai/mxbai-rerank-base-v1
- Conjunto de evaluacion: https://huggingface.co/datasets/sentence-transformers/NanoBEIR-en
- Libreria mteb: https://github.com/embeddings-benchmark/mteb
