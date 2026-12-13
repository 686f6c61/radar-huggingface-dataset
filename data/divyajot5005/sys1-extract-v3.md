# divyajot5005/sys1-extract-v3

## Resumen

System One Extract v3 (identificador `divyajot5005/sys1-extract-v3`) es un modelo de generacion de texto afinado para extraccion estructurada de informacion. Recibe el texto de un documento, una peticion de extraccion y un esquema JSON a traves de la API de chat completions, y devuelve un objeto JSON que se ajusta a ese esquema. El autor es el usuario de Hugging Face `divyajot5005`, y la model card es deliberadamente minima: no documenta el proceso de entrenamiento, los datos utilizados ni los idiomas soportados.

El modelo se apoya en la arquitectura `qwen3_5_text` (familia Qwen 3.5, segun la etiqueta de la libreria transformers) y cuenta con 8.953.803.264 parametros totales segun los tensores en safetensors, es decir, aproximadamente 9.000 millones de parametros. El repositorio ocupa 10,0 GB y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales mas alla de las obligaciones de atribucion de dicha licencia.

Su relevancia practica esta en el nicho: la extraccion de datos estructurados desde documentos no estructurados (facturas, contratos, informes, correos) es una de las tareas empresariales con mayor demanda y donde los modelos generalistas suelen fallar en el cumplimiento estricto de esquemas. Este modelo declara estar especializado precisamente en esa tarea, con soporte explicito de salida JSON y compatibilidad con endpoints. No obstante, la ausencia de benchmarks publicados y el hecho de que el repositorio no tenga descargas ni likes en el momento de la consulta obligan a tratar sus capacidades declaradas como no verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia qwen3_5_text |
| Parametros totales | 8.953.803.264 (aprox. 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; compatible con compressed-tensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 10,0 GB) |

## Arquitectura y entrenamiento

La etiqueta `qwen3_5_text` y la libreria `transformers` indican que se trata de un transformer decoder-only de la familia Qwen 3.5, con aproximadamente 9.000 millones de parametros. La etiqueta `compressed-tensors` sugiere que la distribucion incluye pesos en formato comprimido o cuantizado, aunque la model card no detalla el esquema de cuantizacion ni el numero de bits. El modelo se presenta como una distribucion con "pesos, configuracion y activos de tokenizer modificados", lo que apunta a un ajuste fino (fine-tuning) sobre una base Qwen 3.5, no a un entrenamiento desde cero.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). La model card no menciona ningun paper, blog o repositorio asociado. Cualquier afirmacion sobre el proceso de entrenamiento seria especulativa y, por tanto, se omite.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante la API de chat completions.
- Extraccion estructurada: recibe texto de documento, instruccion de extraccion y esquema JSON, y devuelve un objeto JSON conforme al esquema.
- Salida JSON: la etiqueta `json` y la descripcion de la model card confirman el enfoque en serializacion JSON.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su despliegue en infraestructuras de inferencia gestionada.
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible (no se documenta).

## Casos de uso

- Extraccion de datos de facturas y recibos: el modelo recibe el texto OCR de una factura y un esquema con campos como `numero_factura`, `fecha`, `importe_total` e `iva`, y devuelve un JSON listo para insertar en un ERP. Es adecuado porque la tarea esta acotada y el esquema actua como contrato de salida.
- Procesamiento de contratos y polizas: a partir del texto de un contrato y un esquema de clausulas (partes, vigencia, penalizaciones), el modelo genera un JSON estructurado que alimenta un sistema de gestion documental. La ventana de contexto es desconocida, por lo que conviene trocear documentos largos.
- Enriquecimiento de correos y tickets de soporte: se pasa el cuerpo del mensaje y un esquema con `categoria`, `prioridad`, `producto` y `sentimiento`, y la salida JSON se enruta a un sistema de ticketing. La naturaleza conversacional del modelo permite incluir instrucciones de extraccion en el turno de sistema.
- Normalizacion de datos de formularios: extraer campos de formularios escaneados (texto OCR) a un esquema comun para deduplicacion y carga en base de datos, reduciendo el trabajo manual de revision.
- Pipeline de ingestion documental en RAG: usar el modelo como etapa de preprocesado que convierte documentos heterogeneos en registros JSON normalizados antes de indexarlos en un almacen vectorial.
- Validacion de extracciones en produccion: al devolver JSON conforme a esquema, la salida se puede validar con JSON Schema y reintentar con instrucciones corregidas, lo que encaja en flujos con control de calidad automatizado.
- Extraccion de entidades en investigacion: a partir de abstracts o informes, obtener JSON con entidades (autores, metodologias, metricas) para construir bases de datos bibliograficas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP16/BF16): aproximadamente 18 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 24 GB o mas.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 9-10 GB de pesos, con margen para cache KV; cabe en GPUs de 16 GB.
- VRAM estimada con cuantizacion de 4 bits: aproximadamente 5-6 GB de pesos; cabe en GPUs consumer de 8-12 GB, aunque la calidad de la extraccion estricta de esquemas puede degradarse.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en produccion; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090/4080 para cuantizacion 8 bits.
- Cabe en GPU consumer: si, en RTX 4090 en FP16 y en GPUs de 12-16 GB con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp/Ollama (previa conversion a GGUF), y endpoints compatibles con la API de chat completions. La etiqueta `compressed-tensors` sugiere compatibilidad con vLLM para pesos comprimidos.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sys1-extract-v3 | ~9B | no disponible | Extraccion JSON estructurada | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-7B-Instruct | 7B | 32K (128K en variantes) | Generacion general, JSON | Apache 2.0 | Amplia, muy usado |
| Llama 3.1 8B Instruct | 8B | 128K | Generacion general, tool calling | Llama 3.1 Community | Amplia, muy usado |
| Mistral 7B Instruct | 7B | 32K | Generacion general | Apache 2.0 | Amplia, muy usado |

La comparativa es orientativa: no hay benchmarks publicados de sys1-extract-v3 que permitan contrastar su calidad de extraccion frente a modelos generalistas del mismo tamano. La ventaja declarada es la especializacion en salida JSON conforme a esquema; la desventaja es la falta de validacion publica y de documentacion sobre contexto e idiomas.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad en extraccion estructurada, cumplimiento de esquemas ni robustez ante documentos ruidosos.
- Model card minima: no se documentan datos de entrenamiento, idiomas, contexto ni proceso de ajuste, lo que dificulta evaluar sesgos y cobertura.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar valores de campos ausentes en el documento; es imprescindible validar la salida contra el esquema y, cuando sea posible, contra el texto fuente.
- Cumplimiento de esquema no garantizado: la model card no especifica si la salida se restringe gramaticalmente al esquema (constrained decoding) o si solo se induce por prompt; en el segundo caso, pueden aparecer JSON invalidos.
- Contexto desconocido: no se puede planificar el troceado de documentos largos sin conocer la ventana real del modelo.
- Idiomas no declarados: no hay garantia de buen rendimiento en castellano ni en otros idiomas distintos del ingles.
- Licencia Apache 2.0: permite uso comercial, pero obliga a conservar avisos de copyright y licencia; ademas, el modelo base Qwen 3.5 puede tener sus propias condiciones que conviene revisar.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay comunidad que haya validado el modelo en produccion.
- Pesos comprimidos: la etiqueta `compressed-tensors` implica que la conversion a otros formatos (GGUF, FP16) puede requerir pasos adicionales y no esta documentada.

## Enlaces

- Hugging Face: https://huggingface.co/divyajot5005/sys1-extract-v3
