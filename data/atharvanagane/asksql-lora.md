# atharvanagane/AskSql-lora

## Resumen

AskSql-lora es un adaptador LoRA de tipo QLoRA para la generacion de SQL a partir de lenguaje natural (text-to-SQL), desarrollado por atharvanagane sobre el modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct. El adaptador se ha entrenado con 7.345 ejemplos del conjunto de datos Spider, un benchmark de referencia para text-to-SQL, y se distribuye como pesos PEFT en formato safetensors con licencia Apache 2.0. Su proposito es mejorar la precision de ejecucion del modelo base en tareas de traduccion de preguntas en ingles a consultas SQL sobre esquemas de bases de datos SQLite.

El modelo es relevante por su enfoque practico y ligero: en lugar de un modelo grande especializado, propone un adaptador de bajo rango (r=16, alpha=32) que se acopla a un modelo de 1.5 mil millones de parametros, lo que permite desplegarlo en hardware modesto. El autor reporta una mejora de precision de ejecucion en el conjunto de desarrollo de Spider, pasando de 64,12 con el modelo base y tres filas de ejemplo a 71,08 con el adaptador y el mismo contexto de ejemplo. No obstante, estas cifras proceden de un script de evaluacion simplificado, no del evaluador oficial de Spider.

La ficha se basa exclusivamente en la informacion disponible en Hugging Face y en la model card; los datos no publicados se indican como no disponibles. El adaptador esta pensado para experimentacion e integracion en pipelines de generacion de consultas, no como un sistema de produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer decoder-only (Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 1.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Tipos de cuantizacion | Entrenamiento en 4 bits (QLoRA); el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponible (el dataset Spider es en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador sigue la tecnica QLoRA: el modelo base Qwen2.5-Coder-1.5B-Instruct se cuantiza a 4 bits durante el entrenamiento y se entrenan matrices de bajo rango con r=16 y alpha=32. El entrenamiento se realizo durante 2 epocas con semilla 42 sobre 7.345 ejemplos del dataset Spider (xlangai/spider), un corpus de pares pregunta-SQL con esquemas de bases de datos SQLite. No se especifica en la model card si se aplicaron tecnicas de RLHF, DPO u otras optimizaciones posteriores, ni la composicion exacta del dataset mas alla de su procedencia.

La innovacion principal es la incorporacion de filas de ejemplo del esquema en el contexto de entrada: el autor reporta que el adaptador obtiene su mejor resultado cuando se acompanan el esquema y tres filas de ejemplo, lo que sugiere que el modelo aprende a explotar informacion de muestra para desambiguar tipos y valores. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de consultas SQL a partir de preguntas en lenguaje natural sobre esquemas de bases de datos SQLite.
- Mejora de la precision de ejecucion respecto al modelo base en el conjunto de desarrollo de Spider (71,08 frente a 64,12 con tres filas de ejemplo).
- Aprovechamiento de filas de ejemplo del esquema para mejorar la desambiguacion de columnas y valores.
- Soporte de tool calling y function calling: no disponible (no documentado en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponible (el dataset de entrenamiento es en ingles).
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Asistente de consultas para analistas de datos: el adaptador traduce preguntas en ingles a SQL sobre esquemas SQLite, lo que permite a analistas sin conocimiento profundo de SQL obtener consultas ejecutables a partir de descripciones en lenguaje natural.
- Integracion en herramientas de BI y dashboards: se puede conectar a un catalogo de esquemas y generar consultas bajo demanda para paneles de exploracion de datos, con validacion previa a la ejecucion.
- Generacion de consultas en pipelines ETL: el modelo puede producir sentencias SELECT para transformaciones y extracciones sobre tablas SQLite, reduciendo el trabajo manual en tareas repetitivas.
- Educacion y formacion en SQL: sirve como generador de ejemplos y soluciones para ejercicios de bases de datos, mostrando la traduccion de preguntas a consultas con esquemas reales.
- Prototipado rapido de interfaces de consulta: permite construir demos de chatbots de datos que responden preguntas sobre una base de datos SQLite sin escribir SQL a mano.
- Automatizacion de informes ad hoc: el adaptador puede generar consultas para extraer metricas concretas de una base de datos y alimentar informes automatizados, siempre con ejecucion en modo lectura.
- Evaluacion y experimentacion academica: al ser un adaptador ligero sobre un modelo de 1.5B, es util para reproducir experimentos de text-to-SQL en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto de desarrollo de Spider (1.034 preguntas, 4 bits, decodificacion greedy):

| Configuracion | Precision de ejecucion |
|---|---|
| Modelo base, solo esquema | 59,57 |
| Modelo base + 3 filas de ejemplo | 64,12 |
| Adaptador AskSql + 3 filas de ejemplo | 71,08 |

Nota: las cifras se obtuvieron con un script de precision de ejecucion simplificado, no con el evaluador oficial de Spider. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es pequeno (repo de 0,1 GB), pero requiere cargar el modelo base Qwen2.5-Coder-1.5B-Instruct. En cuantizacion de 4 bits, el modelo base ocupa aproximadamente 1 GB de VRAM; en fp16, alrededor de 3 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM puede ejecutar el modelo base en 4 bits; para fp16 se recomienda al menos 8 GB (RTX 3060, RTX 4060, RTX 4090). Para despliegue en servidor, A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090, e incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: al ser un adaptador PEFT, se puede cargar con la libreria peft sobre transformers; para inferencia optimizada se puede usar vLLM o TGI con soporte de adaptadores, o convertir a GGUF para llama.cpp y Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AskSql-lora (este) | Adaptador sobre 1.5B | No disponible | Text-to-SQL (Spider) | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1.5B | No disponible en la informacion | Generacion de codigo general | Apache 2.0 | Hugging Face |
| Alternativas text-to-SQL especializadas | No disponible | No disponible | Text-to-SQL | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros adaptadores o modelos text-to-SQL en la informacion proporcionada; la comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- La evaluacion se realizo con un script de precision de ejecucion simplificado, no con el evaluador oficial de Spider, por lo que las cifras pueden no ser directamente comparables con la literatura.
- Entrenamiento con una sola semilla (42), lo que limita la robustez estadistica de los resultados.
- El adaptador esta especializado en SQLite; no se ha validado en otros motores de bases de datos (PostgreSQL, MySQL, etc.).
- El SQL generado puede ser incorrecto; el autor recomienda ejecutarlo en modo de solo lectura para evitar modificaciones no deseadas.
- El dataset Spider es en ingles, por lo que el rendimiento en otros idiomas no esta documentado.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos, pero al ser un modelo generativo existe riesgo de producir consultas plausibles pero incorrectas.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y atribuir al autor original.
- No se documentan limitaciones de contexto mas alla de las heredadas del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/atharvanagane/AskSql-lora
- Repositorio de codigo: https://github.com/atharva-nagane/AskSql
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
