# fastbuilderai/FastMemory

## Resumen

FastMemory no es un modelo de lenguaje con pesos, sino una librería de software para memoria de agentes y recuperación de información basada en grafos de conocimiento. La desarrolla fastbuilderai y se distribuye como crate de Rust con bindings para Python, una herramienta de línea de comandos, una API REST y un servidor MCP. Convierte texto en un grafo de funciones, los datos que tocan, quién puede usarlos y qué disparan, permitiendo que los agentes de IA recuperen información relacionada de forma conjunta sin necesidad de embeddings.

Su relevancia actual radica en que propone una alternativa a la búsqueda vectorial clásica: recuperación léxica estructurada con tolerancia a errores tipográficos y coincidencia difusa, sin modelos de embedding ni reranker. El repositorio de Hugging Face no contiene pesos descargables (tamaño de 0.0 GB), por lo que debe tratarse como una ficha de software más que de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (librería de software: grafo de conocimiento y recuperación léxica; Rust con bindings Python, CLI, REST y servidor MCP) |
| Parametros totales | No disponible (no es un modelo con pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (tag de idioma: en) |
| Licencia | MIT |
| Formato de pesos | No disponible (no hay pesos; se instala vía PyPI o crates.io) |

## Arquitectura y entrenamiento

FastMemory construye un grafo a partir de texto: representa funciones, los datos que manipulan, los permisos de acceso y las relaciones de disparo entre elementos. La recuperación combina coincidencia difusa y búsqueda léxica sin embeddings, lo que reduce la infraestructura necesaria (no requiere modelo vectorial ni reranker). Se ofrece en varios formatos de integración: librería Rust, paquete Python (`pip install fastmemory`), CLI, API REST y servidor MCP para conectar con agentes.

No se dispone de información sobre datos de entrenamiento, proceso de ajuste ni innovaciones de aprendizaje automático, ya que el componente no entrena modelos. La innovación técnica destacable es el uso de un grafo estructurado con recuperación tolerante a errores ortográficos y consultas difusas, medido en benchmarks de recuperación como T²-RAGBench, MTEB, SQuAD y BEIR.

## Capacidades

- Recuperación de información sobre texto mediante grafo de conocimiento, sin embeddings ni reranker.
- Búsqueda tolerante a errores tipográficos y coincidencia difusa (etapa "fuzzy" en los resultados).
- Modelado de permisos y relaciones de disparo entre funciones y datos.
- Integración como servidor MCP para agentes de IA.
- API REST y CLI para uso directo.
- Bindings Python y crate Rust.
- Soporte de consultas en inglés (idioma declarado: en).
- No incluye generación de texto, razonamiento, código ni visión propias: esas capacidades dependen del modelo que consuma la memoria.

## Casos de uso

- Memoria persistente para agentes de IA: el agente consulta FastMemory vía MCP para recuperar políticas, datos y relaciones relevantes antes de actuar, sin depender de un índice vectorial.
- Atención al cliente automatizada: almacenar políticas y procedimientos como grafo y recuperar fragmentos relevantes ante consultas con errores ortográficos (por ejemplo, "manger aproved" devuelve la política de aprobación de viajes).
- RAG sobre informes financieros: usar la recuperación de páginas de FastMemory junto a un LLM (el autor lo probó con gpt-oss-120b) para responder preguntas sobre documentos financieros.
- Sistemas de permisos y auditoría: modelar qué funciones pueden acceder a qué datos y qué disparan, útil para control de acceso en pipelines de agentes.
- Búsqueda documental en dominios legales o médicos: recuperación léxica con tolerancia a errores sobre corpus como GerDaLIR o NFCorpus.
- Integración en pipelines de CI/CD o herramientas internas: al ser una librería Rust con bindings Python y CLI, puede incrustarse en servicios existentes sin infraestructura de embeddings.
- Servidor MCP para asistentes de código o agentes multi-paso: exponer la memoria como herramienta consultable por el agente.

## Benchmarks y rendimiento

Los resultados son autodeclarados por el autor y no han sido verificados externamente. Se presentan a continuación los datos publicados en la model card.

T²-RAGBench (MRR@3, encontrar la página correcta; FastMemory 0.4.13 sin embeddings ni reranker):

| Subset | Preguntas | FastMemory | Mejor en leaderboard |
|---|---:|---:|---:|
| FinQA | 8,281 | 91.6 | 90.3 |
| ConvFinQA | 3,458 | 91.6 | 87.9 |
| TAT-DQA | 11,349 | 77.7 | 69.7 |

T²-RAGBench respuestas (Number Match, %; FastMemory + gpt-oss-120b):

| Subset | Preguntas | FastMemory + gpt-oss-120b | Mejor en leaderboard |
|---|---:|---:|---:|
| ConvFinQA | 3,458 | 86.4 | 84.4 |
| TAT-DQA | 11,349 | 78.6 | 73.5 |
| Overall | 23,088 | 78.9 | 76.8 |

MTEB (nDCG@10; FastMemory 0.4.14):

| Tarea | Consultas | FastMemory | Mejor publicado | Mejor modelo de embedding |
|---|---:|---:|---:|---:|
| LEMBQMSumRetrieval | 1,527 | 0.890 | 0.832 (BM25) | 0.810 |
| GerDaLIRSmall | 12,234 | 0.609 | 0.594 (BM25) | 0.547 |
| GerDaLIR | 12,298 | 0.433 | 0.418 (BM25) | 0.352 |

SQuAD v1.1 (recall@5, FastMemory 0.4.12 frente a BM25 y BM25 con stemming):

| Estilo de consulta | Parrafos | FastMemory | BM25 | Stemmed BM25 |
|---|---:|---:|---:|---:|
| Palabras clave mal escritas | 300 | 0.772 | 0.047 | 0.053 |
| Palabras clave mal escritas | 2,000 | 0.585 | 0.016 | 0.024 |
| Todas las palabras largas mal escritas | 300 | 0.893 | 0.427 | 0.477 |
| Todas las palabras largas mal escritas | 2,000 | 0.809 | 0.330 | 0.353 |
| Una palabra mal escrita | 300 | 0.957 | 0.893 | 0.930 |
| Una palabra mal escrita | 2,000 | 0.922 | 0.829 | 0.874 |
| Solo palabras clave | 300 | 0.887 | 0.843 | 0.887 (empate) |
| Solo palabras clave | 2,000 | 0.733 | 0.685 | 0.708 |
| Pregunta limpia | 300 | 0.968 | 0.952 | 0.970 (empate) |
| Pregunta limpia | 2,000 | 0.949 | 0.919 | 0.947 (empate) |

BEIR (nDCG@10):

| Dataset | Documentos | FastMemory | BM25 | Stemmed BM25 |
|---|---:|---:|---:|---:|
| SciFact | 5,183 | 0.701 | 0.652 | 0.690 (empate) |
| NFCorpus | 3,633 | 0.325 | 0.307 | 0.328 (empate) |
| FiQA | 57,638 | 0.248 | 0.218 | 0.245 (empate) |

## Requisitos de hardware

- No requiere GPU: es una librería de software sin pesos ni inferencia neuronal.
- No necesita modelo de embedding ni reranker, lo que reduce el consumo de VRAM a cero para la recuperación.
- Al estar implementada en Rust, puede ejecutarse en CPU en servidores convencionales y entornos con recursos limitados.
- Despliegue posible como librería Python (`pip install fastmemory`), crate Rust, CLI, API REST o servidor MCP.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Sistema | Tipo | Embeddings | Licencia | Disponibilidad | Rendimiento destacado |
|---|---|---|---|---|---|
| FastMemory | Grafo de conocimiento y recuperación léxica (Rust/Python/MCP) | No | MIT | PyPI, crates.io, Hugging Face (sin pesos) | T²-RAGBench FinQA 91.6 MRR@3; SQuAD recall@5 0.957 con una palabra mal escrita |
| BM25 | Recuperación léxica clásica | No | Algoritmo abierto | Amplia | Baseline; superado en la mayoría de filas SQuAD |
| Stemmed BM25 | BM25 con stemming y stopwords | No | Algoritmo abierto | Amplia | Empata con FastMemory en consultas limpias y palabras clave |
| Modelos de embedding (MTEB) | Recuperación densa vectorial | Sí | Variable | Amplia | Inferiores a FastMemory en las tres tareas MTEB reportadas (0.810 vs 0.890 en LEMBQMSumRetrieval) |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni razona por sí mismo; depende de un LLM externo para tareas generativas.
- Los resultados de benchmarks son autodeclarados y no han sido verificados por terceros.
- Idioma soportado declarado únicamente inglés; el rendimiento en castellano no está documentado.
- La licencia MIT permite uso comercial, pero conviene revisar las dependencias y los términos de los servicios integrados (por ejemplo, servidores MCP).
- El repositorio de Hugging Face está vacío en cuanto a pesos (0.0 GB); la instalación debe hacerse vía PyPI o crates.io.
- El ajuste de los benchmarks se realizó sobre conjuntos de entrenamiento específicos (2,400 preguntas en T²-RAGBench, preguntas de entrenamiento de SQuAD), lo que puede introducir sesgo de evaluación.
- No hay información sobre latencia, throughput ni escalabilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/fastbuilderai/FastMemory
- Web oficial: https://fastbuilderai.github.io/
- Paquete Python (PyPI): https://pypi.org/project/fastmemory/
- Crate Rust: https://crates.io/crates/fastmemory
- Leaderboard T²-RAGBench: https://t2ragbench.demo.hcds.uni-hamburg.de/
- Script benchmark T²-RAGBench: https://fastbuilderai.github.io/benchmarks/t2_ragbench.py
- Resultados T²-RAGBench: https://fastbuilderai.github.io/benchmarks/t2_ragbench_0.4.13.json
- Script respuestas T²-RAGBench: https://fastbuilderai.github.io/benchmarks/t2_ragbench_answers.py
- Resultados respuestas T²-RAGBench: https://fastbuilderai.github.io/benchmarks/t2_ragbench_answers_0.4.13.json
- Respuestas completas T²-RAGBench: https://fastbuilderai.github.io/benchmarks/t2_ragbench_answers_0.4.13.jsonl.gz
- Script benchmark MTEB: https://fastbuilderai.github.io/benchmarks/mteb_search.py
- Resultados MTEB: https://fastbuilderai.github.io/benchmarks/mteb_search_0.4.14.json
- Resultados MTEB publicados: https://github.com/embeddings-benchmark/results
