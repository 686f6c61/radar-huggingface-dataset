# aramiskessler/minigat-rerank-v0.1.0

## Resumen

MiniGAT-Rerank v0.1.0 es un reranker híbrido "graph-aware" ultraligero desarrollado por aramiskessler, diseñado para RAG multi-salto, grafos temporales/de contradicción y memoria de agentes, con ejecución en CPU pura y sin dependencia de PyTorch ni de la librería `transformers` en tiempo de ejecución. Combina una etapa de recuperación intercambiable (BM25 en modo Ultra-Light o un cross-encoder MiniLM-L6 en INT8 en modo Hybrid) con un módulo GATv2 denso enmascarado de 281.011 parámetros que puntúa los nodos del subgrafo y decide si abstenerse.

El modelo ataca tres puntos ciegos de los cross-encoders puros como `ms-marco-MiniLM-L-6-v2` o `BAAI/bge-reranker-v2-m3`: las cadenas multi-salto sin solapamiento léxico con la consulta, los nodos obsoletos o contradichos con texto casi idéntico, y la necesidad de abstenerse limpiamente ante consultas fuera de dominio. Se distribuye como ONNX (FP32 e INT8) y ocupa 1,12 MB en FP32 (0,37 MB en INT8) para el módulo GATv2, o 23,11 MB en modo Hybrid.

Su relevancia actual radica en que permite reranking estructurado sobre grafos en entornos sin GPU, con latencias de milisegundos y una huella de memoria inferior a 300 MB, lo que lo hace apto para despliegues en CPU, edge o contenedores ligeros dentro de pipelines RAG y de agentes con MCP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GATv2 denso enmascarado (3 capas, hidden_dim=96, 4 cabezas, residual LayerNorm + GELU FFN) con doble cabeza (ranking por nodo + compuerta global de abstención); etapa 1 intercambiable BM25 o cross-encoder MiniLM-L6 |
| Parametros totales | 281.011 (módulo Mini-GATv2); 22M + 281k en modo Hybrid |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el módulo opera sobre subgrafos con N ≤ 64 nodos) |
| Tipos de cuantizacion | FP32 e INT8 (ONNX); MiniLM-L6 en INT8 ONNX en modo Hybrid |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17), tokenizer.json para el tokenizador Rust |

## Arquitectura y entrenamiento

El núcleo es `MiniGATv2Reranker`, una red de atención sobre grafos con 3 capas GATv2 densas (hidden_dim=96, 4 cabezas, LayerNorm residual y FFN con GELU) implementadas con operadores estándar de ONNX opset 17, sin operadores personalizados de PyG. Cada nodo se representa con 12 características: `text_score`, `bm25_norm`, `entity_overlap`, `domain_match`, `is_seed`, `hop_dist`, `log_node_weight`, `pinned`, `recency_decay`, `success_rate`, `fail_rate` e `is_deprecated`. Las aristas usan 25 embeddings de relación dirigidos (12 tipos de relación × entrada/salida más self-loop) y 4 escalares de arista: `edge_weight`, `is_temporally_valid`, `scope_match` e `is_derived`. La cabeza de ranking es un MLP con conexión skip por nodo y la cabeza de abstención combina attention pooling, max pooling, margen entre las dos mejores puntuaciones y un resumen de evidencia del grafo.

La etapa 1 es intercambiable: en modo Ultra-Light se usa Okapi BM25 con señales de entidad y dominio; en modo Hybrid se usa `cross-encoder/ms-marco-MiniLM-L-6-v2` en INT8 ONNX (21,99 MB, Apache-2.0) junto con el tokenizador Rust independiente. El entrenamiento se apoya en los datasets HotpotQA, MuSiQue y MultiHopRAG, además de un conjunto estructurado propio de ciberseguridad, linaje SQL y AST de código. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Reranking de pasajes y nodos en grafos de conocimiento para RAG multi-salto (cadenas de 2 a 3 saltos).
- Supresión de nodos obsoletos, sustituidos o contradichos en grafos temporales.
- Compuerta global de abstención para consultas fuera de dominio o sin soporte en el grafo.
- Puntuación de relevancia por nodo con salida interpretable (score por nodo y decisión de abstención).
- Ejecución en CPU sin PyTorch ni `transformers` en runtime.
- Integración orientada a pipelines RAG y memoria de agentes (etiqueta MCP en la model card).
- Soporte de dos modos de operación: Ultra-Light (solo BM25 + GATv2) y Hybrid (MiniLM-L6 + GATv2).
- Capacidades multilingües: no disponible.

## Casos de uso

- RAG multi-salto en documentación técnica: el modelo puntúa cadenas de 2 a 3 saltos donde los pasajes relevantes no comparten vocabulario con la consulta, algo que los cross-encoders puros no resuelven; en el suite estructurado reporta 100,0% de Recall@3 en multi-hop frente al 0,0% de MiniLM-L6.
- Gestión de documentación con versiones y deprecaciones: en grafos temporales suprime nodos `deprecated` o sustituidos aunque el texto sea casi idéntico, con `Deprecated@3 = 0,0%` frente al 96,5%–100% de MiniLM-L6 y BGE.
- Memoria de agentes con MCP: el modelo puede actuar como reranker de la memoria de un agente, priorizando nodos recientes, con `recency_decay`, `success_rate` y `fail_rate` como características de nodo, en despliegues sin GPU.
- Atención al cliente sobre bases de conocimiento con contradicciones: la compuerta de abstención evita respuestas cuando la consulta no está soportada por el grafo, con FPIR reportado del 0,0%.
- Linaje de datos y auditoría SQL: el suite estructurado incluye linaje SQL y AST de código, donde el modelo mantiene 100,0% de Recall@3 en single-hop y multi-hop en condiciones limpias.
- Despliegue en edge o contenedores ligeros: con 1,12 MB en FP32 (0,37 MB en INT8) y 74,7 MB de RSS en modo Ultra-Light, cabe en entornos con restricciones severas de memoria y sin acelerador.
- Clasificación y filtrado de candidatos en pipelines de búsqueda: como etapa de reranking sobre los 24 pasajes recuperados por BM25 o MiniLM, con latencias P50 de 3,39 ms en Ultra-Light.

## Benchmarks y rendimiento

Paridad de exportación ONNX y huella en CPU sin PyTorch:

| Modelo | Params | Tamano disco (FP32 / INT8) | Error max abs vs PyTorch | CPU P50 / P95 (ms/query) | RSS (MB) | torch / transformers importados |
|---|---|---|---|---|---|---|
| Mini-GATv2 solo (N=24) | 281.011 | 1,12 / 0,37 MB | 2,38e-06 | 1,33 / 5,43 | 71,7 | No / No |
| Ultra-Light (bm25_minigat_3L_v2) | 281.011 | 1,12 / 0,37 MB | 3,22e-06 (nodos) / 2,38e-06 (abstención) | 3,39 / 7,61 (INT8: 2,27) | 74,7 | No / No |
| Hybrid (minilm_minigat_3L_v2) | 22M + 281k | 23,11 MB total | 2,86e-06 / 1,91e-06 | 279–834 | 265,7 | No / No |
| BAAI/bge-reranker-v2-m3 (BF16, 8t) | 568M | 1,14 GB (2,27 GB FP32) | n/a | 16.344 / 22.088 | 3.978,0 | Sí / Sí |

Suite estructurado (ciberseguridad / linaje SQL / AST de código), split completo n=360:

| Modelo | Single-Hop R@3 | Multi-Hop R@3 / NDCG@5 | Temporal/Contr. R@3 (Dep@3) | Multi+Temp R@3 | FPIR | FAR |
|---|---|---|---|---|---|---|
| bm25 | 100,0% | 5,3% / 8,1% | 100,0% (100,0%) | 35,3% | 0,0% | 27,4% |
| bm25_4head_ppr | 100,0% | 14,6% / 28,1% | 68,4% (0,0%) | 31,7% | 0,0% | 0,0% |
| minilm_l6_onnx_int8 | 100,0% | 0,0% / 0,0% | 96,5% (96,5%) | 30,6% | 0,0% | 49,6% |
| bm25_minigat_3L_v2 (τ=0,50) | 100,0% | 100,0% / 100,0% | 100,0% (0,0%) | 100,0% | 0,0% | 0,0% |
| minilm_minigat_3L_v2 (τ=0,50) | 100,0% | 100,0% / 100,0% | 100,0% (0,0%) | 100,0% | 0,0% | 0,0% |

Split emparejado n=36: `bge_reranker_v2_m3` obtiene 37,5% / 38,0% en multi-hop R@3 / NDCG@5, 100,0% (100,0%) en temporal y 58,3% en multi+temp, con FAR del 12,5%; las dos variantes MiniGAT obtienen 100,0% en todas las métricas con FAR 0,0%.

Prueba de estrés con grafo ruidoso (20% de aristas eliminadas, 10% de aristas de ruido, consultas parafraseadas, n=360):

| Modelo | Single-Hop R@3 | Multi-Hop R@3 | Temporal/Contr. R@3 (Dep@3) | Multi+Temp R@3 | FPIR | FAR |
|---|---|---|---|---|---|---|
| bm25 | 66,7% | 0,0% | 68,4% (68,4%) | 21,7% | 0,0% | 60,7% |
| bm25_4head_ppr | 100,0% | 0,0% | 63,2% (0,0%) | 20,0% | 0,0% | 0,0% |
| minilm_l6_onnx_int8 | 9,7% | 0,0% | 8,8% (8,8%) | 2,8% | 0,0% | 95,2% |
| bm25_minigat_3L_v2 (τ=0,50) | 100,0% | 73,2% | 98,2% (7,0%) | 81,1% | 0,0% | 8,7% |
| minilm_minigat_3L_v2 (τ=0,50) | 100,0% | 78,9% | 78,9% (0,0%) | 78,9% | 0,0% | 9,9% |

La model card menciona además evaluación en HotpotQA, MuSiQue y MultiHop-RAG con construcción de grafo ciega a etiquetas, pero los resultados concretos no aparecen en la información disponible.

## Requisitos de hardware

- VRAM estimada: 0 MB (ejecución en CPU pura; el modelo no requiere GPU).
- VRAM equivalente en memoria de sistema: 74,7 MB de RSS en modo Ultra-Light y 265,7 MB en modo Hybrid.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU. No se reportan datos de ejecución en GPU.
- Cabe en cualquier CPU consumer; el modo Ultra-Light con 1,12 MB en FP32 (0,37 MB en INT8) es apto para entornos edge y contenedores ligeros.
- Opciones de despliegue: runtime ONNX (sin PyTorch ni `transformers` en producción), paquete PyPI `minigat-rerank`, tokenizador Rust independiente en modo Hybrid. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplica a un reranker).
- Latencia y throughput: P50 de 3,39 ms y P95 de 7,61 ms por consulta en Ultra-Light (2,27 ms en INT8); 279–834 ms en Hybrid con 24 pasajes candidatos, escalando linealmente con el número de candidatos de la etapa 1.

## Comparativa con modelos similares

| Modelo | Params | Contexto / alcance | Rendimiento multi-hop (R@3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniGAT-Rerank v0.1.0 (Ultra-Light) | 281.011 | Subgrafos N ≤ 64 nodos | 100,0% en suite limpio; 73,2% en ruidoso | Apache-2.0 | ONNX, PyPI, GitHub |
| MiniGAT-Rerank v0.1.0 (Hybrid) | 22M + 281k | Subgrafos N ≤ 64 nodos | 100,0% en suite limpio; 78,9% en ruidoso | Apache-2.0 | ONNX, PyPI, GitHub |
| ms-marco-MiniLM-L-6-v2 (INT8 ONNX) | ~22M | Cross-encoder pasaje-consulta | 0,0% en suite limpio; 0,0% en ruidoso | Apache-2.0 | Hugging Face |
| BAAI/bge-reranker-v2-m3 | 568M | Cross-encoder pasaje-consulta | 37,5% en split emparejado | Apache-2.0 (según model card) | Hugging Face |
| bm25_4head_ppr (baseline de la model card) | no disponible | Grafo con PPR | 14,6% en suite limpio; 0,0% en ruidoso | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está especializado en reranking sobre grafos: sin una estructura de grafo (nodos, aristas, relaciones y características) no puede operar como un cross-encoder de texto convencional.
- La evaluación se realiza sobre un suite estructurado propio (ciberseguridad, linaje SQL, AST de código) y con conjuntos emparejados pequeños (n=36); los resultados de HotpotQA, MuSiQue y MultiHop-RAG no se detallan en la información disponible.
- El límite de N ≤ 64 nodos por subgrafo restringe el tamaño de las cadenas evaluadas.
- En condiciones de ruido (20% de aristas eliminadas, 10% de aristas de ruido) el rendimiento cae de forma apreciable: multi-hop R@3 baja al 73,2%–78,9% y FAR sube al 8,7%–9,9%.
- El umbral τ=0,50 usado en los benchmarks debe calibrarse para cada dominio; no se documentan recomendaciones generales de calibración.
- Idiomas soportados: no disponible; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación: no aplica directamente (es un reranker, no un generador), pero la compuerta de abstención puede fallar ante grafos mal construidos.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales conocidas.
- El repositorio de Hugging Face tiene 0 descargas y 0 likes, y el tamaño reportado es de 0,0 GB; el proyecto es muy reciente (creado en diciembre de 2026) y carece de validación externa.
- La latencia en modo Hybrid (279–834 ms) depende de la carga de CPU y del número de candidatos de la etapa 1.

## Enlaces

- Hugging Face: https://huggingface.co/aramiskessler/minigat-rerank-v0.1.0
- GitHub: https://github.com/aramisakamed/minigat-rerank
- PyPI: https://pypi.org/project/minigat-rerank/
- Datasets citados: https://huggingface.co/datasets/hotpotqa/hotpot_qa, https://huggingface.co/datasets/dgslibisey/MuSiQue, https://huggingface.co/datasets/yixuantt/MultiHopRAG
- Cross-encoder de la etapa 1 (modo Hybrid): https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2
- Reranker comparado: https://huggingface.co/BAAI/bge-reranker-v2-m3
