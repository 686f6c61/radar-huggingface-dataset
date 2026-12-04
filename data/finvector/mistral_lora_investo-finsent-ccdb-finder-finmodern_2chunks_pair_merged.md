# finvector/mistral_lora_investo-finsent-ccdb-finder-finmodern_2chunks_pair_merged

## Resumen

`finvector/mistral_lora_investo-finsent-ccdb-finder-finmodern_2chunks_pair_merged` es un modelo de embeddings de frases (sentence-transformers) derivado de Mistral-7B y ajustado mediante LoRA por el usuario finvector. Su proposito no es la generacion de texto, sino la extraccion de representaciones vectoriales densas para tareas de similitud semantica, clasificacion y recuperacion de informacion. El pipeline declarado en Hugging Face es `feature-extraction` y la libreria de referencia es `sentence-transformers`.

El nombre del repositorio sugiere un entrenamiento orientado a dominios financieros (terminos como "investo", "finsent", "ccdb-finder" y "finmodern"), con una estrategia de pares y fragmentos ("2chunks_pair") y posterior fusion de pesos LoRA en el modelo base ("merged"). El modelo tiene 7.110.660.096 parametros segun los pesos safetensors, lo que corresponde a la arquitectura Mistral-7B, y el repositorio ocupa 14,2 GB.

Es relevante para quien necesite un encoder de 7B especializado en representaciones semanticas con licencia MIT, aunque conviene advertir que la model card no documenta el proceso de entrenamiento, el dataset utilizado ni los hiperparametros, y que los resultados publicados en el model-index presentan valores atipicamente bajos en algunas tareas, lo que sugiere que deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B) adaptado como encoder de embeddings con LoRA fusionado |
| Parametros totales | 7.110.660.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (declarado); los benchmarks incluyen evaluaciones en de, es, fr, ja, zh |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Mistral-7B, un transformer decoder-only con atencion de ventana deslizante y RoPE, y se reutiliza como encoder de frases al estilo de `e5-mistral-7b-instruct`, es decir, generando un vector de embedding a partir de la ultima capa oculta (habitualmente mediante pooling sobre el token final o promedio). Sobre esta base se aplico un ajuste LoRA, segun indica el nombre del repositorio, y posteriormente se fusionaron los pesos adaptadores en el modelo base ("merged"). El sufijo "2chunks_pair" apunta a una estrategia de construccion de pares de fragmentos para el entrenamiento contrastivo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO (irrelevante en un modelo de embeddings) ni los hiperparametros del ajuste LoRA. Tampoco se documenta la funcion de pooling, la normalizacion aplicada a los embeddings ni la plantilla de instruccion utilizada, datos criticos para reproducir el comportamiento del modelo en produccion. La model card se limita a la estructura de metadatos y al model-index con resultados de MTEB.

## Capacidades

- Generacion de embeddings densos para similitud semantica entre frases y documentos.
- Clasificacion de texto por similitud con prototipos o mediante clasificadores sobre embeddings (evaluado en MTEB en tareas como AmazonCounterfactualClassification, AmazonPolarityClassification y AmazonReviewsClassification).
- Recuperacion de informacion (retrieval) en tareas como ArguAna, con metricas nDCG, MRR y MAP reportadas.
- Soporte de busqueda semantica y clustering sobre representaciones vectoriales.
- Capacidades multilingues parciales: aunque el campo `language` declara solo `en`, los benchmarks incluyen configuraciones en aleman, espanol, frances, japones y chino, lo que sugiere cierta transferencia multilingue no documentada.
- No soporta tool calling, function calling, agentes ni modo de razonamiento: es un modelo de embeddings, no un modelo generativo de proposito general.

## Casos de uso

- Busqueda semantica en documentacion financiera: el modelo puede indexar informes, notas y comunicados y recuperar fragmentos relevantes por similitud vectorial, aprovechando su entrenamiento aparentemente orientado a dominio financiero.
- Deduplicacion y agrupamiento de noticias: generar embeddings de titulares y cuerpos de noticia para detectar duplicados o agrupar por tematica mediante clustering.
- Clasificacion de resenas y opiniones: usar los embeddings como entrada a un clasificador ligero (regresion logistica, SVM) para sentimiento o categoria, tal como se evalua en las tareas de AmazonReviews.
- Deteccion de similitud textual en soporte al cliente: comparar la consulta del usuario con una base de respuestas canonicas para sugerir la mas adecuada.
- Recuperacion aumentada (RAG) sobre corpus especializados: servir como encoder de recuperacion en un pipeline RAG donde el generador sea otro modelo; su tamano de 7B permite buena calidad semantica a costa de mayor coste de inferencia.
- Filtrado de pares en datasets de entrenamiento: calcular similitud entre pares de frases para descartar ejemplos redundantes o inconsistentes antes de entrenar otros modelos.
- Analisis de similitud entre documentos legales o regulatorios: comparar clausulas o secciones para detectar solapamientos o contradicciones.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`). Se muestran las metricas principales de una seleccion de tareas:

| Tarea (MTEB) | Metrica | Valor |
|---|---|---|
| STS AFQMC (validation) | cos_sim_spearman | 38,99 |
| STS ATEC (test) | cos_sim_spearman | 42,84 |
| Classification AmazonCounterfactual (en) | accuracy | 78,69 |
| Classification AmazonCounterfactual (de) | accuracy | 74,05 |
| Classification AmazonCounterfactual (ja) | accuracy | 77,22 |
| Classification AmazonPolarity | accuracy | 95,91 |
| Classification AmazonReviews (en) | accuracy | 55,79 |
| Classification AmazonReviews (es) | accuracy | 50,33 |
| Retrieval ArguAna | ndcg_at_10 | 61,88 |
| Retrieval ArguAna | map_at_10 | 53,08 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de benchmarks generativos, lo cual es coherente con la naturaleza del modelo (embeddings, no generacion). Los valores de STS en AFQMC y ATEC son notablemente bajos para un modelo de 7B, lo que sugiere que el ajuste no esta optimizado para esos dominios o que la evaluacion se realizo con una configuracion no estandar.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 14-15 GB solo para pesos, mas overhead de activaciones y batch; en la practica se recomienda al menos 16-24 GB.
- VRAM en cuantizacion de 8 bits: en torno a 7-8 GB; en 4 bits, en torno a 4-5 GB (aunque no se distribuyen pesos cuantizados oficialmente, es posible cuantizar con herramientas externas).
- GPU recomendadas: A100 40/80 GB o H100 para alto throughput; L40S o RTX 6000 Ada para despliegue en produccion; RTX 4090 (24 GB) para fp16 con batch moderado.
- Cabe en GPU de consumo: si, en RTX 4090 en fp16; en RTX 3090 (24 GB) tambien; en GPUs de 16 GB solo con cuantizacion o batch pequeno.
- Opciones de despliegue: `sentence-transformers` (referencia), `transformers` con pooling manual, Text Embeddings Inference (tag `text-embeddings-inference`), vLLM con soporte de embeddings, y servidores compatibles con la API de endpoints (`endpoints_compatible`).
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia cualitativa, un encoder de 7B es sensiblemente mas lento que encoders de 300-500M, por lo que conviene evaluar throughput antes de desplegar en produccion a gran escala.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (finvector Mistral LoRA merged) | 7,1B | no disponible | Embeddings (Mistral-7B + LoRA) | MIT | Hugging Face |
| intfloat/e5-mistral-7b-instruct | 7,1B | 4096 (segun model card original) | Embeddings con instruccion | MIT | Hugging Face |
| BAAI/bge-large-en-v1.5 | ~335M | 512 | Embeddings | MIT | Hugging Face |
| sentence-transformers/all-MiniLM-L6-v2 | ~22M | 256 | Embeddings | Apache 2.0 | Hugging Face |

Frente a `e5-mistral-7b-instruct`, del que parece derivar, este modelo anade un ajuste LoRA especifico de dominio pero carece de la documentacion de entrenamiento y de la plantilla de instruccion del original. Frente a encoders pequenos como `bge-large-en-v1.5` o `all-MiniLM-L6-v2`, ofrece mayor capacidad representacional a costa de un coste de inferencia mucho mayor; para muchos casos de produccion, un encoder pequeno bien ajustado puede ser suficiente y mas economico.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, los hiperparametros de LoRA ni la funcion de pooling, lo que dificulta reproducir el comportamiento y evaluar su robustez.
- Los resultados del model-index estan marcados como no verificados y algunos valores (especialmente en STS AFQMC y ATEC) son bajos para un modelo de 7B, por lo que no deben tomarse como referencia de calidad sin validacion propia.
- El campo `language` declara unicamente `en`, aunque se evalua en otros idiomas; el soporte multilingue real no esta garantizado ni documentado.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de similitudes espurias en dominios alejados del entrenamiento.
- Sesgos: no documentados; al derivar de Mistral-7B, puede heredar sesgos presentes en los datos originales del modelo base y en el corpus de ajuste.
- Licencia MIT: permite uso comercial, pero el usuario debe verificar el cumplimiento de la licencia del modelo base Mistral-7B (Apache 2.0 en la version original) y de los datos de entrenamiento no documentados.
- El nombre del repositorio sugiere un uso financiero especializado; no hay evidencia publica de validacion en ese dominio mas alla de la denominacion.
- Ausencia de descargas y likes en Hugging Face: no hay comunidad que haya validado el modelo, lo que incrementa el riesgo en produccion.
- No se distribuyen pesos cuantizados oficiales; cualquier cuantizacion corre por cuenta del usuario y puede degradar la calidad de los embeddings.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finvector/mistral_lora_investo-finsent-ccdb-finder-finmodern_2chunks_pair_merged
- Paper de referencia E5 (arxiv:2212.03533): https://arxiv.org/abs/2212.03533
- Paper de referencia Mistral 7B (arxiv:2310.06825): https://arxiv.org/abs/2310.06825
- Paper de referencia LoRA (arxiv:2106.09685): https://arxiv.org/abs/2106.09685
- Paper de referencia Sentence-BERT (arxiv:1908.10084): https://arxiv.org/abs/1908.10084
- Paper de referencia MTEB (arxiv:2210.07316): https://arxiv.org/abs/2210.07316
- Paper de referencia sobre instrucciones en embeddings (arxiv:2401.00368): https://arxiv.org/abs/2401.00368
- Paper de referencia sobre evaluacion de embeddings (arxiv:2104.08663): https://arxiv.org/abs/2104.08663
