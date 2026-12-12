# nathanb1/scm-minilm-l6-onnx

## Resumen

`nathanb1/scm-minilm-l6-onnx` es una exportacion a formato ONNX del modelo de embeddings de frases `sentence-transformers/all-MiniLM-L6-v2`, publicado por el usuario nathanb1 para su uso con la herramienta SCM (concretamente mediante el comando `scm encoders pull`). No se trata de un modelo nuevo ni de un entrenamiento adicional: es una conversión del checkpoint original (revision `1110a243fdf4706b3f48f1d95db1a4f5529b4d41`) a un grafo ONNX de opset 17, acompanado de un tokenizer derivado del original y un fichero `manifest.json` con los detalles de exportacion y paridad.

El modelo subyacente, MiniLM-L6-v2, es un transformer encoder de 6 capas (~22,7 millones de parametros, dimension de embedding 384) destilado por Microsoft Research a partir de un BERT-base mediante destilacion de auto-atencion, y adaptado a embeddings de frases por UKP Lab y Hugging Face segun el esquema Sentence-BERT. Su proposito es generar representaciones vectoriales densas de frases y parrafos para tareas de similitud semantica, busqueda y clustering.

La relevancia de esta ficha es acotada: el repositorio tiene un uso muy bajo (16 descargas, 0 likes) y su interes practico reside en que ofrece el modelo en un formato ONNX listo para inferencia sin dependencia de PyTorch, util para despliegues ligeros en CPU. La licencia Apache-2.0 del modelo original se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-style, MiniLM destilado), exportado a ONNX (opset 17) |
| Parametros totales | Aproximadamente 22,7 M (modelo base MiniLM-L6-v2; no confirmado en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base tiene un maximo de 256 tokens de entrada) |
| Tipos de cuantizacion | No disponible (el repositorio contiene `model.onnx`; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`), mas `tokenizer.json` y `manifest.json` |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base `all-MiniLM-L6-v2`: un transformer encoder de 6 capas con atencion multi-cabeza completa, derivado de un BERT-base mediante la tecnica de destilacion de auto-atencion propuesta en MiniLM (Wang et al., 2020), que reduce el numero de capas manteniendo el comportamiento de las matrices de atencion del profesor. Sobre esa base, Sentence-BERT (Reimers y Gurevych, 2019) introduce el entrenamiento siames con pooling (mean pooling) para producir embeddings de frase comparables mediante similitud coseno, evitando el coste de emparejar frases una a una.

En esta publicacion concreta no se ha realizado entrenamiento adicional: el autor documenta unicamente la exportacion a ONNX con opset 17, un `tokenizer.json` derivado del tokenizer original (vocabulario sin cambios, pero con ajustes distintos de padding y truncacion) y un `manifest.json` que recoge detalles de exportacion y paridad. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ya que corresponden al modelo original y no se detallan en esta model card.

## Capacidades

- Generacion de embeddings densos de frases y parrafos (vectores de dimension 384 en el modelo base).
- Calculo de similitud semantica entre textos mediante similitud coseno.
- Busqueda semantica y recuperacion de informacion (retrieval) sobre corpus indexados por embeddings.
- Clustering y deduplicacion de textos por proximidad vectorial.
- Clasificacion de textos mediante embeddings como caracteristicas de entrada.
- Inferencia sin PyTorch gracias al formato ONNX (ejecutable con ONNX Runtime).
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modos de razonamiento explicito; es exclusivamente un encoder de representaciones.
- Capacidades multilingues: no disponibles en la informacion proporcionada (el modelo base esta orientado principalmente al ingles).

## Casos de uso

- Busqueda semantica en documentacion interna: indexar los fragmentos con `model.onnx` y recuperar los mas cercanos a la consulta del usuario mediante similitud coseno, sin necesidad de infraestructura GPU.
- Deduplicacion de tickets de soporte: agrupar incidencias con embeddings y clustering para reducir el volumen de casos repetidos antes de asignarlos a agentes humanos.
- Clasificacion de correos o mensajes: usar el embedding como entrada a un clasificador ligero (regresion logistica o MLP pequeno) para enrutar por tematica.
- Filtrado de contenido en pipelines de moderacion: comparar la similitud de un texto entrante contra una lista de ejemplos etiquetados como problematicos.
- Sistemas de recomendacion de articulos o preguntas frecuentes: calcular la cercania entre el historial del usuario y el catalogo de contenidos.
- Despliegue en entornos con recursos limitados o sin PyTorch: al ser ONNX, puede ejecutarse con ONNX Runtime en CPU en servicios serverless o contenedores pequenos, con un coste de memoria bajo (repo de 0,1 GB).
- Preprocesamiento para RAG ligero: generar embeddings de chunks de documentos en un pipeline previo a un LLM generador, siempre que la ventana de 256 tokens del modelo base sea suficiente para el tamano de chunk elegido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en la mayoria de despliegues; el modelo (~22,7 M de parametros) ocupa del orden de decenas de MB en precision FP32 y puede ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede servir para lotes pequenos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo, y tambien en CPU.
- Opciones de despliegue: ONNX Runtime (principal, dado el formato), y potencialmente otros runtimes compatibles con ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un encoder de 6 capas, la latencia esperada es baja en CPU, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nathanb1/scm-minilm-l6-onnx | ~22,7 M (base) | No disponible (base: 256 tokens) | ONNX | Apache-2.0 | Hugging Face (16 descargas) |
| sentence-transformers/all-MiniLM-L6-v2 | ~22,7 M | 256 tokens (modelo base) | safetensors / PyTorch | Apache-2.0 | Hugging Face (modelo original, ampliamente usado) |
| sentence-transformers/paraphrase-MiniLM-L6-v2 | ~22,7 M | 256 tokens (modelo base) | safetensors / PyTorch | Apache-2.0 | Hugging Face |
| BAAI/bge-small-en-v1.5 | ~33 M | 512 tokens | safetensors / PyTorch | MIT | Hugging Face |

La comparativa se limita a modelos de la misma categoria (encoders de embeddings de frases de tamano pequeno). Los datos de los modelos alternativos provienen de sus fichas publicas y no se han verificado en la informacion proporcionada para este repositorio; se indican como referencia orientativa.

## Limitaciones y advertencias

- Es una exportacion, no un modelo nuevo: cualquier limitacion del modelo base (`all-MiniLM-L6-v2`) se hereda, incluida su ventana de entrada de 256 tokens en el modelo original.
- El modelo base esta orientado principalmente al ingles; el rendimiento en castellano no esta documentado en la informacion disponible.
- No sirve para generacion de texto ni para tareas generativas; solo produce embeddings.
- Riesgo de alucinacion: no aplica en sentido estricto al no generar texto, pero los embeddings pueden producir similitudes enganosas en dominios muy especializados o con vocabulario fuera de distribucion.
- Sesgos: no documentados en la informacion proporcionada; el modelo base puede reflejar sesgos de sus datos de entrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene conservar el aviso de licencia y la atribucion al modelo original.
- El repositorio tiene un uso muy bajo (16 descargas, 0 likes) y no hay evidencia de validacion por terceros; la fecha de creacion indicada (2026) resulta atipica y conviene verificar la integridad de los ficheros antes de usarlos en produccion.
- No se documentan variantes cuantizadas ni pruebas de paridad numerica mas alla de la mencion del `manifest.json`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nathanb1/scm-minilm-l6-onnx
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Paper Sentence-BERT (Reimers y Gurevych, 2019): https://arxiv.org/abs/1908.10084
- Paper MiniLM (Wang et al., 2020): https://arxiv.org/abs/2002.10957
