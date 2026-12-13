# AlbertSteenstrup/Ministral-3-8B-SQL-Finance

## Resumen

Ministral-3-8B-SQL-Finance es un ajuste fino del modelo mistralai/Ministral-3-8B-Instruct-2512-BF16, desarrollado por AlbertSteenstrup, orientado a la generacion de consultas SQLite y a la respuesta de preguntas sobre tablas y textos financieros. El modelo parte de la arquitectura Mistral 3 de 8B parametros (8.918.026.240 parametros reales segun los pesos en safetensors) y se ha post-entrenado con la herramienta Halo para la competicion White Circle Halo, en la pista `ft-mistral`.

El problema que aborda es el text-to-SQL en dominios financieros: convertir preguntas en lenguaje natural sobre datos tabulares en consultas SQL ejecutables, asi como responder preguntas de razonamiento numerico sobre tablas financieras (estilo TAT-QA y FinQA). Es relevante porque demuestra una mejora sustancial en SQL held-out (de 33,34 a 83,44) manteniendo capacidades generales cercanas al modelo base, aunque con perdidas medibles en algunas tareas.

El modelo se distribuye en bf16 con licencia Apache 2.0, esta pensado principalmente para ingles y se publica como artefacto de competicion, con un writeup asociado y un repositorio de entrenamiento. La longitud de contexto no se especifica en la informacion disponible, aunque el ejemplo de despliegue con vLLM usa `--max-model-len 16384`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mistral 3 (mistral3) |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ejemplo de despliegue con 16384 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16); incluye `lit/lit_coordinates.safetensors` con las entradas entrenadas de la etapa 3 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mistral 3 del modelo base Ministral-3-8B-Instruct-2512-BF16. El post-entrenamiento se realizo con Halo en una unica GPU B200, a partir del dataset AlbertSteenstrup/dualdb-sql-finance-stages, en tres etapas. La primera es autodestilacion on-policy sobre 12 dominios SQL sinteticos con un adaptador LoRA de rango 32, donde el profesor ve una pista construida a partir de una consulta fallida del modelo base. La segunda etapa es de reparacion de SQL: se generan opciones en el primer nombre que SQLite rechaza en las respuestas fallidas del propio modelo y se entrenan las opciones que producen consultas ejecutables. La tercera etapa es financiera: 1.200 preguntas de entrenamiento de TAT-QA con las respuestas correctas del modelo de la etapa 2 como objetivos y un 27% de repaso de SQL; el adaptador se fusiona y despues se entrenan desde cero 2.785.280 entradas de pesos aleatorias (LiT) que se suman a los pesos.

La innovacion tecnica destacable es la combinacion de autodestilacion on-policy con reparacion de errores especificos del motor SQLite y el ajuste LiT (entradas de pesos dispersas entrenadas desde cero y sumadas al modelo fusionado). El entrenamiento se ejecuto con la semilla 1001; no se midio la variacion entre semillas de entrenamiento. Los kernels de GPU no son deterministas, por lo que un reentrenamiento produce un modelo distinto.

## Capacidades

- Generacion de consultas SQLite a partir de preguntas en lenguaje natural sobre esquemas y datos.
- Reparacion de consultas SQL fallidas: el modelo ha sido entrenado especificamente para corregir errores detectados por SQLite.
- Respuesta de preguntas sobre tablas y textos financieros (TAT-QA, FinQA).
- Razonamiento numerico y matematico basico (MATH-500, GSM8K).
- Generacion de texto general y respuesta a instrucciones (IFBench).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No se documenta modo de razonamiento extendido ni etiquetas think en la informacion disponible.

## Casos de uso

- Generacion de SQL en produccion sobre bases de datos SQLite: el modelo traduce preguntas de negocio a consultas ejecutables y ha sido entrenado para reparar errores sintacticos o semanticos detectados por el motor, lo que reduce la tasa de consultas fallidas en pipelines automatizados.
- Asistentes de analisis financiero: responde preguntas sobre tablas y textos financieros (estilo TAT-QA y FinQA) con un rendimiento medido de 77,87 y 74,60 respectivamente, adecuado para herramientas internas de consulta de informes.
- Automatizacion de informes contables: dado un esquema de base de datos financiera, el modelo genera consultas de agregacion y filtrado para extraer cifras recurrentes (balances, ingresos, gastos) en flujos de reporting.
- Copiloto para analistas de datos: integrado en un IDE o notebook, sugiere y corrige consultas SQLite mientras el analista escribe, aprovechando su capacidad de reparacion de errores.
- Validacion y limpieza de pipelines ETL: el modelo puede generar consultas de comprobacion y deteccion de inconsistencias sobre tablas financieras antes de cargarlas en un almacen.
- Evaluacion de calidad de esquemas: al haber sido entrenado en 12 dominios SQL sinteticos, sirve para probar la robustez de esquemas nuevos y detectar consultas problematicas en fase de diseno.
- Prototipado rapido de interfaces de consulta en lenguaje natural: con despliegue via vLLM y contexto de hasta 16.384 tokens en el ejemplo oficial, se puede montar un servicio de preguntas y respuestas sobre SQLite para demos y pruebas internas.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de las semillas de evaluacion 42, 123 y 456, temperatura 0,2, vLLM 0.32.0 en una B200):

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

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 17,9 GB solo para pesos, mas memoria para KV cache y activaciones; en la practica se recomienda al menos 24 GB para contexto corto y 40-80 GB para contextos largos.
- GPU recomendadas: B200 (usada en el entrenamiento y evaluacion), A100 80 GB, H100 80 GB para despliegue con contexto largo; en consumer, RTX 4090 (24 GB) puede alojar los pesos en bf16 pero con margen justo para contexto extendido.
- Cabe en GPU consumer de 24 GB (RTX 4090, RTX 3090) para inferencia con contexto moderado; en GPUs de 16 GB requeriria cuantizacion, no documentada en la informacion disponible.
- Opciones de despliegue: vLLM (comando oficial `vllm serve AlbertSteenstrup/Ministral-3-8B-SQL-Finance --max-model-len 16384`); otras opciones como llama.cpp, Ollama o TGI no se documentan en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento SQL (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-8B-SQL-Finance | 8.918.026.240 | no disponible (ejemplo 16.384) | 83,44 | apache-2.0 | Hugging Face |
| Ministral-3-8B-Instruct-2512-BF16 (base) | no disponible en la informacion | no disponible | 33,34 | no disponible en la informacion | Hugging Face |
| Alternativas text-to-SQL de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos text-to-SQL comparables en la informacion proporcionada; la unica comparacion directa documentada es contra el modelo base.

## Limitaciones y advertencias

- La etapa financiera degrada el rendimiento en SQL: el modelo de la etapa 2 puntuaba 85,58 en held-out, 45,35 en fresh_v5 y 82,05 en fresh_v2, mientras que este modelo obtiene 83,44, 36,05 y 70,51.
- En fresh_v5 (208 preguntas SQL mas dificiles en 4 dominios nuevos) el modelo queda por debajo del base: 36,05 frente a 48,72.
- Pierde capacidad general: GSM8K baja de 93,81 a 91,21 y MMLU-Pro de 63,45 a 61,00; BIRD Mini-Dev practicamente no cambia (13,20 frente a 13,27).
- Solo se ha medido la semilla de entrenamiento 1001; no se conoce la variacion entre semillas.
- No se ejecuto un reentrenamiento completo con run.command, solo una ejecucion con 3 actualizaciones por etapa desde un clon limpio; los kernels de GPU no son deterministas.
- Los dominios SQL son sinteticos y escritos por un unico equipo; las preguntas de un dominio provienen de 13 plantillas, por lo que la puntuacion held-out mide esquemas y datos nuevos, no tipos de pregunta nuevos.
- En TAT-QA, 6 de las 1.663 preguntas de test comparten mas de la mitad de su tabla y texto con una pregunta de entrenamiento (segun el split propio de TAT-QA); ninguna pregunta de test comparte documento con entrenamiento.
- No medido en este modelo: BFCL, LiveCodeBench, GPQA Diamond y AIME.
- Riesgo de alucinacion en respuestas financieras y en la generacion de SQL sobre esquemas no vistos; conviene validar las consultas contra el motor antes de usarlas en produccion.
- Idioma limitado al ingles; no se documenta soporte multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se publica como artefacto de competicion y no se documentan garantias de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/AlbertSteenstrup/Ministral-3-8B-SQL-Finance
- Writeup: https://huggingface.co/spaces/AlbertSteenstrup/halo-sql-finance-writeup
- Repositorio Halo (rama submission): https://github.com/Albertsteenstrup/halo
- Halo (whitecircle): https://github.com/whitecircle/halo
- Dataset de entrenamiento: https://huggingface.co/datasets/AlbertSteenstrup/dualdb-sql-finance-stages
- Dataset de diagnostico: https://huggingface.co/datasets/AlbertSteenstrup/dualdb-sql-diag-opsd
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
