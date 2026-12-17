# AdityaBhoite/sql-sathi-qwen2.5-1.5b-lora

## Resumen

SQL-Sathi es un adaptador LoRA publicado por AdityaBhoite sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, especializado en la tarea text-to-SQL: recibe una pregunta en ingles junto con el esquema de una base de datos SQLite y devuelve una unica consulta SQL. El adaptador se entrena sobre las 7.000 preguntas de entrenamiento del dataset Spider y se evalua en el split de desarrollo (1.034 preguntas sobre 20 bases de datos no vistas durante el entrenamiento).

El modelo resuelve un problema concreto: convertir lenguaje natural en SQL ejecutable sin necesidad de un modelo grande. Con solo 18,5 millones de parametros entrenables sobre un backbone de 1.500 millones, alcanza un 68,6 % de exactitud de ejecucion en Spider dev, frente al 52,0 % del modelo base en modo zero-shot y el 47,6 % en 3-shot. Es relevante porque demuestra que un ajuste LoRA ligero (96 minutos en una GPU de consumo AMD Radeon RX 7900 XTX) puede superar en mas de 16 puntos al modelo base en una tarea estructurada.

El repositorio ocupa 0,1 GB y contiene unicamente los pesos del adaptador en formato safetensors, no el modelo completo. La licencia del adaptador es CC BY-SA 4.0, heredada de Spider, mientras que el modelo base Qwen2.5-1.5B-Instruct es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-1.5B-Instruct) con adaptador LoRA de rango 16 |
| Parametros totales | 1.500 millones en el modelo base; 18,5 millones entrenables en el adaptador LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (unicamente, segun la model card) |
| Licencia | cc-by-sa-4.0 para el adaptador; Apache 2.0 para el modelo base |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el base Qwen/Qwen2.5-1.5B-Instruct |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros. El ajuste usa LoRA con rango 16, alpha 32 y dropout 0,05 sobre todas las capas lineales, lo que da 18,5 millones de parametros entrenables. El entrenamiento se realiza con TRL, durante 2 epocas, con batch efectivo de 16, tasa de aprendizaje 2e-4 con decaimiento coseno, precision bf16 y calculo de la perdida unicamente sobre los tokens de la consulta SQL (no sobre el prompt ni el esquema).

El dataset es Spider (xlangai/spider), con 7.000 preguntas de entrenamiento. El entrenamiento completo tardo 96 minutos en una AMD Radeon RX 7900 XTX con ROCm 7.2.1 sobre Windows, con un pico de 9,4 GB de memoria. El prompt esperado incluye el esquema como sentencias `CREATE TABLE` seguido de la pregunta, con un mensaje de sistema que instruye al modelo a responder solo con SQL. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de consultas SQL a partir de una pregunta en ingles y un esquema SQLite en formato `CREATE TABLE`.
- Razonamiento sobre esquemas de bases de datos para identificar tablas, columnas y joins.
- Formato conversacional compatible con la plantilla de chat de Qwen2.5 (mensajes de sistema, usuario y asistente).
- Generacion de texto en ingles orientada a la tarea text-to-SQL; no se documentan otras capacidades (codigo general, matematicas, vision, audio).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- No se documenta modo de razonamiento explicito ni etiquetas think en la model card.

## Casos de uso

- Asistente de consultas sobre bases de datos internas: el modelo recibe el esquema de una base SQLite y una pregunta en ingles y devuelve una consulta SQL ejecutable, util para empleados no tecnicos que necesitan extraer datos sin escribir SQL.
- Generacion de SQL en pipelines de analitica: integrado en un servicio que expone el esquema de una tabla o vista y devuelve la consulta, con validacion posterior antes de ejecutarla sobre datos de produccion.
- Prototipado de interfaces de lenguaje natural sobre bases de datos: permite anadir una capa text-to-SQL a una aplicacion existente con un coste de inferencia bajo, dado que el modelo base tiene 1.500 millones de parametros.
- Evaluacion y benchmarking de text-to-SQL: el adaptador sirve como referencia reproducible sobre Spider dev con el arnes de evaluacion publicado en el repositorio de GitHub del autor.
- Educacion y formacion en SQL: el modelo puede mostrar la consulta equivalente a una pregunta planteada por un estudiante sobre un esquema de ejemplo, aunque las consultas deben revisarse antes de usarse.
- Automatizacion de informes sobre bases de datos pequenas y limpias: para consultas sencillas o de dificultad media (86,6 % y 71,2 % de exactitud respectivamente en Spider dev), el modelo puede generar consultas de agregacion y filtrado con fiabilidad razonable.
- Clasificacion y extraccion de datos en entornos controlados: con esquemas bien definidos y preguntas en ingles, el modelo puede generar consultas de seleccion y conteo para tareas repetitivas de reporting.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (exactitud de ejecucion en Spider dev, 1.034 preguntas, 20 bases de datos no vistas en entrenamiento):

| Modelo | Exactitud de ejecucion (Spider dev) |
|---|---|
| Qwen2.5-1.5B-Instruct, zero-shot | 52,0 % |
| Qwen2.5-1.5B-Instruct, 3-shot | 47,6 % |
| Qwen2.5-1.5B-Instruct + este adaptador LoRA | 68,6 % |

Desglose por dificultad del adaptador (declarado por el autor):

| Dificultad | Exactitud de ejecucion |
|---|---|
| Easy | 86,6 % |
| Medium | 71,2 % |
| Hard | 58,9 % |
| Extra hard | 44,6 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,1 GB; el modelo base Qwen2.5-1.5B-Instruct en bf16 requiere aproximadamente 3 GB de VRAM, y en cuantizacion de 4 bits alrededor de 1 GB. No se proporcionan cifras oficiales de VRAM en la model card.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el modelo base en bf16; el entrenamiento se realizo en una AMD Radeon RX 7900 XTX con un pico de 9,4 GB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o equivalentes con 8 GB o mas; tambien en GPUs integradas o Apple Silicon con cuantizacion.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card con `PeftModel.from_pretrained` y `merge_and_unload`); no se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI, aunque el modelo base Qwen2.5-1.5B-Instruct es compatible con esos runtimes una vez fusionado el adaptador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud Spider dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SQL-Sathi (Qwen2.5-1.5B-Instruct + LoRA) | 1.500 M base + 18,5 M adaptador | no disponible | 68,6 % | CC BY-SA 4.0 (adaptador) / Apache 2.0 (base) | Hugging Face, repositorio GitHub |
| Qwen2.5-1.5B-Instruct zero-shot | 1.500 M | no disponible | 52,0 % | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct 3-shot | 1.500 M | no disponible | 47,6 % | Apache 2.0 | Hugging Face |

No se dispone de datos de otros adaptadores text-to-SQL comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo genera SQL para SQLite y solo entiende preguntas en ingles.
- La mayoria de los errores restantes se deben a la eleccion de tablas o columnas incorrectas, normalmente un join a traves de la tabla equivocada; conviene revisar las consultas antes de ejecutarlas sobre datos sensibles.
- Las bases de datos de Spider son pequenas y limpias; esquemas reales con cientos de columnas son mas dificiles para el modelo.
- La exactitud cae en preguntas de dificultad alta: 58,9 % en hard y 44,6 % en extra hard, por lo que no es fiable para consultas complejas sin supervision.
- Riesgo de alucinacion en nombres de columnas o tablas inexistentes; no se documenta una capa de validacion en el modelo.
- La licencia CC BY-SA 4.0 del adaptador impone obligaciones de atribucion y compartir igual si se redistribuye o modifica; el uso comercial esta permitido bajo esas condiciones, pero debe verificarse con el modelo base Apache 2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdityaBhoite/sql-sathi-qwen2.5-1.5b-lora
- Repositorio GitHub con codigo, arnes de evaluacion, analisis de errores y predicciones: https://github.com/FlameBLIZZard/sql-sathi
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
