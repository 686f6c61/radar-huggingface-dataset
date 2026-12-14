# alphaedge-ai/granite-embedding-107m-por-32768

## Resumen

`alphaedge-ai/granite-embedding-107m-por-32768` es un modelo de embeddings de frases (sentence-similarity) derivado de `ibm-granite/granite-embedding-107m-multilingual` mediante una tecnica de reduccion de vocabulario conocida como *trimming*. El autor, alphaedge-ai, ha recortado el vocabulario original de 250.002 tokens a 32.768 tokens, seleccionando los tokens mas frecuentes en un corpus de portugues, lo que reduce el numero de parametros de 106.994.304 a 23.576.448 (una reduccion del 77,96 %). El modelo conserva la arquitectura XLM-RoBERTa del original y esta pensado exclusivamente para portugues.

El objetivo es ofrecer un encoder de embeddings mucho mas ligero en memoria y disco para tareas de recuperacion y similitud semantica en portugues, manteniendo un rendimiento cercano al modelo base. El repositorio ocupa 0,1 GB y los pesos se distribuyen en safetensors, compatibles con `sentence-transformers` y con Text Embeddings Inference (TEI). La licencia es Apache 2.0.

Es relevante para equipos que despliegan sistemas RAG o busqueda semantica en portugues con restricciones de memoria (entornos embebidos, contenedores pequenos o GPUs consumer) y que no necesitan cobertura multilingue. El recorte de vocabulario tambien reduce el coste de la capa de embedding, aunque limita el rendimiento fuera del portugues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer) |
| Parametros totales | 23.576.448 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el nombre del modelo sugiere 32.768, pero la model card no lo confirma) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en el repo) |
| Idiomas soportados | portugues (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 32.768 tokens (original: 250.002) |
| Dimension de embedding | no disponible |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base: un encoder transformer de tipo XLM-RoBERTa con 106.994.304 parametros en su version original. El proceso de *trimming* consiste en seleccionar un subconjunto del vocabulario (los 32.768 tokens mas relevantes para portugues) y recortar las matrices de embedding de entrada y de la cabeza de salida en consecuencia, lo que elimina 83.417.856 parametros. No se ha realizado un reentrenamiento completo del modelo segun la informacion disponible; el metodo se apoya en la mineria de frecuencias de tokens sobre un corpus.

Para la seleccion de tokens se utilizaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, filtrados para portugues. La model card no detalla el numero de tokens de entrenamiento del modelo base ni si hubo etapas de contraste (por ejemplo, entrenamiento con pares positivos/negativos) posteriores al recorte. El modelo base Granite Embedding esta descrito en el paper arXiv:2502.20204.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion de informacion en portugues.
- Codificacion separada de consultas y documentos (`encode_query` / `encode_document`) mediante la API de `sentence-transformers`.
- Calculo de similitudes y ranking entre consultas y fragmentos de texto.
- Uso como retriever en pipelines RAG sobre corpus en portugues.
- Compatible con Text Embeddings Inference (TEI) y con endpoints compatibles del Hub.
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es un encoder, no un modelo generativo.
- Cobertura multilingue limitada: el recorte de vocabulario elimina tokens de otros idiomas, por lo que el rendimiento fuera del portugues puede degradarse.

## Casos de uso

- Busqueda semantica en portugues: indexar un corpus de documentos en portugues y recuperar los fragmentos mas relevantes para una consulta, aprovechando el encoder ligero para reducir el coste de almacenamiento de embeddings.
- RAG sobre documentacion interna en portugues: usar el modelo como retriever en un pipeline de generacion aumentada, con un LLM generativo aparte que consuma los fragmentos recuperados.
- Clasificacion y agrupamiento de textos: generar embeddings de tickets, resenas o articulos en portugues y aplicar clustering o clasificacion por similitud coseno.
- Deduplicacion de contenido: detectar documentos o parrafos casi duplicados en un corpus en portugues comparando embeddings.
- Despliegue en entornos con memoria limitada: al ocupar 0,1 GB y tener 23,5 M de parametros, cabe en contenedores pequenos y en GPUs consumer, lo que facilita su uso en edge o en servicios con muchas instancias.
- Filtrado previo en pipelines de moderacion: recuperar candidatos por similitud semantica antes de aplicar un clasificador mas costoso.
- Sistemas de recomendacion de contenido textual: calcular similitud entre el historial del usuario y articulos nuevos en portugues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo recortado "deberia comportarse de forma similar al original" en portugues, sin cifras concretas de MMLU, MTEB ni tareas de recuperacion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,5 GB en fp32 (23,5 M de parametros); en fp16 o bf16, aproximadamente 0,05 GB de pesos mas overhead de activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en T4, L4, RTX 3060/4090 y A100/H100 para despliegues de alto throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para cargas moderadas.
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TEI), `transformers` con `AutoModel`, y servidores compatibles con endpoints del Hub.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un encoder de 23,5 M de parametros, se espera un throughput alto en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/granite-embedding-107m-por-32768 | 23,5 M | no disponible | pt | Apache 2.0 | Version recortada del Granite 107M |
| ibm-granite/granite-embedding-107m-multilingual | 107 M | no disponible | multilingue | Apache 2.0 | Modelo base, mayor cobertura idiomatica |
| intfloat/multilingual-e5-small | 118 M | 512 tokens | multilingue | MIT | Alternativa multilingue popular para recuperacion |
| BAAI/bge-small-en-v1.5 | 33 M | 512 tokens | en | MIT | Alternativa ligera pero solo en ingles |

La comparacion se basa en datos publicos de los modelos citados; no hay benchmarks del modelo recortado que permitan una comparacion cuantitativa directa.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no frecuentes en portugues, por lo que el rendimiento en otros idiomas puede degradarse significativamente respecto al modelo base.
- No se han publicado evaluaciones del modelo recortado; la afirmacion de rendimiento similar al original es una expectativa del autor, no un resultado medido.
- Al ser un encoder de similitud, no genera texto ni razona; no debe usarse para tareas generativas.
- Riesgo de sesgos heredados del corpus de mineria (`fineweb-2-trimming`) y del modelo base, no documentados en la model card.
- La longitud de contexto no esta confirmada en la documentacion; el sufijo "32768" del nombre podria referirse al tamano de vocabulario y no a la ventana de contexto, por lo que conviene verificarlo antes de usarlo con textos largos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de mineria.
- El modelo tiene muy pocas descargas y likes, lo que sugiere poca validacion comunitaria; para produccion se recomienda evaluar en el dominio concreto antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/granite-embedding-107m-por-32768
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Paper Granite Embedding Models: https://arxiv.org/abs/2502.20204
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
