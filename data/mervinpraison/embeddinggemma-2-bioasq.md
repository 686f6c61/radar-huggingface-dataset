# mervinpraison/embeddinggemma-2-bioasq

## Resumen

EmbeddingGemma 2 BioASQ es un modelo de embeddings de frases obtenido mediante fine-tuning de `google/embeddinggemma-2` sobre pares pregunta-pasaje del corpus biomédico `rag-datasets/rag-mini-bioasq`. Lo publica mervinpraison (autor de PraisonAI) y su proposito es mejorar la recuperacion de pasajes relevantes en sistemas RAG de dominio medico en ingles. El modelo base es un encoder de la familia EmbeddingGemma de Google, con 744.371.512 parametros, y el resultado del ajuste se distribuye en formato sentence-transformers (safetensors) con un tamano de repositorio de 1,5 GB.

La relevancia practica del modelo esta en el ajuste fino supervisado con prompts especificos de tarea (`task: search result | query: ` para consultas y `title: none | text: ` para pasajes) y en el uso de MatryoshkaLoss, que permite truncar los vectores de embedding a 512, 256 o 128 dimensiones sin reentrenar. Sobre 500 preguntas reservadas y buscando en los 40.221 pasajes del corpus, el ajuste eleva el acierto en la primera posicion del 67,0% al 69,8% y el NDCG@10 de 0,549 a 0,589 respecto al modelo base.

Se trata de una demostracion de investigacion entrenada en una sola GPU (NVIDIA DGX Spark, GB10) en 3 minutos y 38 segundos, con 3.797 pares de entrenamiento y una epoca. No es un producto sanitario ni un modelo generativo: es un componente de recuperacion para pipelines de busqueda semantica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer de la familia EmbeddingGemma (modelo base `google/embeddinggemma-2`); no se detalla la configuracion interna en la informacion disponible |
| Parametros totales | 744.371.512 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 512 tokens (max_seq_length usado en entrenamiento) |
| Tipos de cuantizacion | no disponible; el repositorio se distribuye en safetensors (bf16 en entrenamiento) |
| Idiomas soportados | ingles (el autor indica que esta ajustado para preguntas biomedicas en ingles) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (libreria sentence-transformers) |
| Dimension de embedding | 768, truncable a 512, 256 y 128 (Matryoshka) |
| Tamano del repositorio | 1,5 GB |
| Pipeline | sentence-similarity |
| Dataset de ajuste | `rag-datasets/rag-mini-bioasq` (3.797 pares pregunta-pasaje) |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-2`, un encoder disenado para generar embeddings de frases y pasajes, y se ajusta con la libreria sentence-transformers (version 6.3.0) sobre transformers 5.27.0 y torch 2.13.0+cu130. El entrenamiento usa MultipleNegativesRankingLoss envuelta en MatryoshkaLoss con dimensiones [768, 512, 256, 128], lo que entrena simultaneamente representaciones de distinta longitud para permitir truncar los vectores en inferencia. Se usa un batch de 32 sin duplicados dentro del batch, una epoca, learning rate 2e-5, warmup del 10%, longitud maxima de 512 tokens y precision bf16.

Los datos son 3.797 pares pregunta-pasaje extraidos de `rag-datasets/rag-mini-bioasq`, divididos por pregunta con semilla 42. Durante el entrenamiento se aplican prompts fijos: `task: search result | query: ` para el ancla (pregunta) y `title: none | text: ` para el positivo (pasaje). El proceso completo tarda 3 minutos y 38 segundos en una NVIDIA DGX Spark (GB10). El autor senala que parte de la mejora observada proviene del uso de los prompts de busqueda del propio modelo: el modelo base sin prompts obtiene NDCG@10 de 0,519, frente a 0,549 con prompts, y el ajuste fino anade el resto hasta 0,589.

## Capacidades

- Generacion de embeddings de consultas y de documentos para busqueda semantica y recuperacion de pasajes.
- Recuperacion densa (dense retrieval) en dominio biomedico en ingles, con prompts especificos de tarea.
- Soporte de embeddings Matryoshka: truncado de vectores a 512, 256 o 128 dimensiones para reducir coste de almacenamiento y latencia.
- Calculo de similitud coseno entre consultas y pasajes mediante `model.similarity`.
- Integracion con el ecosistema sentence-transformers (`encode_query`, `encode_document`).
- No es un modelo generativo: no produce texto, no soporta tool calling, agentes ni razonamiento multi-paso.
- Sin capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Busqueda semantica en literatura biomedica: indexar resumenes o pasajes de PubMed y recuperar los mas relevantes para una pregunta clinica, aprovechando el ajuste sobre BioASQ y el truncado Matryoshka a 256 dimensiones para reducir el indice vectorial.
- Pipeline RAG medico en ingles: usar `encode_query` para la pregunta del usuario y `encode_document` para los fragmentos indexados, y alimentar un LLM generativo con los pasajes recuperados; el modelo actua solo como recuperador.
- Asistente de consulta de guias clinicas: indexar secciones de guias y protocolos y recuperar el fragmento aplicable a una pregunta concreta, con evaluacion previa del recall@10 en el corpus propio.
- Deduplicacion y agrupacion de preguntas frecuentes: calcular embeddings de preguntas de pacientes o profesionales y agruparlas por similitud para construir FAQ o detectar duplicados en un sistema de tickets.
- Enrutado de consultas a bases de conocimiento: comparar el embedding de la consulta con embeddings de descripciones de cada base o especialidad y seleccionar la fuente adecuada antes de la recuperacion.
- Evaluacion comparativa de recuperadores: usar el modelo como referencia ajustada frente al base en pruebas A/B de pipelines RAG, con las metricas NDCG@10, Recall@10 y MRR@10 ya reportadas por el autor.
- Prototipado rapido en una sola GPU: al entrenar en menos de 4 minutos en una DGX Spark, sirve para validar la viabilidad de un ajuste de dominio antes de invertir en un corpus mayor.

## Benchmarks y rendimiento

Evaluacion del autor sobre 500 preguntas reservadas, buscando en los 40.221 pasajes de `rag-datasets/rag-mini-bioasq`, con prompts de busqueda en ambos modelos:

| Metrica | Base | Fine-tuned |
|---|---|---|
| Acierto del pasaje correcto en posicion 1 | 67,0% | 69,8% |
| NDCG@10 | 0,549 | 0,589 |
| Recall@10 | 0,437 | 0,473 |
| MRR@10 | 0,732 | 0,761 |

El autor advierte que las cifras de `eval` del registro de entrenamiento son mas altas porque esa evaluacion busca solo en 422 pasajes, no en el corpus completo. No se han publicado comparaciones con otros modelos de embeddings en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en bf16/fp16 para los 744 millones de parametros, mas el overhead del runtime de PyTorch; cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en bf16; el entrenamiento se realizo en una NVIDIA DGX Spark (GB10).
- Cabe en GPU de consumo: si, por ejemplo RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: sentence-transformers (referencia), y en general servidores de embeddings compatibles con el formato safetensors; el autor no documenta integraciones con vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada; el coste de inferencia es el de un encoder de 744 millones de parametros con secuencias de hasta 512 tokens, y el truncado a 128 dimensiones reduce el coste de almacenamiento y comparacion de vectores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmbeddingGemma 2 BioASQ (este) | 744.371.512 | 512 tokens | Biomedico, ingles | gemma | Hugging Face |
| google/embeddinggemma-2 (base) | no disponible en la informacion | no disponible | General | gemma | Hugging Face |
| Otros recuperadores biomedicos | no disponible | no disponible | Biomedico | no disponible | no disponible |

La unica comparacion documentada es contra el modelo base: el ajuste mejora NDCG@10 de 0,549 a 0,589, Recall@10 de 0,437 a 0,473 y MRR@10 de 0,732 a 0,761 en el corpus de evaluacion del autor. No hay datos publicados frente a alternativas como modelos de embeddings especificos de dominio biomedico.

## Limitaciones y advertencias

- Ajustado para preguntas biomedicas en ingles; en otros dominios o idiomas no hay garantia de mejora e incluso puede degradar respecto al base.
- Es una demostracion de investigacion, no una herramienta medica; no debe usarse para decisiones clinicas sin validacion independiente.
- El corpus de ajuste es pequeno (3.797 pares) y de un unico dataset (BioASQ mini), lo que limita la generalizacion.
- Parte de la mejora reportada se debe al uso de los prompts de busqueda del modelo; usar el modelo sin los prompts predefinidos reduce el rendimiento.
- Riesgo de alucinacion no aplica a la generacion (no genera texto), pero la recuperacion puede devolver pasajes irrelevantes; el Recall@10 de 0,473 implica que mas de la mitad de las preguntas no tienen el pasaje correcto entre los 10 primeros.
- Licencia Gemma Terms of Use: revisar las restricciones de uso comercial y las obligaciones de atribucion antes de desplegar en produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni mantenimiento continuado.
- El truncado Matryoshka a 128 dimensiones reduce la calidad de recuperacion respecto a 768; el autor no publica metricas por dimension.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mervinpraison/embeddinggemma-2-bioasq
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Dataset de ajuste: https://huggingface.co/datasets/rag-datasets/rag-mini-bioasq
- Herramienta de entrenamiento PraisonAI Train: https://github.com/MervinPraison/PraisonAI
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
