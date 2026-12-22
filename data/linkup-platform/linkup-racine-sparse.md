# Linkup-Platform/linkup-racine-sparse

## Resumen

Racine-sparse es un modelo de recuperación léxica dispersa (learned sparse retrieval, estilo SPLADE) desarrollado por Linkup Research, el brazo de investigación de Linkup. Se trata de un encoder de 150M de parámetros entrenado desde cero sobre el backbone Racine, que incorpora normalización de texto estilo BM25 y está diseñado para generar representaciones dispersas de documentos y consultas para búsqueda léxica.

El modelo resuelve el problema de la recuperación de información eficiente: frente a los retrievers densos, que requieren índices vectoriales costosos, Racine-sparse produce representaciones dispersas compatibles con índices invertidos, manteniendo latencias bajas y alta interpretabilidad. Su principal innovación es el uso de un tokenizador con normalización BM25 en lugar de BPE estándar, lo que según el autor proporciona una codificación 2 veces más rápida.

Es relevante ahora porque combina el rendimiento de los retrievers aprendidos (BEIR-13 de 59.3, RELEVER de 36.8) con la eficiencia operativa de la búsqueda léxica tradicional, y se distribuye bajo licencia Apache 2.0 con soporte para sentence-transformers y text-embeddings-inference.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT) con cabeza de proyección dispersa (SPLADE) |
| Parámetros totales | 149.707.140 (~150M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Racine-sparse se construye sobre el backbone Racine, un encoder de 150M de parámetros entrenado desde cero por Linkup Research. La arquitectura es de tipo transformer (etiquetada como modernbert en los metadatos del Hub) con una cabeza de expansión dispersa que produce representaciones tipo SPLADE: vectores de alta dimensionalidad con la mayoría de componentes a cero, indexables mediante estructuras invertidas.

El entrenamiento parte del modelo base `Linkup-Platform/linkup-racine-sparse-pretrain` y se afina sobre el dataset `Linkup-Platform/racine-fine-tuning-filtered`. La innovación técnica destacada es la normalización de texto estilo BM25 integrada en el pipeline de tokenización, que sustituye al tokenizador BPE convencional y, según el autor, duplica la velocidad de codificación. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de representaciones dispersas para recuperación léxica (feature-extraction).
- Codificación de documentos y consultas en el mismo espacio disperso, con expansión de términos aprendida (SPLADE).
- Búsqueda compatible con índices invertidos, sin necesidad de índice vectorial denso.
- Normalización de texto estilo BM25 integrada en el tokenizador.
- Codificación aproximadamente 2 veces más rápida que encoders con tokenizadores BPE estándar.
- Soporte para sentence-transformers y text-embeddings-inference (endpoints compatibles).
- Capacidades multilingües: no disponibles; el modelo está entrenado y evaluado solo en inglés.
- Tool calling, agentes, visión, audio o modo de razonamiento: no disponibles en la información proporcionada.

## Casos de uso

- Búsqueda web y motores de búsqueda: Racine-sparse puede indexar corpus web mediante índices invertidos y recuperar documentos relevantes con baja latencia, aprovechando su velocidad de codificación 2 veces superior a tokenizadores BPE.
- Recuperación aumentada (RAG) sobre documentación técnica: el modelo genera representaciones dispersas de fragmentos y consultas, permitiendo desplegar RAG con infraestructura de búsqueda léxica existente (Elasticsearch, OpenSearch) sin añadir un índice vectorial.
- Búsqueda empresarial sobre grandes volúmenes de documentos: al ser un retriever disperso de 150M de parámetros, el coste de almacenamiento y de CPU es menor que el de un retriever denso de tamaño comparable.
- Filtrado y deduplicación de datasets: el modelo puede puntuar similitud léxica aprendida entre pares de textos para filtrar corpus de entrenamiento, tarea coherente con su dataset de fine-tuning filtrado.
- Sistemas de recomendación de contenido basados en texto: representaciones dispersas interpretables permiten explicar por qué un documento se recupera para una consulta.
- Búsqueda en catálogos y bases de conocimiento con vocabulario específico: la expansión de términos SPLADE ayuda a cubrir sinónimos y variantes morfológicas sin reentrenamiento.
- Evaluación y benchmarking de pipelines de recuperación: el modelo sirve como baseline léxico fuerte en BEIR y RELEVER para comparar frente a retrievers densos.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los siguientes:

| Benchmark | Resultado |
|---|---|
| BEIR-13 | 59.3 |
| BEIR-15 | 57.0 |
| BEIR-15 R@100 | 74.8 |
| RELEVER | 36.8 |

No se han publicado en la información disponible resultados detallados por subconjunto de BEIR ni comparativas numéricas con modelos concretos.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0.6 GB en precisión completa (tamaño del repo), aproximadamente 0.3 GB en fp16 y menos de 0.2 GB en cuantización de 8 bits; no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100, H100 y similares.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para cargas moderadas.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (endpoints compatibles), y despliegue en CPU/GPU mediante la librería estándar; no se documenta soporte específico para vLLM, llama.cpp u Ollama (el modelo no es generativo).
- Latencia y throughput: no disponibles de forma numérica; el autor afirma una codificación 2 veces más rápida que encoders con tokenizadores BPE estándar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Linkup-Platform/linkup-racine-sparse | ~150M | No disponible | BEIR-13 59.3, RELEVER 36.8 | Apache 2.0 | Hugging Face |
| SPLADE-v3 (naver/splade-v3) | ~110M | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| BGE-M3 (retriever denso y disperso) | ~568M | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |

No se dispone en la información proporcionada de resultados comparativos numéricos frente a SPLADE-v3, BGE-M3 u otros retrievers; la comparativa anterior es solo estructural y debe completarse con datos de cada modelo antes de tomar decisiones.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de rendimiento multilingüe.
- La longitud máxima de contexto no está documentada en la información disponible, lo que dificulta planificar el troceado de documentos largos.
- Al ser un retriever disperso, su rendimiento depende de la calidad del índice invertido y de la normalización aplicada; no sustituye a un retriever denso en consultas puramente semánticas.
- Riesgo de alucinación no aplica directamente (no es un modelo generativo), pero la expansión de términos SPLADE puede introducir términos espurios que degraden la precisión en dominios muy especializados.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y el código personalizado (`custom_code`) asociado al modelo.
- El modelo tiene muy pocas descargas (4) y likes (4) en el Hub, lo que indica una validación comunitaria limitada; hay que evaluar su comportamiento en el dominio propio antes de producción.
- El repositorio depende de código personalizado (`custom_code`) y del tokenizador con normalización BM25; es necesario usar la versión de sentence-transformers compatible y revisar el código antes de desplegarlo.
- No se documentan cuantizaciones oficiales ni soporte para motores de inferencia generativos.

## Enlaces

- Hugging Face: https://huggingface.co/Linkup-Platform/linkup-racine-sparse
- Modelo base de preentrenamiento: https://huggingface.co/Linkup-Platform/linkup-racine-sparse-pretrain
- Dataset de fine-tuning: https://huggingface.co/datasets/Linkup-Platform/racine-fine-tuning-filtered
- Web de Linkup: https://www.linkup.so/
- LinkedIn de Linkup: https://www.linkedin.com/company/linkup-platform/
- X de Linkup: https://x.com/Linkup_platform
- Referencia arXiv indicada en los metadatos: arxiv:2612.31336 (no verificable en la información disponible)
