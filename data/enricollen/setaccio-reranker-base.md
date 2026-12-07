# enricollen/setaccio-reranker-base

## Resumen

Setaccio es un reranker cross-encoder monolingue para italiano desarrollado por enricollen. Su funcion es reordenar los candidatos que devuelve un recuperador de primera etapa (BM25, un modelo denso o ambos) en pipelines de busqueda y de generacion aumentada por recuperacion (RAG). Se construye sobre DeepMount00/Italian-ModernBERT-base y se entrena exclusivamente con Nostrano, un dataset de recuperacion generado a partir de textos escritos originalmente en italiano (Wikipedia y legislacion nacional de Normattiva), no traducidos del ingles.

El modelo se destila a partir de un profesor de 8B parametros (Nemotron-3.5-Rerank-8B) mediante destilacion listwise: aprende el ranking completo sobre el pasaje positivo de cada consulta y 10 negativos duros. Con 135,5 millones de parametros, el autor afirma que iguala al mejor reranker multilingue de hasta ~300M en benchmarks publicos de italiano y es 2,3 veces mas rapido que bge-reranker-v2-m3 en CPU.

Es relevante para quien construye RAG o busqueda en italiano y necesita una segunda etapa de reordenacion ligera, desplegable en CPU o en GPU de consumo. El autor advierte explicitamente de que no es estado del arte global: los rerankers de 4 a 13 veces mas grandes siguen por delante, sobre todo en dominios generales y en derecho italiano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder sobre ModernBERT (base: DeepMount00/Italian-ModernBERT-base) |
| Parametros totales | 135.499.009 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens en el modelo base; entrenado y evaluado con truncamiento a 512 tokens |
| Tipos de cuantizacion | no disponible como lista formal; demo en navegador con INT8; inferencia en bf16 recomendada |
| Idiomas soportados | italiano (it) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Setaccio es un cross-encoder clasico: recibe un par (consulta, pasaje) y produce una puntuacion de relevancia, sin prefijo ni instruccion. Se apoya en Italian-ModernBERT-base, una adaptacion al italiano de la arquitectura ModernBERT, que aporta atencion con soporte de contexto largo (hasta 8.192 tokens en el modelo base), aunque el entrenamiento y la evaluacion de Setaccio se realizan con pares truncados a 512 tokens.

El entrenamiento usa solo el dataset Nostrano, compuesto por textos originalmente en italiano (Wikipedia y legislacion de Normattiva). La innovacion principal es la destilacion listwise desde Nemotron-3.5-Rerank-8B: en lugar de aprender etiquetas binarias, el modelo aprende el orden completo que el profesor asigna al pasaje positivo y a 10 negativos duros de cada consulta. El autor no detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Reordenacion de pasajes para una consulta dada (text-ranking), devolviendo puntuaciones que ordenan candidatos de mayor a menor relevancia.
- Cross-encoding de pares (consulta, pasaje) sin instrucciones ni prefijos, integrable con Sentence Transformers y con Transformers.
- Recuperacion de informacion monolingue en italiano, con buen comportamiento en texto legal y en preguntas de razonamiento segun la evaluacion del autor.
- Integracion en pipelines RAG como segunda etapa tras BM25, un modelo denso o una fusion de ambos.
- Compatibilidad con text-embeddings-inference y endpoints compatibles, segun los tags del repositorio.
- No soporta tool calling, agentes, vision ni audio: es un modelo de ranking de texto, no un modelo generativo.

## Casos de uso

- RAG sobre documentacion legal italiana: reordenar los fragmentos recuperados de normativa (por ejemplo, de Normattiva) antes de pasarlos al generador, aprovechando el buen rendimiento declarado en NanoMuPLeR-it y JuriFindIT.
- Busqueda interna en empresas italianas: segunda etapa sobre resultados de BM25 o de un indice denso para mejorar la precision de los primeros puestos sin reindexar todo el corpus.
- Atencion al cliente con base de conocimiento en italiano: seleccionar los articulos mas relevantes de un FAQ o manual antes de que un LLM componga la respuesta.
- Sistemas de preguntas y respuestas sobre Wikipedia en italiano: reordenar pasajes largos (truncados a 512 tokens) en tareas tipo MLDR-it.
- Filtrado de candidatos en pipelines de recuperacion hibrida: combinar BM25 con un embedding denso y usar Setaccio como reordenador final sobre los 50 mejores candidatos.
- Despliegue en CPU o en hardware modesto: al tener 135M parametros y ser 2,3 veces mas rapido que bge-reranker-v2-m3 en CPU, encaja en servicios con presupuesto de computo limitado.
- Evaluacion y experimentacion en investigacion sobre recuperacion en italiano: al ser pequeno y de licencia Apache 2.0, sirve como baseline reproducible en experimentos academicos.

## Benchmarks y rendimiento

Resultados de la model card. Todos los rerankers reordenan los mismos 50 candidatos por consulta (top 100 de BM25 con stemmer italiano y top 100 de bge-m3, fusionados con reciprocal rank fusion). Entrada truncada a 512 tokens, pesos en bf16, metrica nDCG@10 con relevancia binaria.

| Modelo | Parametros | NanoBEIR-it | NanoMuPLeR-it | JuriFindIT | MLDR-it | Media publica | Test A | Test B |
|---|---|---|---|---|---|---|---|---|
| Primera etapa (BM25 + bge-m3) | — | 0,565 | 0,893 | 0,564 | 0,619 | 0,660 | 0,933 | 0,692 |
| Nemotron-3.5-Rerank-1B | 1,6B | 0,651 | 0,983 | 0,712 | 0,584 | 0,733 | 0,980 | 0,914 |
| llama-nemotron-rerank-1b-v2 | 1,2B | 0,637 | 0,977 | 0,710 | no disponible en el fragmento | no disponible | no disponible | no disponible |
| Setaccio-reranker-base | 135M | no disponible en el fragmento | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La tabla de resultados de la model card aparece truncada en la informacion proporcionada: solo se muestran completas las filas de la primera etapa y de Nemotron-3.5-Rerank-1B, y parcialmente la de llama-nemotron-rerank-1b-v2. No se dispone de las cifras exactas de Setaccio en cada benchmark, por lo que no se reproducen aqui. El autor afirma que Setaccio iguala al mejor reranker multilingue de hasta ~300M en la media publica, que en NanoMuPLeR-it solo Nemotron-3.5-Rerank-1B es significativamente mejor y que en Test B (preguntas de razonamiento) empata con el mejor modelo evaluado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en bf16 (135M parametros), en torno a 0,15 GB en INT8 y menos de 1 GB incluyendo overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 y H100 son sobredimensionadas para este modelo, que funciona bien incluso en CPU.
- Cabe en cualquier GPU de consumo actual y en muchos entornos integrados; el autor destaca su velocidad en CPU (2,3 veces mas rapido que bge-reranker-v2-m3).
- Opciones de despliegue: sentence-transformers, Transformers, text-embeddings-inference y endpoints compatibles; el autor publica una demo en navegador con una version cuantizada en INT8.
- Latencia y throughput: no disponibles de forma numerica en la informacion proporcionada; el autor solo indica que bf16 es unas 2,5 veces mas rapido que float32 en GPU con calidad equivalente (diferencia media de nDCG@10 de 0,001).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de evaluacion | Media publica (nDCG@10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Setaccio-reranker-base | 135M | 512 tokens | no disponible en el fragmento | apache-2.0 | Hugging Face |
| Nemotron-3.5-Rerank-1B | 1,6B | 512 tokens | 0,733 | no disponible | Hugging Face |
| llama-nemotron-rerank-1b-v2 | 1,2B | 512 tokens | no disponible | no disponible | Hugging Face |
| bge-reranker-v2-m3 | no disponible | 512 tokens | no disponible | no disponible | Hugging Face |

Segun el autor, Setaccio iguala al mejor reranker multilingue de hasta ~300M en la media publica de italiano y es 2,3 veces mas rapido que bge-reranker-v2-m3 en CPU; los rerankers de 4 a 13 veces mas grandes siguen por delante, especialmente en NanoBEIR-it y JuriFindIT. No se dispone de las cifras completas de Setaccio ni de bge-reranker-v2-m3 en la informacion proporcionada.

## Limitaciones y advertencias

- No es estado del arte global: los rerankers de 4 a 13 veces mas grandes obtienen mejores resultados, sobre todo en dominios generales (NanoBEIR-it) y en derecho italiano (JuriFindIT).
- Monolingue en italiano: no se ha entrenado ni evaluado para otros idiomas.
- Entrenado y evaluado con pares truncados a 512 tokens; aunque el modelo base admite 8.192, las entradas mas largas no estan probadas. Se recomiendan pasajes de hasta ~400 palabras.
- Las puntuaciones solo sirven para ordenar pasajes de una misma consulta; no son probabilidades calibradas y no deben usarse con un umbral fijo entre consultas sin validarlo sobre los datos propios.
- Riesgo de sesgo y de alucinacion heredado de los datos de entrenamiento (Wikipedia y legislacion italiana) y del profesor de destilacion; no se documentan analisis de sesgo en la informacion disponible.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar las condiciones de los datos de origen (Normattiva, Wikipedia) y del modelo base.
- La demo en navegador usa una version cuantizada en INT8, por lo que sus puntuaciones pueden diferir del checkpoint original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enricollen/setaccio-reranker-base
- Dataset Nostrano: https://huggingface.co/datasets/enricollen/nostrano
- Modelo base: https://huggingface.co/DeepMount00/Italian-ModernBERT-base
- Profesor de destilacion: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-BF16
- Demo en navegador: https://huggingface.co/spaces/enricollen/Setaccio-demo
- bge-m3 (recuperador de primera etapa en la evaluacion): https://huggingface.co/BAAI/bge-m3
