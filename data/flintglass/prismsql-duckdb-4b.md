# flintglass/PrismSQL-DuckDB-4B

## Resumen

PrismSQL-DuckDB-4B es un ajuste fino supervisado (SFT) mediante LoRA de rango 64 sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por Flintglass Labs. Su proposito es la generacion de SQL analitico (OLAP) para DuckDB a partir de lenguaje natural, un nicho donde los modelos generalistas suelen fallar por desconocer las particularidades dialectales del motor y los casos limite de los datos analiticos (NULLs, empates, denominadores cero, particiones vacias).

El modelo se entrena exclusivamente sobre el corpus sintetico flintglass/PrismSQL-DuckDB-Hard-Corpus, compuesto por tareas verificadas mediante ejecucion dual contra dos snapshots de DuckDB. Esta verificacion por ejecucion, en lugar de por coincidencia textual, es la innovacion metodologica central: cada ejemplo del dataset ha sido validado comprobando que produce el resultado correcto en una base de datos real.

Con 4.205.751.296 parametros y pesos en BF16 bajo licencia Apache-2.0, el modelo es relevante porque demuestra que un ajuste fino pequeno y especializado puede superar a modelos frontera de 27B a 120B parametros en una tarea concreta de text-to-SQL analitico, manteniendo un coste de despliegue muy inferior. No obstante, su rendimiento absoluto (37,80% de Pass@1 en la evaluacion dual) sigue por debajo de los modelos grandes evaluados en zero-shot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5, tag qwen3_5_text) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); GGUF disponible en repositorio separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en flintglass/PrismSQL-DuckDB-4B-GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de 4.200 millones de parametros, y se ajusta mediante LoRA con rango 64 en formato SFT. No se especifica en la informacion disponible la longitud de contexto nativa del modelo base ni la composicion exacta del dataset de preentrenamiento original. Los pesos se publican en BF16, lo que implica un repositorio de 8,4 GB.

El entrenamiento utiliza exclusivamente el corpus flintglass/PrismSQL-DuckDB-Hard-Corpus, generado de forma 100% sintetica por un pipeline de oraculo de ejecucion DuckDB de doble modelo (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b). El corpus cubre 14 dominios analiticos de entrenamiento y cada ejemplo se verifica ejecutandolo contra dos snapshots de DuckDB: uno visible y otro oculto con casos limite (NULLs, empates, denominadores cero, particiones vacias, fechas frontera). El checkpoint seleccionado es el de la epoca 3, elegido por mejor Pass@1 en validacion (300 tareas, 56,33% Both-DB Pass@1). No se menciona en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Generacion de SQL analitico (OLAP) para el dialecto DuckDB a partir de descripciones en lenguaje natural.
- Manejo de consultas analiticas complejas: agregaciones, ventanas, particiones y joins sobre dominios de analitica de negocio.
- Robustez ante casos limite de datos: NULLs, empates en ordenaciones, divisiones por cero y particiones vacias.
- Generacion de texto conversacional (pipeline text-generation) heredada del modelo base.
- Capacidad multilingue limitada al ingles segun la model card.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de consultas analiticas en herramientas de BI: el modelo traduce preguntas de negocio en lenguaje natural a SQL de DuckDB, aprovechando su entrenamiento especifico en OLAP para producir consultas con agregaciones y funciones de ventana correctas.
- Asistentes de exploracion de datos sobre ficheros Parquet: DuckDB opera directamente sobre Parquet y CSV, por lo que el modelo encaja en flujos de analitica ad-hoc donde el usuario describe la consulta y el modelo la genera.
- Automatizacion de informes periodicos: generacion de consultas parametrizadas para paneles de metricas, donde la robustez ante NULLs y particiones vacias reduce errores en produccion.
- Educacion y formacion en SQL analitico: el modelo puede servir como generador de ejemplos de consultas DuckDB para materiales docentes o entornos de practica.
- Validacion de pipelines de datos: generacion de consultas de comprobacion (checks) que verifiquen invariantes sobre tablas, aprovechando su tolerancia a casos limite.
- Prototipado de interfaces text-to-SQL en local: al ser un modelo de 4B con licencia Apache-2.0 y cuantizaciones GGUF, permite desplegar un asistente SQL en hardware modesto sin dependencia de APIs externas.
- Preprocesamiento en pipelines de agentes: como componente especializado que convierte intenciones en SQL antes de pasarlas a un motor de ejecucion, con un coste de inferencia bajo.

## Benchmarks y rendimiento

Evaluacion sobre PrismSQL-DuckDB-Hard (hard_test, n = 500 tareas, 1.000 snapshots de DuckDB, 4 dominios no vistos), temperatura 0,0 y max_tokens 512, con ejecucion real contra un snapshot visible y otro oculto:

| Modelo | Both-DB Exec Pass@1 | Sample DB Exact | Valid SQL Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| PrismSQL-DuckDB-4B (Ep 3) | 37,80% | 53,20% | 55,80% | 197,0 |
| Qwen3.5-4B (base sin ajustar) | 14,40% | 23,20% | 42,20% | 176,6 |
| Gemma-4-31B-IT | 64,60% | 74,20% | 86,20% | 223,2 |
| Qwen3.8-27B | 56,00% | 65,60% | 84,20% | 237,4 |
| GPT-OSS-120B | 53,40% | 60,80% | 71,20% | 326,3 |
| DeepSeek-V3.2 | 52,20% | 63,00% | 82,00% | 238,9 |
| Qwen3.6-35B-A3B | 46,80% | 54,60% | 77,80% | 257,9 |

El ajuste aporta +23,40 puntos sobre el modelo base en Pass@1 dual, pero el modelo queda por debajo de todos los baselines frontera evaluados en zero-shot. Los baselines se evaluaron sin ajuste sobre este corpus.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 10-12 GB para inferencia comoda.
- VRAM estimada en cuantizacion GGUF Q4: alrededor de 2,5-3 GB de pesos, apto para GPUs de 6-8 GB.
- GPU recomendadas: A100 o H100 para throughput alto en BF16; RTX 4090, RTX 3090 o L4 para despliegue individual.
- Cabe en GPUs de consumo: si, en BF16 en tarjetas de 12 GB o mas (RTX 3060 12GB, RTX 4070 Ti, RTX 4090); en Q4 en tarjetas de 6-8 GB.
- Opciones de despliegue: vLLM o TGI para servidores en BF16; llama.cpp u Ollama con los GGUF publicados para entornos locales.
- Latencia y throughput: no disponibles en la informacion proporcionada. El modelo genera una media de 197 tokens por respuesta en la evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Both-DB Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSQL-DuckDB-4B | 4,2B | no disponible | 37,80% | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3.5-4B (base) | 4,2B | no disponible | 14,40% | no disponible | Hugging Face |
| Qwen3.6-35B-A3B | 35B totales (A3B MoE) | no disponible | 46,80% | no disponible | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 52,20% | no disponible | API / pesos |

La comparativa se limita a los datos de la evaluacion del autor; los baselines frontera se midieron en zero-shot sobre el mismo corpus, sin ajuste. El modelo especializado supera ampliamente a su base con un coste de parametros identico, pero no alcanza a los modelos grandes en la tarea.

## Limitaciones y advertencias

- Rendimiento absoluto modesto: 37,80% de Pass@1 dual implica que casi dos tercios de las consultas generadas no superan la verificacion de ejecucion contra ambos snapshots.
- Sesgo de distribucion sintetica: todo el entrenamiento y la evaluacion provienen de un corpus generado por el mismo pipeline; el rendimiento en esquemas y dominios reales puede diferir.
- Solo ingles: la model card declara exclusivamente el idioma ingles.
- Especializacion estrecha: optimizado para SQL analitico de DuckDB; su utilidad fuera de ese dialecto o de tareas OLAP no esta documentada.
- Riesgo de alucinacion en nombres de columnas y tablas: al no recibir el esquema real en la evaluacion, el modelo puede inventar identificadores; en produccion conviene incluir el DDL en el prompt.
- Licencia Apache-2.0 permisiva para uso comercial, pero sin garantias del autor sobre exactitud de las consultas generadas.
- Sin datos publicados sobre longitud de contexto, sesgos especificos ni comportamiento en conversaciones multi-turno.
- Fecha de publicacion en 2026 y ausencia de descargas o validacion comunitaria: no hay evidencia independiente de su rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismSQL-DuckDB-4B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismSQL-DuckDB-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
