# finvector/mistral_lora_edgartools2026_tri_merged

## Resumen

`finvector/mistral_lora_edgartools2026_tri_merged` es un modelo de embeddings de texto derivado de Mistral 7B, publicado por el usuario finvector en Hugging Face. Por su nomenclatura y por el `model-index` de la model card, se trata de un ajuste fino con LoRA sobre la base de `e5-mistral-7b-instruct` (o una variante muy cercana), con fusion de tres adaptadores ("tri_merged"), orientado a la tarea de extraccion de caracteristicas (`feature-extraction`) y pensado para su uso con `sentence-transformers` y TEI (Text Embeddings Inference).

El modelo resuelve el problema de generar representaciones vectoriales densas de calidad para busqueda semantica, recuperacion aumentada (RAG) y clasificacion de texto, aprovechando la ventana de contexto larga caracteristica de la familia Mistral. Con 7.110.660.096 parametros (aproximadamente 7,1 mil millones) y un repositorio de 14,2 GB en `safetensors`, es relevante para equipos que necesitan un encoder de alto rendimiento con licencia MIT y compatibilidad con el ecosistema `transformers`/`sentence-transformers`.

No obstante, conviene senalar que el modelo tiene 0 descargas y 0 likes en el momento de la consulta, no incluye una model card descriptiva mas alla de los metadatos de MTEB, y los resultados publicados corresponden aparentemente a la evaluacion de la base `e5-mistral-7b-instruct` mas que a una validacion independiente del ajuste. Debe tratarse, por tanto, como un artefacto experimental sin validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Mistral 7B (uso como encoder de embeddings) |
| Parametros totales | 7.110.660.096 (~7,1 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la base Mistral 7B soporta hasta 32k tokens, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos `safetensors` en precision completa; no se listan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (segun metadatos del Hub) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Libreria | sentence-transformers |
| Pipeline | feature-extraction |
| Tamano del repositorio | 14,2 GB |
| Compatibilidad | text-embeddings-inference, endpoints_compatible |
| Fecha de creacion | 2026-12-31 |
| Fecha de actualizacion | 2026-12-31 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Mistral 7B, reutilizado como modelo de embeddings mediante pooling sobre las representaciones del ultimo token o de la secuencia (el detalle exacto de pooling no se especifica en la informacion disponible). El nombre del repositorio indica un ajuste con LoRA seguido de una fusion de tres adaptadores ("tri_merged"), probablemente entrenados sobre un dataset interno relacionado con "edgartools" (herramientas de analisis de documentos financieros de la SEC). No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

Las innovaciones tecnicas destacables se limitan a las heredadas de la base `e5-mistral-7b-instruct`: uso de instrucciones prefijadas para tareas de embedding, soporte de contexto largo y entrenamiento con datos sinteticos de recuperacion. No hay evidencia en la informacion proporcionada de tecnicas adicionales como decodificacion especulativa, attention lineal o arquitecturas hibridas. La fusion de adaptadores LoRA es el unico elemento diferencial respecto a la base, pero no se aportan hiperparametros, rangos ni detalles del procedimiento de merge.

## Capacidades

- Generacion de embeddings densos de texto para similitud semantica y recuperacion.
- Extraccion de caracteristicas (`feature-extraction`) compatible con `sentence-transformers` y TEI.
- Soporte de instrucciones de tarea (herencia de e5-mistral-7b-instruct) para prefijos como "query:" o "passage:".
- Capacidad multilingue limitada: los metadatos declaran solo `en`, aunque los benchmarks de MTEB incluyen configuraciones en de, es, fr, ja y zh, lo que sugiere cierta transferencia multilingue no confirmada oficialmente.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, vision ni audio; el pipeline es exclusivamente de embeddings.
- No se documenta capacidad de generacion de texto conversacional en este ajuste (aunque la base Mistral 7B la tiene, el uso previsto aqui es como encoder).

## Casos de uso

- Busqueda semantica sobre documentacion tecnica: indexar fragmentos con el modelo y recuperar los mas relevantes por similitud coseno; adecuado por su tamano de 7B y su entrenamiento orientado a recuperacion.
- RAG sobre documentos financieros (10-K, 10-Q, filings SEC): el nombre "edgartools" sugiere especializacion en este dominio; el modelo generaria embeddings de chunks para alimentar un pipeline de recuperacion aumentada.
- Clasificacion de texto por vecino mas cercano: usar los embeddings como entrada a un clasificador ligero (kNN o regresion logistica) para categorizar tickets, resenas o documentos; los resultados de MTEB Classification en amazon_polarity (accuracy ~95,9) respaldan esta aplicacion.
- Deduplicacion y agrupacion de documentos: calcular similitudes entre embeddings para detectar near-duplicates en corpus grandes.
- Recomendacion de contenido: representar articulos o productos como vectores y sugerir items similares mediante busqueda vectorial.
- Evaluacion de similitud entre pares de frases: util en sistemas de control de calidad de traducciones o comparacion de respuestas, apoyado en los resultados STS de MTEB.
- Filtrado de candidatos en pipelines de anotacion: pre-seleccionar ejemplos relevantes antes de revision humana, reduciendo coste.

## Benchmarks y rendimiento

Los datos provienen del `model-index` de la model card, que corresponde a la evaluacion de `e5-mistral-7b-instruct` (no verificada, `verified: false`). Se presentan los resultados principales; el listado completo es extenso.

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| STS | MTEB AFQMC (validation) | cos_sim_spearman | 38,99 |
| STS | MTEB ATEC (test) | cos_sim_spearman | 42,84 |
| Classification | AmazonCounterfactual (en) | accuracy | 78,69 |
| Classification | AmazonCounterfactual (de) | accuracy | 74,05 |
| Classification | AmazonCounterfactual (ja) | accuracy | 77,22 |
| Classification | AmazonPolarity | accuracy | 95,91 |
| Classification | AmazonReviews (en) | accuracy | 55,79 |
| Classification | AmazonReviews (es) | accuracy | 50,33 |
| Classification | AmazonReviews (zh) | accuracy | 46,24 |
| Retrieval | ArguAna | ndcg_at_10 | 61,88 |
| Retrieval | ArguAna | map_at_10 | 53,08 |

Advertencia: estos numeros no estan verificados y no se ha publicado una evaluacion independiente del ajuste "tri_merged". No se aportan comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 14-15 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda al menos 24 GB para uso comodo.
- VRAM en cuantizacion 8 bits: ~8 GB; en 4 bits: ~4-5 GB (aunque no se distribuyen pesos cuantizados oficialmente, pueden generarse con `bitsandbytes` o `llama.cpp` si se convierte a GGUF).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para FP16; RTX 3090/4080 para cuantizacion 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 en FP16 y en GPUs de 12-16 GB con cuantizacion.
- Opciones de despliegue: `sentence-transformers`, `transformers`, Text Embeddings Inference (TEI, etiqueta `text-embeddings-inference`), y potencialmente vLLM o llama.cpp tras conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| finvector/mistral_lora_edgartools2026_tri_merged | ~7,1 B | no disponible | MIT | Hugging Face (0 descargas) |
| intfloat/e5-mistral-7b-instruct | ~7,1 B | 32k (segun documentacion publica de la base) | MIT | Hugging Face (ampliamente usado) |
| BAAI/bge-large-en-v1.5 | ~0,3 B | 512 | MIT | Hugging Face |
| sentence-transformers/all-MiniLM-L6-v2 | ~0,02 B | 256 | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de la misma categoria (embeddings de texto en ingles). El modelo aqui descrito es esencialmente una variante ajustada de e5-mistral-7b-instruct; sin evaluacion independiente no puede afirmarse que supere a la base. Frente a bge-large o MiniLM, ofrece mayor capacidad pero con coste computacional muy superior (7B frente a 300M o 20M).

## Limitaciones y advertencias

- Modelo sin validacion externa: 0 descargas, 0 likes y benchmarks no verificados (`verified: false`) que corresponden a la base, no al ajuste.
- Model card practicamente inexistente: no se documentan datos de entrenamiento, hiperparametros de LoRA, procedimiento de merge ni evaluacion propia.
- Riesgo de alucinacion y sesgos: no evaluado; al ser un encoder, el riesgo se traslada a la calidad de los embeddings y a posibles sesgos en recuperacion.
- Idioma: los metadatos declaran solo `en`; el soporte multilingue no esta confirmado oficialmente pese a los benchmarks en varios idiomas.
- Longitud de contexto: no confirmada para este ajuste; asumir la de la base (32k) puede ser arriesgado sin pruebas.
- Licencia MIT: permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento del ajuste (posible uso de datos de la SEC o de edgartools) por si hubiera restricciones adicionales no declaradas.
- Formato: solo se distribuyen pesos `safetensors` en precision completa; no hay versiones cuantizadas oficiales, lo que complica el despliegue en hardware limitado.
- Fecha de creacion futura (2026-12-31) en los metadatos: inconsistencia que sugiere que el repositorio puede ser un artefacto de prueba o generado automaticamente.

## Enlaces

- Hugging Face: https://huggingface.co/finvector/mistral_lora_edgartools2026_tri_merged
- Paper e5-mistral-7b-instruct (referencia de la base): https://arxiv.org/abs/2401.00368
- Paper Sentence-BERT: https://arxiv.org/abs/2104.08663
- Paper MTEB: https://arxiv.org/abs/2210.07316
- Paper GTE (referencia adicional citada en tags): https://arxiv.org/abs/2212.03533
- Repositorio sentence-transformers: https://github.com/UKPLab/sentence-transformers
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
