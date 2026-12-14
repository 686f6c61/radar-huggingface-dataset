# naiss-se/nordic-saga-large

## Resumen

`naiss-se/nordic-saga-large` es un modelo de embeddings de texto de 4.021.774.336 parámetros (4,0B) especializado en las tres lenguas escandinavas continentales (sueco, danés y noruego), además de inglés y multilingüe. Lo desarrolla NAISS (National Academic Infrastructure for Supercomputing in Sweden) y se construye mediante un fine-tuning contrastivo Matryoshka de parámetros completos en `bf16` sobre `Qwen/Qwen3-Embedding-4B`, seguido de un merging lineal en el espacio de pesos con $\alpha = 0.35$.

El modelo resuelve el problema de la baja calidad de recuperación semántica en lenguas nórdicas de recursos medios: partiendo de un backbone Qwen3 de 4B, mejora al modelo base en las tres lenguas escandinavas y se posiciona como el mejor modelo abierto de ≤4B en el benchmark sueco interno `NAISS-SweEmbed v1` (10 tareas). Su relevancia actual radica en que ofrece embeddings de calidad estado del arte en nórdico con licencia Apache 2.0 y pesos en safetensors, lo que facilita su despliegue en producción.

La arquitectura subyacente es un transformer denso de Qwen3 en su variante de embeddings, con soporte de representaciones Matryoshka (dimensiones truncables) y prompts de instrucción oficiales de Qwen3-Embedding. El contexto y la dimensionalidad de salida no se detallan en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-Embedding-4B) con fine-tuning contrastivo Matryoshka |
| Parametros totales | 4.021.774.336 (4,0B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16; safetensors) |
| Idiomas soportados | sv, da, no, en, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería sentence-transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-Embedding-4B` (Apache 2.0), un backbone transformer denso de 4,0B parámetros. Sobre él se aplica un fine-tuning contrastivo Matryoshka de parámetros completos en `bf16`, ejecutado en el clúster Berzelius con GPUs NVIDIA H200. Posteriormente se realiza un merging lineal en el espacio de pesos con coeficiente $\alpha = 0.35$, técnica que combina los pesos ajustados con los del modelo base para preservar capacidades generales y evitar olvido catastrófico.

Los datos de entrenamiento son exclusivamente de licencia abierta, dominio público nórdico (CC0) o sintéticos generados por modelos abiertos. La composición incluye 214k tripletas sintéticas suecas con control de calidad ISO 2859-1 de 7 puertas, 117k tripletas sintéticas danesas y noruegas, los datasets `NorskHelsenett/nordic-embedding-training-data-v3` y `thivy/nordic-embedding-training-data-v4`, y replay de `MIRACL`/`AllNLI` para preservar inglés y capacidades generales. Se excluyeron libros y archivos de noticias con copyright, sentencias judiciales suecas (`COURTS`), decisiones del JO (`jo_tillsyn`), datos personales y todos los conjuntos de evaluación de MTEB/EuroEval, con descontaminación por hash exacto y 13-gramas previa al entrenamiento.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación (pipeline `sentence-similarity`).
- Recuperación de pasajes (retrieval) en sueco, danés, noruego, inglés y multilingüe.
- Clustering y clasificación de textos nórdicos.
- Pair classification (similitud entre pares de frases).
- Representaciones Matryoshka: permite truncar la dimensionalidad del embedding para reducir coste de almacenamiento e inferencia.
- Soporte de prompts de instrucción oficiales de Qwen3-Embedding para consultas asimétricas (query/passage).
- Compatible con Text Embeddings Inference (TEI) y endpoints de Hugging Face (`text-embeddings-inference`, `endpoints_compatible`).
- Capacidades multilingües más allá del nórdico, preservadas mediante replay de MIRACL/AllNLI.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Búsqueda semántica en sitios públicos nórdicos: indexar documentación administrativa sueca, danesa o noruega y recuperar pasajes relevantes ante consultas en lenguaje natural, aprovechando la mejora en `SweFaqRetrieval` (+2,34) y `SweRiksdagQARetrieval` (+0,91).
- Atención al cliente multilingüe: construir un sistema RAG que recupere respuestas de bases de conocimiento en sueco, danés y noruego con un único modelo, evitando mantener tres índices separados.
- Deduplicación y clustering de corpus: agrupar noticias, informes o tickets de soporte por similitud semántica usando las dimensiones truncadas de Matryoshka para abaratar el almacenamiento.
- Clasificación de documentos: asignar categorías temáticas a textos nórdicos mediante embeddings y un clasificador ligero encima, apoyándose en la puntuación de Classification (90,27 en el suite sueco).
- Búsqueda jurídica y parlamentaria: recuperar actas y textos legislativos (excluyendo los conjuntos de `COURTS` del entrenamiento) con alta precisión en recuperación (`SweRiksdagQARetrieval` 86,92).
- Sistemas de recomendación de contenido: calcular similitud entre artículos, vídeos o productos descritos en lenguas nórdicas para generar recomendaciones.
- Detección de duplicados y near-duplicates en pipelines de ingesta de datos: usar pair classification (95,55) para filtrar contenido repetido antes de indexar.

## Benchmarks y rendimiento

Resultados internos en `bf16` sobre NVIDIA H200 (`mteb 2.28.6`, prompts oficiales de Qwen3-Embedding). El suite sueco `NAISS-SweEmbed v1` (10 tareas) está pendiente de merge upstream (`mteb#6144`); el danés (8 tareas) y el noruego (13 tareas) provienen de `MTEB(Scandinavian, v1)`.

| Modelo | Base | Params | Pan-Nordic Macro | Sueco (10) | Danés (8) | Noruego (13) |
|---|---|---|---|---|---|---|
| `naiss-se/nordic-saga-large` | Qwen3-Embedding-4B | 4,0B | **76,11** (+0,13) | **83,92** (+0,13) | **76,97** (+0,22) | **67,45** (+0,05) |
| `Qwen/Qwen3-Embedding-4B` | Base | 4,0B | 75,98 | 83,79 | 76,75 | 67,40 |

Desglose por categoría en sueco (`NAISS-SweEmbed v1`): Retrieval 86,00; Clustering 64,41 (+0,47); Classification 90,27 (+0,23); Pair Classification 95,55 (+0,07). Destacan `SNLRetrieval` (NO) 96,51, `NorwegianCourtsBitextMining` 93,71 y `TV2Nordretrieval` (DA) 92,89. En `SweRiksdagQARetrieval` alcanza 86,92, superando a `Qwen3-Embedding-8B` (86,78), el doble de grande.

## Requisitos de hardware

- VRAM estimada: en `bf16` los 4,0B parámetros ocupan aproximadamente 8 GB de pesos; con overhead de activaciones y batch, se recomienda entre 12 y 16 GB de VRAM para inferencia cómoda.
- GPU recomendadas: NVIDIA H200 (usada en el entrenamiento y evaluación), H100, A100 40/80 GB para producción de alto throughput.
- Cabe en GPU de consumo: sí, en tarjetas con ≥12 GB (RTX 4090, RTX 4080, RTX 3090) en `bf16`; en cuantización de 8 bits cabría en GPUs de 8 GB, aunque el autor no publica cuantizaciones oficiales.
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TEI), endpoints de Hugging Face (`endpoints_compatible`); no se documentan despliegues vLLM, llama.cpp u Ollama para este modelo de embeddings.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Pan-Nordic Macro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `naiss-se/nordic-saga-large` | 4,0B | no disponible | 76,11 | apache-2.0 | Hugging Face |
| `Qwen/Qwen3-Embedding-4B` | 4,0B | no disponible | 75,98 | apache-2.0 | Hugging Face |
| `Qwen/Qwen3-Embedding-8B` | 8,0B | no disponible | no disponible (86,78 en `SweRiksdagQARetrieval`) | apache-2.0 | Hugging Face |
| `naiss-se/nordic-embed-saga-v2` | 404M | no disponible | no disponible | apache-2.0 | Hugging Face |

El modelo supera a su base en las tres lenguas escandinavas con un coste de parámetros idéntico. Frente a `Qwen3-Embedding-8B`, ofrece mejor resultado en la tarea de recuperación parlamentaria sueca con la mitad de parámetros. La variante compacta de 404M de la misma familia es la alternativa si el presupuesto de cómputo es limitado.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento; solo genera embeddings.
- El benchmark sueco `NAISS-SweEmbed v1` es interno y está pendiente de merge upstream en `mteb` (`mteb#6144`); los resultados no son directamente comparables con el leaderboard público de MTEB.
- Las mejoras sobre el base son modestas (+0,13 macro pan-nórdico, +0,05 en noruego); en noruego la ganancia es marginal y podría no justificar el cambio en todos los casos.
- Riesgo de sesgo heredado del backbone Qwen3 y de los datos sintéticos generados por modelos abiertos.
- Aunque se descontaminó con hash exacto y 13-gramas, existe riesgo residual de solapamiento con conjuntos de evaluación.
- El contexto máximo y la dimensionalidad de salida no están documentados en la información disponible; conviene verificarlos antes de desplegar.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las licencias de los datasets de entrenamiento enlazados para cumplimiento estricto.
- El modelo se creó y actualizó el 2026-12-14 con 0 descargas y 0 likes, por lo que carece de validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/nordic-saga-large
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Variante compacta: https://huggingface.co/naiss-se/nordic-embed-saga-v2
- Variante compacta sueca: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Variante frontier 27B: https://huggingface.co/naiss-se/global-saga
- Dataset de entrenamiento nórdico v3: https://huggingface.co/datasets/NorskHelsenett/nordic-embedding-training-data-v3
- Dataset de entrenamiento nórdico v4: https://huggingface.co/datasets/thivy/nordic-embedding-training-data-v4
- Pull request de MTEB para el suite sueco: `mteb#6144` (pendiente de merge)
