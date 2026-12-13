# crystas/distilbert-command-data-tagger

## Resumen

distilbert-command-data-tagger es un modelo ligero derivado de distilbert-base-uncased, publicado por el usuario crystas, que resuelve una tarea doble en un unico pase de inferencia: clasificacion de intencion (intent classification) y etiquetado de datos o reconocimiento de entidades nombradas (NER) sobre comandos de usuario en lenguaje natural. El modelo esta orientado a asistentes de productividad que interpretan ordenes como "bold this sentence" o "send email to john@example.com" y las traducen en una intencion estructurada mas los datos extraidos necesarios para ejecutarla.

La relevancia practica del modelo esta en su formato de despliegue: se distribuye exclusivamente como grafo ONNX (joint_command_parser.onnx junto con su fichero de pesos externo) e incluye un handler de endpoint personalizado, lo que permite ejecutarlo en CPU con ONNX Runtime sin dependencias de GPU. El repositorio ocupa aproximadamente 0,5 GB y la licencia es MIT, lo que facilita su integracion comercial.

Se trata de un modelo muy acotado: la longitud maxima de secuencia es de 64 tokens, el vocabulario de intenciones es cerrado (19 clases mas la clase de fallback unknown) y solo soporta ingles. No es un modelo generativo ni de proposito general, sino un clasificador especializado para un dominio concreto de comandos de edicion de documentos, correo electronico y mensajes directos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo DistilBERT (destilado de BERT) con dos cabezas de clasificacion (intent y NER) |
| Parametros totales | no disponible en la informacion proporcionada (modelo base distilbert-base-uncased, aproximadamente 66 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens (max sequence length) |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (joint_command_parser.onnx + joint_command_parser.onnx.data) |

## Arquitectura y entrenamiento

El modelo parte de distilbert-base-uncased, un encoder transformer de 6 capas obtenido por destilacion de BERT-base, y anade dos cabezas de salida sobre la representacion del token CLS y de la secuencia: una cabeza de logits de intencion (clasificacion a nivel de frase) y una cabeza de logits de etiquetado por token para NER o data tagging. Ambas salidas se obtienen en una unica pasada del grafo ONNX, que devuelve dos tensores (intent_logits y ner_logits).

El entrenamiento se realizo de forma conjunta (joint) para las dos tareas, segun indica el autor, pero la model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni detalles del procedimiento de ajuste fino. El tokenizador utilizado en inferencia es el de distilbert-base-uncased, con padding a longitud fija de 64 y truncacion. La decodificacion de intencion aplica softmax y un umbral estricto de confianza de 0,65: por debajo de ese valor la prediccion se sustituye por unknown. La decodificacion NER toma el argmax por token y reconstruye los subtokens WordPiece eliminando el prefijo ## para recomponer las palabras extraidas.

## Capacidades

- Clasificacion de intencion en 19 clases cerradas mas la clase de fallback unknown, con umbral de confianza configurable a 0,65.
- Etiquetado de datos por token (NER) para extraer el texto objetivo de una edicion, direcciones de correo de destinatario o terminos de busqueda.
- Edicion de documentos: add_text, search_delete, prev_sentence_delete, bold, italic, underline.
- Navegacion: navigate_email, navigate_dm.
- Operaciones de correo: email_compose, email_send, email_reply, email_forward, email_delete, email_search.
- Operaciones de mensajeria directa: dm_send, dm_reply, dm_delete, dm_search.
- Inferencia en CPU mediante ONNX Runtime con el handler de endpoint incluido.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Asistente de edicion de documentos en aplicaciones de escritura: el modelo recibe comandos como "bold this sentence" o "delete previous sentence" y devuelve la intencion bold o prev_sentence_delete, que la aplicacion traduce en una accion sobre el editor. Es adecuado por su baja latencia en CPU y su ventana de 64 tokens, suficiente para comandos cortos.
- Redaccion y envio de correo por voz o texto: comandos como "send email to john@example.com" se clasifican como email_send y la cabeza NER extrae la direccion del destinatario, que el cliente de correo usa para rellenar el campo correspondiente.
- Busqueda dentro de correo y mensajes: la intencion email_search o dm_search combinada con el termino extraido por NER permite lanzar consultas de busqueda en el backend del cliente sin que el usuario escriba en un formulario.
- Navegacion por interfaz conversacional: navigate_email y navigate_dm permiten a un asistente cambiar de vista dentro de una aplicacion de comunicaciones a partir de una frase natural.
- Respuesta y reenvio de mensajes: email_reply, email_forward, dm_reply y dm_delete cubren las operaciones habituales de gestion de bandeja de entrada y se pueden encadenar con la extraccion de datos para identificar el mensaje objetivo.
- Preprocesado de comandos en pipelines de automatizacion: el modelo actua como primer eslabon que normaliza lenguaje natural a una estructura (intencion mas datos) antes de invocar logica de negocio o APIs, reduciendo el coste frente a un LLM generativo.
- Despliegue en entornos de bajos recursos: al ejecutarse con ONNX Runtime en CPU y ocupar 0,5 GB, encaja en dispositivos edge, contenedores pequenos o endpoints serverless con poca memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo documentado; el handler usa CPUExecutionProvider y no requiere GPU.
- Memoria en CPU estimada: el repositorio ocupa 0,5 GB, por lo que la huella de memoria del proceso es del orden de varios cientos de MB incluyendo tokenizador y runtime.
- GPU recomendadas: no disponible; no se documenta ejecucion en GPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer si se configura un provider CUDA de ONNX Runtime, aunque no es el modo previsto por el autor.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), Hugging Face Inference Endpoints con el handler.py incluido (tag endpoints_compatible), y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponible; al tratarse de un DistilBERT con secuencia fija de 64 tokens, la latencia esperada en CPU es baja, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| crystas/distilbert-command-data-tagger | no disponible (base DistilBERT, ~66 M) | 64 tokens | Intent + NER conjunto, dominio cerrado | MIT | ONNX |
| distilbert-base-uncased | ~66 M | 512 tokens | Representaciones generales, requiere cabeza propia | Apache 2.0 | safetensors / PyTorch |
| BERT-base-uncased | ~110 M | 512 tokens | Representaciones generales, requiere cabeza propia | Apache 2.0 | safetensors / PyTorch |

La comparacion con los modelos base es estructural: este modelo es un ajuste fino especializado de distilbert-base-uncased con dos cabezas y un vocabulario de intenciones cerrado, mientras que los modelos base no resuelven la tarea sin entrenamiento adicional. No se dispone de datos de rendimiento comparativo entre este modelo y alternativas de la misma categoria.

## Limitaciones y advertencias

- Ventana de contexto muy corta: 64 tokens, con truncacion silenciosa de entradas mas largas, lo que puede perder informacion en comandos extensos.
- Solo ingles: no hay soporte documentado para castellano ni otros idiomas.
- Dominio cerrado: las 19 intenciones cubren exclusivamente edicion de documentos, correo y mensajes directos; cualquier otro comando cae en unknown o se clasifica erroneamente.
- Umbral de fallback fijo de 0,65: no es configurable en el handler publicado y puede provocar rechazos en comandos validos con baja confianza.
- Riesgo de alucinacion en la extraccion NER: la decodificacion por argmax por token puede generar spans incompletos o mal alineados si el texto no sigue el formato esperado.
- Sin datos de evaluacion publicados: no se documentan metricas de precision, recall ni F1, lo que impide estimar la calidad en produccion.
- Sesgos: al derivar de distilbert-base-uncased, hereda los sesgos del corpus de preentrenamiento en ingles, no cuantificados en la informacion disponible.
- Repositorio con cero descargas y cero likes: no hay evidencia de uso en produccion ni validacion por la comunidad.
- Licencia MIT: permite uso comercial, pero el modelo base distilbert-base-uncased se distribuye bajo Apache 2.0, cuyas condiciones conviene verificar en el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crystas/distilbert-command-data-tagger
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- ONNX Runtime: https://onnxruntime.ai/
- Documentacion de Hugging Face Inference Endpoints (custom handler): https://huggingface.co/docs/inference-endpoints/guides/custom_handler
