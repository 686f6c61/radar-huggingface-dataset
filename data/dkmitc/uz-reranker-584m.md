# Dkmitc/uz-reranker-584m

## Resumen

uz-reranker-584m es un cross-encoder de reordenamiento (reranker) multilingue de 584 millones de parametros, desarrollado por Dkmitc como parte del Uzbek Retrieval Suite. Su proposito es puntuar pares `(consulta, documento)` para mejorar la precision en etapas de reordenamiento dentro de pipelines de busqueda y RAG, cubriendo uzbeko (alfabetos latino y cirilico), karakalpak (latino y cirilico), ruso e ingles.

Parte del modelo base BAAI/bge-reranker-v2-m3 (XLM-RoBERTa Large de 24 capas y 1.024 de dimension oculta) y le anade 16.000 subtokens especificos de uzbeko en latino y cirilico, ampliando el vocabulario hasta 266.002 tokens. Mantiene la ventana de contexto de 8.192 tokens del modelo original y devuelve un unico logit de relevancia por par, sin plantilla de chat ni envoltorio de prompt.

Es relevante porque cubre un nicho poco atendido: el reordenamiento de recuperacion en lenguas turquicas de Asia Central, donde los rerankers genericos rinden peor. Segun la evaluacion del autor, supera a BAAI/bge-reranker-v2-m3 en 11 de 14 conjuntos de pruebas y obtiene 92,0 de nDCG@10 en recuperacion cruzada en uzbeko, con un rendimiento por GPU muy superior al de rerankers generativos de 4B y 8B parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa Large (`XLMRobertaForSequenceClassification`), 24 capas, hidden size 1.024 |
| Parametros totales | 584,1 M (584.139.777) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; el autor no documenta cuantizaciones GGUF/INT8) |
| Idiomas soportados | uzbeko (latino y cirilico), karakalpak (latino y cirilico), ruso, ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (1,17 GB en bfloat16) |
| Vocabulario | 266.002 tokens (250.002 base + 16.000 subtokens de uzbeko latino y cirilico) |
| Salida | Un unico logit de relevancia (mayor = mas relevante) |
| Formato de prompt | Ninguno: se pasan pares `(query, document)` en bruto |
| Modelo base | BAAI/bge-reranker-v2-m3 (Apache 2.0) |
| Libreria | sentence-transformers |
| Pipeline | text-ranking |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en XLM-RoBERTa Large (`XLMRobertaForSequenceClassification`) con 24 capas y dimension oculta de 1.024. A diferencia de un bi-encoder, procesa conjuntamente consulta y documento en una sola pasada y emite un logit escalar de relevancia, lo que permite modelar interacciones token a token entre ambos textos. Se inicializa desde BAAI/bge-reranker-v2-m3 y amplia el tokenizador con 16.000 subtokens de uzbeko en alfabeto latino y cirilico, alcanzando un vocabulario de 266.002 tokens.

La model card menciona maestros de destilacion (distillation teachers) entre los que figura Qwen/Qwen..., aunque el texto disponible se corta y no permite detallar la lista completa ni el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal; la innovacion principal es la extension del vocabulario para lenguas turquicas y el mantenimiento del contexto de 8.192 tokens del modelo base.

## Capacidades

- Reordenamiento de pares `(consulta, documento)` mediante un cross-encoder que devuelve un logit de relevancia.
- Recuperacion multilingue en uzbeko (latino y cirilico), karakalpak (latino y cirilico), ruso e ingles, incluyendo recuperacion cruzada entre idiomas.
- Manejo de documentos largos de hasta 8.192 tokens, con buen rendimiento declarado en documentos de 1k a 8k tokens.
- Integracion directa con sentence-transformers (`CrossEncoder`) y con Transformers (`AutoModelForSequenceClassification`).
- Compatible con el endpoint `/v1/rerank` de vLLM (con `use_activation: false` para obtener logits en bruto).
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso ni agentes.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Reordenamiento en pipelines RAG para uzbeko y karakalpak: tras una recuperacion inicial con un bi-encoder como Dkmitc/uz-embedder-568m, el cross-encoder puntua los candidatos y reordena el top-k antes de pasarlo al generador, mejorando la precision en consultas en lenguas turquicas.
- Busqueda empresarial multilingue en Asia Central: en organizaciones con documentacion en uzbeko, ruso e ingles, el modelo puntua resultados de forma uniforme sin necesidad de rerankers separados por idioma.
- Recuperacion cruzada ruso-uzbeko y ingles-uzbeko: gracias a los subtokens anadidos y al entrenamiento multilingue, puede ordenar documentos en un idioma para consultas en otro, util en corpus bilingues.
- Atencion al cliente con base de conocimiento: reordenar articulos de ayuda y FAQ antes de que un LLM componga la respuesta, reduciendo alucinaciones al priorizar fragmentos relevantes.
- Busqueda legal o administrativa con documentos largos: la ventana de 8.192 tokens permite puntuar contratos, normativas o expedientes extensos sin trocearlos agresivamente.
- Sistemas de recomendacion de contenido textual: puntuar noticias, articulos o publicaciones frente a una consulta o perfil de usuario en tiempo casi real, aprovechando su mayor rendimiento por GPU frente a rerankers generativos.
- Filtrado de candidatos en motores de busqueda internos: como segunda etapa sobre el top-30 o top-50 de un retriever denso o BM25, con latencia baja gracias a sus 584M de parametros.

## Benchmarks y rendimiento

Resultados declarados por el autor (nDCG@10 en %, mismos pools de candidatos de BAAI/bge-m3, 1x NVIDIA B200, 14 benchmarks publicos):

| Modelo | BEIR ingles (5) | MIRACL ruso | Uzbeko cruzado (8) | Media (14) |
|---|---:|---:|---:|---:|
| BAAI/bge-m3 (dense) | 40,8 | 70,3 | 89,2 | 70,5 |
| BAAI/bge-reranker-v2-m3 | 42,7 | 76,3 | 86,6 | 70,2 |
| Qwen/Qwen3-Reranker-4B | 52,5 | 78,1 | 88,2 | 74,7 |
| Qwen/Qwen3-Reranker-8B | 53,7 | 80,0 | 87,1 | 74,7 |
| uz-reranker-584m | 44,6 | 74,9 | 92,0 | 73,8 |

Resultados individuales declarados en el model-index del Hub (no verificados):

| Dataset | Metrica | Valor |
|---|---|---:|
| BEIR SciFact (test) | nDCG@10 | 73,5 |
| MIRACL ruso (dev) | nDCG@10 | 74,9 |

Datos adicionales del autor: gana 11 de 14 conjuntos frente a BAAI/bge-reranker-v2-m3 y supera a Qwen3-Reranker-4B y 8B en recuperacion cruzada en uzbeko. En documentos de 1k a 8k tokens (MIRACL y SciFact) obtiene entre 92,1 y 97,1 de nDCG@10 con un rendimiento 7,3 veces mayor que Qwen3-Reranker-8B (193 frente a 26 documentos por segundo en 1x B200). Los benchmarks cubiertos son BEIR ingles (ArguAna, FiQA, NFCorpus, SCIDOCS, SciFact, top-50), MIRACL ruso (top-30) y 8 conjuntos cruzados en uzbeko (Belebele RU-UZ, NTREX EN/RU-UZ, Tatoeba UZ-EN, top-30).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en bfloat16 para los pesos; con activaciones y lotes pequenos, entre 2 y 4 GB, y mas si se procesan pares de hasta 8.192 tokens con lotes grandes.
- GPU recomendadas: NVIDIA A100, H100 o B200 para produccion de alto rendimiento; el autor reporta mediciones en 1x B200.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3070, RTX 4060 Ti, RTX 4090) en bfloat16 o float16; en GPUs sin bfloat16 nativo puede usarse float16.
- Opciones de despliegue: sentence-transformers (`CrossEncoder`), Transformers, vLLM (`vllm serve ... --runner pooling --dtype bfloat16 --max-model-len 8192`) y text-embeddings-inference (etiqueta `text-embeddings-inference`).
- Latencia y throughput estimados: 193 documentos por segundo en 1x B200 segun el autor; no se publican cifras para otras GPU.
- Requisito tecnico: usar el tokenizador rapido (`AutoTokenizer.from_pretrained(...)` con `tokenizer.json`), donde residen los 16.000 subtokens de uzbeko anadidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BEIR ingles | MIRACL ruso | Uzbeko cruzado | Licencia |
|---|---:|---:|---:|---:|---:|---|
| uz-reranker-584m | 584 M | 8.192 | 44,6 | 74,9 | 92,0 | MIT |
| BAAI/bge-reranker-v2-m3 | ~568 M | 8.192 | 42,7 | 76,3 | 86,6 | Apache 2.0 |
| Qwen/Qwen3-Reranker-4B | 4 B | no disponible | 52,5 | 78,1 | 88,2 | no disponible |
| Qwen/Qwen3-Reranker-8B | 8 B | no disponible | 53,7 | 80,0 | 87,1 | no disponible |

uz-reranker-584m sacrifica unos 9 puntos en BEIR ingles frente a los rerankers generativos de 4B y 8B, pero ofrece un rendimiento entre 1,9 y 7,4 veces mayor y mejores resultados en recuperacion cruzada en uzbeko. Frente a su modelo base, mejora en uzbeko y en BEIR ingles, con una ligera perdida en MIRACL ruso.

## Limitaciones y advertencias

- En BEIR ingles rinde peor que rerankers generativos de 4B y 8B (unos 9 puntos por debajo), por lo que para cargas puramente en ingles puede no ser la mejor opcion.
- Requiere el tokenizador rapido (`tokenizer.json`); con el tokenizador lento se pierden los 16.000 subtokens de uzbeko anadidos.
- Se recomienda usar logits en bruto (`activation_fn=torch.nn.Identity()` en `CrossEncoder` o `use_activation: false` en vLLM) para evitar la saturacion de la sigmoide.
- La model card no documenta sesgos conocidos, riesgo de alucinacion (es un modelo discriminativo, no generativo) ni detalles del dataset de entrenamiento.
- La cobertura linguistica se limita a uzbeko, karakalpak, ruso e ingles; otros idiomas no estan garantizados.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false` en el model-index).
- La licencia MIT es permisiva para uso comercial, pero el modelo base BAAI/bge-reranker-v2-m3 es Apache 2.0; conviene conservar las atribuciones.
- El modelo tiene muy pocas descargas y likes en el Hub, por lo que no existe validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/Dkmitc/uz-reranker-584m
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Retriever companero: https://huggingface.co/Dkmitc/uz-embedder-568m
- Bi-encoder BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- Qwen3-Reranker-4B: https://huggingface.co/Qwen/Qwen3-Reranker-4B
- Qwen3-Reranker-8B: https://huggingface.co/Qwen/Qwen3-Reranker-8B
