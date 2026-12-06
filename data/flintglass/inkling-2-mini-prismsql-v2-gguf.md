# flintglass/Inkling-2-Mini-PrismSQL-v2-GGUF

## Resumen

Inkling-2-Mini-PrismSQL-v2 es un modelo de generacion de texto especializado en text-to-SQL, desarrollado por Flintglass Labs. Se construye sobre el modelo base `thinkingmachines/Inkling-2-Mini` (licencia Apache-2.0), una arquitectura MoE con 26.070 millones de parametros totales, y se afina mediante RLVR (Reinforcement Learning with Verifiable Rewards) sobre ejecucion real en SQLite. El resultado es un modelo orientado a traducir preguntas en lenguaje natural a consultas SQL verificables, con un enfasis explicito en consultas complejas (CTEs, window functions) y en la reduccion del numero de tokens generados.

El modelo reporta un 90,52% en el benchmark fuera de distribucion PrismSQL-Hard, lo que supone una mejora de 25,53 puntos sobre el modelo base (64,99%), y un 85,26% de media en dos benchmarks sobre 1.717 tareas de ejecucion en SQLite en vivo. Ademas, el autor indica un 99,3% de SQL crudo valido y una reduccion del 40% en tokens generados.

Esta ficha cubre la version GGUF del modelo, publicada por el mismo autor (flintglass) para su uso con llama.cpp y Ollama. Incluye cuantizaciones Q4_K_M (17 GB) y Q6_K (22 GB), ademas de un proyector de vision BF16 (613 MB) que preserva la capacidad multimodal nativa del modelo base. El repositorio ocupa 41,6 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en `thinkingmachines/Inkling-2-Mini`; cuantizada a GGUF para llama.cpp |
| Parametros totales | 26.070.385.152 (26,07 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de quickstart usa `--ctx-size 16384`) |
| Tipos de cuantizacion | Q4_K_M (17 GB), Q6_K (22 GB); proyector de vision BF16 (613 MB) |
| Idiomas soportados | en, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es `thinkingmachines/Inkling-2-Mini`, una arquitectura MoE con 26,07 mil millones de parametros totales. El autor no detalla en la informacion disponible el numero de parametros activos por token, el numero de expertos ni la composicion exacta de la capa de atencion. La model card menciona que el modelo conserva capacidad multimodal de vision nativa, materializada en el proyector `mmproj-Inkling-2-Mini-BF16.gguf` para `llama-server`.

El afinamiento se realiza mediante RLVR (Reinforcement Learning with Verifiable Rewards) sobre ejecucion en vivo de SQLite, en lo que el autor denomina "Pure On-Policy Live-SQLite Execution-Verified Text-to-SQL RLVR v2". Esto implica que la recompensa del entrenamiento se deriva de la ejecucion real de las consultas generadas contra bases de datos SQLite, no de coincidencia textual con una referencia. El autor reporta que este enfoque eleva el rendimiento en PrismSQL-Hard del 64,99% al 90,52%, con una mejora de 47,54 puntos en window functions y una reduccion del 40% en tokens generados. No se especifican en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO adicional.

## Capacidades

- Generacion de texto y traduccion de lenguaje natural a SQL (text-to-SQL) sobre esquemas SQLite.
- Generacion de consultas SQL complejas: CTEs (Common Table Expressions) y window functions.
- Razonamiento multi-paso para descomponer preguntas en consultas encadenadas.
- Capacidad multimodal de vision nativa heredada del modelo base, preservada mediante el proyector `mmproj-Inkling-2-Mini-BF16.gguf` en `llama-server`.
- Soporte multilingue segun la etiqueta `multilingual` de la model card, aunque el idioma principal declarado es el ingles.
- Compatibilidad con el formato conversacional (`conversational`) y con plantillas Jinja (`--jinja`) en llama.cpp.
- No se confirma en la informacion disponible soporte explicito de tool calling o function calling, ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Asistente de analitica para bases de datos SQLite: el modelo traduce preguntas de negocio en lenguaje natural a consultas SQL ejecutables, validables por ejecucion contra la base de datos, lo que encaja con su entrenamiento RLVR sobre ejecucion real.
- Generacion de informes con window functions: adecuado para consultas de ranking, medias moviles y particiones, area donde el autor reporta una mejora de 47,54 puntos sobre el modelo base.
- Integracion en herramientas de BI y notebooks: el formato GGUF permite desplegarlo en local con llama.cpp u Ollama junto a un motor SQLite, sin dependencia de API externa.
- Automatizacion de pipelines ETL: generacion de consultas de transformacion y agregacion sobre esquemas conocidos, con la ventaja de la reduccion del 40% en tokens que abarata la inferencia en lote.
- Copiloto de SQL en el editor: autocompletado y generacion de consultas a partir de descripciones, ejecutandose en hardware de consumo con la cuantizacion Q4_K_M (17 GB).
- Analisis de documentos con tablas: gracias al proyector de vision, puede procesar capturas o imagenes de esquemas y tablas para derivar consultas, siempre que se despliegue con `llama-server` y el `mmproj` correspondiente.
- Educacion y formacion en SQL: generacion de consultas de ejemplo y explicacion de patrones complejos sobre bases de datos de practica.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| PrismSQL-Hard (OOD) | 90,52% | Base: 64,99% (+25,53 pts) |
| Window Functions (PrismSQL-Hard) | mejora de +47,54 pts | respecto al modelo base |
| SQL crudo valido | 99,3% | no disponible comparativa |
| Media de 2 benchmarks (1.717 tareas live SQLite) | 85,26% | no disponible comparativa |
| Reduccion de tokens generados | -40% | respecto al modelo base |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_K_M requiere aproximadamente 17 GB; Q6_K requiere aproximadamente 22 GB. El proyector de vision anade 613 MB.
- El autor indica que Q4_K_M funciona con 24 GB de RAM o en Apple Silicon; Q6_K esta pensado para 32 GB de RAM/VRAM.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. Por el tamano de las cuantizaciones, encajan GPUs con 24 GB o mas de VRAM (por ejemplo, RTX 4090, A100 40 GB, H100) o configuraciones con RAM unificada en Apple Silicon.
- Cabe en GPU de consumo con 24 GB de VRAM usando Q4_K_M; Q6_K requiere 32 GB.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`), Ollama (`ollama run hf.co/...`). El modelo base dispone de quickstart en `transformers`.
- Latencia y throughput estimados: no disponibles. El autor reporta una reduccion del 40% en tokens generados, lo que reduce el coste de inferencia respecto al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-PrismSQL-v2 (este) | 26,07 B (MoE) | no disponible | 90,52% PrismSQL-Hard; 85,26% media 2 benchmarks | apache-2.0 | GGUF en HF (este repo) |
| Inkling-2-Mini (base) | 26,07 B (MoE) | no disponible | 64,99% PrismSQL-Hard | apache-2.0 | HF (`thinkingmachines/Inkling-2-Mini`) |
| Otros modelos text-to-SQL de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks de modelos alternativos de text-to-SQL para una comparativa cuantitativa mas amplia.

## Limitaciones y advertencias

- El modelo esta especializado en text-to-SQL sobre SQLite; su rendimiento en otros dialectos SQL (PostgreSQL, MySQL, T-SQL) no esta documentado y podria degradarse.
- El idioma principal declarado es el ingles; el soporte multilingue se anuncia de forma generica, sin datos de evaluacion por idioma.
- Riesgo de alucinacion en esquemas desconocidos: aunque el entrenamiento RLVR verifica la ejecucion, una consulta puede ejecutarse sin error y devolver resultados incorrectos si el esquema o la semantica de la pregunta no se interpretan bien.
- El autor reporta un 99,3% de SQL crudo valido, lo que implica que una fraccion pequena de salidas puede no ser SQL ejecutable; conviene validar antes de ejecutar en produccion.
- No se detallan en la informacion disponible los sesgos conocidos del modelo base ni los datos de entrenamiento, lo que limita la evaluacion de riesgos.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento RLVR deben verificarse por separado si se redistribuye.
- El repositorio GGUF tiene 0 descargas y 1 like en el momento de la consulta, lo que indica validacion comunitaria limitada.
- Las cuantizaciones Q4_K_M y Q6_K introducen perdida de precision respecto al BF16; para tareas de ventana y CTEs complejas el autor recomienda Q6_K.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismSQL-v2-GGUF
- Modelo base afinado (BF16 y benchmarks completos): https://huggingface.co/flintglass/Inkling-2-Mini-PrismSQL-v2
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Coleccion de cuantizaciones GGUF de Flintglass: https://huggingface.co/collections/flintglass/flintglass-gguf-quantizations-llamacpp-ollama-6b0df222b79effee35bee9a6
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
