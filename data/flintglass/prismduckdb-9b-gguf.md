# flintglass/PrismDuckDB-9B-GGUF

## Resumen

PrismDuckDB-9B-GGUF es la distribucion cuantizada en formato GGUF del modelo PrismDuckDB-9B (Wave 54), un ajuste fino de Qwen/Qwen3.5-9B especializado en SQL analitico para DuckDB. Lo desarrolla el usuario flintglass y se distribuye bajo licencia Apache-2.0. Su proposito es generar consultas analiticas complejas de DuckDB (joins avanzados, window functions, QUALIFY, ASOF JOIN, agregaciones con NULLs y empates exactos) con mayor tasa de ejecucion limpia que el modelo base.

El modelo parte de Qwen3.5-9B (8.953.803.264 parametros) y se ha entrenado sobre el corpus sintetico flintglass/PrismDuckDB-Hard-Corpus (3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test retenido), con verificacion en vivo de cada consulta contra DuckDB en bases de datos visibles y bases adversarias ocultas. En el test retenido de 500 casos, el ajuste eleva el Pass@1 exacto de 16,80% a 38,20% y la tasa de ejecucion limpia de 47,8% a 79,0%, superando en ese benchmark a modelos mucho mayores como Gemma-4-31B-IT, GPT-OSS-120B, DeepSeek-V3.2 y Qwen3.8-27B.

Es relevante ahora porque demuestra que un ajuste fino de 9B con datos verificados por ejecucion puede superar a modelos de 30B-120B en una tarea vertical concreta de ingenieria de datos, y porque se distribuye en GGUF Q4_K_M (5,29 GB), lo que permite desplegarlo en hardware de consumo con llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 8.953.803.264 (aprox. 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada) |
| Idiomas soportados | No disponibles (la model card no los declara; hereda los del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante PEFT LoRA (adaptador publicado como flintglass/PrismDuckDB-9B) sobre Qwen/Qwen3.5-9B. La arquitectura subyacente es la del transformer de Qwen3.5-9B; la informacion disponible no detalla configuracion de capas, atencion ni contexto maximo. La distribucion GGUF aplica cuantizacion Q4_K_M sobre los pesos fusionados.

El entrenamiento se realizo exclusivamente sobre flintglass/PrismDuckDB-Hard-Corpus, un corpus sintetico generado con google/gemma-4-26b-a4b-it y verificado en vivo con DuckDB. El corpus comprende 3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test retenido (hard_test). Cada consulta se valida contra bases de datos semilla visibles y bases ocultas adversariales que incluyen NULLs, empates exactos, joins sin coincidencia, timestamps en frontera y claves duplicadas. La seleccion de checkpoint se hizo estrictamente por validacion (best_epoch=2). No se menciona RLHF ni DPO.

## Capacidades

- Generacion de SQL analitico para DuckDB, incluyendo ASOF JOIN, QUALIFY, window functions, agregaciones con NULLs y empates exactos.
- Razonamiento multi-paso para construir consultas a partir de esquemas y requisitos en lenguaje natural.
- Ajuste especifico a dialecto DuckDB (no se declara soporte para otros dialectos SQL).
- Capacidad conversacional (tag conversational en el Hub).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingues y de codigo general: no disponibles de forma explicita; se heredan del modelo base Qwen3.5-9B.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo vision, audio o thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de consultas analiticas en pipelines de datos: el modelo traduce requisitos de negocio a SQL de DuckDB con joins complejos y window functions, reduciendo la tasa de consultas que fallan al ejecutarse (79,0% de ejecucion limpia en hard_test frente a 47,8% del base).
- Asistentes de BI y analitica self-service: integrado en una interfaz que recibe el esquema de tablas y la pregunta del analista, devuelve SQL ejecutable contra DuckDB para exploracion de datos en memoria o Parquet local.
- Migracion y refactorizacion de SQL: reescribir consultas a dialecto DuckDB aprovechando QUALIFY y ASOF JOIN, utiles en procesos de atribucion de conversiones o analisis de series temporales.
- Validacion automatizada en CI/CD de capa de datos: generar y comprobar consultas de test contra bases de datos semilla en pipelines de data engineering.
- Formacion y documentacion interna: explicar o proponer consultas equivalentes para casos dificiles (NULLs, duplicados, empates) con menos tokens de salida que el base (456,2 frente a 562,1 tokens de media).
- Despliegue local en estaciones de trabajo de analistas: al caber en GGUF Q4_K_M de 5,29 GB, permite consultas asistidas sin enviar esquemas ni datos fuera de la maquina mediante llama.cpp u Ollama.
- Prototipado de agentes de datos: usar el modelo como generador de SQL en un agente que itera con resultados de ejecucion de DuckDB (aunque el soporte explicito de tool calling no esta documentado).

## Benchmarks y rendimiento

Resultados de la model card en hard_test (n=500, mismo entorno para base y ajustado):

| Modelo | All-DuckDB Pass@1 | Exec Rate | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismDuckDB-9B (9B) | 38,20% | 79,0% | 52,0% | 38,2% | 456,2 |
| Gemma-4-31B-IT | 37,40% | 78,4% | 54,2% | 37,4% | 586,5 |
| GPT-OSS-120B | 33,80% | 69,8% | 48,4% | 33,8% | 1855,2 |
| DeepSeek-V3.2 | 33,20% | 72,2% | 45,6% | 33,2% | 502,5 |
| Qwen3.8-27B | 32,20% | 75,2% | 49,8% | 32,2% | 573,6 |
| Qwen3.6-35B-A3B | 28,20% | 64,2% | 40,2% | 28,2% | 696,6 |
| Qwen/Qwen3.5-9B (base) | 16,80% | 47,8% | 26,0% | 16,8% | 562,1 |

Mejoras del ajuste frente al base: +21,40 puntos en Pass@1, +31,2 puntos en tasa de ejecucion limpia y -18,8% de tokens de salida. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la unica cuantizacion publicada (Q4_K_M, 5,29 GB) requiere aproximadamente 5,5-6,5 GB de VRAM para inferencia con contexto moderado; con contexto muy largo la KV cache incrementa el consumo (longitud de contexto no disponible).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para Q4_K_M; RTX 3060/4060 Ti 8 GB como minimo practico, RTX 4070/4080/4090 o superiores con margen. A100, H100 y L40S para despliegue servido con mayor concurrencia.
- Cabe en GPU de consumo: si, en GPU de 8 GB o mas; tambien en CPU con llama.cpp aunque con menor throughput.
- Opciones de despliegue: llama.cpp (llama-cli -hf), Ollama (ollama run hf.co/...:Q4_K_M) y cualquier runtime compatible con GGUF (llama-cpp-python, LM Studio). vLLM y TGI no estan documentados para esta distribucion GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Pass@1 DuckDB | Exec Rate | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismDuckDB-9B-GGUF | 9B | 38,20% | 79,0% | Apache-2.0 | GGUF Q4_K_M en HF |
| Qwen/Qwen3.5-9B (base) | 9B | 16,80% | 47,8% | No indicada en la ficha | Modelo base en HF |
| Gemma-4-31B-IT | 31B | 37,40% | 78,4% | No disponible | No disponible |
| DeepSeek-V3.2 | 120B+ (no confirmado) | 33,20% | 72,2% | No disponible | No disponible |
| Qwen3.8-27B | 27B | 32,20% | 75,2% | No disponible | No disponible |

Frente a alternativas de mayor tamano, PrismDuckDB-9B acierta ligeramente mas en el test de DuckDB y consume menos tokens medios de salida (456,2 frente a 586,5 de Gemma-4-31B-IT y 1855,2 de GPT-OSS-120B). La comparativa se apoya exclusivamente en el benchmark de la model card y no en evaluaciones independientes.

## Limitaciones y advertencias

- Alcance restringido: la evaluacion cubre esquemas analiticos en memoria; I/O externo a S3/Parquet y extensiones de DuckDB quedan fuera de la distribucion evaluada.
- Corpus sintetico: los datos se generaron con google/gemma-4-26b-a4b-it, por lo que el modelo puede arrastrar sesgos y patrones de ese generador; la model card no documenta mitigaciones de sesgo.
- Riesgo de alucinacion: aunque las consultas se verifican en DuckDB durante el entrenamiento, siguen produciendose errores en 21% de los casos (tasa de no ejecucion limpia 79,0%) y un 61,8% de fallo en Pass@1 exacto en hard_test.
- Dialecto y detectibilidad: no se documenta rendimiento fuera de DuckDB; el uso como generador generico de SQL (Postgres, BigQuery, etc.) no esta respaldado por datos.
- Idioma: no se declara idioma ni capacidad multilingue; la evaluacion probablemente se realizo en ingles.
- Contexto y tool calling: no disponibles; no conviene asumir ventanas largas ni integracion nativa con agentes sin verificar.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar tambien la licencia de Qwen/Qwen3.5-9B como modelo base (no declarada en la informacion).
- Exposicion y madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y ha sido publicado el mismo dia (2026-12-27); no existe validacion de terceros.
- Sin checkpoint en precision completa: solo existe GGUF Q4_K_M, lo que limita posibles re-cuantizaciones u otros fines (ajuste adicional, evaluacion en fp16).

## Enlaces

- Hugging Face: https://huggingface.co/flintglass/PrismDuckDB-9B-GGUF
- Adaptador PEFT origen: https://huggingface.co/flintglass/PrismDuckDB-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset: https://huggingface.co/datasets/flintglass/PrismDuckDB-Hard-Corpus
- Otros enlaces (papers, blog, repos, demos): no disponibles en la informacion proporcionada
