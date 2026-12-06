# christianengel/Nemotron-3.5-Rerank-1B-ONNX

## Resumen

Nemotron-3.5-Rerank-1B-ONNX es la exportacion a formato ONNX del modelo de reranking de NVIDIA Nemotron-3.5-Rerank-1B-BF16, publicada por el usuario christianengel. Se trata de un cross-encoder de 1,14 mil millones de parametros construido sobre el backbone Ministral3Model con una cabeza lineal de scoring, atencion bidireccional y mean pooling. Su funcion es puntuar pares consulta-documento para tareas de recuperacion de informacion, es decir, reordenar un conjunto de candidatos devueltos por un retriever inicial segun su relevancia respecto a la consulta.

La relevancia de esta exportacion radica en que, en la fecha de publicacion (diciembre de 2026), el modelo original de NVIDIA no contaba con ninguna version ONNX en Hugging Face. El autor cubre ese hueco con dos variantes verificadas numericamente contra la referencia en PyTorch FP32: una version FP32 completa de 4,56 GB y una version cuantizada W8A32 de 1,97 GB que cabe en un unico fichero protobuf de menos de 2 GB. Ambas mantienen una correlacion de Pearson de 1,000 y 0,997 respectivamente sobre un conjunto de 12 pares consulta-documento, con un acuerdo de ranking por pares de 6/6 en ambos casos.

La exportacion es estrictamente texto a texto: excluye la torre de vision del modelo original y acepta unicamente `input_ids` y `attention_mask` para producir logits de relevancia. Esta pensada para su uso con onnxruntime en entornos de produccion donde PyTorch no esta disponible o donde se prefiere un grafo estatico con latencias predecibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en Ministral3Model (transformer) con cabeza lineal de scoring y atencion bidireccional |
| Parametros totales | 1,14 mil millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso trunca a 512 tokens) |
| Tipos de cuantizacion | FP32 y W8A32 (MatMulNBits, block_size=128, simetrica); FP16 descartado por desbordamiento a NaN |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (terminos originales de NVIDIA en LICENSE, NOTICE y THIRD_PARTY_NOTICES.md) |
| Formato de pesos | ONNX (model.onnx + model.onnx_data para FP32; model_q8_w8a32.onnx en un unico fichero para W8A32) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: procesa conjuntamente la consulta y el documento en una sola secuencia y produce una puntuacion escalar de relevancia mediante una cabeza lineal de una sola salida (`/score/MatMul`). El backbone es Ministral3Model con atencion bidireccional (no causal) y mean pooling sobre las representaciones, lo que es el patron habitual en rerankers de recuperacion. El modelo base fue entrenado por NVIDIA; esta exportacion no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La innovacion tecnica de esta ficha no esta en el entrenamiento sino en el proceso de exportacion. El autor documenta que la conversion estandar a FP16 del backbone Ministral3 desborda a NaN (Pearson r = NaN) incluso manteniendo LayerNorm, RMSNorm, Softmax y ReduceMean en FP32, por lo que FP16 se excluyo deliberadamente. En su lugar se ofrece W8A32 con cuantizacion MatMulNBits de 8 bits y bloque de 128, excluyendo de la cuantizacion la proyeccion de scoring de una sola salida: esa exclusion eleva la correlacion de Pearson de 0,9734 a 0,9970 y permite mantener todo el modelo en un unico fichero de menos de 2 GB. La verificacion se hizo contra `AutoModelForSequenceClassification` en PyTorch FP32 con `trust_remote_code=True` sobre 12 pares (6 relevantes y 6 irrelevantes en dominios de CUDA, Python, robotica, SQL, Rust y conocimiento general).

## Capacidades

- Reranking de pares consulta-documento: devuelve un logit escalar de relevancia por par, apto para reordenar candidatos de un retriever.
- Scoring de relevancia en dominios tecnicos diversos: los pares de verificacion cubren CUDA, Python, robotica, SQL, Rust y conocimiento general.
- Procesamiento por lotes con padding y truncacion mediante el tokenizer de Hugging Face (`AutoTokenizer`), con `max_length` configurable.
- Inferencia en CPU y GPU via onnxruntime (CPUExecutionProvider y CUDAExecutionProvider documentados en la tabla de latencias).
- Alcance estrictamente texto a texto: no incluye la torre de vision del modelo original.
- No se documentan capacidades de generacion, tool calling, agentes ni modo thinking: es un modelo discriminativo de ranking, no generativo.

## Casos de uso

- Reranking en pipelines RAG: tras una busqueda vectorial o lexica que devuelve decenas de candidatos, el modelo puntua cada par consulta-documento y reordena para que los fragmentos mas relevantes entren en el contexto del LLM generador. Su tamano de 1,14B y su latencia de decenas de milisegundos en GPU lo hacen viable como etapa intermedia.
- Busqueda empresarial sobre documentacion tecnica: el modelo demuestra capacidad de discriminacion en dominios como CUDA, SQL y Rust, por lo que encaja en buscadores internos de documentacion de ingenieria donde el vocabulario especializado penaliza a los retrievers puramente semanticos.
- Despliegue en entornos sin PyTorch: la variante ONNX permite servir el reranker en infraestructura basada en onnxruntime, con un grafo estatico y sin dependencia del stack de PyTorch, lo que simplifica el empaquetado en contenedores.
- Servicio de bajo coste en CPU: la variante W8A32 ofrece una latencia p50 de 504 ms en CPU a 128 tokens (3,89 veces mas rapida que PyTorch FP32), adecuada para servicios con trafico moderado que no justifican GPU.
- Filtrado de candidatos en pipelines de evaluacion de calidad: dado un conjunto de respuestas o documentos candidatos y una consulta o criterio, el modelo puntua la relevancia para descartar los irrelevantes antes de una revision humana o de una etapa de generacion.
- Componente en sistemas de recomendacion de contenido textual: el par consulta-documento puede reinterpretarse como perfil de interes y articulo, usando el logit como senal de afinidad dentro de un ranking mas amplio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible, ya que el modelo es un reranker y no un modelo generativo. La unica evaluacion publicada es la de paridad y latencia de la exportacion frente a la referencia en PyTorch FP32:

| Variante | Tamano total | Pearson r vs PT FP32 | Diferencia media absoluta | Diferencia maxima absoluta | Acuerdo de ranking por pares | CPU p50 (128 tok) | RTX 3090 p50 (128 tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| PyTorch FP32 (referencia) | — | 1,000000 | 0,00000 | 0,00000 | 6/6 | 1.963,59 ms | — |
| ONNX FP32 | 4.564,3 MB | 1,000000 | 0,00000 | 0,00001 | 6/6 | 1.406,28 ms (1,40x) | 20,59 ms |
| ONNX W8A32 (MatMulNBits) | 1.974,4 MB | 0,996987 | 0,01044 | 0,03229 | 6/6 | 504,40 ms (3,89x) | 27,42 ms |

## Requisitos de hardware

- VRAM estimada: la variante FP32 ocupa 4,56 GB en disco y requiere al menos ese espacio en memoria; la variante W8A32 ocupa 1,97 GB, por lo que cabe en GPUs consumer con 4 GB o mas de VRAM.
- GPU recomendadas: RTX 3090 (referencia medida por el autor, 20,59 ms p50 en FP32 y 27,42 ms p50 en W8A32 a 128 tokens). Cualquier GPU con soporte de CUDAExecutionProvider de onnxruntime deberia funcionar; no se documentan medidas en A100 o H100.
- Cabe en GPU consumer: si, la variante W8A32 en GPUs de 4 GB o mas; la FP32 en GPUs de 6 GB o mas.
- Opciones de despliegue: onnxruntime con CPUExecutionProvider o CUDAExecutionProvider, segun el quickstart documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un cross-encoder ONNX de este tipo.
- Latencia y throughput: p50 de 20,59 ms (FP32) y 27,42 ms (W8A32) en RTX 3090 a batch 1 y 128 tokens; p50 de 1.406,28 ms (FP32) y 504,40 ms (W8A32) en CPU en las mismas condiciones. No se documenta throughput agregado con lotes mayores.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la informacion proporcionada. La comparacion natural seria contra el modelo original nvidia/Nemotron-3.5-Rerank-1B-BF16 en PyTorch, que sirve como referencia de paridad en la tabla anterior, pero no se aportan sus metricas de calidad de ranking en benchmarks publicos. Tampoco se documentan alternativas como bge-reranker o Cohere Rerank en esta informacion.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Rerank-1B-ONNX | 1,14B | no disponible | ONNX | openmdw-1.1 | Hugging Face |
| nvidia/Nemotron-3.5-Rerank-1B-BF16 | 1,14B | no disponible | PyTorch (BF16) | openmdw-1.1 | Hugging Face |
| Otros rerankers | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo discriminativo, no generativo: no produce texto, solo logits de relevancia; no debe esperarse de el generacion, razonamiento explicito ni tool calling.
- Sin torre de vision: la exportacion cubre solo texto a texto, por lo que no puede rerankear imagenes o documentos multimodales.
- FP16 no es viable: la conversion estandar del backbone a FP16 desborda a NaN, por lo que no existe una variante FP16 intermedia; las opciones son FP32 o W8A32.
- La cuantizacion W8A32 introduce desviaciones pequenas pero medibles (Pearson r de 0,9970, diferencia maxima absoluta de 0,03229); en aplicaciones donde el orden exacto de los candidatos sea critico, conviene validar contra FP32.
- La evaluacion de paridad se hizo sobre solo 12 pares consulta-documento, un conjunto muy reducido que no garantiza el comportamiento en dominios no cubiertos.
- Idiomas soportados no documentados: no hay informacion sobre el rendimiento multilingue del modelo.
- Licencia openmdw-1.1 con terminos originales de NVIDIA: es responsabilidad del usuario revisar LICENSE, NOTICE y THIRD_PARTY_NOTICES.md antes de un uso comercial.
- Riesgo de sesgo y alucinacion: no documentado en la informacion proporcionada; al ser un reranker, el riesgo principal es ordenar mal documentos ambiguos o favorecer sesgos presentes en los datos de entrenamiento de NVIDIA, no la generacion de contenido falso.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopcion ni de validacion independiente por parte de la comunidad.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/christianengel/Nemotron-3.5-Rerank-1B-ONNX)
- [Modelo base nvidia/Nemotron-3.5-Rerank-1B-BF16](https://huggingface.co/nvidia/Nemotron-3.5-Rerank-1B-BF16)
- [Licencia openmdw-1.1](https://openmdw.ai/license/1-1/)
