# flintglass/PrismDuckDB-35B-A3B-GGUF

## Resumen

PrismDuckDB-35B-A3B-GGUF es la distribucion cuantizada del modelo PrismDuckDB-35B-A3B (Wave 54), un especialista en SQL analitico para DuckDB desarrollado por flintglass mediante fine-tuning del modelo base Qwen/Qwen3.6-35B-A3B. El modelo esta pensado para resolver un problema muy concreto: la generacion de consultas analiticas correctas en DuckDB sobre esquemas complejos, un escenario donde los modelos generalistas fallan con frecuencia por detalles semanticos como NULLs, empates exactos, joins sin coincidencia o timestamps en limites de intervalo.

El fine-tuning se realizo sobre el corpus sintetico flintglass/PrismDuckDB-Hard-Corpus (3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test reservado), con verificacion en vivo de cada consulta contra DuckDB tanto en bases visibles como en bases adversarias ocultas. Los resultados publicados en el hard_test (n=500) muestran una mejora de +12,80 puntos en Pass@1 exacto (30,40% a 43,20%) respecto al base identico, junto con una reduccion del 22,4% en tokens de salida.

La relevancia practica es doble: por un lado, es un modelo pequeno (35B totales, MoE) que cabe en GPUs de consumo en cuantizacion Q4_K_M (20,25 GB); por otro, la licencia es 100% Apache-2.0, lo que permite uso comercial sin restricciones adicionales, algo relevante en herramientas de analitica y data engineering.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de Qwen3.6-35B-A3B; detalles internos no disponibles |
| Parametros totales | 35.505.251.456 (~35,5B) |
| Parametros activos | A3B, aprox. 3B activos por token (segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada) |
| Idiomas soportados | no disponibles (metadatos Hub) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (conversion desde el adaptador PEFT LoRA original) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer de tipo mixture of experts con 35,5 mil millones de parametros totales y aproximadamente 3 mil millones activos por token. Sobre este base se aplico un fine-tuning mediante adaptador PEFT LoRA (publicado por separado en flintglass/PrismDuckDB-35B-A3B) especializado en SQL analitico para DuckDB. El corpus de entrenamiento, flintglass/PrismDuckDB-Hard-Corpus, contiene 3.200 ejemplos de entrenamiento, 300 de validacion y 500 reservados para hard_test, y fue sintetizado con google/gemma-4-26b-a4b-it pero verificado en vivo contra una instancia oficial de DuckDB.

La pieza diferencial del proceso de entrenamiento es la verificacion dual: cada consulta se ejecuta contra bases de datos semilla visibles y contra bases adversarias ocultas que introducen NULLs, empates exactos, joins sin coincidencia, timestamps en fronteras y claves duplicadas. La seleccion de checkpoint se realizo estrictamente sobre validacion (best_epoch=2). No se reporta en la informacion disponible si hubo fases de RLHF, DPO ni que volumen total de tokens se utilizo.

## Capacidades

- Generacion de SQL analitico especifico para DuckDB, incluyendo clausulas avanzadas como ASOF JOIN, QUALIFY, window functions, agregaciones con filtrado y CTEs.
- Razonamiento sobre esquemas analiticos con casos adversarios: gestion de NULLs, empates exactos, joins sin coincidencia, timestamps en fronteras y duplicados de clave.
- Conversaciones multi-turno (tag `conversational`) con soporte de endpoints compatibles.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Capacidad especifica destacable: reduccion del 22,4% en tokens de salida respecto al base identico (478,0 frente a 616,3 de media en hard_test), lo que implica respuestas mas concisas y menor coste por consulta.

## Casos de uso

- Asistente de generacion de consultas en notebooks y BI: el modelo puede convertir preguntas en lenguaje natural sobre un esquema analitico en consultas DuckDB correctas, con una tasa de ejecucion limpia del 87,6% en el hard_test, adecuada para autocompletado y revision asistida en herramientas como notebooks de analitica o entornos de exploracion de datos.
- Validacion y reparacion de SQL existente: dado que el modelo fue entrenado contra bases adversarias con NULLs, empates y duplicados, es util para detectar consultas que producen resultados incorrectos solo en casos limite y proponer reescrituras equivalentes.
- Pipelines de data engineering sobre Parquet y ficheros locales: para tareas de transformacion reproducible donde DuckDB se usa embebido, el modelo genera consultas listas para ejecutar con eliminacion de tokens innecesaria, lo que reduce el coste por llamada en lotes grandes.
- Generacion de consultas analiticas para agentes de datos: aunque el tool calling no esta documentado, el modelo emite SQL ejecutable contra DuckDB y su tasa de ejecucion limpia facilita su integracion en un bucle de ejecucion-y-verificacion.
- Formacion y evaluacion interna de modelos SQL: el corpus y los resultados publicados permiten usar este modelo como referencia o baseline para comparar otros generadores de SQL analitico (Gemma-4-31B-IT, GPT-OSS-120B, DeepSeek-V3.2, Qwen3.8-27B).
- Despliegue en entornos con GPU de consumo: en Q4_K_M cabe en una sola GPU con 24 GB de VRAM, lo que permite ejecutarlo en estaciones de trabajo locales para prototipado de herramientas de analitica sin dependencia de APIs externas.
- Automatizacion de informes periodicos: para consultas recurrentes sobre tablas locales, el modelo puede generar plantillas de SQL reutilizables con parametros, reduciendo el tiempo de escritura manual.

## Benchmarks y rendimiento

Resultados publicados por el autor en el hard_test (n=500, base identico frente a modelo entrenado) y comparativa con modelos de la misma categoria:

| Modelo | All-DuckDB Pass@1 | Exec rate | Visible pass | Hidden pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| PrismDuckDB-35B-A3B (35B-A3B MoE) | 43,20% | 87,6% | 61,2% | 43,2% | 478,0 |
| Gemma-4-31B-IT | 37,40% | 78,4% | 54,2% | 37,4% | 586,5 |
| GPT-OSS-120B | 33,80% | 69,8% | 48,4% | 33,8% | 1855,2 |
| DeepSeek-V3.2 | 33,20% | 72,2% | 45,6% | 33,2% | 502,5 |
| Qwen3.8-27B (etiqueta qwen/qwen3.5-27b) | 32,20% | 75,2% | 49,8% | 32,2% | 573,6 |
| Base identico (Qwen/Qwen3.6-35B-A3B) | 30,40% | 63,0% | 41,0% | 30,4% | 616,3 |
| Qwen3.6-35B-A3B | 28,20% | 64,2% | 40,2% | 28,2% | 696,6 |

Mejoras del modelo sobre el base identico: +12,80 puntos de Pass@1, +24,6 puntos de tasa de ejecucion limpia y -22,4% de tokens de salida. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: en torno a 22-24 GB, dado que el fichero pesa 20,25 GB y hay que anadir overhead de contexto y KV cache (el contexto maximo no esta disponible).
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para produccion; RTX 4090 (24 GB) o RTX 3090 (24 GB) para prototipado.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y similares de 24 GB con Q4_K_M. En GPUs de 16 GB no cabe en la unica cuantizacion publicada.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con endpoints (tag endpoints_compatible), y teoricamente cualquier runtime GGUF (por ejemplo vLLM con backend GGUF, si bien no se documenta en la model card).
- Latencia y throughput: no disponibles. Se infiere una ventaja indirecta por la reduccion del 22,4% en tokens de salida frente al base, pero no hay mediciones publicadas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Pass@1 DuckDB hard_test | Disponibilidad |
|---|---|---|---|---|---|
| PrismDuckDB-35B-A3B-GGUF | 35,5B totales / ~3B activos | no disponible | Apache-2.0 | 43,20% | GGUF Q4_K_M en Hugging Face |
| Gemma-4-31B-IT | 31B (no disponible el detalle de arquitectura) | no disponible | no disponible en esta ficha | 37,40% | disponible como referencia en la comparativa del autor |
| GPT-OSS-120B | 120B | no disponible | no disponible en esta ficha | 33,80% | disponible como referencia en la comparativa del autor |
| DeepSeek-V3.2 | no disponible | no disponible | no disponible en esta ficha | 33,20% | disponible como referencia en la comparativa del autor |
| Qwen3.8-27B | no disponible | no disponible | no disponible en esta ficha | 32,20% | disponible como referencia en la comparativa del autor |

Nota: los modelos de comparacion son los publicados por el autor en su propia tabla; no se ha verificado de forma independiente la metodologia de evaluacion.

## Limitaciones y advertencias

- Distribucion sintetica: el entrenamiento se realizo exclusivamente sobre SQL analitico en memoria sobre esquemas sinteticos; la model card advierte explicitamente de que el I/O externo a S3/Parquet y las extensiones de DuckDB quedan fuera de la distribucion evaluada.
- Riesgo de alucinacion en SQL: aunque la tasa de ejecucion limpia es del 87,6%, sigue habiendo un 12,4% de salidas con errores de ejecucion o advertencias; se recomienda ejecutar y validar cada consulta generada antes de usarla en produccion.
- Riesgo de sobreajuste al corpus: la evaluacion procede del propio autor y el modelo se selecciono solo con validacion; no hay evaluaciones independientes sobre esquemas reales de clientes.
- Idiomas: no disponibles en los metadatos del Hub; se desconoce el rendimiento en castellano mas alla de lo que herede del modelo base.
- Longitud de contexto: no disponible; no se puede garantizar el comportamiento con esquemas muy grandes o prompts extensos.
- Licencia: Apache-2.0, permisiva para uso comercial, pero conviene revisar la licencia del modelo base Qwen3.6-35B-A3B por si introduce condiciones adicionales en el uso derivado (no documentadas en la informacion proporcionada).
- Unica cuantizacion Q4_K_M publicada: no hay versiones en Q5, Q6, Q8 ni formato safetensors en este repositorio; el adaptador LoRA original esta en el repo enlazado.
- Cero descargas y cero likes en el momento de la Consulta, lo que indica un modelo recien publicado sin validacion externa de la comunidad.
- Fecha del fichero de metadatos del autor (Wave 54) y nombres de modelos de la comparativa (Gemma-4-31B-IT, GPT-OSS-120B, DeepSeek-V3.2, Qwen3.8-27B) no verificables de forma independiente; tratar los resultados como declaraciones del autor.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/flintglass/PrismDuckDB-35B-A3B-GGUF
- Adaptador PEFT LoRA fuente: https://huggingface.co/flintglass/PrismDuckDB-35B-A3B
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismDuckDB-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
