# flintglass/Gemma-4-E4B-PrismExtract

## Resumen

Flintglass Gemma-4-E4B-PrismExtract es un ajuste fino del modelo multimodal `google/gemma-4-e4b-it` de Google, publicado por el usuario flintglass. Su proposito es especializarse en extraccion estructurada de datos: recibe un documento y un JSON Schema y devuelve un objeto JSON que cumple estrictamente ese esquema, sin texto adicional, sin bloques de codigo Markdown y respetando invariantes aritmeticas entre campos. El modelo conserva intactos los codificadores de vision y audio del modelo base, por lo que mantiene la compatibilidad multimodal de Gemma 4.

El modelo tiene 7.941.100.832 parametros (aproximadamente 7,9 mil millones) segun los pesos en safetensors, aunque la nomenclatura "E4B" del modelo base sugiere una variante eficiente de 4B; el autor etiqueta el modelo como "Edge 4B". Se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales, y esta entrenado exclusivamente sobre el corpus `flintglass/PrismExtract-Hard-Corpus`, tambien Apache-2.0.

Su relevancia radica en que, segun la model card, un modelo de este tamano supera en exactitud de coincidencia estricta a modelos frontier entre 30 y 160 veces mas grandes en esquemas JSON no vistos durante el entrenamiento (OOD), manteniendo el 100% de validez de esquema y de invariantes matematicas entre campos. Esto lo posiciona como una alternativa ligera para pipelines de extraccion en produccion y despliegue en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Gemma 4; codificadores de vision y audio congelados |
| Parametros totales | 7.941.100.832 (aprox. 7,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (5,0 GB), Q5_K_M (5,4 GB), Q8_0 (7,5 GB); pesos completos en bfloat16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-e4b-it`, un transformer multimodal de Gemma 4 que procesa texto, imagen y audio. El ajuste fino se centra en la cabeza de generacion de texto para especializarla en extraccion estructurada; los codificadores de vision y audio permanecen congelados y sin modificar, de modo que el modelo conserva la compatibilidad multimodal completa del base. La arquitectura subyacente es un transformer decoder-only con atencion estandar, aunque la model card no detalla configuraciones de capas, dimensiones ocultas ni mecanismos de atencion especificos.

El entrenamiento se realizo sobre el corpus `flintglass/PrismExtract-Hard-Corpus`, compuesto por documentos con esquemas JSON anidados estrictos, fechas en formato ISO-8601, enumeraciones, campos anulables para evitar alucinaciones y restricciones aritmeticas entre campos. La model card no especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; unicamente indica que el corpus es 100% Apache-2.0. La innovacion destacable es el entrenamiento orientado a invariantes matematicas entre campos y a la salida de JSON crudo sin preambulos ni fences, verificado con decodificacion greedy y `enable_thinking=False`.

## Capacidades

- Extraccion estructurada de JSON a partir de documentos y un JSON Schema objetivo, con salida de JSON crudo sin bloques de codigo ni texto adicional.
- Cumplimiento estricto de esquemas anidados, enumeraciones, campos anulables y fechas ISO-8601.
- Verificacion de invariantes aritmeticas entre campos (por ejemplo, coherencia de totales y subtotales).
- Procesamiento multimodal de imagen y texto, heredado del modelo base Gemma 4 (codificadores de vision y audio intactos).
- Generacion de texto conversacional y respuesta a instrucciones en formato chat.
- Soporte de plantilla de chat con opcion de desactivar el modo de razonamiento (`enable_thinking=False`), con etiquetas think segun la model card.
- Capacidad multilingue limitada al ingles segun la model card.
- No se documenta soporte explicito de tool calling ni de razonamiento multi-paso agentico.

## Casos de uso

- Extraccion de datos de facturas y documentos financieros: el modelo recibe el texto o la imagen de una factura y un esquema con campos como `invoice_id`, `due_date` y `total_usd`, y devuelve el JSON validado, incluyendo campos anulables cuando el dato no aparece. Es adecuado por su 100% de validez de esquema y de invariantes aritmeticas.
- Procesamiento de formularios y documentos empresariales en pipelines ETL: se integra en un paso de extraccion que transforma documentos no estructurados en registros JSON conformes a un esquema corporativo, con salida cruda que evita postprocesado de fences o preambulos.
- Digitalizacion de registros medicos o legales con esquemas estrictos: la capacidad de manejar esquemas anidados y enumeraciones permite mapear campos a codigos controlados, y los campos anulables reducen el riesgo de inventar datos ausentes.
- Despliegue en el borde (edge): con cuantizaciones GGUF de 5,0 GB (Q4_K_M) puede ejecutarse en hardware consumer, lo que habilita extraccion local en dispositivos sin conexion para datos sensibles.
- Validacion de documentos con vision: al conservar el codificador de vision, puede extraer datos directamente de imagenes de documentos escaneados o fotografias, sin necesidad de un paso OCR separado.
- Automatizacion de atencion al cliente con extraccion de entidades: a partir de conversaciones o correos, el modelo puede poblar esquemas de tickets o CRM con campos estructurados y fechas normalizadas.
- Generacion de datos sinteticos conformes a esquema para pruebas: el modelo puede producir JSON valido contra un esquema dado, util para generar fixtures de test en pipelines de integracion.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados con decodificacion greedy (`temperature=0.0`, `enable_thinking=False`) y validacion determinista de esquema, invariantes matematicas y coincidencia exacta campo a campo:

| Modelo | Parametros | Val EM (300) | Hard Test EM (700) | Unseen OOD Schema EM (665) | Esquema / Matematicas / JSON crudo | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|
| google/gemma-4-31b-it (base) | 31B | — | 94,00% | 93,67% | 100% / 100% / 100% | — |
| deepseek-ai/DeepSeek-V3.2 | 671B | — | 94,86% | 94,71% | 100% / 100% / 100% | — |
| openai/gpt-oss-120b | 120B | — | 96,00% | 96,00% | 100% / 100% / 100% | — |
| flintglass/GPT-OSS-20B-PrismExtract | 20B | 94,33% | 96,14% | 96,54% | 100% / 100% / 100% | — |
| google/gemma-4-e4b-it (base) | E4B | 89,67% | 95,43% | 95,49% | 100% / 100% / 100% | 267,8 |
| flintglass/Gemma-4-E4B-PrismExtract | E4B | 97,67% | 97,43% | 97,29% | 100% / 100% / 100% | 234,4 |
| Delta frente al base gemma-4-e4b-it | — | +8,00 pts | +2,00 pts | +1,80 pts | — | -12,5% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB para los pesos completos (7,9 B parametros a 2 bytes por parametro), mas overhead de activaciones y cache KV.
- Cuantizaciones GGUF: Q4_K_M ocupa 5,0 GB, Q5_K_M 5,4 GB y Q8_0 7,5 GB, segun la model card.
- GPU recomendadas: A100 o H100 para inferencia en bfloat16 con contexto largo; RTX 4090 (24 GB) para pesos completos; GPUs consumer con 8-12 GB para cuantizaciones Q4_K_M o Q5_K_M.
- Cabe en GPU consumer: si, con cuantizaciones GGUF de 5,0-7,5 GB en tarjetas de 8 GB o mas.
- Opciones de despliegue: transformers (con `AutoModelForImageTextToText`), llama.cpp y Ollama mediante los GGUF publicados; no se mencionan vLLM ni TGI en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Unseen OOD Schema EM | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| flintglass/Gemma-4-E4B-PrismExtract | 7,9 B | no disponible | 97,29% | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| flintglass/GPT-OSS-20B-PrismExtract | 20 B | no disponible | 96,54% | no disponible en la informacion | Hugging Face |
| google/gemma-4-e4b-it (base) | E4B | no disponible | 95,49% | no disponible en la informacion | Hugging Face |
| openai/gpt-oss-120b | 120 B | no disponible | 96,00% | no disponible en la informacion | no disponible en la informacion |

La comparativa se limita a los datos de la model card; no se dispone de informacion sobre contexto, licencia ni disponibilidad de los modelos alternativos mas alla de lo indicado.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente en ingles; el rendimiento en otros idiomas no esta documentado y probablemente sea inferior.
- Especializado en extraccion estructurada; su rendimiento en tareas generales de generacion, razonamiento abierto o codigo no se ha evaluado y puede degradarse respecto al modelo base.
- Los benchmarks son autoinformados por el autor y se basan en un corpus propio (`PrismExtract-Hard-Corpus`), lo que puede introducir sesgo de seleccion; no hay validacion independiente.
- Riesgo de alucinacion en campos no anulables: aunque el modelo usa campos nullable para mitigarlo, un esquema sin campos anulables puede forzar la invencion de valores.
- La longitud de contexto no esta documentada, lo que limita la planificacion de pipelines con documentos largos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion por parte de la comunidad.
- Aunque la licencia es Apache-2.0, el modelo base Gemma 4 puede estar sujeto a terminos adicionales de Google; conviene revisar la licencia del modelo base antes de un uso comercial.
- No se documenta soporte de tool calling ni de razonamiento agentico multi-paso, por lo que no es adecuado como orquestador de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismExtract
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismExtract-Hard-Corpus
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismExtract-GGUF
- Leaderboard PrismBench: https://huggingface.co/spaces/flintglass/PrismBench-Leaderboard
- Coleccion Flintglass Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
