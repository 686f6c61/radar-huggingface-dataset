# frankmorales2020/mistral-7b-text-to-sql-topo-Q8_0-GGUF

## Resumen

`mistral-7b-text-to-sql-topo-Q8_0-GGUF` es un ajuste fino completo de `mistralai/Mistral-7B-Instruct-v0.1` especializado en traduccion de lenguaje natural a SQL (text-to-SQL) para ingles. Lo desarrolla el usuario independiente frankmorales2020 y se distribuye unicamente como cuantizacion GGUF de 8 bits (`Q8_0`) para su uso con `llama.cpp` y `llama-cpp-python`. El problema que aborda es acotado pero muy concreto: dado un esquema SQL y una pregunta en ingles, generar la consulta SQL correspondiente con alta fidelidad y reproducibilidad determinista.

El modelo parte de la arquitectura Mistral-7B (transformer decoder-only denso, 7.241.732.096 parametros) y se ha afinado sobre el dataset `b-mc2/sql-create-context` durante 3 epocas con un optimizador propietario denominado `TopoAdamW`, que incorpora redondeo estocastico, compensacion de Kahan y un mecanismo de "zero anchor drift". Segun la model card, la perdida de validacion converge a aproximadamente 0,0289 y la deriva sobre las filas ancla de embeddings es exactamente 0.

Su relevancia es practica: ofrece un pipeline text-to-SQL listo para produccion en entornos con GPU de consumo, con un formato de prompt fijo, plantilla `[INST] ... [/INST]` de un solo turno y un rendimiento medido de 79 % de exact match y 83 % de normalized match en una porcion de validacion de 100 ejemplos. No es un modelo generalista: es una herramienta de un solo proposito, en ingles y con contexto de 1024 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Mistral-7B-Instruct-v0.1) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens (valor usado en entrenamiento y evaluacion; el modelo base soporta mas, pero no se valida en esta ficha) |
| Tipos de cuantizacion | Q8_0 (8 bits) unicamente |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`mistral-7b-text-to-sql-topo-Q8_0.gguf`) |
| Tamano del repo | 7,7 GB (~7,17 GiB) |
| Dataset de ajuste | `b-mc2/sql-create-context` |
| Optimizador | TopoAdamW (redondeo estocastico, compensacion de Kahan) |
| Epocas de entrenamiento | 3 |
| Perdida de validacion | ~0,0289 |
| Deriva de anclas (anchor drift) | 0.000000e+00 |

## Arquitectura y entrenamiento

La arquitectura es la de Mistral-7B-Instruct-v0.1 sin modificaciones estructurales: un transformer decoder-only denso con atencion de ventana deslizante y los componentes habituales de la familia Mistral. El autor no documenta cambios en la atencion ni en el tokenizador; el trabajo se concentra en el ajuste fino supervisado sobre tareas text-to-SQL.

El entrenamiento consistio en un fine-tuning completo (no LoRA) sobre `b-mc2/sql-create-context` durante 3 epocas, usando el optimizador `TopoAdamW`, que segun la model card combina redondeo estocastico, compensacion de Kahan para reducir error numerico acumulado y una restriccion de "zero anchor drift" que mantiene fijas determinadas filas ancla de la matriz de embeddings. El autor reporta una deriva de 0.000000e+00 sobre esas anclas y una perdida de validacion de ~0,0289. No se documentan fases de RLHF, DPO ni preferencias humanas; es un ajuste supervisado puro sobre pares (esquema + pregunta, SQL). El formato de prompt es un unico turno `[INST] ... [/INST]` con el esquema y la pregunta concatenados; el autor advierte de no anteponer manualmente `<s>` porque `llama-cpp-python` inserta el token BOS automaticamente.

## Capacidades

- Traduccion de lenguaje natural a SQL (text-to-SQL) en ingles, dado un esquema DDL y una pregunta.
- Generacion de consultas SQL a partir de esquemas con tablas, columnas y tipos declarados en `CREATE TABLE`.
- Inferencia determinista: con `temperature=0.0` y la plantilla `[INST] ... [/INST]`, el autor afirma que los resultados son identicos entre ejecuciones locales y en Hugging Face Hub.
- Generacion de texto autoregresiva estandar heredada del modelo base (no es su proposito principal).
- No soporta tool calling ni function calling de forma documentada.
- No soporta agentes ni razonamiento multi-paso de forma documentada.
- No soporta vision, audio ni modo "thinking".
- Capacidad multilingue limitada al ingles; el dataset y el prompt estan en ingles.
- No se documenta soporte de decodificacion especulativa ni de atencion lineal.

## Casos de uso

- Generacion automatica de consultas SQL en asistentes de analitica: el usuario describe en ingles lo que quiere consultar y el modelo produce la sentencia SQL contra el esquema proporcionado, con 79 % de exact match en la validacion del autor.
- Integracion en pipelines de CI/CD para validar esquemas: dado un DDL versionado, el modelo genera consultas de prueba que se ejecutan contra una base de datos de staging para detectar roturas de compatibilidad.
- Herramientas internas de BI (business intelligence): un chat interno que traduce preguntas de negocio a SQL sobre un catalogo de tablas conocido, reduciendo la dependencia del equipo de datos para consultas repetitivas.
- Generacion de consultas para migraciones de datos: a partir del esquema origen y destino, el modelo ayuda a redactar las consultas de transformacion y validacion.
- Educacion y formacion en SQL: el modelo sirve como generador de ejemplos de consultas a partir de enunciados en ingles, util en plataformas de ensenanza.
- Prototipado rapido de APIs de consulta: al ser un GGUF Q8_0 de ~7,7 GB, se puede desplegar en una GPU de consumo o incluso en CPU con `llama.cpp` para demos y pruebas de concepto sin infraestructura dedicada.
- Automatizacion de informes ad-hoc: dado un esquema de data warehouse y una pregunta en lenguaje natural, generar la consulta que alimenta un informe periodico.

## Benchmarks y rendimiento

Evaluacion del autor sobre los primeros 100 ejemplos de la porcion de validacion `eval_raw` (indices 12500-13000 tras `.shuffle(seed=123)`), con `llama-cpp-python`, `temperature=0.0`, `n_ctx=1024` y `stop=["</s>"]`:

| Metrica | Resultado |
|---|---|
| Exact match | 79/100 (79,0 %) |
| Normalized match | 83/100 (83,0 %) |
| Similitud semantica media | 0,9844 (minimo 0,7104) |
| Throughput | ~141,9 tok/s (3.010 tokens en 21,22 s) |

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos en MMLU, HumanEval, GSM8K ni similares. Los datos anteriores son los unicos reportados y corresponden a la tarea especifica de text-to-SQL.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,7 GB solo para los pesos en Q8_0; con overhead de contexto y cache KV, contar con 9-10 GB para `n_ctx=1024`.
- GPU recomendadas: cualquier GPU con al menos 10-12 GB de VRAM, como RTX 3080 (10 GB), RTX 4080 (16 GB), RTX 4090 (24 GB), A10 (24 GB), L4 (24 GB), A100 (40/80 GB) o H100.
- Cabe en GPU de consumo: si, en RTX 3080/3090/4070 Ti/4080/4090 con `n_gpu_layers=-1`; en GPUs de 8 GB puede requerir descarga parcial de capas a CPU.
- Despliegue: `llama.cpp`, `llama-cpp-python`, y por extension cualquier runtime compatible con GGUF (Ollama, LM Studio, servidores basados en llama.cpp). No se documenta soporte para vLLM ni TGI en formato GGUF.
- Latencia y throughput: el autor reporta ~141,9 tok/s en su entorno de evaluacion (hardware no especificado). La latencia por consulta depende del hardware y de la longitud del esquema.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| mistral-7b-text-to-sql-topo-Q8_0-GGUF | 7,24 B | 1024 (validado) | Text-to-SQL afinado, GGUF Q8_0 | Apache 2.0 | GGUF |
| mistralai/Mistral-7B-Instruct-v0.1 (base) | 7,24 B | 8k (nominal) | Instrucciones generales | Apache 2.0 | safetensors |
| Defog SQLCoder (variantes) | 7-15 B | variable | Text-to-SQL especializado | variable | safetensors/GGUF |

No se dispone de datos de benchmark comparativos en la informacion proporcionada para establecer una comparacion cuantitativa con SQLCoder u otros modelos text-to-SQL. La comparacion con el modelo base es estructural: este ajuste anade especializacion en text-to-SQL y distribucion en GGUF Q8_0, a costa de restringir el uso al ingles y a la tarea de generacion de SQL.

## Limitaciones y advertencias

- Modelo de proposito unico: no es adecuado para generacion de texto general, razonamiento abierto ni tareas fuera de text-to-SQL.
- Solo ingles: el dataset y el prompt estan en ingles; el rendimiento en otros idiomas no esta validado.
- Contexto limitado a 1024 tokens en la configuracion validada; esquemas grandes o preguntas largas pueden truncarse.
- Riesgo de alucinacion: puede generar SQL sintacticamente valido pero semanticamente incorrecto, especialmente con esquemas complejos o preguntas ambiguas; el 79 % de exact match implica un 21 % de fallo en la porcion evaluada.
- Requiere el formato de prompt exacto `[INST] ... [/INST]` de un solo turno; desviarse de el degrada la calidad.
- No se documenta soporte de tool calling, agentes ni multi-turno conversacional.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se distribuye "tal cual".
- El optimizador `TopoAdamW` y la metodologia de "zero anchor drift" son propietarios y no estan revisados por pares en la informacion disponible.
- Solo se distribuye la cuantizacion Q8_0; no hay versiones Q4, Q5 ni safetensors en este repositorio.
- El repositorio tiene 202 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/frankmorales2020/mistral-7b-text-to-sql-topo-Q8_0-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.1
- Dataset de ajuste: https://huggingface.co/datasets/b-mc2/sql-create-context
- Codigo de entrenamiento (notebook): https://github.com/frank-morales2020/AST/blob/main/TOPO_CBP_FineTuning_LLM_Mistral_7B_Instruct_v0_1_for_TEXT_to_SQL.ipynb
