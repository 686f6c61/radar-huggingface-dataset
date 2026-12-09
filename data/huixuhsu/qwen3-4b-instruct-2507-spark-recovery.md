# huixuhsu/Qwen3-4B-Instruct-2507-spark-recovery

## Resumen

Qwen3-4B-Instruct-2507-spark-recovery es un ajuste fino supervisado del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario huixuhsu para la competicion White Circle Halo. El modelo esta especializado en una tarea muy concreta: leer la descripcion de un trabajo de Apache Spark que ha fallado y devolver un objeto JSON con una configuracion de cinco parametros que haga que el trabajo se ejecute con exito dentro de un presupuesto de memoria de ejecutor, o bien una escalada cuando ninguna configuracion valida existe dentro de ese presupuesto.

Se trata de un transformer denso de 4.022.468.096 parametros (aproximadamente 4B), derivado del Qwen3-4B-Instruct-2507, con licencia Apache 2.0 y pesos en safetensors. El modelo solo declara soporte para ingles y su ventana de contexto practica en la evaluacion es de 2.048 tokens. Su relevancia radica en que demuestra como un modelo pequeno, ajustado con supervision sobre un dataset especifico de fallos de Spark, puede superar ampliamente a su modelo base en una tarea de configuracion tecnica: 0,775 frente a 0,293 de puntuacion media en el split principal.

El modelo no es un asistente generalista: es una herramienta de dominio especifico para la reparacion automatica de configuraciones de Spark, y su interes para desarrolladores e investigadores esta en el enfoque de ajuste fino sobre tareas de configuracion con salida estructurada y en la comparacion honesta contra reglas hechas a mano y busquedas en tabla que ofrece su model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens en la evaluacion (contexto nativo del modelo base no disponible en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4B parametros, y se ajusta mediante supervised fine-tuning con la herramienta Halo (repositorio whitecircle/halo) sobre el dataset huixuhsu/spark-failure-recovery. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card solo indica que el ajuste es supervisado y que el dataset contiene filas de entrenamiento con prompts completos.

La innovacion tecnica principal no esta en la arquitectura, sino en el diseno de la tarea: el modelo recibe un mensaje de sistema fijo con las restricciones y los valores permitidos de cinco parametros de Spark (spark.executor.memory, spark.sql.shuffle.partitions, spark.sql.adaptive.enabled, spark.sql.autoBroadcastJoinThreshold y spark.driver.maxResultSize), y un mensaje de usuario con la descripcion del trabajo, la configuracion actual, el presupuesto de memoria, el error y las metricas de ejecucion. Debe responder unicamente con un objeto JSON con los cinco parametros como cadenas, o con {"action": "escalate"} cuando ninguna configuracion dentro del presupuesto funcione. El entrenamiento se realizo con tres ejecuciones de una misma receta y se selecciono el checkpoint con mejor puntuacion en el draw 0 del split principal (0,762, 0,744 y 0,775).

## Capacidades

- Generacion de configuraciones de Apache Spark en formato JSON estricto, con los cinco parametros y valores permitidos por el enunciado.
- Deteccion de imposibilidad de reparacion dentro del presupuesto de memoria, respondiendo con una escalada en lugar de una configuracion invalida.
- Razonamiento sobre errores y metricas de ejecucion de Spark para inferir la causa del fallo y ajustar los parametros en consecuencia.
- Salida estructurada y parseable, adecuada para integracion en pipelines automatizados.
- Capacidad conversacional limitada al formato de prompt definido (mensaje de sistema fijo y mensaje de usuario con campos concretos).
- Soporte unicamente en ingles.
- No dispone de tool calling, function calling, modo thinking, vision ni audio segun la informacion disponible.

## Casos de uso

- Reparacion automatica de trabajos de Spark en produccion: el modelo lee el error y las metricas de un fallo y devuelve una configuracion corregida en JSON, que un orquestador puede aplicar directamente antes de reintentar el trabajo, reduciendo la intervencion manual.
- Integracion en plataformas de gestion de clusters: un servicio que recibe eventos de fallo de Spark puede invocar al modelo para obtener una configuracion valida dentro del presupuesto de memoria del cluster y aplicarla de forma automatica.
- Asistente para ingenieros de datos: el modelo puede sugerir configuraciones corregidas a partir de la descripcion del trabajo y las metricas, sirviendo como primera linea de diagnostico en herramientas internas.
- Automatizacion de reintentos con presupuesto de memoria: cuando un trabajo falla por memoria del ejecutor, el modelo propone una configuracion que respeta el limite de 512m, 1g o 2g, evitando reintentos ciegos que consumen recursos.
- Escalado controlado de incidencias: cuando ninguna configuracion dentro del presupuesto puede resolver el fallo, el modelo responde con una escalada, lo que permite enrutar el caso a un ingeniero humano sin generar intentos invalidos.
- Evaluacion y benchmarking de estrategias de configuracion: el modelo y su dataset asociado permiten comparar estrategias de reparacion (modelo, regla hecha a mano, regla ajustada, busqueda en tabla) sobre un conjunto de fallos reproducibles.
- Generacion de datos sinteticos de fallos y reparaciones: el dataset y el formato de prompt pueden reutilizarse para entrenar o evaluar otros modelos en tareas de configuracion de Spark.

## Benchmarks y rendimiento

La model card reporta puntuaciones medias de 250 elementos sobre las semillas 0, 1 y 2, con el modelo servido por vLLM 0.32.0 en una L4 en bfloat16, contexto de 2.048 tokens y decodificacion greedy con un maximo de 512 tokens de respuesta. La puntuacion va de 0 a 1, donde 1 corresponde a la reparacion mas rapida registrada.

| Conjunto | Modelo base | Este modelo | Runbook manual | Mejor respuesta en tabla |
|---|---|---|---|---|
| Split principal, draw 0 | 0,293129 | 0,775343 | 0,785517 | 0,940349 |
| Split principal, draw 1 | 0,317652 | 0,784372 | 0,775472 | 0,941957 |
| Split principal, draw 2 | 0,358448 | 0,764819 | 0,758290 | 0,935510 |
| Split extra, draw 0 | 0,160572 | 0,611781 | 0,691808 | 0,882541 |

Tras la subida, ambos modelos se volvieron a puntuar en el draw 0 del split principal: este modelo obtuvo 0,772256 (0,770902, 0,771795 y 0,774072 en las semillas 0, 1 y 2) y el modelo base 0,290867 (0,290019, 0,291255 y 0,291326). El modelo base respondio con una configuracion por encima del presupuesto en el 11-14% de los elementos del split principal, mientras que este modelo no lo hizo en ninguno y dio una respuesta invalida en 2 de las 2.250 respuestas puntuadas del split principal. Una regla ajustada sobre los elementos de entrenamiento obtuvo 0,754 en el split extra y 0,371 en el draw 0 del split principal.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo denso de 4B en bfloat16 se requiere aproximadamente 8 GB de pesos, y en cuantizaciones de 8 bits o 4 bits el requisito baja considerablemente, aunque la informacion proporcionada no detalla las cuantizaciones soportadas.
- GPU recomendadas: la evaluacion se realizo en una NVIDIA L4 en bfloat16 con vLLM 0.32.0; tambien es adecuado para A100, H100 y RTX 4090 por su tamano de 4B.
- Cabe en GPU de consumo: si, por su tamano de 4B es viable en GPUs de consumo con suficiente VRAM, aunque no se especifican modelos concretos ni cuantizaciones en la informacion disponible.
- Opciones de despliegue: vLLM (usado en la evaluacion), transformers (libreria declarada) y text-generation-inference (tag endpoints_compatible); no se confirma soporte de llama.cpp u Ollama.
- Latencia y throughput: no disponibles; la evaluacion uso contexto de 2.048 tokens y un maximo de 512 tokens de respuesta con decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-spark-recovery | 4,02B | 2.048 tokens (evaluacion) | 0,775 (split principal) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible en la informacion | 0,293 (split principal) | Apache 2.0 | Hugging Face |
| Runbook manual (regla escrita a mano) | no aplica | no aplica | 0,786 (draw 0 split principal); 0,692 (split extra) | no aplica | no aplica |
| Regla ajustada sobre entrenamiento | no aplica | no aplica | 0,371 (draw 0 split principal); 0,754 (split extra) | no aplica | no aplica |

No se dispone de comparacion con otros modelos de la misma categoria (modelos especializados en configuracion de Spark) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte para ingles; no se garantiza un comportamiento correcto en otros idiomas.
- La tarea esta acotada a cinco parametros de Spark con valores discretos y a un presupuesto de memoria de ejecutor de 512m, 1g o 2g; fuera de ese espacio de configuracion el modelo no es aplicable.
- El split principal comparte plantillas de trabajo con los datos de entrenamiento: cada prompt comparte descripcion del trabajo, configuracion y presupuesto con prompts de entrenamiento, y solo difieren el texto del error y las metricas. Esto limita la generalizacion a plantillas nuevas, como muestra el descenso a 0,612 en el split extra.
- El modelo queda por debajo del runbook manual en el split extra (0,612 frente a 0,692) y muy por debajo de la mejor respuesta de la tabla en todos los conjuntos (0,940 en el draw 0 del split principal).
- Riesgo de respuestas invalidas: se registraron 2 respuestas invalidas de 2.250 en el split principal, por lo que en produccion conviene validar el JSON de salida.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni restricciones adicionales de licencia para uso comercial; la licencia Apache 2.0 permite uso comercial con las obligaciones habituales de atribucion.
- No se dispone de informacion sobre cuantizaciones soportadas, latencia ni throughput, lo que limita la planificacion de despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huixuhsu/Qwen3-4B-Instruct-2507-spark-recovery
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de fallos y recuperacion: https://huggingface.co/datasets/huixuhsu/spark-failure-recovery
- Writeup de la competicion (Space): https://huggingface.co/spaces/huixuhsu/spark-failure-recovery
- Repositorio de la herramienta Halo: https://github.com/whitecircle/halo
