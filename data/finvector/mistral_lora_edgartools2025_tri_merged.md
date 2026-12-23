# finvector/mistral_lora_edgartools2025_tri_merged

## Resumen

`finvector/mistral_lora_edgartools2025_tri_merged` es un modelo de embeddings de texto derivado de la familia Mistral, publicado por el usuario finvector y orientado a la extraccion de caracteristicas (feature-extraction) mediante la libreria sentence-transformers. El identificador del model-index interno es `e5-mistral-7b-instruct`, lo que indica que la base es el conocido modelo de embeddings E5-Mistral-7B-Instruct, sobre el que se han aplicado adaptadores LoRA y una fusion posterior (tri_merged) para especializarlo en dominios financieros y regulatorios (segun sugiere el nombre edgartools2025).

Con 7.110.660.096 parametros (aproximadamente 7,1 mil millones) y un tamano de repositorio de 14,2 GB en formato safetensors, el modelo produce representaciones vectoriales densas de frases y documentos, no texto generativo. Su relevancia radica en que combina la arquitectura Mistral con tecnicas de adaptacion eficiente (LoRA y fusion de multiples adaptadores), lo que permite obtener un encoder especializado sin reentrenar el modelo completo.

La licencia es MIT, lo que facilita su uso comercial, aunque el modelo solo declara soporte para ingles en sus metadatos. La informacion publica disponible es limitada: no hay descripcion narrativa en la model card ni detalles sobre el dataset de adaptacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral) adaptado como encoder de embeddings |
| Parametros totales | 7.110.660.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Mistral de 7 mil millones de parametros, empleada en configuracion de encoder para generar embeddings de frases y documentos. El sufijo `tri_merged` sugiere la fusion de tres adaptadores LoRA sobre la base `e5-mistral-7b-instruct`, una tecnica habitual para combinar capacidades de varios dominios en un unico conjunto de pesos sin necesidad de reentrenamiento completo. El nombre `edgartools2025` apunta a un ajuste orientado a datos financieros y documentos regulatorios (Edgar es el sistema de presentacion electronica de la SEC estadounidense).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de adaptacion, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla del uso de LoRA y su fusion. La model card publicada no incluye texto descriptivo; unicamente contiene la estructura de metadatos de evaluacion MTEB.

## Capacidades

- Generacion de embeddings densos para frases, parrafos y documentos, orientados a tareas de similitud semantica y recuperacion.
- Extraccion de caracteristicas (feature-extraction) mediante la libreria sentence-transformers y transformers.
- Evaluado en tareas de MTEB: STS (similitud semantica textual), clasificacion y recuperacion.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- Soporte de busqueda semantica y ranking de documentos.
- Capacidad multilingue limitada: los metadatos solo declaran ingles, aunque los benchmarks incluyen configuraciones en aleman, espanol, frances, japones y chino.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso como tal.

## Casos de uso

- Busqueda semantica en corpus financieros: el modelo genera embeddings de documentos regulatorios (por ejemplo, filings de la SEC) que permiten recuperar fragmentos relevantes ante consultas en lenguaje natural, aprovechando el ajuste aparente sobre datos tipo Edgar.
- Sistemas de recomendacion de articulos o informes: al codificar titulos y resumenes en vectores densos, se pueden calcular similitudes coseno para sugerir contenido relacionado en portales de noticias financieras.
- Clustering y deduplicacion de documentos: agrupar grandes volumenes de informes o articulos por tematica sin etiquetas previas, usando los embeddings como entrada a algoritmos de clustering.
- Clasificacion de textos por similitud: asignar categorias a resenas o documentos comparando su embedding con prototipos de cada clase, con resultados declarados en MTEB AmazonPolarity (95,9 % de accuracy) y AmazonReviews.
- RAG (generacion aumentada por recuperacion): usar el modelo como retriever en pipelines RAG para localizar pasajes relevantes antes de pasarlos a un LLM generativo.
- Analisis de similitud entre consultas y respuestas en sistemas de atencion al cliente: medir si una respuesta candidata es semanticamente cercana a la pregunta del usuario.
- Deteccion de contenido duplicado o casi duplicado en bases documentales legales o financieras.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| STS | MTEB AFQMC (validation) | cos_sim_pearson | 37,86 |
| STS | MTEB AFQMC (validation) | cos_sim_spearman | 38,99 |
| STS | MTEB ATEC (test) | cos_sim_pearson | 43,34 |
| STS | MTEB ATEC (test) | cos_sim_spearman | 42,84 |
| Classification | AmazonCounterfactual (en) | accuracy | 78,69 |
| Classification | AmazonCounterfactual (de) | accuracy | 74,05 |
| Classification | AmazonCounterfactual (en-ext) | accuracy | 77,93 |
| Classification | AmazonCounterfactual (ja) | accuracy | 77,22 |
| Classification | AmazonPolarity | accuracy | 95,91 |
| Classification | AmazonReviews (en) | accuracy | 55,79 |
| Classification | AmazonReviews (de) | accuracy | 53,26 |
| Classification | AmazonReviews (es) | accuracy | 50,33 |
| Classification | AmazonReviews (fr) | accuracy | 49,30 |
| Classification | AmazonReviews (ja) | accuracy | 48,69 |
| Classification | AmazonReviews (zh) | accuracy | 46,24 |
| Retrieval | ArguAna | ndcg_at_10 | 61,88 |
| Retrieval | ArguAna | map_at_10 | 53,08 |
| Retrieval | ArguAna | mrr_at_10 | 53,34 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni cifras agregadas del benchmark MTEB completo.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (fp16/bf16) el modelo de 7,1 mil millones de parametros requiere aproximadamente 14-16 GB de VRAM solo para los pesos, mas memoria para activaciones y batch.
- En cuantizacion de 8 bits: alrededor de 7-8 GB de VRAM.
- En cuantizacion de 4 bits: alrededor de 4-5 GB de VRAM (no se documentan formatos de cuantizacion soportados oficialmente).
- GPU recomendadas: A100 40 GB, H100, L40S o A10G para despliegue en produccion con batches grandes; RTX 4090 (24 GB) es suficiente para inferencia en fp16 con batches moderados.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en fp16, y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: text-embeddings-inference (declarado en los tags), sentence-transformers, transformers, y potencialmente vLLM o TGI para servir embeddings a escala.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| finvector/mistral_lora_edgartools2025_tri_merged | 7,1 B | no disponible | MIT | Ajuste LoRA fusionado sobre E5-Mistral-7B-Instruct |
| intfloat/e5-mistral-7b-instruct | 7,1 B | 32.768 tokens (segun documentacion publica del modelo base) | MIT | Modelo base de embeddings; referencia habitual en MTEB |
| BAAI/bge-large-en-v1.5 | 335 M | 512 tokens | MIT | Encoder BERT pequeno, menor coste pero menor calidad en tareas complejas |
| jinaai/jina-embeddings-v3 | 570 M | 8.192 tokens | CC BY-NC 4.0 | Multilingue, pero licencia no comercial |

La comparativa se basa en caracteristicas publicas conocidas de los modelos alternativos; no se dispone de resultados MTEB directos del modelo evaluado frente a ellos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no incluye descripcion del proceso de entrenamiento ni del dataset de adaptacion, lo que dificulta evaluar sesgos introducidos por los datos financieros.
- Los resultados de benchmarks declarados no estan verificados (`verified: false` en el model-index).
- El modelo solo declara soporte para ingles en sus metadatos, aunque los benchmarks muestran rendimiento en otros idiomas; el rendimiento multilingue puede ser inferior al de modelos disenados especificamente para ello.
- Al ser un modelo de embeddings, no es adecuado para generacion de texto, razonamiento o tareas conversacionales.
- Riesgo de alucinacion no aplica directamente (no genera texto), pero los embeddings pueden reflejar sesgos del corpus de entrenamiento en tareas de recuperacion y clasificacion.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- La licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del modelo base E5-Mistral-7B-Instruct y de Mistral.
- La longitud de contexto no esta documentada en la ficha; debe consultarse la del modelo base antes de usarlo con documentos largos.

## Enlaces

- Hugging Face: https://huggingface.co/finvector/mistral_lora_edgartools2025_tri_merged
- Modelo base de referencia (E5-Mistral-7B-Instruct): https://huggingface.co/intfloat/e5-mistral-7b-instruct
- Paper E5 (arxiv:2212.03533): https://arxiv.org/abs/2212.03533
- Paper Mistral 7B (arxiv:2310.06825): https://arxiv.org/abs/2310.06825
- Paper MTEB (arxiv:2210.07316): https://arxiv.org/abs/2210.07316
- Paper LoRA (arxiv:2106.09685): https://arxiv.org/abs/2106.09685
- Paper sobre adaptadores y fusion (referencia arxiv:2401.00368): https://arxiv.org/abs/2401.00368
- Documentacion de sentence-transformers: https://www.sbert.net/
- Documentacion de text-embeddings-inference: https://github.com/huggingface/text-embeddings-inference
