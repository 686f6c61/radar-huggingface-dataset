# iamaber/banglatok-embed-base

## Resumen

`iamaber/banglatok-embed-base` es un modelo de embeddings de recuperación de 106,8 millones de parámetros, desarrollado por el usuario iamaber, especializado en búsqueda semántica y recuperación de información en bengalí (Bangla), Banglish (bengalí romanizado), inglés y texto code-mixed. Se publica como un encoder RoBERTa de 12 capas y 768 dimensiones de ocultación, entrenado mediante destilación de conocimiento y orientado a pipelines de RAG, búsqueda híbrida y recuperación cross-script.

Su principal innovación es el uso del tokenizador `banglatok bn-bpe-28k` (27.760 tokens) en lugar del vocabulario de 250.000 tokens de XLM-R, lo que reduce los parámetros de embedding de 256M a 21,3M y deja el modelo completo en 427 MB en disco: 5,3 veces más pequeño y 2,3 veces más rápido en GPU que `BAAI/bge-m3` (567M parámetros, 2,27 GB). El modelo está diseñado para resolver un problema concreto y poco cubierto: la recuperación entre consultas en Banglish o bengalí romanizado y pasajes en bengalí nativo, un escenario frecuente en usuarios de Bangladesh y en corpus code-mixed.

La ficha se basa en la información pública disponible en Hugging Face y en la model card del autor; los resultados de benchmarks son los declarados por el propio autor y no están verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder RoBERTa (12 capas, 768 de dimensión oculta, 12 cabezas de atención) |
| Parametros totales | 106.783.488 (106,8M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el tamaño de 427 MB sugiere fp32/fp16, dato no confirmado) |
| Idiomas soportados | Bengalí (bn), inglés (en), Banglish / bengalí romanizado y texto code-mixed |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (librería sentence-transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer tipo RoBERTa de 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, con 106,8M de parámetros totales. Emplea el tokenizador `banglatok bn-bpe-28k` de 27.760 tokens, que sustituye al vocabulario de 250k de XLM-R y reduce drásticamente el tamaño de la matriz de embeddings (de 256M a 21,3M de parámetros). El checkpoint se denomina `hc07-r2-soup-3way`, lo que sugiere una fusión de tres checkpoints, aunque el detalle del procedimiento no está documentado en la información disponible.

El entrenamiento se basa en destilación de conocimiento, según las etiquetas del modelo, y utiliza datasets de recuperación multilingüe e índicos: MIRACL, Mr. TyDi, SWIM-IR monolingüe, TyDi QA, Dakshina, Belebele, IndicQA y WANDS. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO (poco habituales en modelos de embeddings). Tampoco se detallan innovaciones como atención lineal o decodificación especulativa, que no aplican a un encoder de recuperación.

## Capacidades

- Generación de embeddings de frases y pasajes para similitud semántica y recuperación (pipeline `sentence-similarity` y `feature-extraction`).
- Recuperación cross-script: consultas en Banglish o bengalí romanizado contra pasajes en bengalí nativo, y viceversa.
- Búsqueda semántica densa y búsqueda híbrida combinada con BM25 (el autor reporta mejoras con ponderación BM25 w=0.10).
- Soporte para RAG (retrieval-augmented generation) y pipelines de búsqueda semántica.
- Manejo de texto code-mixed bengalí-inglés.
- Capacidad zero-shot en inglés para dominios de comercio electrónico (evaluado en WANDS-en).
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.

## Casos de uso

- Búsqueda semántica en bengalí para sitios de noticias y portales locales: el modelo indexa artículos en bengalí nativo y permite consultas tanto en escritura bengalí como en Banglish, cubriendo el comportamiento real de usuarios que escriben con teclado latino.
- RAG sobre documentación en bengalí: integrado como retriever en un pipeline RAG, recupera pasajes relevantes de corpus bengalíes (por ejemplo, MIRACL-bn con 297k documentos) para alimentar a un LLM generador.
- Atención al cliente en Bangladesh: recuperación de respuestas de una base de conocimiento cuando el usuario escribe en bengalí romanizado o mezcla inglés y bengalí, un patrón habitual en chats de soporte.
- Búsqueda híbrida en comercio electrónico: combinación de BM25 y embeddings densos para consultas de productos en bengalí e inglés; el autor reporta nDCG@10 de 64,84 en denso y 69,85 en híbrido sobre WANDS-en.
- Normalización y búsqueda cross-script en corpus de investigación: alinear transcripciones romanizadas (Dakshina, BanglaTLit) con texto bengalí nativo para tareas de recuperación y minería de datos lingüísticos.
- Deduplicación y clustering de documentos multilingües: usar los embeddings para agrupar documentos bengalíes e ingleses por similitud semántica en pipelines de curación de datos.
- Sistemas de preguntas y respuestas extractivas: recuperar pasajes de IndicQA-bn o Belebele-bn antes de un lector extractivo, aprovechando el rendimiento reportado en nDCG@10 (83,91 en IndicQA-bn denso; 90,10 con híbrido BM25).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Dataset | Métrica | Denso | Híbrido BM25 (w=0.10) |
|---|---|---|---|
| BanglaTLit-bn-test (Banglish a Bangla) | nDCG@10 | 99,21 | no disponible |
| BanglaTLit-bn-test | Recall@10 | 99,56 | no disponible |
| BanglaTLit-bn-test | MRR@10 | 99,09 | no disponible |
| Dakshina-bn-test (Banglish a Bangla) | nDCG@10 | 99,71 | no disponible |
| Dakshina-bn-test | Recall@10 | 99,88 | no disponible |
| Dakshina-bn-test | MRR@10 | 99,66 | no disponible |
| Belebele-bn-Latn (romanizado a Bangla) | nDCG@10 | 77,35 | no disponible |
| Belebele-bn-Latn | Recall@10 | 88,44 | no disponible |
| Belebele-bn-Latn | MRR@10 | 73,80 | no disponible |
| Belebele-bn (Bangla nativo) | nDCG@10 | 88,20 | 90,06 |
| IndicQA-bn-eval (Bangla nativo) | nDCG@10 | 83,91 | 90,10 |
| MIRACL-bn-dev (297k docs) | nDCG@10 | 77,80 | 78,70 |
| WANDS-en (zero-shot, 43k docs) | nDCG@10 | 64,84 | 69,85 |

El autor afirma en la model card que el modelo obtiene el doble de nDCG@10 que `BAAI/bge-m3` en bengalí romanizado (`belebele-bn-latn`) y que lo supera en los tres pilares de recuperación cuando se combina con BM25 con filtro por script. No se proporcionan en la información disponible los números concretos de `bge-m3` ni de otros modelos comparados.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo ocupa 427 MB en disco; en fp32 serían aproximadamente 0,4 GB de pesos, y en fp16 unos 0,2 GB. Con overhead de activaciones, cabe holgadamente en cualquier GPU con 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100, H100 o L4 son válidas pero sobredimensionadas para un encoder de 107M. El autor indica que es 2,3 veces más rápido en GPU que `BAAI/bge-m3`.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: sentence-transformers (librería nativa), Text Embeddings Inference (TEI, etiqueta `text-embeddings-inference`), endpoints compatibles de Hugging Face; no se mencionan GGUF, llama.cpp ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles. El único dato indirecto es la afirmación del autor de ser 2,3 veces más rápido en GPU que `BAAI/bge-m3`.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño en disco | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| iamaber/banglatok-embed-base | 106,8M | 427 MB | no disponible | bn, en, Banglish | CC BY-SA 4.0 | Hugging Face |
| BAAI/bge-m3 | 567M | 2,27 GB | no disponible | multilingüe (100+) | MIT (según información pública) | Hugging Face |
| multilingual-e5-base | ~278M | no disponible | no disponible | multilingüe | MIT (según información pública) | Hugging Face |
| multilingual-e5-large | ~560M | no disponible | no disponible | multilingüe | MIT (según información pública) | Hugging Face |

El autor compara explícitamente su modelo con `BAAI/bge-m3`, `multilingual-e5-base` y `multilingual-e5-large` en un gráfico de benchmarks incluido en la model card, aunque los valores numéricos de esos tres modelos no se detallan en la información disponible. La ventaja declarada de `banglatok-embed-base` es su tamaño (5,3 veces menor que `bge-m3`) y su especialización en bengalí romanizado y code-mixed. La contrapartida es una cobertura multilingüe mucho más limitada (solo bn y en) frente a los modelos multilingües generales.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible. Al estar entrenado principalmente con datasets de recuperación bengalí e índicos, puede presentar sesgos hacia dominios y estilos presentes en esos corpus (Wikipedia, QA, comercio electrónico en inglés).
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir falsos positivos en recuperación cuando las consultas son ambiguas o cuando el dominio difiere del de entrenamiento.
- Limitaciones de contexto o idioma: la longitud máxima de secuencia no está documentada; el soporte multilingüe se limita a bengalí e inglés, por lo que no es adecuado para otros idiomas. El rendimiento en bengalí romanizado (77,35 nDCG@10 en Belebele-bn-Latn) es notablemente inferior al de Banglish en datasets de transcripción (99,21-99,71), lo que sugiere que la tarea de romanización a bengalí nativo sigue siendo más difícil.
- Restricciones de licencia: CC BY-SA 4.0 exige atribución y compartir bajo la misma licencia las obras derivadas; para uso comercial conviene revisar las implicaciones de la cláusula ShareAlike antes de integrarlo en productos propietarios.
- Caveats para producción: los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente; el modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica una validación comunitaria nula. La fecha de creación indicada en el Hub (2026-12-19) es posterior a la fecha de redacción de esta ficha y debe tratarse con cautela. El checkpoint `hc07-r2-soup-3way` sugiere una fusión de modelos cuyo procedimiento no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/iamaber/banglatok-embed-base
- Tokenizador banglatok bn-bpe-28k: https://huggingface.co/iamaber/banglatok-bn-bpe-28k
- Repositorio GitHub: https://github.com/iamaber/bangla-embeddings
- Repositorio banglatok: https://github.com/iamaber/banglatok
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Datasets citados: miracl/miracl, castorini/mr-tydi, nthakur/swim-ir-monolingual, google-research-datasets/tydiqa, google-research-datasets/dakshina, facebook/belebele, ai4bharat/IndicQA, wayfair/WANDS, farhanishmam/BanglaTLit (todos en Hugging Face).
