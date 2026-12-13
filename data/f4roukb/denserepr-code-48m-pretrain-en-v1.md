# f4roukb/denserepr-code-48M-pretrain-EN-v1

## Resumen

denserepr-code-48M-pretrain-EN-v1 es un modelo de embeddings densos para recuperación de código (code retrieval), desarrollado por Farouk B. (usuario f4roukb). Convierte consultas en lenguaje natural y fragmentos de código en vectores de 384 dimensiones, de modo que una búsqueda semántica puede emparejar una descripción como "leer un CSV en una lista de diccionarios" con la función de código correspondiente. Es un fine-tune del modelo ibm-granite/granite-embedding-small-english-r2 de IBM, con arquitectura ModernBERT y 47,6 millones de parámetros.

El modelo resuelve un problema concreto: la búsqueda de código por similitud semántica en repositorios, documentación y bases de datos de fragmentos. Frente a la búsqueda por palabras clave, permite encontrar código relevante aunque la formulación de la consulta no coincida léxicamente. Su ventana de contexto es de 8.192 tokens, lo que permite indexar funciones o ficheros completos sin truncar.

Es relevante por su relación rendimiento/tamaño: según el autor, alcanza 64,84 de nDCG@10 medio en CoIR, la mejor puntuación entre modelos densos de un solo vector por debajo de 80M de parámetros a fecha de 2026-11-14. Esta versión es la etapa de preentrenamiento; existe una versión afinada posterior (denserepr-code-48M-EN-v1). Licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), fine-tune de ibm-granite/granite-embedding-small-english-r2 |
| Parametros totales | 47.662.464 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Dimension del embedding | 384 |
| Tipos de cuantizacion | no disponible (pesos safetensors; compatible con cuantizacion estandar de sentence-transformers, no verificada) |
| Idiomas soportados | Ingles (consultas); codigo en Python, Go, Java, PHP, JavaScript, Ruby y SQL |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | sentence-transformers |
| Tamano del repo | 0,2 GB |
| Pipeline | sentence-similarity / feature-extraction |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT, derivado del modelo de embeddings de IBM granite-embedding-small-english-r2, al que se le modificaron los pesos mediante el entrenamiento descrito. Produce un unico vector denso de 384 dimensiones por entrada, sin prompts ni instrucciones: consultas y documentos se codifican de la misma forma. Soporta entradas de hasta 8.192 tokens.

El entrenamiento utilizo aproximadamente 24,8 millones de pares (reducidos a 23,1 millones tras limpieza) provenientes de tres fuentes: lightonai/cornstack (docstring a codigo en Python, Go, Java, PHP, JavaScript y Ruby, 21,5M pares), codefuse-ai/F2LLM-v2 (OCGI instruccion a Python y xCodeEval problema a solucion, 1,1M pares) y los splits de entrenamiento de las 10 tareas de CoIR-Retrieval (2,2M pares). La limpieza incluyo deduplicacion exacta de pares normalizados, eliminacion de codigo stub (pass, cuerpos vacios, return true) con tree-sitter en 14 lenguajes y descontaminacion frente a los conjuntos de test de CoIR y NanoCoIR. No se documenta en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Generacion de embeddings densos de 384 dimensiones para similitud semantica entre texto y codigo.
- Recuperacion de codigo a partir de consultas en lenguaje natural (text-to-code retrieval).
- Busqueda semantica dentro de repositorios, documentacion y bases de fragmentos de codigo.
- Manejo de contextos largos de hasta 8.192 tokens, adecuado para funciones o ficheros extensos.
- Soporte de codigo en Python, Go, Java, PHP, JavaScript, Ruby y SQL.
- Codificacion simetrica sin prompts: la misma funcion `encode` sirve para consultas y documentos.
- Integracion con sentence-transformers y con text-embeddings-inference (endpoints compatibles).
- No soporta tool calling, agentes, vision ni audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en repositorios internos: indexar funciones y ficheros como vectores de 384 dimensiones y recuperar el codigo relevante ante una consulta en lenguaje natural, sin depender de coincidencias exactas de identificadores.
- Asistentes de IDE y autocompletado contextual: dado un comentario o una descripcion del comportamiento deseado, recuperar fragmentos de codigo similares del propio proyecto para sugerirlos al desarrollador.
- Generacion aumentada por recuperacion (RAG) sobre bases de codigo: alimentar a un LLM generador con los fragmentos mas relevantes recuperados por este modelo, mejorando la precision de respuestas sobre APIs internas.
- Busqueda text-to-SQL: emparejar preguntas de negocio con consultas SQL existentes, gracias al entrenamiento sobre SyntheticText2SQL (59,69 nDCG@10 en esa tarea).
- Deduplicacion y deteccion de codigo similar: comparar embeddings de fragmentos para identificar funciones duplicadas o casi duplicadas en grandes bases de codigo.
- Documentacion tecnica y soporte: responder preguntas de Stack Overflow o foros internos recuperando el hilo o la respuesta mas relevante (90,97 nDCG@10 en StackOverflowQA).
- Traduccion y migracion de codigo asistida: localizar implementaciones equivalentes entre lenguajes para apoyar tareas de portado (tareas CodeTransOcean).
- Filtrado de datasets de codigo: clasificar pares instruccion-codigo por similitud semantica en pipelines de curacion de datos de entrenamiento.

## Benchmarks y rendimiento

Resultados en CoIR (MTEB), nDCG@10 x100, medidos a 8.192 tokens con mteb 2.27.8. La base se midio de la misma forma; las puntuaciones de otros modelos provienen del repositorio de resultados de MTEB.

| Tarea | Base (granite r2) | Este modelo |
|---|---|---|
| AppsRetrieval | 13,48 | 30,75 |
| CodeFeedbackMT | 52,20 | 81,19 |
| CodeFeedbackST | 76,84 | 81,26 |
| CodeSearchNetCCRetrieval | 48,42 | 75,97 |
| CodeTransOceanContest | 77,63 | 80,00 |
| CodeTransOceanDL | 33,63 | 34,84 |
| CosQA | 35,40 | 33,84 |
| COIRCodeSearchNetRetrieval | 60,42 | 79,90 |
| StackOverflowQA | 90,04 | 90,97 |
| SyntheticText2SQL | 46,44 | 59,69 |
| Media | 53,45 | 64,84 |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K); no aplican a un modelo de embeddings.

## Requisitos de hardware

- Inferencia muy ligera: 47,6M de parametros (repo de 0,2 GB en safetensors), cabe holgadamente en cualquier GPU consumer.
- VRAM estimada: por debajo de 1 GB en fp32 para el modelo; con batches grandes y contexto de 8.192 tokens, unos pocos GB.
- GPU recomendadas: cualquier GPU moderna; una RTX 4090 o incluso GPUs de gama baja son suficientes. En CPU es viable para cargas moderadas.
- Despliegue: sentence-transformers, text-embeddings-inference (endpoints compatibles), y compatible con los backends habituales de la libreria (PyTorch, ONNX). No se documenta soporte explicito de llama.cpp u Ollama (no es un modelo generativo).
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera alta capacidad de procesamiento por lotes, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dim. embedding | CoIR (nDCG@10) | Licencia |
|---|---|---|---|---|---|
| denserepr-code-48M-pretrain-EN-v1 | 47,6M | 8.192 | 384 | 64,84 | Apache-2.0 |
| granite-embedding-small-english-r2 (base) | ~47M | 8.192 | 384 | 53,45 | Apache-2.0 |
| denserepr-code-48M-EN-v1 (version afinada) | 47,6M | 8.192 | 384 | no disponible | Apache-2.0 |

La comparativa con otros modelos de embeddings de codigo de terceros no esta disponible en la informacion proporcionada; el autor afirma que es el mejor modelo denso de un solo vector por debajo de 80M de parametros en CoIR a fecha de 2026-11-14, sin listar los modelos comparados.

## Limitaciones y advertencias

- Consultas solo en ingles; el codigo cubre principalmente los seis lenguajes de cornstack (Python, Go, Java, PHP, JavaScript, Ruby) mas SQL. Otros lenguajes pueden rendir peor.
- Es la etapa de preentrenamiento: existe una version afinada (denserepr-code-48M-EN-v1) que probablemente rinda mejor en uso final.
- Riesgo de recuperacion irrelevante en consultas ambiguas o muy alejadas de la distribucion de entrenamiento; los embeddings densos pueden confundir fragmentos sintacticamente similares pero semanticamente distintos.
- Rendimiento inferior al base en CosQA (33,84 frente a 35,40), lo que indica degradacion en esa tarea concreta.
- No es un modelo generativo: no produce texto, codigo ni razonamiento; solo vectores. No soporta tool calling ni agentes.
- Licencia Apache-2.0 permite uso comercial, pero es un modelo modificado de IBM y no debe presentarse como un modelo de IBM; requiere atribucion segun la model card.
- Los datos de entrenamiento incluyen fuentes con licencias variadas (CC-BY-4.0, MIT, CC-BY-SA); conviene revisar la procedencia si se usa en productos comerciales.
- No se documentan sesgos especificos; al entrenarse sobre codigo publico, puede heredar sesgos de estilo y ecosistema (predominio de ciertos lenguajes y convenciones).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/f4roukb/denserepr-code-48M-pretrain-EN-v1
- Version afinada: https://huggingface.co/f4roukb/denserepr-code-48M-EN-v1
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-small-english-r2
- Dataset cornstack: https://huggingface.co/datasets/lightonai/cornstack
- Dataset F2LLM-v2: https://huggingface.co/datasets/codefuse-ai/F2LLM-v2
- Coleccion CoIR-Retrieval: https://huggingface.co/CoIR-Retrieval
- Dataset StackOverflowQA: https://huggingface.co/datasets/mteb/StackOverflowQA
