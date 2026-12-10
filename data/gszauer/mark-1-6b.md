# gszauer/Mark-1.6B

## Resumen

Mark-1.6B es un modelo de lenguaje de 1.630 millones de parametros (1,63 B) desarrollado por el usuario gszauer, publicado bajo licencia Apache 2.0. Se trata de un ajuste fino completo (full fine-tune) del modelo base ibm-granite/granite-4.0-1b-base de IBM, y su proposito es muy concreto: actuar como asistente de gestion de notas personales almacenadas en ficheros Markdown. El usuario le habla en lenguaje natural ("recoge la tintoreria", "dentista el 14 a las 14:30", "que queda en mi lista?") y el modelo guarda, busca y modifica esa informacion llamando a once herramientas sencillas como `read`, `search`, `append` o `replace`.

La arquitectura subyacente es Granite MoE Hybrid (etiqueta `granitemoehybrid` en Hugging Face), heredada del modelo base de IBM, con 1,63 B de parametros totales. El modelo no utiliza plantilla de chat ni llamadas a herramientas en formato JSON: emplea un formato de conversacion propio en texto plano con cinco etiquetas especiales (`<|harness|>`, `<|user|>`, `<|assistant|>`, `<|call|>`, `<|echo|>`), cada una de las cuales es un unico token. Esto lo hace dependiente de un programa contenedor (harness) que gestiona los ficheros, ejecuta las herramientas y devuelve los resultados.

Su relevancia radica en que demuestra un patron de especializacion extrema sobre un modelo pequeno: en lugar de competir en capacidades generales, Mark esta disenado exclusivamente para una tarea de gestion de notas, lo que permite desplegarlo en hardware modesto y con un protocolo de interaccion determinista (temperatura 0, parada en etiquetas concretas, maximo de 20 llamadas por mensaje). No obstante, el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Granite MoE Hybrid (transformer hibrido con mezcla de expertos), heredada de ibm-granite/granite-4.0-1b-base |
| Parametros totales | 1.631.750.144 (1,63 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de despliegue con vLLM: `--max-model-len 32768`) |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene pesos safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 3,3 GB |
| Modelo base | ibm-granite/granite-4.0-1b-base |
| Pipeline | text-generation |
| Temperatura recomendada | 0 (determinista) |
| Tokens maximos por turno | 4.096 |
| Llamadas maximas por mensaje | 20 |

## Arquitectura y entrenamiento

Mark-1.6B es un ajuste fino completo del modelo IBM Granite 4.0 1B base, que emplea la arquitectura Granite MoE Hybrid: un transformer hibrido con componentes de mezcla de expertos. El modelo conserva los 1.631.750.144 parametros del base y no se documenta en la model card ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla la innovacion tecnica del ajuste mas alla de que es un full fine-tune orientado a una unica tarea.

La innovacion mas destacable no esta en la arquitectura sino en el protocolo de interaccion: el modelo usa cinco etiquetas especiales, cada una tokenizada como un unico token, que marcan el turno de cada participante. Cada turno del modelo es un pensamiento seguido de exactamente una llamada a herramienta (`<|call|>`) o una respuesta al usuario (`<|echo|>`). El modelo no usa plantilla de chat ni JSON; en su lugar, el harness construye el texto de la conversacion completa, termina con `<|assistant|>` y genera con temperatura 0 deteniendose en `<|harness|>` o `<|user|>`. El modelo puede escribir un fichero entero en un solo turno (hasta 4.096 tokens nuevos). El entrenamiento se realizo presumiblemente sobre conversaciones sinteticas de gestion de notas con llamadas a las once herramientas documentadas, aunque este extremo no se confirma en la informacion disponible.

## Capacidades

- Generacion de texto en ingles orientada exclusivamente a la gestion de notas personales; el modelo declara explicitamente que no conversa sobre otros temas.
- Llamada a herramientas (tool calling) mediante un formato propio de texto plano: once herramientas (`read`, `read FILE 12-17`, `search`, `make`, `append`, `insert`, `replace`, y otras no detalladas en el fragmento disponible).
- Razonamiento multi-paso: cada turno incluye un pensamiento breve antes de la llamada, y el harness puede encadenar hasta 20 llamadas por mensaje.
- Lectura y escritura de ficheros Markdown con numeracion de lineas, busqueda insensible a mayusculas con contexto de 5 lineas antes y despues (hasta 20 coincidencias), creacion, anexado, insercion y reemplazo de lineas.
- Interpretacion de marcas temporales: el modelo lee la fecha y hora actuales de la linea de timestamp del mensaje del usuario (formato `Tue 2026-11-24 9:12 AM`).
- Gestion de listas de ficheros con titulo y descripcion extraidos de la primera y segunda linea de cada fichero.
- Sin capacidades de vision, audio, codigo general, matematicas ni conversacion abierta.
- Multilingue: solo ingles.
- No soporta modo thinking explicito mas alla del pensamiento previo a cada llamada.

## Casos de uso

- Gestion de listas de la compra: el usuario dicta "anade limas a la lista" y el modelo busca primero si ya existen, lee el fichero `groceries.md` para ver el formato (casillas de verificacion) y anexa la nueva linea en el mismo estilo. Es adecuado porque el modelo esta entrenado especificamente para este flujo de buscar-leer-escribir.
- Registro de habitos y entrenamiento: el usuario indica "hoy hice 30 minutos de bici" y el modelo anexa la entrada al fichero `workout.md` con el timestamp correcto, leyendo la fecha de la linea del mensaje.
- Agenda y recordatorios: el usuario escribe "dentista el 14 a las 14:30" y el modelo crea o actualiza una entrada en un fichero de agenda, usando `make` si el fichero no existe o `append`/`insert` si ya existe.
- Consultas sobre notas existentes: el usuario pregunta "que queda en mi lista?" y el modelo usa `search` o `read` para localizar los elementos pendientes y responde en una o dos frases con `<|echo|>`.
- Edicion y correccion de notas: el usuario pide "cambia la cita del dentista al 15" y el modelo localiza la linea con `search`, la reemplaza con `replace FILE 12-17` y confirma el cambio.
- Limpieza y reorganizacion de ficheros: el usuario pide "borra las tareas hechas" y el modelo lee el fichero, identifica las lineas con casillas marcadas y las elimina con `replace` sin contenido.
- Integracion en asistentes personales autoalojados: al ser un modelo de 1,63 B con licencia Apache 2.0, puede desplegarse en un servidor modesto o incluso en local para un asistente de notas privado, sin dependencia de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 3,3 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 6-8 GB de VRAM para contexto largo.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,7 GB para pesos; en 4 bits, alrededor de 0,9 GB (aunque no se documentan cuantizaciones oficiales en el repositorio).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) puede ejecutar el modelo en fp16; para contexto de 32.768 tokens se recomienda 16 GB o mas.
- Cabe en GPU consumer: si, en la mayoria de GPUs modernas con 8 GB o mas.
- Opciones de despliegue: vLLM (documentado en la model card con `vllm serve gszauer/Mark-1.6B --max-model-len 32768`), transformers (carga estandar de modelo y tokenizer), y cualquier servidor compatible con la API de completions de OpenAI (`endpoints_compatible` en las etiquetas). No se documenta soporte de llama.cpp u Ollama, y al no haber pesos GGUF publicados, su uso requeriria conversion manual.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un modelo de 1,63 B con decodificacion determinista y turnos cortos (pensamiento + una llamada), se espera una latencia baja en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Mark-1.6B (gszauer) | 1,63 B | 32.768 | en | Apache 2.0 | Asistente de notas con tool calling en texto plano |
| ibm-granite/granite-4.0-1b-base | 1 B (aprox.) | no disponible | multilingue | Apache 2.0 | Modelo base generalista |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 | multilingue | Apache 2.0 | Asistente generalista con plantilla de chat |
| Llama-3.2-1B-Instruct | 1,2 B | 128.000 | multilingue | Llama 3.2 Community License | Asistente generalista |

Mark-1.6B se diferencia de los modelos generalistas de tamano similar en que esta especializado en una unica tarea y en que no usa plantilla de chat estandar, lo que limita su reutilizacion fuera del harness para el que fue disenado. Frente a su modelo base (Granite 4.0 1B base), Mark anade la capacidad de gestion de notas y el protocolo de herramientas, pero pierde la conversacion general. No se dispone de datos de rendimiento comparativo con estas alternativas.

## Limitaciones y advertencias

- Modelo de proposito unico: no conversa sobre otros temas y no debe usarse como asistente generalista.
- Solo soporta ingles; no hay soporte documentado de otros idiomas.
- Requiere un harness externo que gestione los ficheros, ejecute las herramientas y devuelva los resultados; no funciona de forma autonoma.
- No usa plantilla de chat ni JSON tool calls: cualquier integracion debe implementar el formato de texto plano con las cinco etiquetas especiales.
- Riesgo de inyeccion de etiquetas: cualquier texto externo (mensajes del usuario, contenido de ficheros) debe sanitizarse para que no contenga las cinco etiquetas; la model card recomienda romperlas (por ejemplo, `<| call |>`).
- Limite de 20 llamadas por mensaje; al alcanzarlo, el harness debe anadir una linea indicando al modelo que responda ya.
- Riesgo de alucinacion en la confirmacion de cambios: el modelo puede afirmar que ha modificado un fichero sin que la herramienta lo haya confirmado, por lo que el harness debe verificar los resultados.
- Sin datos publicados de benchmarks, sesgos o evaluaciones de seguridad; 0 descargas y 0 likes en Hugging Face, lo que indica ausencia de validacion comunitaria.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de IBM Granite 4.0 1B base conviene revisar los terminos del modelo base.
- No se documentan cuantizaciones oficiales; el uso en hardware muy limitado requerira conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gszauer/Mark-1.6B
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b-base
- Documentacion de vLLM: https://docs.vllm.ai
