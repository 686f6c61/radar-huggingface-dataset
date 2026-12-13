# AceVikings/system-one-qwen3.5-9b-extractor

## Resumen

System One Qwen3.5-9B Extractor es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-9B desarrollado por el usuario AceVikings. Su proposito es especializar el modelo base en la extraccion de datos estructurados en formato JSON a partir de texto no estructurado, como transcripciones OCR, hilos de correo electronico o transcripciones de conversaciones. El modelo recibe en un unico mensaje de usuario el texto fuente, la tarea a realizar y un JSON Schema que define la estructura de salida esperada.

El checkpoint publicado contiene los pesos fusionados en BF16 con 8.953.803.264 parametros en la arquitectura nativa `Qwen3_5ForCausalLM`. El ajuste se realizo mediante un piloto de aprendizaje supervisado de 1.000 ejemplos tras 250 actualizaciones del optimizador, y se distribuye bajo licencia Apache 2.0 heredada del modelo base. Incluye el tokenizador y la plantilla de chat de Qwen, y carga directamente en instalaciones recientes de Transformers o vLLM.

La relevancia de este modelo radica en su enfoque acotado: en lugar de competir en capacidades generales, se posiciona como una herramienta especializada para pipelines de extraccion de informacion donde la conformidad con un esquema JSON es critica. El autor recomienda temperatura 0 y desactivar las etiquetas think para extraccion en una sola pasada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer decoder-only) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `Qwen3_5ForCausalLM`, un transformer decoder-only del linaje Qwen3.5. El checkpoint publicado es el resultado de fusionar el adaptador ajustado con los pesos del modelo base `Qwen/Qwen3.5-9B` (revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a`) y exportar los pesos de generacion de texto junto con la configuracion. Se incluyen el tokenizador y la plantilla de chat originales de Qwen.

El entrenamiento consistio en un piloto de aprendizaje supervisado con 1.000 ejemplos de extraccion estructurada, que produjo el adaptador tras 250 actualizaciones del optimizador. No se especifica el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal no reside en la arquitectura, sino en la especializacion de la tarea: el modelo se entrena para recibir texto fuente, instruccion y JSON Schema en un unico mensaje y devolver JSON conforme al esquema.

## Capacidades

- Extraccion de datos estructurados en JSON a partir de texto no estructurado (OCR, correos, transcripciones).
- Generacion de salida conforme a un JSON Schema proporcionado por el usuario en el mismo mensaje.
- Procesamiento de documentos de entrada de distinta naturaleza (transcripciones, hilos de correo, conversaciones).
- Generacion de texto conversacional heredada del modelo base Qwen3.5-9B.
- Soporte de plantilla de chat de Qwen y modo de extraccion en una sola pasada con temperatura 0 y etiquetas think desactivadas.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingues especificas en la informacion disponible.

## Casos de uso

- Extraccion de campos de facturas y recibos: a partir de transcripciones OCR, el modelo recibe el texto y un esquema con campos como importe, fecha, emisor y numero de factura, y devuelve un JSON conforme para alimentar sistemas de contabilidad.
- Procesamiento de hilos de correo para CRM: se suministra el hilo completo y un esquema con datos de contacto, intencion y siguiente accion, y el modelo extrae la informacion estructurada para registrarla en el sistema.
- Normalizacion de transcripciones de conversaciones: se pasa la transcripcion y un esquema con participantes, temas tratados y acuerdos, y el modelo devuelve un JSON que puede indexarse en una base de datos.
- Pipelines de ingestion documental: integrado en un flujo ETL, el modelo actua como etapa de extraccion por documento, con temperatura 0 para reducir variabilidad entre ejecuciones.
- Enriquecimiento de tickets de soporte: se extraen campos como categoria, prioridad y producto afectado a partir del texto del ticket, usando un esquema fijo por cola de soporte.
- Extraccion de entidades en documentos legales o administrativos: se define un esquema con partes, fechas y clausulas y el modelo devuelve la estructura para revision humana posterior.

## Benchmarks y rendimiento

El autor reporta un resultado de calibracion interna (practica), no un benchmark publico estandar:

| Metrica | Resultado |
|---|---|
| Precision de hojas ponderada por complejidad (panel de 30 casos) | 56,96 % |
| Respuestas validas frente al esquema (panel de 30 casos) | 27/30 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos (8.953.803.264 parametros x 2 bytes), mas memoria para KV cache y activaciones; en la practica se recomienda al menos 24 GB.
- En cuantizacion de 8 bits: alrededor de 9-10 GB de pesos; en 4 bits: alrededor de 5-6 GB, aunque no se publican pesos cuantizados oficiales.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para BF16; GPUs consumer de 16 GB o menos requeririan cuantizacion.
- Opciones de despliegue: Transformers (carga directa segun el autor) y vLLM (soporte indicado en la model card); llama.cpp u Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| System One Qwen3.5-9B Extractor | 8,95 B | no disponible | Extraccion JSON con esquema | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9 B | no disponible | Proposito general | Apache 2.0 | Hugging Face |
| Alternativas de extraccion estructurada | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El resultado de calibracion (56,96 % de precision de hojas y 27/30 respuestas validas) es una medicion de practica sobre 30 casos, no una evaluacion exhaustiva; la precision real dependera del documento y de los campos solicitados.
- La conformidad con el esquema y la precision de los valores no estan garantizadas; se recomienda validacion posterior del JSON en produccion.
- No se documentan sesgos conocidos, pero al derivar de un modelo base general puede heredar los sesgos de este.
- Riesgo de alucinacion en campos ausentes del texto fuente; conviene definir campos opcionales y validar contra el documento original.
- No se especifican idiomas soportados ni longitud de contexto; el rendimiento multilingue y con documentos largos es incierto.
- El ajuste se realizo con solo 1.000 ejemplos y 250 actualizaciones, lo que limita la cobertura de dominios y formatos.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia upstream incluido.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AceVikings/system-one-qwen3.5-9b-extractor
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
