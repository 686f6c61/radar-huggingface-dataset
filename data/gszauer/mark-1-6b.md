# gszauer/Mark-1.6B

## Resumen

Mark 1.6B es un modelo de lenguaje de 1.630 millones de parametros especializado en la gestion de notas personales en formato Markdown. Lo desarrolla el usuario gszauer como un ajuste fino completo (full fine-tune) sobre IBM Granite 4.0 1B base. Su proposito es concreto: recibir instrucciones en lenguaje natural ("apunta recoger la tintoreria", "que queda en mi lista?") y traducirlas en llamadas a once herramientas (leer, buscar, anadir, insertar, reemplazar, crear ficheros, etc.) que operan sobre ficheros Markdown planos.

El modelo no emplea plantilla de chat ni llamadas a herramientas en JSON. En su lugar define un formato conversacional propio en texto plano con cinco etiquetas de un solo token (`harness`, `user`, `assistant`, `call`, `echo`) que marcan turnos y acciones. Cada turno del asistente es un pensamiento breve seguido de exactamente una llamada a herramienta o una respuesta al usuario. Requiere un programa externo (harness) que gestione los ficheros, ejecute las herramientas y devuelva los resultados.

Es relevante por su enfoque de diseno: en lugar de un asistente generalista, apuesta por un modelo pequeno y de proposito unico que delega la logica de estado en el harness y mantiene el modelo centrado en la generacion de llamadas correctas. Su licencia Apache 2.0 y su tamano lo hacen desplegable en hardware modesto, y su formato explicito facilita la depuracion del bucle agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoeehybrid (derivada de IBM Granite 4.0, familia hibrida MoE) |
| Parametros totales | 1.631.750.144 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32.768 tokens en despliegue recomendado (vLLM `--max-model-len 32768`); generacion de hasta 4.096 tokens nuevos por turno |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en transformers, admite cuantizacion posterior (GGUF, AWQ, GPTQ) segun herramientas externas |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Mark 1.6B es un ajuste fino completo de IBM Granite 4.0 1B base, un modelo de la familia Granite 4.0 de IBM con arquitectura hibrida MoE (etiqueta `granitemoehybrid`). El modelo conserva los 1.630 millones de pesos del base y se reentrena para una tarea de agente con herramientas sobre ficheros Markdown. No se documentan en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal no esta en la arquitectura sino en el protocolo de interaccion: un formato de conversacion en texto plano con cinco etiquetas de un solo token que separan quien habla y que accion se toma. Cada turno del asistente consta de un pensamiento y una unica accion (`call` o `echo`), lo que impone un patron de razonamiento paso a paso verificable. El modelo no usa plantilla de chat ni JSON, y el harness debe sanear cualquier texto externo para que no contenga las etiquetas reservadas. El entrenamiento se orienta a que el modelo razone sobre el estado de los ficheros (listado inicial con recuento de lineas, titulo y descripcion) y emita llamadas bien formadas a las once herramientas disponibles.

## Capacidades

- Generacion de texto en ingles con formato conversacional propio basado en etiquetas `harness`, `user`, `assistant`, `call` y `echo`.
- Llamada a herramientas (tool calling) mediante un formato de texto plano: `read`, `read FILE 12-17`, `search`, `make`, `append`, `insert`, `replace` y otras hasta once, con argumentos en la misma linea y contenido a escribir en las lineas siguientes.
- Razonamiento de un paso por turno: cada turno produce un pensamiento breve y exactamente una accion, lo que permite bucles agente multi-paso controlados por el harness.
- Gestion de estado de ficheros Markdown: lectura con numeracion de lineas, busqueda insensible a mayusculas con contexto de cinco lineas, creacion, insercion, reemplazo y borrado de lineas.
- Interpretacion de marcas temporales en el mensaje del usuario (`Tue 2026-11-24 9:12 AM`) para resolver fechas y horas relativas.
- Capacidad de respuesta directa (`echo`) cuando no se requiere herramienta, en una o dos frases.
- Delimitacion de alcance: ante peticiones ajenas a las notas, el modelo lo indica en lugar de inventar una respuesta.

## Casos de uso

- Gestion de listas de la compra y tareas: el usuario dicta "anade limas a la lista" y el modelo busca primero si ya existe, lee el fichero para replicar el formato de casillas y anade la linea con `append`, confirmando el numero de linea resultante.
- Registro de citas y eventos: con la marca temporal del mensaje, el modelo puede insertar una cita ("dentista el 14 a las 2:30") en el fichero adecuado mediante `insert` o `append`, respetando la estructura existente.
- Diario o registro de entrenamiento: el modelo anade entradas a ficheros largos (por ejemplo, 41 lineas de registro) usando `read` con rangos de lineas para inspeccionar solo lo necesario y `append` para la nueva entrada.
- Busqueda y recuperacion de informacion personal: ante "que queda en mi lista?", el modelo usa `search` o `read` sobre los ficheros relevantes y responde en una o dos frases con los elementos pendientes.
- Edicion y correccion de notas: el modelo puede reemplazar rangos de lineas (`replace FILE 12-17`) o eliminar contenido, util para mantener notas actualizadas sin reescribir ficheros completos.
- Asistente local de bajo coste: al ser un modelo de 1.6B con licencia Apache 2.0, puede desplegarse en una sola GPU consumer o incluso en CPU con cuantizacion, sirviendo a un unico usuario con un harness que posee los ficheros en disco.
- Integracion en pipelines de productividad personal: el harness puede programar prompts (turnos `harness` con prompt programado) para que el modelo revise o actualice notas de forma periodica sin intervencion del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (fp16/bf16) el modelo de 1.63B parametros ocupa aproximadamente 3,3 GB de pesos; con cuantizacion de 8 bits en torno a 1,7 GB y en 4 bits alrededor de 0,9 GB, mas el coste de la cache KV para contextos de hasta 32.768 tokens.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 con contexto moderado; A100, H100 o L40S para servir con vLLM a contexto completo de 32.768 tokens y mayor throughput.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, especialmente con cuantizacion.
- Opciones de despliegue: vLLM (comando documentado: `vllm serve gszauer/Mark-1.6B --max-model-len 32768`), transformers con tokenizer y parada en las etiquetas `harness` y `user`; tambien es compatible con endpoints que completen texto. No se documentan integraciones con llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. La generacion se realiza con temperatura 0 y hasta 4.096 tokens nuevos por turno, con parada en las etiquetas de control.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mark 1.6B | 1,63B | hasta 32.768 tokens en despliegue | Agente de notas Markdown con protocolo de texto propio y 11 herramientas | Apache 2.0 | Hugging Face (gszauer/Mark-1.6B) |
| IBM Granite 4.0 1B base | ~1B | no disponible en la informacion | Modelo base generalista, sin ajuste para herramientas | Apache 2.0 (segun el base) | Hugging Face (ibm-granite/granite-4.0-1b-base) |
| Modelos generalistas de ~1-2B con tool calling | variable | variable | Asistentes generales con plantilla de chat y JSON | variable | variable |

La comparativa se limita al modelo base del que deriva, ya que no se dispone de datos de rendimiento de alternativas especializadas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de proposito unico: fuera del ambito de las notas Markdown, responde que no puede ayudar; no es un asistente generalista.
- Solo ingles: la model card declara unicamente el idioma ingles, por lo que el rendimiento en castellano no esta garantizado.
- Requiere un harness externo: el modelo no ejecuta herramientas ni gestiona ficheros por si mismo; sin el programa que implemente el bucle y las once herramientas, el modelo no es utilizable.
- Protocolo fragil ante texto externo: cualquier contenido de usuario o de fichero que contenga las etiquetas reservadas (`harness`, `user`, `assistant`, `call`, `echo`) debe romperse (por ejemplo, `<| call |>`); de lo contrario se puede inyectar comportamiento no deseado.
- Limite de 20 llamadas por mensaje: el harness debe cortar el bucle y forzar una respuesta al usuario en la llamada numero veinte.
- Riesgo de alucinacion en la confirmacion de acciones: el modelo confia en los resultados devueltos por el harness; un harness defectuoso puede producir confirmaciones incorrectas.
- Sesgos: no se documentan sesgos conocidos en la model card; al derivar de un modelo base generalista, puede heredar los sesgos del corpus de entrenamiento original.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las obligaciones de atribucion y las condiciones del modelo base IBM Granite 4.0.
- Sin datos de benchmarks publicados: no hay evidencia cuantitativa de calidad en la informacion disponible, por lo que se recomienda evaluacion propia antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gszauer/Mark-1.6B
- Modelo base IBM Granite 4.0 1B base: https://huggingface.co/ibm-granite/granite-4.0-1b-base
- Documentacion de vLLM: https://docs.vllm.ai
