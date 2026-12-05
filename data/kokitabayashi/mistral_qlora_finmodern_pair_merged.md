# kokitabayashi/mistral_qlora_finmodern_pair_merged

## Resumen

`kokitabayashi/mistral_qlora_finmodern_pair_merged` es un modelo de embeddings de frases (sentence transformer) derivado de Mistral-7B, publicado por el usuario kokitabayashi en Hugging Face. El nombre sugiere un proceso de ajuste fino con QLoRA sobre pares de datos del dominio financiero moderno, seguido de una fusión de pesos (merged). El modelo tiene 7.110.660.096 parametros (aproximadamente 7,1 mil millones) y se distribuye en formato safetensors con un tamano de repositorio de 28,4 GB, lo que corresponde a pesos en precision de 16 bits.

La relevancia de esta ficha es acotada: se trata de un modelo de la comunidad, con 126 descargas y sin likes, orientado a la extraccion de caracteristicas (feature-extraction) y evaluado con la suite MTEB. Su licencia MIT facilita el uso comercial, pero la informacion publica sobre datos de entrenamiento, contexto y metodologia es practicamente inexistente en la model card.

La model card incluye resultados de MTEB en tareas de similitud semantica (STS) y clasificacion, aunque el `model-index` aparece etiquetado como "e5-mistral-7b-instruct", lo que sugiere que los resultados podrian corresponder a una evaluacion heredada de esa arquitectura base y no necesariamente verificada para este checkpoint concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Mistral-7B, adaptado como sentence transformer (pooling para embeddings) |
| Parametros totales | 7.110.660.096 (aproximadamente 7,1 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en fp16/bf16; no se listan GGUF ni cuantizaciones alternativas) |
| Idiomas soportados | en (segun la model card); los benchmarks MTEB incluyen configuraciones en de, es, fr, ja, zh |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Mistral-7B (transformer decoder-only con atencion de ventana deslizante y RoPE), reutilizada como encoder de embeddings mediante la tecnica habitual de los sentence transformers: se anade una cabeza de pooling sobre las representaciones del modelo y se ajusta para producir vectores normalizados utiles en tareas de similitud y recuperacion. El sufijo "pair" del nombre indica que el ajuste fino se realizo sobre pares de textos (positivos/negativos), y "qlora" que se empleo cuantizacion de 4 bits durante el entrenamiento para reducir requisitos de memoria. "finmodern" apunta a un corpus de dominio financiero moderno.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla si la fusion de pesos ("merged") combina el adaptador LoRA con el modelo base o si fusiona varios checkpoints. La model card no incluye innovaciones tecnicas documentadas mas alla del pipeline estandar de sentence-transformers.

## Capacidades

- Generacion de embeddings de frases para similitud semantica, busqueda semantica y recuperacion de informacion.
- Extraccion de caracteristicas (pipeline `feature-extraction`) compatible con `text-embeddings-inference` y endpoints compatibles.
- Clasificacion de texto por similitud (evaluada en MTEB en tareas de clasificacion como AmazonCounterfactual, AmazonPolarity y AmazonReviews).
- Recuperacion (retrieval) evaluada en MTEB, por ejemplo en ArguAna.
- Soporte multilingue parcial en benchmarks (en, de, es, fr, ja, zh), aunque la model card declara solo "en" como idioma oficial.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes; el uso previsto es exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en corpus financieros: el modelo puede indexar documentos y consultas del dominio financiero para recuperar pasajes relevantes mediante similitud coseno, aprovechando el ajuste QLoRA sobre pares de ese dominio.
- Deduplicacion y agrupacion de noticias o informes: generar embeddings de titulares y agrupar por similitud para detectar duplicados o temas recurrentes en flujos de noticias economicas.
- Clasificacion zero-shot por prototipos: comparar embeddings de textos con embeddings de etiquetas descriptivas para categorizar tickets, resenas o documentos sin entrenamiento adicional.
- Motor de recomendacion de contenido: calcular similitud entre articulos o productos financieros y el perfil del usuario expresado como texto.
- Enriquecimiento de pipelines RAG: usar el modelo como retriever en un sistema de generacion aumentada, alimentando a un LLM generador con pasajes recuperados.
- Analisis de resenas de productos: los resultados de MTEB en AmazonReviews sugieren utilidad para tareas de clasificacion y analisis de sentimiento basado en similitud.
- Filtrado de candidatos en busquedas legales o regulatorias: recuperar fragmentos normativos o contractuales relevantes para una consulta dada.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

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
| Classification | AmazonReviews (fr) | accuracy | 49,30 |
| Retrieval | ArguAna | ndcg_at_10 | 61,88 |
| Retrieval | ArguAna | map_at_10 | 53,08 |

Nota: el `model-index` esta etiquetado como "e5-mistral-7b-instruct", por lo que estos resultados podrian no corresponder de forma verificada a este checkpoint. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 14-15 GB solo para pesos, mas overhead de activaciones y contexto; en la practica se recomienda al menos 16-24 GB.
- En cuantizacion de 8 bits: alrededor de 7-8 GB de VRAM; en 4 bits: alrededor de 4-5 GB (aunque el repo no distribuye pesos cuantizados, pueden generarse con herramientas externas).
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 (24 GB) para fp16; RTX 3090 (24 GB) tambien viable.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en fp16; en GPUs de 8-12 GB requeriria cuantizacion.
- Opciones de despliegue: `text-embeddings-inference` (soportado segun tags), vLLM con soporte de embeddings, Hugging Face Inference Endpoints, `sentence-transformers` en Python, y llama.cpp/Ollama si se generan pesos GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| kokitabayashi/mistral_qlora_finmodern_pair_merged | 7,1 B | no disponible | MIT | Ajuste QLoRA de dominio financiero, comunidad, 126 descargas |
| intfloat/e5-mistral-7b-instruct | 7,1 B | 4.096 tokens (segun documentacion publica del modelo base) | MIT | Referencia en embeddings de Mistral-7B; probable origen de los benchmarks |
| BAAI/bge-large-en-v1.5 | 335 M | 512 tokens | MIT | Mucho mas pequeno, ampliamente usado en retrieval en ingles |
| jinaai/jina-embeddings-v2-base-en | 137 M | 8.192 tokens | Apache 2.0 | Contexto largo, alternativo para documentos extensos |

La comparativa de rendimiento directo no esta disponible porque los benchmarks declarados no se han contrastado con los de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de la comunidad con escasa documentacion: no se detallan datos de entrenamiento, hiperparametros ni metodologia de fusion, lo que dificulta reproducir o auditar el modelo.
- El `model-index` etiqueta los resultados como "e5-mistral-7b-instruct", lo que genera dudas sobre si los benchmarks corresponden realmente a este checkpoint; todos los valores estan marcados como no verificados.
- Idioma oficial declarado solo "en"; el rendimiento en castellano no esta garantizado pese a aparecer en benchmarks multilingues.
- Riesgo de sesgos heredados del corpus de ajuste (dominio financiero) y del modelo base Mistral-7B, no evaluados en la model card.
- No apto para generacion de texto ni razonamiento: es un modelo de embeddings; usarlo como generador produciria resultados pobres.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Posible sobreajuste al dominio financiero ("finmodern"), lo que puede degradar el rendimiento en dominios generales.
- Longitud de contexto no documentada: conviene validar empiricamente el truncamiento antes de usarlo con documentos largos.

## Enlaces

- Hugging Face: https://huggingface.co/kokitabayashi/mistral_qlora_finmodern_pair_merged
- Paper E5 (arxiv:2212.03533): https://arxiv.org/abs/2212.03533
- Paper de sentence-transformers (arxiv:2104.08663): https://arxiv.org/abs/2104.08663
- Paper de MTEB (arxiv:2210.07316): https://arxiv.org/abs/2210.07316
- Paper de QLoRA (arxiv:2401.00368): https://arxiv.org/abs/2401.00368
