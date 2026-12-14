# huixuhsu/Qwen3-4B-Instruct-2507-spark-recovery

## Resumen

Qwen3-4B-Instruct-2507-spark-recovery es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario huixuhsu para la White Circle Halo Competition. El modelo está especializado en una tarea muy concreta: leer la descripción de un job de Apache Spark que ha fallado, junto con su configuración actual, el presupuesto de memoria de ejecutor y las métricas de la ejecución fallida, y devolver un objeto JSON con una nueva configuración de cinco parámetros que haga que el job tenga éxito dentro del presupuesto, o una señal de escalado cuando ninguna configuración válida puede lograrlo.

El modelo parte de la arquitectura Qwen3 del modelo base (transformer denso de 4.000 millones de parámetros, según el nombre del checkpoint) y hereda su ventana de contexto, aunque la tarea concreta opera con prompts cortos (la evaluación se hizo con contexto de 2.048 tokens). La relevancia de esta ficha no está en el modelo en sí, sino en el patrón que ilustra: un ajuste fino pequeño y muy dirigido que multiplica el rendimiento del modelo base en una tarea de dominio (de 0,293 a 0,775 de puntuación media en el split principal) y que supera a reglas hechas a mano en varios escenarios.

El modelo se distribuye con licencia Apache 2.0, en formato safetensors para transformers, y está pensado exclusivamente para inglés. No es un modelo de propósito general: es un componente de un sistema de recuperación automática de fallos en pipelines de Spark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), ajuste fino supervisado sobre Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.000 millones (según el nombre del checkpoint; recuento no verificado) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; la evaluación se realizó con contexto de 2.048 tokens |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en bfloat16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del checkpoint Qwen3-4B-Instruct-2507, un transformer denso de la familia Qwen3 con 4.000 millones de parámetros. El entrenamiento se realizó con la herramienta Halo (repositorio whitecircle/halo, con el código de entrenamiento y evaluación en la rama `work` del repositorio huixu11/halo). No se documentan en la model card el número de tokens de entrenamiento, la composición exacta del dataset más allá del identificador huixuhsu/spark-failure-recovery, ni si hubo etapas de RLHF o DPO adicionales; el autor describe el proceso como SFT.

La innovación no está en la arquitectura, sino en la formulación de la tarea: el prompt tiene un mensaje de sistema fijo que define los cinco parámetros de Spark y sus valores permitidos (spark.executor.memory, spark.sql.shuffle.partitions, spark.sql.adaptive.enabled, spark.sql.autoBroadcastJoinThreshold y spark.driver.maxResultSize), y el modelo debe responder únicamente con un objeto JSON válido o con `{"action": "escalate"}`. El entrenamiento se hizo sobre escenarios generados a partir de cinco plantillas de jobs, y la evaluación separa un split principal (mismas plantillas con tamaños o formas de datos no vistos) de un split extra (una sexta plantilla nunca vista en entrenamiento). El checkpoint final se eligió entre tres ejecuciones de la misma receta según su puntuación en el draw 0 del split principal (0,762, 0,744 y 0,775).

## Capacidades

- Generación de configuración de Apache Spark en formato JSON estricto, con valores restringidos a los permitidos por el prompt.
- Diagnóstico implícito de fallos a partir de la clase de error, el resumen y las métricas de runtime de la ejecución fallida.
- Decisión de escalado: responde `{"action": "escalate"}` cuando ninguna configuración dentro del presupuesto de memoria puede hacer que el job tenga éxito.
- Cumplimiento del presupuesto de memoria de ejecutor (512m, 1g o 2g): en el split principal no produjo ninguna respuesta por encima del presupuesto, frente al 11-14 % del modelo base.
- Generación de JSON válido: solo 2 respuestas inválidas de 2.250 puntuadas en el split principal.
- Conversación de un solo turno con mensaje de sistema fijo; no se documentan capacidades de tool calling, agentes multi-paso, visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Recuperación automática de fallos en pipelines de Spark en producción: el modelo recibe el error y las métricas de una ejecución fallida y devuelve una configuración corregida que respeta el presupuesto de memoria del clúster, lo que permite reintentar el job sin intervención humana.
- Tuning de parámetros en plataformas de orquestación (Airflow, Dagster, Databricks Jobs): integrado como paso previo al reintento, el modelo ajusta shuffle partitions, adaptive execution y broadcast join threshold según el fallo observado.
- Asistente para ingenieros de datos: dado un job que falla por OOM o por shuffle excesivo, el modelo propone una configuración concreta y explicable en JSON, que el ingeniero puede revisar antes de aplicar.
- Automatización de guardias (on-call): el modelo puede clasificar si un fallo es recuperable dentro del presupuesto (y proponer la configuración) o si requiere escalado a un humano, reduciendo el ruido de alertas.
- Generación de configuraciones de referencia para tests de integración: los equipos pueden usar el modelo para producir configuraciones válidas para jobs de prueba con restricciones de memoria, sustituyendo tablas de configuración mantenidas a mano.
- Evaluación comparativa de políticas de recuperación: al ser un modelo pequeño y determinista (decodificación greedy), sirve como baseline reproducible frente a reglas hechas a mano o reglas ajustadas sobre datos de entrenamiento en estudios de recuperación de fallos.

## Benchmarks y rendimiento

La métrica es una puntuación de 0 a 1 donde 1 corresponde a la reparación más rápida registrada dentro del presupuesto; una ejecución fallida, una configuración por encima del presupuesto o una respuesta inválida puntúan 0; un escalado puntúa 1 solo si nada dentro del presupuesto tiene éxito. Cada número es la media de 250 ítems sobre las semillas 0, 1 y 2, con vLLM 0.32.0 en una L4, bfloat16, contexto de 2.048 tokens y decodificación greedy con un máximo de 512 tokens de respuesta.

| Split | Modelo base | Este modelo | Runbook manual | Mejor respuesta de la tabla |
|---|---|---|---|---|
| Principal, draw 0 | 0,293129 | 0,775343 | 0,785517 | 0,940349 |
| Principal, draw 1 | 0,317652 | 0,784372 | 0,775472 | 0,941957 |
| Principal, draw 2 | 0,358448 | 0,764819 | 0,758290 | 0,935510 |
| Extra, draw 0 | 0,160572 | 0,611781 | 0,691808 | 0,882541 |

En una reevaluación posterior a la subida, con los pesos de este repositorio, el modelo obtuvo 0,772256 en el draw 0 del split principal (0,770902, 0,771795 y 0,774072 en las semillas 0, 1 y 2), frente a 0,290867 del modelo base. La diferencia entre ambas evaluaciones fue de 0,003 en la media de tres semillas para este modelo y de 0,002 para el base. Una regla ajustada sobre los ítems de entrenamiento obtuvo 0,754 en el split extra y 0,371 en el draw 0 del split principal. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card; el tamaño del repo es de 8,1 GB, coherente con pesos en bfloat16 de un modelo de 4.000 millones de parámetros. En bfloat16 se necesitan aproximadamente 8 GB solo para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: la evaluación oficial se ejecutó en una NVIDIA L4 con vLLM 0.32.0 en bfloat16. Una RTX 4090 (24 GB) o una A100/H100 son suficientes y holgadas para esta carga.
- Consumer GPU: sí, cabe en GPUs de consumo con 12 GB o más en bfloat16; con cuantización a 8 bits o 4 bits cabría en GPUs de 8 GB o menos, aunque no se documentan versiones cuantizadas en el repositorio.
- Opciones de despliegue: vLLM (usado en la evaluación oficial), transformers con safetensors, y previsiblemente TGI y llama.cpp/Ollama si se generan cuantizaciones, aunque estas últimas no están publicadas.
- Latencia y throughput: no disponibles de forma numérica; la evaluación usó contexto de 2.048 tokens y un máximo de 512 tokens de respuesta con decodificación greedy, lo que sugiere respuestas cortas y latencia baja en una L4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-spark-recovery | 4.000 M (no verificado) | no disponible (evaluado a 2.048) | 0,775 (split principal, draw 0) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4.000 M | no disponible | 0,293 (split principal, draw 0) | Apache 2.0 | Hugging Face |
| Runbook manual (regla escrita a mano) | no aplica | no aplica | 0,786 (split principal, draw 0); 0,692 (split extra) | no aplica | descrito en la model card |
| Regla ajustada sobre entrenamiento | no aplica | no aplica | 0,371 (split principal, draw 0); 0,754 (split extra) | no aplica | descrito en la model card |

No se dispone de comparación con otros modelos de la misma categoría (por ejemplo, otros ajustes finos de Qwen3-4B para tareas de configuración) en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: el modelo solo responde a la tarea de configuración de Spark definida en el mensaje de sistema fijo; fuera de ese formato no se ha evaluado su comportamiento.
- Rendimiento inferior al runbook manual en el split extra (0,612 frente a 0,692), es decir, generaliza peor a plantillas de jobs nunca vistas.
- Dependencia de la distribución de entrenamiento: el split principal comparte plantillas con los datos de entrenamiento, solo cambian tamaños o formas; el rendimiento en escenarios realmente nuevos puede ser menor.
- Solo inglés: no se ha entrenado ni evaluado en otros idiomas.
- Riesgo de alucinación en el JSON: aunque solo produjo 2 respuestas inválidas de 2.250 en el split principal, el modelo puede generar valores fuera del conjunto permitido en entradas atípicas; conviene validar la salida con un esquema JSON antes de aplicarla.
- Sesgos: no se documentan análisis de sesgos; al ser un modelo de dominio técnico, el riesgo principal es la sobrerrepresentación de los patrones de las cinco plantillas de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 tiene su propia licencia Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- En producción, la decisión de escalado debe combinarse con comprobaciones externas: el modelo puede escalar cuando existe una configuración válida o viceversa en escenarios fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huixuhsu/Qwen3-4B-Instruct-2507-spark-recovery
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/huixuhsu/spark-failure-recovery
- Dataset de trayectorias del agente de codificación: https://huggingface.co/datasets/huixuhsu/spark-failure-recovery-trajectories
- Writeup de la competición: https://huggingface.co/spaces/huixuhsu/spark-failure-recovery
- Código de entrenamiento y evaluación (rama `work`): https://github.com/huixu11/halo/tree/work
- Herramienta Halo: https://github.com/whitecircle/halo
