# huixuhsu/Qwen3-4B-Instruct-2507-spark-recovery

## Resumen

Qwen3-4B-Instruct-2507-spark-recovery es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario huixuhsu para la White Circle Halo Competition. El modelo está especializado en una tarea muy concreta: dado un job de Apache Spark que ha fallado, devolver un objeto JSON con cinco parámetros de configuración que permitan al job ejecutarse con éxito dentro de un presupuesto de memoria de ejecutor, o bien una señal de escalado cuando ninguna configuración dentro del presupuesto puede resolverlo.

El modelo parte de la arquitectura Qwen3 de 4.022 millones de parámetros (aproximadamente 4B) y se ajusta mediante LoRA de rango 16 sobre las proyecciones de atención y MLP, con 3.700 filas de entrenamiento durante 2 épocas. La relevancia de este modelo es acotada pero clara: demuestra que un modelo de 4B puede aproximarse al rendimiento de un runbook escrito a mano en una tarea de recuperación de fallos de infraestructura, con una puntuación media de 0,775 frente a 0,293 del modelo base en el split principal.

El contexto de entrenamiento e inferencia reportado es de 2.048 tokens, suficiente para los prompts estructurados de la tarea. El modelo está pensado exclusivamente para inglés y para la tarea de configuración de Spark, no como un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con LoRA rank 16 y fusión de adaptador |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens (configuración de evaluación reportada) |
| Tipos de cuantizacion | bfloat16 en el repositorio; no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only basado en Qwen3-4B-Instruct-2507, con 4.022 millones de parámetros. El ajuste se realizó mediante LoRA de rango 16 aplicado a las proyecciones de atención y MLP, con 3.700 filas de entrenamiento, 2 épocas, 464 pasos de optimizador a batch efectivo de 16, learning rate de 1e-4 con schedule coseno y pérdida calculada únicamente sobre el turno del asistente. El adaptador se fusionó con los pesos base, que se distribuyen en bfloat16.

Los datos de entrenamiento provienen del dataset huixuhsu/spark-failure-recovery, construido a partir de una tabla de replay de ejecuciones de Spark. El prompt del sistema es fijo e incluye los cinco parámetros a predecir con sus valores permitidos: spark.executor.memory (512m, 1g, 2g), spark.sql.shuffle.partitions (4, 32, 200), spark.sql.adaptive.enabled (false, true), spark.sql.autoBroadcastJoinThreshold (-1, 10m, 512m) y spark.driver.maxResultSize (64m, 1g). El entrenamiento completo, incluyendo la fusión del adaptador, tomó 571 segundos en una H100.

## Capacidades

- Generación de configuración de Apache Spark en formato JSON estricto a partir de la descripción de un job fallido, su configuración actual, el presupuesto de memoria y las métricas de runtime.
- Clasificación de escalado: devuelve {"action": "escalate"} cuando ninguna configuración dentro del presupuesto puede hacer que el job tenga éxito.
- Razonamiento sobre errores de ejecución y métricas de runtime para seleccionar valores de configuración válidos.
- Cumplimiento estricto del espacio de valores permitidos: en el split principal no produjo ninguna configuración por encima del presupuesto (el modelo base lo hizo en un 11-14% de los ítems) y solo dio 2 respuestas inválidas de 2.250.
- Capacidades generales heredadas del modelo base: MMLU (1.016/1.447 correctas), GSM8K (635/712) y BFCL v3 (495/515), aunque con una ligera degradación en matemáticas respecto al base.
- No soporta visión, audio ni tool calling más allá de la generación de JSON estructurado.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Recuperación automática de jobs de Spark en producción: el modelo lee el error y las métricas de una ejecución fallida y devuelve una configuración corregida en JSON, que un orquestador puede aplicar directamente antes de reintentar el job.
- Guardrail de presupuesto de memoria: al no haber producido ninguna configuración por encima del presupuesto en 2.250 respuestas del split principal, es adecuado como capa de validación que evita reintentos con configuraciones inviables.
- Triaje y escalado: cuando el modelo devuelve la señal de escalado, el sistema puede derivar el caso a un ingeniero de datos en lugar de reintentar a ciegas, reduciendo ciclos de reintento inútiles.
- Ajuste de parámetros en pipelines de datos por lotes: integrado en un scheduler (Airflow, Dagster) para reajustar shuffle partitions, broadcast join threshold y adaptive execution tras un fallo.
- Asistente para ingenieros de datos: dado un log de fallo, sugiere una configuración concreta y explicable, útil como primera respuesta en un chatops interno.
- Evaluación y benchmarking de agentes de infraestructura: sirve como componente de referencia en competiciones o pruebas de recuperación de fallos, dado que su evaluación se basa en replay de ejecuciones reales.
- Docencia y experimentación: ejemplo reproducible de SFT con LoRA sobre un modelo de 4B para una tarea de configuración estructurada, con receta y código publicados.

## Benchmarks y rendimiento

Evaluación sobre ítems held-out con replay de ejecuciones de Spark. La puntuación va de 0 a 1; 1 significa la reparación más rápida registrada. Cada número es la media de 250 ítems sobre las semillas 0, 1 y 2.

| Split | Modelo base | Este modelo | Runbook manual | Mejor respuesta de la tabla |
|---|---|---|---|---|
| Main split, draw 0 | 0,293 | 0,775 | 0,786 | 0,940 |
| Main split, draw 1 | 0,318 | 0,784 | 0,775 | 0,942 |
| Main split, draw 2 | 0,358 | 0,765 | 0,758 | 0,936 |
| Extra split, draw 0 | 0,161 | 0,612 | 0,692 | 0,883 |

Capacidades generales (respuestas greedy, máximo 512 tokens):

| Benchmark | Preguntas distintas | Modelo base correctas | Este modelo correctas |
|---|---|---|---|
| MMLU, test | 1.447 | 1.011 | 1.016 |
| GSM8K, test | 712 | 652 | 635 |
| BFCL v3, simple y multiple | 515 | 496 | 495 |

El modelo queda a 0,011 del runbook manual en cada draw del split principal y 0,080 por debajo en el split extra (plantilla de job no vista en entrenamiento). Una regla ajustada sobre los ítems de entrenamiento obtiene 0,754 en el split extra y 0,371 en el draw 0 del split principal.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8 GB para los pesos (4.022 millones de parámetros × 2 bytes), más overhead de KV cache para 2.048 tokens de contexto.
- Cabe en GPUs de consumo: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 3090 (24 GB) y similares con al menos 10-12 GB de VRAM.
- GPU de datacenter recomendadas: L4 (usada en la evaluación reportada), A100, H100. El entrenamiento y fusión del adaptador se completó en 571 segundos en una H100.
- Despliegue: servido con vLLM 0.32.0 en la evaluación reportada; compatible con text-generation-inference y transformers. No se documentan despliegues con llama.cpp u Ollama, aunque al ser safetensors en bfloat16 sería posible convertirlo.
- Latencia y throughput: no disponibles en la información proporcionada; la evaluación usó decodificación greedy con un máximo de 512 tokens de respuesta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Puntuación en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-spark-recovery | 4,02B | 2.048 tokens (evaluación) | 0,775 (main draw 0) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02B | No disponible en la información | 0,293 (main draw 0) | Apache 2.0 | Hugging Face |
| Runbook manual (regla escrita a mano) | No aplica | No aplica | 0,786 (main draw 0) | No aplica | No aplica |

No se dispone de comparación con otros modelos ajustados para la misma tarea en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: solo conoce cinco plantillas de job en entrenamiento; en el split extra con una sexta plantilla no vista baja a 0,612, 0,080 por debajo del runbook manual.
- El modelo solo responde en inglés y para la tarea de configuración de Spark; no es un modelo de propósito general.
- Degradación en matemáticas: GSM8K baja 2,4 puntos respecto al base (635 frente a 652), con 20 de las 27 respuestas perdidas truncadas por el límite de 512 tokens antes de la línea de respuesta.
- Mayor tendencia a exceder el límite de tokens: alcanza el tope de 512 en 51 preguntas frente a 37 del base, lo que puede truncar respuestas en otros dominios.
- En MMLU, con instrucción de responder una sola letra, añade con más frecuencia el texto de la opción tras la letra (1.263 frente a 1.284 del base).
- Riesgo de alucinación en dominios fuera de la tarea: las capacidades generales se heredan del base con ligeras pérdidas, por lo que no debe usarse como modelo generalista en producción.
- El checkpoint se eligió entre tres ejecuciones por su puntuación en el draw 0; los draws 1 y 2 se puntuaron una sola vez después de esa elección, por lo que son el test limpio.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3 también es Apache 2.0, sin restricciones adicionales documentadas.
- Sin descargas ni likes en el momento de la ficha (0/0), lo que limita la validación comunitaria del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huixuhsu/Qwen3-4B-Instruct-2507-spark-recovery
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/huixuhsu/spark-failure-recovery
- Repositorio de Halo: https://github.com/whitecircle/halo
