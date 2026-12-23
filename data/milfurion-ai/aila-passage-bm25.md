# Milfurion-AI/aila-passage-bm25

## Resumen

`Mifurion-AI/aila-passage-bm25` es un recuperador léxico (retriever) basado en BM25 orientado a la búsqueda de casos judiciales y estatutos del sistema legal indio (conjuntos de datos AILA). No es un modelo neuronal: no contiene pesos entrenados, no utiliza embeddings ni representaciones aprendidas y se ejecuta íntegramente en CPU mediante un script Python (`retriever.py`). El autor lo publica bajo el pipeline `text-ranking` de Hugging Face con el objetivo de servir como línea base reproducible para experimentos de recuperación de información (information retrieval) sobre dominios legales.

El método segmenta cada documento en ventanas de hasta 192 tokens con un desplazamiento (stride) de 128, aplica stemming en inglés y puntúa tanto los stems individuales como pares de stems adyacentes con BM25 (k1 = 1,2 y b = 0,65). La puntuación final de un documento es la de su mejor pasaje, normalizada respecto a la puntuación máxima de la consulta. El modelo declara soporte únicamente para inglés y no especifica licencia.

Su relevancia es metodológica más que de rendimiento: ofrece una referencia transparente y reproducible (MTEB 2.10.12, 50 consultas por tarea) frente a la que comparar recuperadores neuronales o híbridos en el dominio legal indio, con resultados publicados de nDCG@10 de 0,39803 en AILACasedocs y 0,23354 en AILAStatutes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recuperador léxico BM25 por pasajes (sin red neuronal ni pesos aprendidos) |
| Parametros totales | 0 (no tiene parametros entrenados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como ventana de modelo; segmentacion en pasajes de hasta 192 tokens con stride de 128 |
| Tipos de cuantizacion | No aplica (no hay pesos que cuantizar) |
| Idiomas soportados | Ingles (stemming en ingles) |
| Licencia | No disponible |
| Formato de pesos | No aplica; implementacion en codigo Python (`retriever.py`) |

Parametros adicionales del método: BM25 con k1 = 1,2 y b = 0,65; indexacion sobre stems individuales y pares de stems adyacentes; agregacion por mejor pasaje normalizado por la puntuacion maxima de la consulta.

## Arquitectura y entrenamiento

No existe entrenamiento ni ajuste de pesos. El sistema es un algoritmo de recuperación estadística clásica (BM25) implementado en Python y ejecutado en CPU. Cada documento se divide en ventanas de hasta 192 tokens con un solapamiento controlado por un stride de 128 tokens; sobre esas ventanas se tokeniza y se aplica stemming en inglés, generando términos de índice que incluyen tanto stems aislados como pares de stems consecutivos. La consulta se procesa de la misma forma y se puntúa cada pasaje mediante la fórmula BM25 con los parámetros k1 = 1,2 y b = 0,65.

La puntuación de un documento se obtiene seleccionando su mejor pasaje y escalándola por la puntuación máxima alcanzada para esa consulta. Esta decisión de diseño implica que un único pasaje muy relevante puede dominar sobre el contexto global de un caso completo, algo que el propio autor señala como limitación. No hay datos de entrenamiento, dataset de ajuste, RLHF, DPO ni innovaciones de decodificación; la reproducibilidad se garantiza mediante un script (`run_mteb.py`) que descarga revisiones fijadas de los datasets y genera métricas, top-10 de documentos recuperados por consulta y un digest SHA-256 del código del recuperador.

## Capacidades

- Recuperación de pasajes y documentos por coincidencia léxica exacta y por pares de stems adyacentes.
- Ranking de documentos legales (casos y estatutos) para una consulta en inglés.
- Ejecución en CPU sin GPU ni dependencias de inferencia neuronal.
- Indexación incremental mediante la API `Retriever.index()` y búsqueda con `Retriever.search(..., top_k)`.
- Reproducción determinista de la evaluación MTEB 2.10.12 sobre AILACasedocs y AILAStatutes.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al inglés; no hay manejo de otros idiomas ni de morfología no inglesa.

## Casos de uso

- Línea base para experimentos de recuperación legal: usar el retriever como referencia BM25 frente a la que medir recuperadores neuronales o híbridos sobre AILACasedocs y AILAStatutes, aprovechando que los resultados están publicados con revisiones fijadas de los datasets.
- Búsqueda de precedentes por coincidencia literal: localizar casos que contienen una frase o combinación de términos jurídicos concreta (por ejemplo, "criminal breach of trust by a public servant"), donde BM25 destaca frente a modelos semánticos por su precisión léxica.
- Filtrado previo (pre-retrieval) en pipelines RAG legales: reducir un corpus de miles de documentos a un top-k manejable antes de aplicar un re-ranker neuronal, gracias a su coste mínimo en CPU y a la ausencia de requisitos de GPU.
- Recuperación de estatutos por pasaje: identificar el artículo o sección concreta de una norma que mejor coincide con una consulta, usando la segmentación en ventanas de 192 tokens para devolver el fragmento más relevante.
- Auditoría y depuración de sistemas de búsqueda: al ser un método determinista y sin pesos, permite aislar si un fallo de recuperación proviene del corpus, de la tokenización o del componente neuronal comparado.
- Despliegue en entornos con recursos restringidos: servir búsqueda legal en máquinas sin GPU o en contenedores ligeros, ya que el retriever solo requiere Python 3.12 y las dependencias de `requirements.txt`.
- Evaluación reproducible en investigación: el script `run_mteb.py` genera métricas completas, top-10 por consulta y digest del código, lo que facilita la verificación de resultados por terceros.

## Benchmarks y rendimiento

Resultados autodeclarados por el autor, ejecutados localmente con MTEB 2.10.12 sobre 50 consultas por tarea:

| Tarea y dataset fijado | Consultas | Metrica | Score | Hub ×100 |
|---|---:|---|---:|---:|
| AILACasedocs (`mteb/AILA_casedocs`, rev. 4106e6b) | 50 | nDCG@10 | 0,39803 | 39,803 |
| AILAStatutes (`mteb/AILA_statutes`, rev. ebfcd84) | 50 | nDCG@10 | 0,23354 | 23,354 |

Notas del autor: el benchmark era visible durante el desarrollo e influyó en la selección del método; el ranking usa únicamente texto de consulta y documento, sin etiquetas de relevancia. No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM: 0 GB; el recuperador se ejecuta en CPU.
- GPU: no requiere GPU; funciona en cualquier máquina con Python 3.12.
- Cabe en cualquier equipo, incluidos portátiles y contenedores sin acelerador; el entorno de referencia del autor fue macOS arm64.
- Despliegue: script Python propio (`retriever.py`) con las dependencias de `requirements.txt`; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, ya que no existen pesos de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del tamaño del corpus indexado y del número de pasajes por documento (ventanas de 192 tokens, stride 128).
- Almacenamiento: proporcional al corpus indexado (índice de stems y pares de stems), no al tamaño de un modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Milfurion-AI/aila-passage-bm25 | BM25 por pasajes (CPU) | 0 | Pasajes de 192 tokens | nDCG@10 0,39803 (AILACasedocs) y 0,23354 (AILAStatutes) | No disponible | Hugging Face |
| BM25 estandar (p. ej. Pyserini/Lucene) | BM25 a nivel de documento | 0 | No aplica | No disponible en la informacion proporcionada | Segun implementacion | Amplia |
| Recuperadores neuronales densos (p. ej. familia BGE, E5) | Embeddings densos | No disponible | No disponible | No disponible en la informacion proporcionada | Variable segun modelo | Amplia |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; el autor no publica resultados de otros sistemas sobre las mismas tareas.

## Limitaciones y advertencias

- Un único pasaje puede pesar más que el contexto completo de un caso, lo que puede penalizar documentos cuya relevancia es global y no local.
- La evaluación cubre solo 50 consultas por tarea, por lo que las métricas tienen alta incertidumbre estadística.
- El benchmark era visible durante el desarrollo e informó la selección del método, lo que introduce riesgo de sesgo de selección.
- El método está pensado para experimentos de recuperación y no puede establecer relevancia legal por sí mismo; no debe usarse como única fuente en decisiones jurídicas.
- Solo soporta inglés con stemming en inglés; no hay manejo de otros idiomas ni de variantes morfológicas fuera de ese esquema.
- La licencia no está especificada, por lo que el uso comercial queda sin garantías legales hasta que el autor la declare.
- Al ser un método léxico, falla ante paráfrasis, sinónimos no cubiertos por el stemming y consultas puramente conceptuales.
- No hay datos publicados de latencia, throughput ni consumo de memoria para corpus de gran tamaño.
- Los resultados publicados omiten el texto de consultas y documentos, lo que limita la inspección cualitativa de los errores.

## Enlaces

- Hugging Face: https://huggingface.co/Milfurion-AI/aila-passage-bm25
- Dataset AILACasedocs (revisión fijada): https://huggingface.co/datasets/mteb/AILA_casedocs/tree/4106e6bcc72e0698d714ea8b101355e3e238431a
- Dataset AILAStatutes (revisión fijada): https://huggingface.co/datasets/mteb/AILA_statutes/tree/ebfcd844eadd3d667efa3c57fc5c8c87f5c2867e
- MTEB (repositorio de evaluación): https://github.com/embeddings-benchmark/mteb
- Métricas AILACasedocs: `./results/AILACasedocs/metrics.json` (relativo al repositorio del modelo)
- Top 10 AILACasedocs: `./results/AILACasedocs/top10.json`
- Métricas AILAStatutes: `./results/AILAStatutes/metrics.json`
- Top 10 AILAStatutes: `./results/AILAStatutes/top10.json`
- Implementación del recuperador: `./retriever.py` (relativo al repositorio del modelo)
