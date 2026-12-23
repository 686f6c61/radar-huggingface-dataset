# MLlearner146/llama-3.2-3b-text2sql-lora

## Resumen

`MLlearner146/llama-3.2-3b-text2sql-lora` es un adaptador LoRA (entrenado con QLoRA) que se aplica sobre el modelo base `unsloth/Llama-3.2-3B-Instruct` para convertir preguntas en ingles en consultas SQLite sobre un esquema de base de datos de comercio electronico. Lo publica el usuario MLlearner146 como proyecto de aprendizaje, con un conjunto de datos sintetico de 150 pares pregunta-SQL generado con ayuda de un asistente de IA.

El adaptador se entrena con SFT sobre 60 pasos (unas 3 epocas) en una GPU T4 gratuita de Colab, con LoRA de rango 16 sobre todas las proyecciones de atencion y MLP. En la evaluacion del autor, sobre 20 preguntas retenidas y midiendo exactitud de ejecucion contra una base SQLite real, el modelo pasa de 12/20 (60%) con el base a 20/20 (100%) con el adaptador.

Su relevancia es acotada: demuestra el flujo completo de fine-tuning ligero con Unsloth, TRL y PEFT para una tarea de text-to-SQL sobre un esquema concreto, pero no es un modelo de proposito general ni esta validado fuera de ese esquema de cinco tablas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) con adaptador LoRA acoplado |
| Parametros totales | No disponible (adaptador LoRA de rango 16; el repo ocupa 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso fija `max_seq_length = 1024` |
| Tipos de cuantizacion | Base cargado en 4-bit (QLoRA) durante el entrenamiento; inferencia con `load_in_4bit = True` en el ejemplo |
| Idiomas soportados | Ingles (`en`) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Modelo base | unsloth/Llama-3.2-3B-Instruct |
| Libreria | peft |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se monta sobre Llama 3.2 3B Instruct, un transformer decoder-only de 3.000 millones de parametros. El entrenamiento es SFT con QLoRA: el modelo base se carga en 4 bits y se insertan adaptadores LoRA con r = 16, alpha = 16 y dropout = 0 sobre todas las proyecciones de atencion y MLP. La perdida se calcula unicamente sobre la respuesta del asistente (`train_on_responses_only`), de modo que el modelo aprende a emitir solo la consulta SQL y no a repetir el esquema ni la pregunta.

Los datos son 150 pares sinteticos ingles-SQL en formato JSONL (instruccion / input / output), cada uno verificado para que la consulta se ejecute correctamente. El entrenamiento dura 60 pasos con tamano de lote efectivo 8 (aproximadamente 3 epocas), tasa de aprendizaje 2e-4 con schedule lineal, 5 pasos de warmup y AdamW de 8 bits. Se realizo en una NVIDIA T4 (fp16) de la capa gratuita de Google Colab, usando Unsloth, TRL, PEFT y Transformers. El prompt esperado emplea la plantilla de chat de Llama 3.1 con un mensaje de sistema fijo y un mensaje de usuario que incluye las sentencias `CREATE TABLE` del esquema seguido de la pregunta.

## Capacidades

- Generacion de consultas SQLite a partir de preguntas en lenguaje natural, condicionada por un esquema proporcionado en el prompt.
- Salida restringida a SQL: el mensaje de sistema pide devolver unicamente la consulta.
- Conversacional en el sentido de que usa la plantilla de chat de Llama 3.1, aunque el entrenamiento es de un solo turno.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No hay capacidades multimodales (vision, audio) ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles: el campo `language` del modelo solo declara `en`.

## Casos de uso

- Prototipado de asistentes de consulta sobre bases SQLite: el adaptador traduce preguntas como "que productos estan sin stock" a SQL ejecutable sobre un esquema dado, util para demos internas y validacion de concepto.
- Generacion asistida de consultas en herramientas de analitica para pequenos equipos: se inyecta el esquema en el prompt y el modelo devuelve la consulta, que despues se revisa antes de ejecutar.
- Educacion y formacion en SQL: sirve como ejemplo didactico de fine-tuning con LoRA/QLoRA y de evaluacion por exactitud de ejecucion, reproducible en una T4 gratuita.
- Base para experimentos de investigacion en text-to-SQL: el pipeline (dataset sintetico verificado, evaluacion por ejecucion, adaptador PEFT) se puede reutilizar cambiando el esquema y ampliando los datos.
- Automatizacion de informes internos sobre un esquema fijo de cinco tablas (clientes, productos, pedidos, lineas de pedido, empleados): el adaptador ha aprendido ese dominio concreto y responde con la redaccion esperada.
- Generacion de consultas de apoyo en pipelines de datos de desarrollo: como paso previo a revision humana, acelera la escritura de consultas SQLite sencillas sobre esquemas conocidos.

## Benchmarks y rendimiento

El autor publica una unica evaluacion: 20 preguntas retenidas, ejecutadas contra una base SQLite real, contando como correcta solo la consulta que devuelve las mismas filas que la referencia (exactitud de ejecucion).

| Modelo | Correctas | Exactitud de ejecucion |
|---|---|---|
| Llama 3.2 3B Instruct (base) | 12 / 20 | 60% |
| Llama 3.2 3B Instruct + adaptador LoRA | 20 / 20 | 100% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, Spider, BIRD) en la informacion disponible. La muestra de 20 preguntas es pequena y el propio autor advierte que el 100% no implica fiabilidad general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el ejemplo de la model card carga el base en 4 bits con `load_in_4bit = True` y `max_seq_length = 1024`, lo que encaja en GPUs de 8-16 GB. El entrenamiento se hizo en una T4 (16 GB) en fp16.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas en cuantizacion 4 bits (RTX 3060, RTX 4060, RTX 4070, RTX 4090); para fp16 completo se requieren del orden de 6-8 GB solo de pesos mas cache KV, por lo que una RTX 4090 o una A100/H100 sobran.
- Cabe en GPU consumer: si, en cuantizacion 4 bits cabe en GPUs de 8 GB; en fp16 cabe en GPUs de 12 GB o mas.
- Opciones de despliegue: el ejemplo oficial usa Unsloth (`FastLanguageModel.from_pretrained` con `load_in_4bit=True`) y Transformers. Al ser un adaptador PEFT sobre Llama 3.2 3B, tambien es desplegable con vLLM, TGI, llama.cpp u Ollama tras fusionar el adaptador con el base y convertir a GGUF, aunque no se documenta ningun procedimiento concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `MLlearner146/llama-3.2-3b-text2sql-lora` | Base 3B + LoRA r=16 | No disponible (ejemplo a 1024) | Text-to-SQL SQLite sobre un esquema fijo | llama3.2 | Hugging Face, adaptador PEFT |
| `unsloth/Llama-3.2-3B-Instruct` (base) | 3B | 128K en la familia Llama 3.2 (no verificado en esta ficha) | Instrucciones generales | llama3.2 | Hugging Face |
| Modelos text-to-SQL especializados tipo CodeLlama/SQLCoder | No disponible en la informacion proporcionada | No disponible | Generacion de SQL generica | Variable | Hugging Face |

La comparativa con alternativas especializadas en text-to-SQL no se puede completar con datos verificados en la informacion disponible. La unica comparacion con cifras es la del propio autor frente al base: 60% frente a 100% de exactitud de ejecucion en 20 preguntas sobre el mismo esquema.

## Limitaciones y advertencias

- Muestra de evaluacion muy pequena: 20 preguntas. El 100% no es extrapolable a un uso general.
- Un unico esquema: entrenamiento y prueba usan el mismo esquema de cinco tablas (customers, products, orders, order_items, employees) con redaccion similar. No hay pruebas de generalizacion a otras bases de datos.
- Cobertura SQL limitada: pocos ejemplos de `HAVING` y subconsultas, ninguno de funciones ventana ni de joins complejos entre varias tablas; el rendimiento sera peor en esos casos.
- Dialecto SQLite: usa funciones especificas como `strftime` y puede no ejecutarse tal cual en MySQL o PostgreSQL.
- Solo ingles: el campo `language` declara unicamente `en`.
- Licencia llama3.2: impone las condiciones de la licencia comunitaria de Llama 3.2, que deben revisarse antes de cualquier uso comercial.
- Proyecto de aprendizaje: el autor indica explicitamente que no es para produccion y recomienda revisar siempre el SQL generado antes de ejecutarlo sobre datos reales.
- Riesgo de alucinacion: como cualquier modelo de 3B, puede inventar columnas o tablas no presentes en el esquema; la evaluacion por ejecucion mitiga pero no elimina este riesgo.
- Datos sinteticos generados con ayuda de un asistente de IA: pueden contener sesgos o simplificaciones del generador.
- Sin soporte documentado de tool calling, agentes ni capacidades multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/MLlearner146/llama-3.2-3b-text2sql-lora
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft
