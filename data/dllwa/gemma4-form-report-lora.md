# dllwa/gemma4-form-report-lora

## Resumen

`dllwa/gemma4-form-report-lora` es un adaptador LoRA (Low-Rank Adaptation) desarrollado por el usuario dllwa sobre el modelo base `google/gemma-4-31B-it`. Su funcion es especializar un modelo de lenguaje de gran tamano en la tarea de rellenar formularios administrativos coreanos: recibe una plantilla de documento vacia y una peticion en lenguaje natural (notas, lenguaje coloquial o tablas pegadas), y devuelve un borrador que respeta la estructura del formulario y rellena unicamente los campos con valores presentes en la peticion.

El adaptador tiene un tamano de repositorio de 0,5 GB y se distribuye en formato safetensors bajo la libreria PEFT. Se entreno durante 2 epocas (2.074 pasos) con LoRA de rango 16, alpha 32, dropout 0,05 y aplicacion all-linear, sobre un conjunto de 8.296 pares construidos a partir de 54 tipos de CSV del portal de datos publicos de Corea del Sur. La licencia del adaptador es Apache 2.0, mientras que el uso del modelo base queda sujeto a la licencia Gemma 4 de Google.

Su relevancia radica en que aborda un caso de uso muy concreto y de alto valor operativo en la administracion publica: la redaccion de documentos a partir de plantillas oficiales, con una regla estricta de no inventar datos. El modelo esta disenado exclusivamente para coreano y no es un modelo generalista, sino una especializacion de tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (base: google/gemma-4-31B-it) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 31B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens de prompt (limite recomendado); maximo de generacion 1.536 tokens |
| Tipos de cuantizacion | no disponible (el adaptador se entrena y evalua en bf16 sin cuantizar) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 para el adaptador; licencia Gemma 4 para el modelo base |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-31B-it`, un transformer decoder-only de 31.000 millones de parametros en bf16. La especializacion se realiza mediante LoRA con rango 16, alpha 32, dropout 0,05, aplicado a todas las capas lineales (all-linear) y sin sesgo (bias none). El entrenamiento uso una tasa de aprendizaje de 2e-4 con scheduler cosine y un ratio de calentamiento de 0,03, batch de 2 con acumulacion de 4 (batch efectivo 8), longitud maxima de secuencia de 1.536 y 2 epocas completas (2.074 pasos) con semilla 42.

Los datos de entrenamiento proceden del conjunto `dllwa/gemma4-form-report-data`, compuesto por 8.296 pares de entrenamiento (`pairs10_train.jsonl`) y 237 pares de validacion (`pairs6_val.jsonl`), generados a partir de 54 tipos de CSV del portal de datos publicos coreano con licencia de uso sin restricciones. La innovacion principal no es arquitectonica sino de contrato de tarea: el modelo aprende tres reglas explicitas (rellenar solo valores presentes en la peticion, dejar en blanco los campos sin dato y descartar informacion sin campo correspondiente en la plantilla), lo que reduce la tendencia a la invencion en tareas de relleno de formularios. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Relleno de plantillas de documentos administrativos coreanos respetando la estructura original del formulario.
- Extraccion de valores a partir de peticiones en lenguaje natural, incluyendo notas, lenguaje coloquial y tablas pegadas.
- Aplicacion estricta del contrato de tarea: no inventa valores ausentes y descarta contenido sin campo asignado.
- Generacion de borradores de documentos completos en un solo turno de usuario, sin system prompt.
- Capacidad multilingue limitada al coreano; no se documenta soporte de otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- No se documenta modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Redaccion de actas y planes de reunion en la administracion publica: a partir de una plantilla de "plan de celebracion de reunion" y una nota informal con fecha, lugar, asistentes y orden del dia, el modelo genera el borrador con cada dato en su campo correspondiente.
- Tramitacion de solicitudes y formularios oficiales: el adaptador toma un CSV o una plantilla de solicitud y una descripcion del solicitante para producir el documento cumplimentado, dejando vacios los campos no aportados.
- Conversion de tablas pegadas en documentos estructurados: cuando el usuario pega una tabla de datos y una plantilla, el modelo mapea las columnas a los campos del formulario sin alterar la estructura.
- Asistencia a funcionarios en la redaccion de informes internos: integrado en una herramienta de escritorio o web, reduce el tiempo de transcripcion manual de notas a plantillas normalizadas.
- Normalizacion de documentacion heterogenea: dado que el entrenamiento cubre 54 tipos de CSV del portal de datos publicos, el adaptador puede aplicarse a distintos formatos administrativos con una sola plantilla de instrucciones.
- Generacion de borradores para revision humana en flujos de aprobacion: el modelo produce el borrador y un revisor valida antes de la exportacion final, encajando en pipelines con paso de revision obligatorio.
- Prototipado de asistentes de relleno de formularios para otros dominios: la receta de entrenamiento y el codigo de generacion y evaluacion incluidos en el repositorio permiten replicar el enfoque con otros conjuntos de plantillas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica unicamente que se comparo el adaptador con el modelo base de 31B sobre las mismas entradas para verificar que mantiene la estructura del formulario y rellena los campos, sin aportar metricas numericas.

## Requisitos de hardware

- El adaptador pesa 0,5 GB, pero requiere cargar el modelo base `google/gemma-4-31B-it` en bf16, lo que implica aproximadamente 62 GB de VRAM solo para los pesos.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU con `device_map="auto"`; en GPUs consumer de 24 GB (RTX 4090) no cabe en bf16 sin cuantizacion del modelo base.
- No se documenta una version cuantizada del adaptador ni del modelo base; el entrenamiento y la evaluacion se realizaron en bf16 sin cuantizar.
- Opciones de despliegue: el ejemplo oficial usa `transformers` con `AutoModelForCausalLM` y `peft.PeftModel`; no se documenta soporte explicito para vLLM, llama.cpp, Ollama o TGI.
- Parametros de generacion recomendados: greedy, repetition_penalty 1.0, semilla 42, max_new_tokens 1.536 y limite de prompt de 4.096 tokens.
- No se documentan latencia ni throughput estimados.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA para relleno de formularios en coreano) ni datos de rendimiento que permitan una comparacion fundamentada.

## Limitaciones y advertencias

- El adaptador esta ajustado a formularios similares a los usados en el entrenamiento; su rendimiento puede degradarse con plantillas de estructura muy distinta.
- Es una herramienta de borrador: la model card advierte explicitamente que no debe usarse para exportar documentos sin revision humana.
- Idioma limitado al coreano; no se ha validado su comportamiento en otros idiomas.
- Riesgo de alucinacion mitigado por el contrato de tarea, pero no eliminado; conviene validar que los campos rellenados proceden realmente de la peticion.
- La licencia Apache 2.0 cubre solo el adaptador; el uso del modelo base esta sujeto a la licencia Gemma 4 de Google, que puede imponer restricciones adicionales para uso comercial.
- No se documentan sesgos conocidos, pero al entrenarse sobre datos de la administracion publica coreana puede heredar sesgos de ese corpus.
- El limite de contexto practico es de 4.096 tokens de prompt mas 1.536 de generacion, lo que restringe plantillas y peticiones muy extensas.
- No hay benchmarks publicados que permitan estimar su calidad frente al modelo base de forma cuantitativa.
- El repositorio tiene un volumen de descargas bajo (32) y una sola marca de like, por lo que la validacion por parte de la comunidad es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dllwa/gemma4-form-report-lora
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/dllwa/gemma4-form-report-data
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
