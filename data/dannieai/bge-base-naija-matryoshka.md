# DannieAI/bge-base-naija-matryoshka

## Resumen

bge-base-naija-matryoshka es un modelo de embeddings de frases (sentence transformer) desarrollado por DannieAI, obtenido mediante fine-tuning de BAAI/bge-base-en-v1.5 sobre un conjunto de datos de 5.184 pares orientado a dominio nigeriano ("naija"). Su proposito es generar representaciones densas para similitud semantica y recuperacion de informacion, con soporte de embeddings truncables de estilo Matryoshka.

El modelo parte de una arquitectura BERT base (109.482.240 parametros, 768 dimensiones de embedding) y anade entrenamiento con MatryoshkaLoss combinada con MultipleNegativesRankingLoss, lo que permite truncar las representaciones a dimensiones menores sin reentrenar. Esta pensado para tareas de busqueda y recuperacion sobre textos legales y administrativos de Nigeria, como se deduce del ejemplo de la model card basado en la Constitucion nigeriana de 1999 (rev. 2023).

Es relevante porque aplica la tecnica Matryoshka a un dominio poco cubierto por los modelos generalistas en ingles, manteniendo la licencia Apache 2.0 y la compatibilidad con el ecosistema sentence-transformers y text-embeddings-inference. El modelo es muy reciente (creado en diciembre de 2026) y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder), sentence-transformers |
| Parametros totales | 109.482.240 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; compatible con cuantizacion estandar via herramientas externas) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de BAAI/bge-base-en-v1.5, un encoder BERT base de 12 capas y 768 dimensiones ocultas. La salida es un embedding denso por frase, normalizado para similitud coseno. El entrenamiento se realizo con la libreria sentence-transformers y combina dos funciones de perdida: MatryoshkaLoss, que fuerza a que los prefijos truncados del vector (por ejemplo, 768, 512, 256, 128 dimensiones) sean representaciones utiles por si mismas, y MultipleNegativesRankingLoss, habitual en recuperacion con pares positivos y negativos en el batch.

El conjunto de entrenamiento consta de 5.184 pares (dataset_size: 5184), presumiblemente centrados en texto legal y administrativo nigeriano segun el ejemplo de la model card. No se detalla el numero de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (no aplica en modelos de embeddings). La innovacion principal es la combinacion de Matryoshka con un dominio especifico, lo que permite reducir la dimensionalidad del indice vectorial sin reentrenar.

## Capacidades

- Generacion de embeddings de frases y parrafos para similitud semantica (pipeline sentence-similarity).
- Extraccion de caracteristicas densas (feature-extraction) para pipelines de recuperacion.
- Embeddings truncables de estilo Matryoshka: permite usar dimensiones reducidas (por ejemplo 512, 256 o 128) manteniendo calidad razonable.
- Recuperacion de informacion (information retrieval) sobre documentos en ingles, con enfasis en dominio nigeriano.
- Busqueda semantica y clustering de documentos legales y administrativos.
- No soporta tool calling, agentes, vision ni audio: es un encoder, no un modelo generativo.
- Capacidad multilingue limitada al ingles (idioma declarado: en).

## Casos de uso

- Busqueda semantica sobre constituciones y textos legales: indexar articulos y parrafos de la Constitucion nigeriana y recuperar fragmentos relevantes ante consultas en lenguaje natural, aprovechando el entrenamiento de dominio.
- Sistemas de preguntas y respuestas extractivas (RAG): usar el modelo como retriever en un pipeline RAG sobre documentacion administrativa o regulatoria en ingles.
- Deduplicacion y clustering de documentos: agrupar comunicados, expedientes o articulos por similitud coseno para organizar archivos grandes.
- Moderacion y clasificacion de contenido: comparar mensajes entrantes contra embeddings de referencia para detectar temas o categorias predefinidas.
- Recomendacion de contenido: calcular similitud entre consultas de usuario y un catalogo de articulos o FAQ para sugerir resultados.
- Indices vectoriales de bajo coste: gracias a Matryoshka, almacenar embeddings truncados a 256 o 128 dimensiones reduce memoria y latencia en bases vectoriales como FAISS o Qdrant.
- Enrutamiento de tickets de soporte: clasificar consultas entrantes comparandolas con embeddings de categorias previamente definidas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados), tarea de recuperacion de informacion, dimension 768:

| Metrica | Valor |
|---|---|
| Cosine Accuracy@1 | 0,4774 |
| Cosine Accuracy@3 | 0,4774 |
| Cosine Accuracy@5 | 0,4774 |
| Cosine Accuracy@10 | 0,4774 |
| Cosine Precision@1 | 0,4774 |
| Cosine Precision@3 | 0,4774 |
| Cosine Precision@5 | 0,4774 |
| Cosine Precision@10 | 0,4774 |
| Cosine Recall@1 | 0,0239 |
| Cosine Recall@3 | 0,0716 |
| Cosine Recall@5 | 0,1194 |
| Cosine Recall@10 | 0,2387 |

Los valores de accuracy y precision son identicos en todos los cortes, lo que sugiere un conjunto de evaluacion con un unico positivo por consulta o un artefacto de calculo. Los resultados no estan verificados por un tercero.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en fp32; menos de 0,5 GB en fp16 o int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100 o RTX 4090 no son necesarias pero funcionan.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU para cargas moderadas.
- Opciones de despliegue: sentence-transformers, Hugging Face Text Embeddings Inference (TEI), vLLM (soporte de embeddings), llama.cpp (con conversion a GGUF), Ollama (via conversiones de la comunidad) y ONNX Runtime.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera un throughput alto en GPU (miles de frases por segundo en lotes).

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| DannieAI/bge-base-naija-matryoshka | 109,5 M | 768 (truncable) | no disponible | apache-2.0 | Fine-tune de dominio nigeriano, Matryoshka |
| BAAI/bge-base-en-v1.5 | 109,5 M | 768 | 512 tokens | mit | Modelo base, proposito general en ingles |
| BAAI/bge-small-en-v1.5 | 33,4 M | 384 | 512 tokens | mit | Version mas ligera, menor calidad en recuperacion |
| intfloat/e5-base-v2 | 109,5 M | 768 | 512 tokens | mit | Alternativa generalista con buen rendimiento en MTEB |

La comparacion de rendimiento con estas alternativas no esta disponible en la informacion proporcionada; los benchmarks del modelo solo cubren su propio conjunto de evaluacion.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en otros idiomas, incluido el espanol, no esta garantizado.
- Entrenado sobre un conjunto pequeno (5.184 pares) y de dominio especifico (texto legal nigeriano); puede generalizar peor que el modelo base en dominios distintos.
- Los resultados de benchmarks son declarados por el autor y no estan verificados; los valores de accuracy y precision identicos en todos los cortes sugieren un conjunto de evaluacion limitado.
- Riesgo de sesgos derivados del corpus de entrenamiento (textos legales y administrativos de Nigeria), que puede infrarepresentar otras variedades del ingles.
- No es un modelo generativo: no produce texto, no soporta tool calling ni agentes.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base BAAI/bge-base-en-v1.5.
- Sin descargas ni validacion de la comunidad en el momento de la consulta; conviene evaluar en el dominio objetivo antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DannieAI/bge-base-naija-matryoshka
- Modelo base: https://huggingface.co/BAAI/bge-base-en-v1.5
- Paper de Sentence-BERT (arXiv:1908.10084): https://arxiv.org/abs/1908.10084
- Paper de Matryoshka Representation Learning (arXiv:2205.13147): https://arxiv.org/abs/2205.13147
- Paper de Multiple Negatives Ranking (arXiv:1807.03748): https://arxiv.org/abs/1807.03748
- Libreria sentence-transformers: https://www.sbert.net
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
