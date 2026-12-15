# naiss-se/sv-embed-saga-v2

## Resumen

`naiss-se/sv-embed-saga-v2` es un modelo de embeddings de texto compacto de 404 millones de parámetros, desarrollado por Birger Moëll para la National Academic Infrastructure for Supercomputing in Sweden (NAISS), sobre el trabajo previo de Niclas Hertzberg con `SagaEmbed/saga-embed_v1`. Está especializado en sueco y otras lenguas escandinavas (danés, noruego) además de inglés, y resuelve la necesidad de recuperación semántica de alta calidad en corpus suecos sin depender de APIs externas ni de modelos multilingües de gran tamaño.

Se basa en una arquitectura ModernBERT y aplica Matryoshka Representation Learning (MRL), lo que permite truncar la dimensión nativa de 1024 a 512, 256, 128 o 64 sin reentrenar. Su relevancia actual radica en que ofrece rendimiento competitivo con modelos hasta diez veces más grandes en tareas de recuperación en sueco, con licencia Apache 2.0 y pesos en safetensors y ONNX, lo que facilita su despliegue en infraestructura propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parámetros totales | 394.781.696 (~404,22 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors y ONNX; el autor menciona fp16 en su ejemplo de índice de 44k casos en 43 MB) |
| Idiomas soportados | sv, da, no, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |
| Dimensión de embedding | 1024 nativa, truncable a 512 / 256 / 128 / 64 (Matryoshka) |
| Librería | sentence-transformers |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de ~404 M de parámetros con dimensión de salida nativa de 1024, entrenado con Matryoshka Representation Learning para permitir truncamiento de dimensiones. Según la model card, se entrenó con 214.150 tripletas suecas de recuperación, cross-lingual, STS y clustering que pasaron control de calidad ISO 2859-1 y fueron decontaminadas frente a MTEB Swedish y EuroEval, excluyendo contenido con derechos de autor, datos `JO`/`COURTS` y PII. A esto se suman 250.000 ejemplos de `DDSC/nordic-embedding-training-data`.

El paper asociado describe tres innovaciones: datos sintéticos con control de calidad, entrenamiento Matryoshka con *prompt-dropout* y fusión en el espacio de pesos (*weight-space merging*). El modelo se presenta como la base semántica de la pila de IA sueca de NAISS, junto a los modelos de decisión `sv-decision-qwen35-4b` y `sv-decision-gemma4-31b` y el benchmark `swedish-decision-bench-v1`. El entrenamiento se realizó en un MacBook Pro con chip M5, según indica el autor.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación (pipeline `sentence-similarity`).
- Búsqueda y recuperación de información (RAG) en sueco, danés, noruego e inglés.
- Truncamiento Matryoshka de dimensiones (1024 → 512 → 256 → 128 → 64) para equilibrar precisión y coste de almacenamiento.
- Clustering y deduplicación de corpus suecos.
- Clasificación de pares de texto y minería de negativos duros.
- Detección de entradas fuera de distribución (OOD) como puerta de seguridad antes de invocar un LLM.
- Recuperación de precedentes mediante kNN sobre casos históricos indexados (el autor reporta 44.000 casos en 43 MB a 512 dimensiones en fp16).
- Soporte de prompts por tarea (evaluado con los prompts oficiales de MTEB de cada modelo).
- Compatible con Text Embeddings Inference (TEI) y endpoints de Hugging Face.
- No es un modelo generativo: no realiza tool calling, razonamiento multi-paso ni generación de texto.

## Casos de uso

- RAG soberano en administración pública sueca: indexar documentación municipal, sanitaria o académica con embeddings de 1024 dimensiones (o 512 si se prioriza el coste) y recuperar fragmentos relevantes sin exportar documentos sensibles a APIs externas, gracias a la licencia Apache 2.0 y al despliegue local con TEI o sentence-transformers.
- Enrutamiento de decisiones de coste mínimo: usar el modelo como primera capa de una cascada de decisión, resolviendo por similitud semántica los casos de alta confianza en menos de 10 ms antes de invocar un LLM, según el diseño de tres niveles descrito por NAISS.
- Recuperación de precedentes administrativos (Praxis-kNN): indexar decenas de miles de resoluciones históricas a 512 dimensiones Matryoshka (43 MB en fp16 para 44.000 casos) y votar por kNN en menos de 2 ms para obtener una recomendación preliminar.
- Búsqueda empresarial multilingüe nórdica: consultas en sueco, danés, noruego o inglés sobre un corpus común, aprovechando el entrenamiento cross-lingual con tripletas y el dataset nórdico de DDSC.
- Deduplicación y clustering de corpus: agrupar documentos académicos o registros administrativos por similitud semántica para eliminar duplicados y organizar colecciones, con truncamiento a 256 o 128 dimensiones para reducir memoria.
- Minería de negativos duros para post-entrenamiento: generar pares de contraste mínimo para afinar modelos de decisión o LLMs suecos, tal como describe el autor en el flujo de trabajo de NAISS.
- Filtro OOD previo a LLM: calcular la distancia de una consulta frente a los embeddings del dominio conocido y rechazar o derivar entradas fuera de distribución antes de gastar inferencia en un modelo generativo.
- Clasificación de sentimiento y temas en textos suecos: usar los embeddings como características de entrada para clasificadores ligeros en tareas de moderación o análisis de opinión.

## Benchmarks y rendimiento

Los resultados provienen de `NAISS-SweEmbed v1`, un benchmark interno de 10 tareas en sueco con licencia abierta, evaluado en bf16 sobre NVIDIA H200 con `mteb 2.28.6`. El autor advierte de que `MTEB(swe, v1)` aún no está fusionado en MTEB upstream, por lo que la tabla es interna de NAISS.

| Rango | Modelo | Params | Media 10 tareas | Retrieval (4) | Clustering (2) | Classification (3) | Pair Clf (1) | SweFaq | SweRiksdagQA | SweAcademic | Sentim.v2 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `Qwen/Qwen3-Embedding-8B` | 7.567 M | 86,41 | 89,36 | 67,59 | 91,64 | 96,53 | 78,08 | 86,78 | 75,76 | 95,30 |
| 2 | `Qwen/Qwen3-Embedding-4B` | 4.022 M | 83,79 | 86,11 | 63,94 | 90,04 | 95,48 | 72,79 | 86,01 | 71,79 | 92,16 |
| 3 | `intfloat/multilingual-e5-large-instruct` | 560 M | 82,03 | 85,41 | 61,02 | 87,09 | 95,32 | 75,56 | 81,45 | 64,64 | 97,27 |
| 4 | `naiss-se/sv-embed-saga-v2` | 404 M | 81,62 | 88,28 | 49,23 | 89,70 | 95,53 | 85,56 | 84,67 | no disponible en el extracto | no disponible en el extracto |

Datos adicionales citados en la model card: 91,69 en `WikipediaRetrievalMultilingual` y 94,23 en `NorwegianCourtsBitextMining`. En el benchmark de decisión `SwedishDecisionBench v1`, la fusión de las probabilidades de precedentes del modelo con `sv-decision-qwen35-4b` alcanza 94,69 SDB, 0,0070 ECE y 86,11% Macro-F1, y el kNN de precedentes puro obtiene un 71,6% en el caso ÖNH. La tabla de la model card está truncada en el extracto disponible, por lo que faltan algunas celdas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,8 GB para los 404 M de parámetros, más overhead de activaciones y batch (el tamaño del repositorio es de 2,0 GB, incluyendo ONNX y otros artefactos).
- En cuantización int8 o fp16, el modelo cabe con holgura en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090; también se ejecuta en CPU.
- El autor entrenó el modelo en un MacBook Pro con chip M5, lo que sugiere viabilidad en Apple Silicon.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (TEI), ONNX Runtime, Hugging Face Endpoints; el tag `endpoints_compatible` confirma compatibilidad con endpoints gestionados.
- Latencia: el autor reporta menos de 10 ms para enrutamiento de decisión de alta confianza y menos de 2 ms para kNN de precedentes con 44.000 casos a 512 dimensiones, aunque no se especifica el hardware de esas mediciones.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Media 10 tareas (NAISS-SweEmbed v1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `naiss-se/sv-embed-saga-v2` | 404 M | no disponible | 81,62 | Apache 2.0 | Hugging Face, safetensors y ONNX |
| `intfloat/multilingual-e5-large-instruct` | 560 M | no disponible | 82,03 | MIT (según el modelo original) | Hugging Face |
| `Qwen/Qwen3-Embedding-4B` | 4.022 M | no disponible | 83,79 | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3-Embedding-8B` | 7.567 M | no disponible | 86,41 | Apache 2.0 | Hugging Face |

La comparativa se limita a los datos del benchmark interno de NAISS. En recuperación en sueco, `sv-embed-saga-v2` supera a los tres modelos comparados en la media de las cuatro tareas de retrieval (88,28 frente a 89,36 del 8B, 86,11 del 4B y 85,41 del e5-large), y es el mejor en `SweFaqRetrieval` con 85,56. En clustering queda por detrás (49,23 frente a 61-67 de los demás), lo que sugiere que su ventaja se concentra en recuperación y clasificación.

## Limitaciones y advertencias

- El benchmark `NAISS-SweEmbed v1` es interno y no está fusionado en MTEB upstream; los resultados no son directamente comparables con tablas públicas de MTEB sin verificar la configuración de evaluación.
- El rendimiento en clustering es notablemente inferior al de los modelos comparados (49,23 frente a más de 60), por lo que no es la mejor opción para tareas de agrupamiento.
- Cobertura lingüística limitada a sueco, danés, noruego e inglés; no se ha validado para otras lenguas.
- La longitud de contexto no está documentada en la información disponible; conviene verificar la ventana máxima de ModernBERT antes de indexar documentos largos.
- El modelo es un encoder de embeddings, no un generador: no produce texto ni ejecuta razonamiento o tool calling.
- Aunque la licencia Apache 2.0 permite uso comercial, el entrenamiento excluyó datos con derechos de autor y PII, pero no hay garantía explícita sobre sesgos en los datos sintéticos generados.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de recuperación errónea si el corpus de indexación está fuera de la distribución de entrenamiento; el autor recomienda usar el modelo como filtro OOD.
- El tamaño del repositorio (2,0 GB) incluye artefactos ONNX y el paper; el despliegue debe seleccionar solo los pesos safetensors necesarios.
- Los datos de latencia reportados (menos de 10 ms y menos de 2 ms) no especifican hardware ni tamaño de batch, por lo que deben tomarse como orientativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Modelo base original: https://huggingface.co/SagaEmbed/saga-embed_v1
- Modelo de decisión asociado: https://huggingface.co/naiss-se/sv-decision-qwen35-4b
- Modelo de decisión asociado: https://huggingface.co/naiss-se/sv-decision-gemma4-31b
- Dataset de benchmark de decisión: https://huggingface.co/datasets/naiss-se/swedish-decision-bench-v1
- Dataset SweRiksdagQA: https://huggingface.co/datasets/naiss-se/swe-riksdag-qa-retrieval
- Dataset SweAcademicClustering: https://huggingface.co/datasets/naiss-se/swe-academic-clustering
- Paper (PDF en el repositorio): `paper/paper.pdf`
- Issue de MTEB para `MTEB(swe, v1)`: `mteb#6144` (referenciado en la model card)
