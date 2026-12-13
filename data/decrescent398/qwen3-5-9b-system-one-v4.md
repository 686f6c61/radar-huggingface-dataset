# Decrescent398/qwen3.5-9b-system-one-v4

## Resumen

qwen3.5-9b-system-one-v4 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-9B desarrollado por el usuario Decrescent398, orientado especificamente a la extraccion de informacion estructurada. El modelo recibe un contexto, una pregunta y un esquema JSON, y devuelve un unico objeto JSON compacto como respuesta. Esta disenado para funcionar en modo "system one", es decir, sin razonamiento explicito: la plantilla de chat desactiva por defecto el modo de pensamiento (thinking off), lo que prioriza la latencia baja frente a la profundidad de razonamiento.

El modelo se construyo mediante la fusion de dos checkpoints LoRA entrenados sobre el modelo base: uno inicial (v1) y otro con entrenamiento adicional sobre un conjunto de practica y documentos sinteticos (v2). La fusion aplica una extrapolacion de pesos en la direccion A -> B con la formula W = W0 + 1.5 x delta_B - 0.5 x delta_A, realizada en fp32 y almacenada en bf16. Esto mantiene exactamente la misma arquitectura, nombres de tensores y estructura de archivos que el modelo base.

Con 9.653.104.368 parametros totales (aproximadamente 9,65 mil millones), licencia Apache 2.0 y un tamano de repositorio de 19,3 GB en safetensors, el modelo resulta relevante para pipelines de extraccion de datos y generacion de salidas estructuradas donde se necesita un modelo de tamano medio, desplegable en infraestructura propia y con comportamiento determinista en formato JSON.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B, arquitectura qwen3_5) |
| Parametros totales | 9.653.104.368 (aproximadamente 9,65 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, con fusion calculada en fp32) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-9B, un transformer denso de aproximadamente 9,65 mil millones de parametros. El ajuste fino se realizo mediante LoRA sobre dos ejecuciones del mismo entrenamiento: el checkpoint A corresponde a la primera entrega (Decrescent398/qwen3.5-9b-system-one) y el checkpoint B a una version con entrenamiento adicional sobre el conjunto de practica y documentos sinteticos (Decrescent398/qwen3.5-9b-system-one-v2). La fusion final aplica extrapolacion de pesos en la direccion A -> B segun W = W0 + 1.5 x delta_B - 0.5 x delta_A, calculada en fp32 y almacenada en bf16. Esta tecnica busca desplazar los pesos mas alla del checkpoint B en la direccion de mejora observada entre A y B.

El modelo esta especializado en extraccion estructurada: se le proporciona un contexto, una pregunta y un esquema JSON, y genera un unico objeto JSON compacto. La plantilla de chat desactiva por defecto el modo de razonamiento (thinking off), lo que elimina la generacion de etiquetas think y reduce la latencia. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El entrenamiento se centro en la tarea de extraccion segun esquema, no en capacidades generales.

## Capacidades

- Extraccion de informacion estructurada: dado un contexto, una pregunta y un JSON Schema, devuelve un objeto JSON compacto que se ajusta al esquema.
- Generacion de salida estructurada (structured output) y JSON: la tarea principal para la que fue entrenado.
- Modo sin razonamiento (system one): la plantilla de chat desactiva el pensamiento por defecto, priorizando respuestas rapidas y directas.
- Procesamiento de contexto y pregunta: capacidad de interpretar documentos o contextos extensos para localizar y extraer los campos solicitados.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues especificas en la informacion disponible.

## Casos de uso

- Extraccion de campos en facturas y recibos: se proporciona el texto del documento como contexto, una pregunta sobre los campos a extraer y un esquema con los campos (importe, fecha, emisor), y el modelo devuelve un JSON listo para insertar en una base de datos.
- Procesamiento de curriculos: dado el texto de un CV y un esquema con nombre, experiencia, formacion y habilidades, el modelo genera un objeto JSON normalizado para sistemas de RRHH.
- Enriquecimiento de registros en pipelines ETL: el modelo actua como paso de extraccion sobre documentos no estructurados (correos, articulos, informes) y produce JSON que alimenta un almacen de datos, gracias a su salida compacta y ajustada a esquema.
- Clasificacion y etiquetado con esquema fijo: con un esquema que defina categorias y campos de confianza, el modelo etiqueta tickets de soporte o incidencias en un unico paso, sin cadena de razonamiento.
- Extraccion de entidades en dominios regulados: en documentos legales o financieros, se define un esquema con las entidades y relaciones relevantes y el modelo devuelve la estructura, lo que facilita la validacion posterior con reglas.
- Generacion de JSON para APIs: en un servicio interno, el modelo transforma lenguaje natural o texto libre en payloads JSON conformes a un esquema, reduciendo el trabajo de parseo y validacion en el cliente.
- Preprocesado para busqueda y RAG: el modelo extrae metadatos estructurados (fechas, autores, temas) de fragmentos de documentos para indexarlos y filtrar en un sistema de recuperacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo denso de aproximadamente 9,65 mil millones de parametros, en bf16 se requieren del orden de 19-20 GB solo para los pesos, mas memoria para el contexto y el runtime.
- En cuantizacion de 8 bits, la huella de pesos se reduce aproximadamente a la mitad (del orden de 10 GB); en 4 bits, a unos 5-6 GB, aunque no se documentan cuantizaciones oficiales para este modelo.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria esperar ejecucion en GPUs de 24 GB o mas en bf16, y en GPUs consumer de 8-16 GB con cuantizacion, pero estos datos no estan confirmados por el autor.
- Opciones de despliegue: no documentadas. Al mantener la misma arquitectura y estructura de archivos que Qwen3.5-9B, podria servirse con runtimes compatibles con dicho modelo base, pero no se confirma en la model card.
- Latencia y throughput: no disponibles. El diseno sin razonamiento (thinking off) busca reducir la latencia frente a modelos con cadena de pensamiento, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-9b-system-one-v4 | 9,65 mil millones | no disponible | Extraccion JSON estructurada, sin razonamiento | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9,65 mil millones | no disponible | Modelo generalista | no disponible en la informacion | Hugging Face |
| Decrescent398/qwen3.5-9b-system-one (v1) | 9,65 mil millones | no disponible | Extraccion JSON estructurada (version previa) | Apache 2.0 | Hugging Face |
| Decrescent398/qwen3.5-9b-system-one-v2 | 9,65 mil millones | no disponible | Extraccion JSON estructurada (version previa) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado para extraccion segun esquema; su rendimiento en tareas generales de conversacion, codigo o matematicas puede degradarse respecto al modelo base.
- Sin razonamiento explicito: al desactivar el modo thinking por defecto, puede fallar en tareas de extraccion que requieran inferencia compleja o multi-paso.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar valores o campos no presentes en el contexto; la salida JSON deberia validarse contra el esquema y contra el texto fuente.
- Sin datos publicados de benchmarks, contexto, idiomas ni cuantizaciones: no es posible verificar su calidad frente a alternativas con datos objetivos.
- Idiomas no especificados: no se documenta el soporte multilingue; conviene evaluar el comportamiento en castellano antes de usarlo en produccion.
- Adherencia al esquema no garantizada: no se documenta el uso de gramaticas o decodificacion restringida, por lo que la salida podria no cumplir el JSON Schema en casos limite.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B, cuyos terminos no se detallan en la informacion disponible.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad, por lo que se recomienda una evaluacion propia antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Decrescent398/qwen3.5-9b-system-one-v4
- Version previa v1: https://huggingface.co/Decrescent398/qwen3.5-9b-system-one
- Version previa v2: https://huggingface.co/Decrescent398/qwen3.5-9b-system-one-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
