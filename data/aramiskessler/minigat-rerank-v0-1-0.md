# aramiskessler/minigat-rerank-v0.1.0

## Resumen

MiniGAT-Rerank (versión v0.1.0) es un reranker híbrido ultraligero desarrollado por aramiskessler que combina un módulo de red neuronal de grafos Mini-GATv2 con una compuerta de abstención global (Global Abstention Gate). A diferencia de los cross-encoders convencionales, que puntúan cada par (consulta, fragmento) de forma aislada, este modelo incorpora explícitamente la topología del grafo y metadatos temporales para resolver cadenas multi-hop, supersesiones temporales y contradicciones en sistemas RAG y memorias de agentes.

El modelo se exporta a ONNX con un tamaño de 1,12 MB en FP32 (0,37 MB en INT8) para el módulo GATv2 de 281.011 parámetros, con una latencia en CPU de entre 2,27 y 3,39 ms por consulta y sin dependencia de PyTorch ni de transformers en tiempo de ejecución. La variante híbrida añade un MiniLM de 22 millones de parámetros para un total de 23,11 MB.

Es relevante porque ataca tres puntos ciegos estructurales del RAG con grafos: las cadenas multi-hop de 2 a 3 saltos, la fuga de nodos obsoletos por versionado temporal y la abstención con tasa de inyección de falsos positivos del 0,0 %. Se distribuye también como paquete de PyPI y como servidor MCP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos Mini-GATv2 de 3 capas con compuerta de abstención global; variante híbrida con MiniLM-L6 como etapa 1 |
| Parametros totales | 281.011 (módulo GATv2); 22M + 281k en la variante híbrida |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 e INT8 en ONNX |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

MiniGAT-Rerank emplea un módulo de red neuronal de grafos basado en GATv2 (Graph Attention Network v2) de 3 capas y 281.011 parámetros, al que se añade una compuerta de abstención global que opera sobre el pooling de atención y el máximo del subgrafo, junto con el margen entre las dos puntuaciones superiores. Esta compuerta permite rechazar consultas fuera de dominio con una tasa de falsos positivos del 0,0 % sin colapsar la recall en consultas multi-hop válidas. La variante híbrida ejecuta primero un MiniLM-L6 para filtrar candidatos y después el módulo GATv2 para el reordenamiento consciente del grafo.

El entrenamiento se realizó sobre tres conjuntos públicos de razonamiento multi-hop: HotpotQA, MuSiQue y MultiHopRAG, evaluados sobre una partición holdout con verificación de ausencia de fuga. La model card menciona evaluaciones específicas sobre grafos estructurados de dominio (CVE/SBOM, linaje SQL/RLS, AST de código) y pruebas de estrés con un 20 % de aristas eliminadas y paráfrasis. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reordenamiento de pasajes con conciencia de grafo para pipelines RAG.
- Resolución de cadenas multi-hop de 2 a 3 saltos donde el pasaje objetivo no repite términos de la consulta.
- Manejo de supersesión temporal y contradicciones entre nodos versionados.
- Abstención global con tasa de falsos positivos del 0,0 % para evitar contaminación de contexto.
- Ejecución en CPU pura sin PyTorch ni transformers en runtime.
- Exportación ONNX con cuantización INT8 y demo en navegador vía WASM.
- Integración como servidor MCP para memorias de agentes.
- Uso en grafos de memoria bi-temporal (SQLite con tablas memory_entries y memory_edges).
- No dispone de capacidades de generación de texto, visión, audio ni tool calling propiamente dichas: es un modelo de ranking.

## Casos de uso

- RAG sobre datos estructurados de dominio (CVE/SBOM, linaje SQL/RLS): el modelo reordena nodos del grafo aprovechando las aristas de dependencia y obtiene un 100 % de R@3 limpio y un 81,1 % bajo estrés de ruido, con 0,0 % de fugas de nodos obsoletos.
- Memoria bi-temporal de agentes con LLMs pequeños (3B–8B): combinado con el servidor minigat-rerank-mcp, evita la intoxicación de contexto por nodos obsoletos y mantiene un consumo de 74,7 MB de RSS sin PyTorch.
- Reordenamiento en entornos sin GPU: la latencia de 2,27–3,39 ms por consulta en CPU permite integrar el reranker en servicios con presupuesto de cómputo muy ajustado.
- Demo interactiva en navegador: la exportación ONNX de 1,12 MB se ejecuta en WASM en una pestaña, útil para validación de pipelines RAG antes de desplegar.
- Análisis de grafos de código (AST, call-graph): las cadenas multi-hop permiten localizar parches o funciones de destino que no repiten términos de la consulta original.
- Filtrado de consultas fuera de dominio: la compuerta de abstención global con FPIR del 0,0 % sirve para descartar consultas que no tienen respuesta en el grafo antes de invocar al LLM.
- Evaluación comparativa de pipelines RAG: su bajo coste permite usarlo como referencia frente a cross-encoders pesados en experimentos de ablación.

## Benchmarks y rendimiento

Paridad de exportación ONNX y huella en CPU:

| Modelo | Parametros | Tamano en disco (FP32 / INT8) | Error maximo abs vs PyTorch (FP32) | CPU P50 / P95 (ms/consulta) | RSS independiente (MB) | Importa torch / transformers |
|---|---|---|---|---|---|---|
| Mini-GATv2 solo (N=24) | 281.011 | 1,12 / 0,37 MB | 2,38e-06 | 1,33 / 5,43 ms | 71,7 MB | No / No |
| Ultra-Light (bm25_minigat_3L_v2) | 281.011 | 1,12 / 0,37 MB | 3,22e-06 (nodos) / 2,38e-06 (abstención) | 2,62–3,39 / 7,61 ms (INT8: 2,27 ms) | 74,7 MB | No / No |
| Hybrid (minilm_minigat_3L_v2) | 22M + 281k | 23,11 MB total | 2,86e-06 (nodos) / 1,91e-06 (abstención) | 70–279 ms | 265,7 MB | No / No |
| BAAI/bge-reranker-v2-m3 (BF16, 8t) | 568M | 1,14 GB (2,27 GB FP32) | n/a | 16.344 / 22.088 ms | 3.978,0 MB | Sí / Sí |

Suite de dominio estructurado y prueba de estrés con grafo ruidoso (n=360 holdout):

| Modelo | R@3 single-hop limpio | R@3 multi-hop limpio | R@3 temporal limpio (Dep@3) | R@3 multi+temporal limpio | R@3 multi+temporal bajo estrés (20 % aristas eliminadas + paráfrasis) | FPIR |
|---|---|---|---|---|---|---|
| bm25 | 100,0 % | 5,3 % | 100,0 % (100,0 %) | 35,3 % | 21,7 % | 0,0 % |
| bm25_4head_ppr | 100,0 % | 14,6 % | 68,4 % (0,0 %) | 31,7 % | 20,0 % | 0,0 % |
| minilm_l6_onnx_int8 | 100,0 % | 0,0 % | 96,5 % (96,5 %) | 30,6 % | 2,8 % | 0,0 % |
| bge_reranker_v2_m3 (n=36 emparejado) | 100,0 % | 37,5 % | 100,0 % (100,0 %) | 58,3 % | — | 0,0 % |
| bm25_minigat_3L_v2 (τ=0,50) | 100,0 % | 100,0 % | 100,0 % (0,0 %) | 100,0 % | 81,1 % | 0,0 % |
| minilm_minigat_3L_v2 (τ=0,50) | 100,0 % | 100,0 % | 100,0 % (0,0 %) | 100,0 % | 78,9 % (Dep@3=0,0 %) | 0,0 % |

Resultados adicionales citados en la model card: en la rodaja pública emparejada de multi-hop abierto con grafos ruidosos de entidades y títulos, MiniGAT-Rerank Hybrid obtiene 64,0 % de R@3 frente al 54,3 % de MiniLM puro (+9,7 puntos porcentuales) con FPIR del 0,0 % y una latencia entre 20 y 58 veces inferior a BGE-v2-m3. En texto plano sin aristas de grafo ni versionado temporal, BGE-v2-m3 (568M) sigue siendo superior (65,9 % frente a 54,5 %).

## Requisitos de hardware

- VRAM: no requiere GPU; el módulo GATv2 en ONNX ocupa 1,12 MB en FP32 y 0,37 MB en INT8. La variante híbrida ocupa 23,11 MB en disco.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU. Se puede ejecutar en cualquier CPU moderna.
- Consumo en CPU: 74,7 MB de RSS en la variante Ultra-Light y 265,7 MB en la híbrida, sin importar torch ni transformers.
- Latencia: 1,33–5,43 ms (P50/P95) para el módulo GATv2 solo con N=24; 2,62–3,39 ms P50 / 7,61 ms P95 para Ultra-Light; 70–279 ms para la híbrida según el número de candidatos de etapa 1 (16 a 24 pasajes).
- Opciones de despliegue: runtime ONNX (onnxruntime), paquete minigat-rerank en PyPI (Python 3.11+), servidor minigat-rerank-mcp para agentes y demo WASM en Hugging Face Spaces.
- Cabe en cualquier GPU de consumo, aunque el diseño está optimizado para ejecución sin GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Contexto | R@3 multi-hop (limpio) | Latencia CPU P50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| MiniGAT-Rerank Ultra-Light | 281.011 | 1,12 MB FP32 / 0,37 MB INT8 | No disponible | 100,0 % | 2,62–3,39 ms | Apache 2.0 | HF + PyPI + Spaces |
| MiniGAT-Rerank Hybrid | 22M + 281k | 23,11 MB | No disponible | 100,0 % | 70–279 ms | Apache 2.0 | HF + PyPI + Spaces |
| BAAI/bge-reranker-v2-m3 | 568M | 1,14 GB BF16 | No disponible | 37,5 % (n=36) | 16.344 ms | No disponible en la información | HF |
| ms-marco-MiniLM-L-6-v2 (minilm_l6_onnx_int8) | 22M | No disponible | No disponible | 0,0 % | No disponible (INT8 en ONNX) | No disponible en la información | HF |

En texto plano sin aristas ni metadatos temporales, BGE-v2-m3 supera a MiniGAT-Rerank (65,9 % frente a 54,5 % en la rodaja pública emparejada); el autor recomienda explícitamente no forzar un reranker de grafos en ese escenario.

## Limitaciones y advertencias

- El modelo depende de la existencia de aristas de grafo y metadatos temporales; sin ellos, rinde peor que un cross-encoder denso como BGE-v2-m3.
- Los resultados de la model card provienen de suites de dominio estructurado y holdouts propios; la comparación con BGE-v2-m3 se realizó sobre una muestra emparejada de n=36, no sobre la suite completa.
- La longitud de contexto no está documentada; el rendimiento depende del tamaño del subgrafo de candidatos (N) pasado al módulo GATv2.
- Los idiomas soportados no están declarados; el entrenamiento se apoya en datasets en inglés (HotpotQA, MuSiQue, MultiHopRAG), lo que puede limitar el rendimiento en otros idiomas.
- Es un modelo de ranking, no de generación: no debe usarse como sustituto de un LLM.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de licencia, pero no ofrece garantías.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto reciente (creado el 23 de diciembre de 2026) sin validación independiente publicada.
- Los parámetros de umbral (τ=0,50) están fijados en los experimentos reportados y pueden requerir ajuste en dominios nuevos.

## Enlaces

- Hugging Face: https://huggingface.co/aramiskessler/minigat-rerank-v0.1.0
- Demo en Spaces (ONNX en navegador): https://huggingface.co/spaces/aramiskessler/minigat-rerank-demo
- PyPI: https://pypi.org/project/minigat-rerank/
- Estadísticas de PyPI: https://pepy.tech/projects/minigat-rerank
- Repositorio GitHub: https://github.com/aramisakamed/minigat-rerank
- CI GitHub Actions: https://github.com/aramisakamed/minigat-rerank/actions/workflows/ci.yml
- Licencia: https://github.com/aramisakamed/minigat-rerank/blob/main/LICENSE
- Dataset HotpotQA: https://huggingface.co/datasets/hotpotqa/hotpot_qa
- Dataset MuSiQue: https://huggingface.co/datasets/dgslibisey/MuSiQue
- Dataset MultiHopRAG: https://huggingface.co/datasets/yixuantt/MultiHopRAG
- Modelo de comparación BGE reranker v2 m3: https://huggingface.co/BAAI/bge-reranker-v2-m3
