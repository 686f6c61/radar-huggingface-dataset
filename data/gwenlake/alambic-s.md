# gwenlake/alambic-s

## Resumen

Alambic-S es un reranker (cross-encoder) especializado en texto biomédico y clínico, desarrollado por gwenlake. Con 68 millones de parámetros, su propósito es reordenar los candidatos devueltos por un sistema de recuperación de primera etapa (por ejemplo, BM25) para mejorar la calidad de los resultados en tareas de búsqueda sobre literatura biomédica, ensayos clínicos y preguntas médicas. Es relevante porque, según los datos del autor, supera a todos los rerankers abiertos de hasta 568M de parámetros en sus cuatro benchmarks médicos, y lo hace sin necesidad de GPU.

El modelo es uno de los tres destilados de Qwen3-Reranker-4B (la familia Alambic-S/M/L), y se inicializa a partir del encoder Ettin 68M (`jhu-clsp/ettin-encoder-68m`). Su arquitectura es un cross-encoder ModernBERT de 19 capas con tamaño oculto de 512. Se distribuye bajo licencia Apache 2.0, en inglés, y está pensado para integrarse en pipelines de RAG médico o de búsqueda documental clínica.

Su interés práctico radica en la relación calidad/tamaño: ofrece cifras cercanas a las de un teacher de 4B en recuperación biomédica con un coste de inferencia que permite ejecutarlo en CPU (44,8 pares por segundo con 8 hilos) o en una sola GPU H100 (3.765 pares por segundo en bf16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT cross-encoder, 19 capas, hidden size 512 |
| Parametros totales | 68.407.809 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | entrenado con hasta 1.024 tokens; acepta hasta 7.999 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con sentence-transformers y transformers) |

## Arquitectura y entrenamiento

Alambic-S es un cross-encoder basado en ModernBERT con 19 capas y tamaño oculto de 512, inicializado desde el encoder Ettin 68M (`jhu-clsp/ettin-encoder-68m`). Recibe un par consulta-pasaje y devuelve una puntuación de relevancia; no requiere instrucción ni prefijo especial. Fue entrenado con entradas de hasta 1.024 tokens, aunque acepta secuencias de hasta 7.999 tokens (los resultados de HAKARI y MTEB medical usan entradas de hasta esa longitud).

El entrenamiento consistió en destilación listwise de las puntuaciones de Qwen3-Reranker-4B sobre aproximadamente 257.000 listas de candidatos. La composición del dataset incluye question answering biomédico, consultas sintéticas sobre abstracts de PubMed y ensayos clínicos generadas por un generador de pesos abiertos, y consultas largas que requieren razonamiento. En las listas de razonamiento se combina un segundo teacher más potente, Nemotron-3.5-Rerank-8B, junto con el primero. Como medida de higiene de evaluación, los datos de entrenamiento se filtraron contra todos los conjuntos de test antes del entrenamiento.

## Capacidades

- Reordenación de pasajes para recuperación de información: puntuación de relevancia consulta-pasaje en un rango continuo (mayor es más relevante).
- Recuperación biomédica: evaluación en 12 datasets biomédicos (NFCorpus, SciFact, SCIDOCS, TREC-COVID descontaminados y las ocho tareas R2MED).
- Recuperación en ensayos clínicos: TREC Clinical Trials 2021 y 2022 y BIRCO Clinical-Trial.
- Razonamiento médico: evaluación en HAKARI medical (13 datasets de razonamiento, medicina y ensayos clínicos).
- Integración en pipelines de RAG: pensado para reordenar el top-k de un retriever de primera etapa antes de la generación.
- Ejecución sin GPU: inferencia viable en CPU con ordenación por longitud de candidatos para acelerar el batching (2,4 a 2,9 veces más rápido al reordenar 100 candidatos).
- No soporta tool calling, agentes, visión ni audio: es exclusivamente un reranker de texto.

## Casos de uso

- RAG sobre literatura biomédica: reordenar el top-100 devuelto por BM25 o un retriever denso sobre PubMed antes de pasarlo al generador, mejorando la precisión de las citas y reduciendo el ruido en las respuestas.
- Búsqueda en ensayos clínicos: ordenar candidatos de TREC Clinical Trials o BIRCO Clinical-Trial para que un investigador encuentre ensayos relevantes a una pregunta clínica concreta; el modelo está entrenado específicamente sobre este tipo de consultas.
- Asistencia a la revisión sistemática: priorizar abstracts recuperados por palabra clave en una búsqueda de evidencia, usando el reranker para descartar documentos poco relevantes antes de la lectura manual.
- Question answering médico con recuperación aumentada: integrar el modelo como segunda etapa en un sistema de preguntas y respuestas sobre guías clínicas y artículos, aprovechando que acepta entradas de hasta 7.999 tokens para pasajes largos.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU (44,8 pares/s con 8 hilos en un Xeon Platinum 8468), es adecuado para servicios on-premise o edge sin GPU dedicada.
- Filtrado de candidatos en pipelines de datos clínicos: reordenar grandes volúmenes de documentos médicos para seleccionar los más relevantes antes de un proceso de anotación o extracción de información.
- Búsqueda interna en hospitales o aseguradoras: ordenar documentos clínicos y protocolos internos en inglés para consultas de personal sanitario, con la ventaja de no requerir GPU.

## Benchmarks y rendimiento

nDCG@10 tras reordenar el top-100 de la primera etapa; HAKARI es la puntuación del leaderboard (0 a 100).

| Modelo | Parámetros | bio-en | Clinical trials | HAKARI medical | MTEB medical |
|---|---|---|---|---|---|
| Alambic-S | 68M | 0,322 | 0,400 | 39,3 | 0,361 |
| ettin-reranker-68m | 68M | 0,282 | 0,353 | 36,3 | 0,336 |
| ms-marco-MiniLM-L6-v2 | 23M | 0,230 | 0,254 | 28,3 | 0,271 |
| Qwen3-Reranker-4B (teacher) | 4B | 0,384 | 0,407 | 48,2 | 0,429 |

Fuera del dominio biomédico:

| Benchmark | Alambic-S | ettin-reranker-68m |
|---|---|---|
| NanoBEIR (13 datasets) | 0,680 | 0,695 |
| MTEB(eng, v2), 10 tareas de retrieval | 0,540 | 0,569 |

Velocidad (pares por segundo, entradas de hasta 512 tokens):

| Hardware | Alambic-S |
|---|---|
| Una GPU H100, bf16 | 3.765 |
| CPU, 8 hilos (Intel Xeon Platinum 8468), fp32 | 44,8 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 68M de parámetros (unos 0,3 GB en el repositorio); en fp32 ocupa aproximadamente 0,27 GB de pesos y en bf16 unos 0,14 GB, más memoria para activaciones y batches.
- GPU recomendadas: H100 para máximo throughput (3.765 pares/s en bf16); cualquier GPU consumer moderna (RTX 4090, RTX 3090, etc.) es más que suficiente para el modelo.
- Cabe en cualquier GPU consumer e incluso en CPU: el autor reporta 44,8 pares/s con 8 hilos en un Xeon Platinum 8468 en fp32.
- Opciones de despliegue: sentence-transformers (`CrossEncoder`), transformers (`AutoModelForSequenceClassification`), y el tag `text-embeddings-inference` y `endpoints_compatible` indica compatibilidad con Text Embeddings Inference y endpoints de Hugging Face.
- Latencia y throughput: 3.765 pares/s en H100 bf16 y 44,8 pares/s en CPU fp32 con 8 hilos (entradas de hasta 512 tokens). En CPU, ordenar los candidatos por longitud antes de hacer batching acelera el reranking de 100 candidatos entre 2,4 y 2,9 veces sin cambiar las puntuaciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | bio-en (nDCG@10) | HAKARI medical | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Alambic-S | 68M | hasta 7.999 tokens (entrenado a 1.024) | 0,322 | 39,3 | Apache 2.0 | Hugging Face |
| ettin-reranker-68m | 68M | no disponible | 0,282 | 36,3 | no disponible | Hugging Face |
| ms-marco-MiniLM-L6-v2 | 23M | no disponible | 0,230 | 28,3 | no disponible | Hugging Face |
| Qwen3-Reranker-4B (teacher) | 4B | no disponible | 0,384 | 48,2 | no disponible | Hugging Face |

Alambic-S supera a ettin-reranker-68m (mismo tamaño) y a ms-marco-MiniLM-L6-v2 en los cuatro benchmarks médicos, y se acerca al teacher de 4B con 59 veces menos parámetros. En dominio general, en cambio, queda ligeramente por debajo de ettin-reranker-68m (0,680 frente a 0,695 en NanoBEIR; 0,540 frente a 0,569 en MTEB(eng, v2)).

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas.
- Modelo especializado: en recuperación de dominio general rinde por debajo de un reranker general del mismo tamaño.
- Brecha en razonamiento: la diferencia restante frente a los rerankers grandes se concentra en consultas que requieren razonamiento multi-paso.
- Consultas de entrenamiento sintéticas: las queries de entrenamiento se generaron de forma sintética, lo que puede introducir un sesgo de distribución respecto a consultas reales.
- No es una herramienta de diagnóstico: recupera documentos, no da consejo médico ni sirve como sistema de apoyo a la decisión clínica.
- Riesgo de alucinación: no aplica directamente al ser un reranker, pero su uso aguas arriba de un generador puede propagar errores de ordenación; conviene validar el pipeline completo.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos al biomédico.
- Longitud: aunque acepta hasta 7.999 tokens, fue entrenado con entradas de hasta 1.024; el rendimiento en secuencias mucho más largas no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gwenlake/alambic-s
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Alambic-M: https://huggingface.co/gwenlake/alambic-m
- Alambic-L: https://huggingface.co/gwenlake/alambic-l
- Teacher Qwen3-Reranker-4B: https://huggingface.co/Qwen/Qwen3-Reranker-4B
- Repositorio sentence-transformers: https://github.com/UKPLab/sentence-transformers
- HAKARI leaderboard: https://huggingface.co/spaces/hakari/leaderboard (referencia del benchmark citado)
