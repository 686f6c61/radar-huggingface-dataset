# AlbertSteenstrup/Ministral-3-8B-SQL-Finance

## Resumen

Ministral-3-8B-SQL-Finance es un ajuste fino (post-entrenamiento) del modelo base Mistral AI `Ministral-3-8B-Instruct-2512-BF16`, orientado a la generacion de consultas SQLite y a la respuesta de preguntas sobre tablas y texto financiero. Lo desarrolla Albert Steenstrup como participante en la competicion White Circle Halo, en la pista `ft-mistral`, y se publica bajo licencia Apache 2.0 con pesos en formato safetensors en bf16.

El modelo parte de una arquitectura Mistral 3 de tipo transformer denso con 8.918.026.240 parametros (unos 8,9 mil millones). El entrenamiento combina destilacion offline autogenerada sobre 12 dominios SQL sinteticos, una etapa de reparacion de consultas SQL y una etapa final de finanzas sobre 1.200 preguntas de entrenamiento de TAT-QA, ademas de un ajuste mediante LoRA (rango 32) y una fase de reentrenamiento selectivo de pesos (LiT) sobre 2.785.280 entradas aleatorias. En evaluacion, mejora el modelo base en SQL retenido (de 33,34 a 83,44) y en TAT-QA (de 70,61 a 77,87), aunque empeora en preguntas SQL mas dificiles de dominios nuevos (36,05 frente a 48,72).

Es relevante ahora porque muestra un caso practico de post-entrenamiento ligero y muy especializado sobre un modelo abierto de 8B, ejecutable con vLLM y con un coste de entrenamiento de una sola GPU B200. Su nicho es acotado: text-to-SQL y QA financiero en ingles, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Mistral 3), denso; no se especifica mas detalle en la informacion disponible |
| Parametros totales | 8.918.026.240 (aprox. 8,9B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; la instruccion de despliegue con vLLM usa `--max-model-len 16384` |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16); `lit/lit_coordinates.safetensors` con los indices y valores de la fase LiT |
| Modelo base | mistralai/Ministral-3-8B-Instruct-2512-BF16 |
| Tamano del repositorio | 17,9 GB |
| Datasets de entrenamiento | AlbertSteenstrup/dualdb-sql-finance-stages, AlbertSteenstrup/dualdb-sql-diag-opsd |
| Framework de entrenamiento | Halo (whitecircle/halo) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Ministral 3 8B Instruct (BF16) y se post-entrena en tres etapas documentadas. Primero, una destilacion offline autogenerada (self-distillation) de Halo sobre 12 dominios SQL sinteticos, con un adaptador LoRA de rango 32 donde el profesor ve una pista construida a partir de una consulta fallida del modelo base. Segundo, una etapa de reparacion SQL: se generan opciones en el primer nombre que SQLite rechaza en las respuestas fallidas del propio modelo y se entrenan las opciones que producen consultas ejecutables. Tercero, una etapa financiera con 1.200 preguntas de entrenamiento de TAT-QA, usando como objetivos las respuestas correctas del modelo de la etapa 2 y un 27% de repeticion (rehearsal) de SQL.

Tras la etapa 2 se fusiona el adaptador. En la etapa 3 se entrenan desde cero 2.785.280 entradas de peso aleatorias mediante LiT (Weight Learning through Iterative Training, segun la model card) y se suman a los pesos. El fichero `lit/lit_coordinates.safetensors` almacena, por cada matriz, los indices planos, la forma y los valores entrenados. El entrenamiento se ejecuto con la semilla 1001 en una sola GPU B200 usando el script `competition_ft/train_sql_finance.sh 1001` en la rama `submission` del repositorio `Albertsteenstrup/halo`. No se documenta el numero total de tokens de entrenamiento ni detalles de RLHF/DPO; la tecnica destacable es la combinacion de destilacion autogenerada, reparacion iterativa de SQL y ajuste disperso de pesos (LiT).

## Capacidades

- Generacion de consultas SQLite a partir de preguntas en lenguaje natural (text-to-SQL) sobre esquemas sinteticos y financieros.
- Reparacion de consultas SQL: el entrenamiento incluye la correccion de errores en el primer punto donde SQLite rechaza una consulta.
- Respuesta a preguntas sobre tablas y texto financiero (QA financiero, estilo TAT-QA y FinQA).
- Razonamiento numerico y aritmetico moderado (MATH-500 71,40; GSM8K 91,21 en el modelo ajustado).
- Instrucciones con formato estricto (IFBench prompt-strict 25,66).
- Capacidades multilingues: solo ingles (`en`).
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de consultas SQLite para analitica interna: el modelo traduce preguntas en ingles a SQL ejecutable sobre esquemas nuevos, con un rendimiento de 83,44 en SQL retenido sobre 6 dominios no vistos y 73,39-79,80 en conjuntos fresh de dominios nuevos.
- Reparacion automatica de consultas fallidas: integrado en un pipeline que captura el error de SQLite y pide al modelo una consulta corregida, aprovechando que la etapa 2 se entreno especificamente sobre el primer nombre rechazado por el motor.
- QA sobre informes financieros: responde preguntas sobre tablas y texto de documentos financieros con 77,87 en TAT-QA test y 74,60 en FinQA test, adecuado para extraccion de cifras y comparaciones en informes.
- Asistente de consultas para bases de datos de negocio en SQLite: util en herramientas internas donde el esquema cambia con frecuencia, ya que el modelo generaliza a esquemas nuevos (fresh_v1 a fresh_v4 entre 63,14 y 79,80).
- Generacion de SQL en pipelines de CI/CD de datos: puede usarse para proponer y validar consultas contra una base SQLite de pruebas antes de desplegarlas, con la salvedad de que no se ha medido tool calling ni integracion con agentes.
- Evaluacion comparativa de post-entrenamiento: sirve como referencia reproducible para investigadores que quieran replicar destilacion autogenerada, LoRA y LiT sobre un modelo abierto de 8B con una sola GPU B200.
- Prototipado de asistentes financieros en ingles: para demos y pruebas de concepto sobre tablas financieras, dado su tamano de 8,9B y su licencia Apache 2.0.

## Benchmarks y rendimiento

Resultados publicados en la model card (semilla de entrenamiento 1001; media de semillas de evaluacion 42, 123 y 456 a temperatura 0,2; vLLM 0.32.0 en una B200):

| Punto medido | Modelo base | Este modelo |
|---|---:|---:|
| SQL held-out, 312 preguntas en 6 dominios no usados en entrenamiento | 33,34 | 83,44 |
| SQL fresh_v1, 104 preguntas en 2 dominios nuevos | 53,85 | 73,39 |
| SQL fresh_v2, 104 preguntas | 66,35 | 70,51 |
| SQL fresh_v3, 104 preguntas | 56,74 | 63,14 |
| SQL fresh_v4, 208 preguntas en 4 dominios nuevos | 68,92 | 79,80 |
| SQL fresh_v5, 208 preguntas mas dificiles en 4 dominios nuevos | 48,72 | 36,05 |
| TAT-QA test, 1.663 preguntas | 70,61 | 77,87 |
| FinQA test, 1.147 preguntas, nunca entrenado | 71,81 | 74,60 |
| MATH-500 | 70,00 | 71,40 |
| GSM8K test, 1.319 preguntas | 93,81 | 91,21 |
| MMLU-Pro, 300 preguntas | 63,45 | 61,00 |
| IFBench prompt-strict, 300 prompts | 22,00 | 25,66 |
| BIRD Mini-Dev, 500 preguntas | 13,27 | 13,20 |

No se han publicado resultados de BFCL, LiveCodeBench, GPQA Diamond ni AIME para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16 ocupan aproximadamente 17,9 GB (8,9B parametros x 2 bytes), por lo que se necesita una GPU con al menos unos 20-24 GB de VRAM para cargar el modelo completo en bf16 con margen para la cache KV.
- GPU recomendadas: el autor midio con una B200; por tamano, encajan tambien A100 40/80 GB, H100 y L40S. En consumer, una RTX 4090 (24 GB) o RTX 3090 (24 GB) puede cargar los pesos en bf16 con contexto limitado; con cuantizacion a 8 bits o 4 bits cabria en GPUs de 16 GB o menos, aunque no se publican cuantizaciones oficiales.
- Cabe en consumer GPU: si, en RTX 4090/3090 de 24 GB en bf16 con contexto reducido; en GPUs menores requiere cuantizacion no publicada.
- Opciones de despliegue: vLLM (instruccion oficial `vllm serve AlbertSteenstrup/Ministral-3-8B-SQL-Finance --max-model-len 16384`). No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; no se publican mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento SQL/QA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-8B-SQL-Finance (este) | 8,9B | no disponible (uso con 16384) | SQL held-out 83,44; TAT-QA 77,87; FinQA 74,60 | Apache 2.0 | Hugging Face |
| Ministral-3-8B-Instruct-2512-BF16 (base) | 8,9B | no disponible | SQL held-out 33,34; TAT-QA 70,61; FinQA 71,81 | Apache 2.0 | Hugging Face (Mistral AI) |
| Otros modelos text-to-SQL de ~8B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente a su modelo base, que es el mismo transformer con los mismos parametros y licencia; la diferencia esta en el post-entrenamiento, que mejora SQL y QA financiero a costa de algo de rendimiento general (GSM8K y MMLU-Pro). No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La etapa financiera degrada el rendimiento en SQL: el modelo de la etapa 2 puntuaba 85,58 en held-out, 45,35 en fresh_v5 y 82,05 en fresh_v2, frente a 83,44, 36,05 y 70,51 en este modelo.
- En fresh_v5 (208 preguntas SQL mas dificiles en 4 dominios nuevos) el modelo queda por debajo del base: 36,05 frente a 48,72.
- Pierde algo de habilidad general: GSM8K 91,21 frente a 93,81 y MMLU-Pro 61,00 frente a 63,45; BIRD Mini-Dev no mejora (13,20 frente a 13,27).
- Solo se midio la semilla de entrenamiento 1001; no se conoce la variabilidad entre semillas.
- No se ejecuto un reentrenamiento completo con `run.command`, solo una ejecucion con 3 actualizaciones por etapa desde un clon limpio; los kernels de GPU no son deterministas, por lo que un reentrenamiento produce un modelo distinto.
- Los dominios SQL son sinteticos y escritos por un solo equipo; las preguntas de un dominio provienen de 13 plantillas, por lo que la puntuacion held-out mide esquemas y datos nuevos, no tipos de pregunta nuevos.
- 6 de las 1.663 preguntas de TAT-QA test comparten mas de la mitad de su tabla y texto con una pregunta de entrenamiento (division propia de TAT-QA); ninguna pregunta de test comparte documento con el entrenamiento.
- No medido en este modelo: BFCL, LiveCodeBench, GPQA Diamond y AIME.
- Solo soporta ingles; no hay datos de otros idiomas.
- Riesgo de alucinacion en consultas SQL y en cifras financieras no cuantificado en la informacion disponible; conviene validar las consultas contra la base de datos antes de usarlas en produccion.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los terminos del modelo base de Mistral AI.
- No se documenta soporte de tool calling ni de agentes, por lo que su uso en pipelines con herramientas requiere capas adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlbertSteenstrup/Ministral-3-8B-SQL-Finance
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento (etapas SQL y finanzas): https://huggingface.co/datasets/AlbertSteenstrup/dualdb-sql-finance-stages
- Dataset de diagnostico/opsd: https://huggingface.co/datasets/AlbertSteenstrup/dualdb-sql-diag-opsd
- Writeup de la competicion: https://huggingface.co/spaces/AlbertSteenstrup/halo-sql-finance-writeup
- Repositorio Halo (whitecircle): https://github.com/whitecircle/halo
- Repositorio Halo del autor (rama submission): https://github.com/Albertsteenstrup/halo
