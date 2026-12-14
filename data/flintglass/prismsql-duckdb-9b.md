# flintglass/PrismSQL-DuckDB-9B

## Resumen

PrismSQL-DuckDB-9B es un ajuste fino por LoRA SFT (r=64) del modelo Qwen/Qwen3.5-9B, desarrollado por Flintglass Labs y especializado en la generacion de SQL analitico (OLAP) para el motor DuckDB. El modelo parte de una base densa de aproximadamente 8.950 millones de parametros y se entrena exclusivamente sobre el corpus sintetico flintglass/PrismSQL-DuckDB-Hard-Corpus, compuesto por tareas de text-to-SQL verificadas mediante ejecucion dual contra dos snapshots de DuckDB. Resuelve el problema de la traduccion fiable de lenguaje natural a consultas analiticas complejas sobre esquemas relacionales, un caso de uso donde los modelos generalistas suelen fallar por sintaxis invalida o semantica incorrecta.

Su relevancia actual radica en que combina una licencia permisiva (Apache-2.0) con un tamano contenido que permite despliegue en hardware modesto, y en que supera a su modelo base en 10,20 puntos porcentuales de Pass@1 en ejecucion dual (37,80% frente a 27,60%) reduciendo ademas el consumo medio de tokens en un 20%. Aunque no alcanza a modelos frontera de mayor tamano como Gemma-4-31B-IT o Qwen3.8-27B en la tarea especifica, ofrece una relacion calidad-coste favorable para pipelines de analitica embebida.

El modelo esta publicado en formato BF16 con cuantizaciones GGUF disponibles en un repositorio separado, y su idioma declarado es exclusivamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, tag qwen3_5_text) |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos principales); GGUF en repositorio separado (niveles no especificados) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo flintglass/PrismSQL-DuckDB-9B-GGUF) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) mediante LoRA con rango r=64 sobre el checkpoint base Qwen/Qwen3.5-9B, una arquitectura transformer densa de la familia Qwen3.5. No se trata de un modelo de mezcla de expertos ni de una arquitectura hibrida SSM; los metadatos del Hub lo etiquetan como qwen3_5_text.

El entrenamiento se realizo exclusivamente sobre el corpus sintetico flintglass/PrismSQL-DuckDB-Hard-Corpus, que contiene tareas de SQL analitico OLAP verificadas mediante ejecucion dual contra dos snapshots de DuckDB, distribuidas en 14 dominios de entrenamiento. La verificacion por ejecucion (execution-verified) implica que cada ejemplo se valido comprobando que la consulta generada se ejecuta correctamente y devuelve el resultado esperado en ambos snapshots. El corpus fue generado por un pipeline oraculo dual basado en google/gemma-4-26b-a4b-it y openai/gpt-oss-120b, ambos bajo licencia Apache-2.0. El checkpoint publicado corresponde a la epoca 2, seleccionada estrictamente sobre validation.jsonl (300 tareas, mejor Pass@1 en ejecucion dual del 36,67%). No se documenta en la informacion disponible si hubo fases de RLHF o DPO adicionales.

La innovacion tecnica principal es el uso de un oraculo de ejecucion dual con un snapshot oculto de casos limite (NULLs, empates, denominadores cero, particiones vacias, fechas limite), lo que obliga al modelo a generalizar mas alla del esquema visible y reduce el sobreajuste a patrones superficiales del snapshot de muestra.

## Capacidades

- Generacion de SQL analitico (OLAP) para DuckDB a partir de descripciones en lenguaje natural.
- Razonamiento sobre esquemas relacionales y construccion de consultas con agregaciones, ventanas, joins y subconsultas.
- Manejo de casos limite: valores NULL, empates en ordenaciones, denominadores cero, particiones vacias y fechas limite.
- Generacion de texto conversacional segun el pipeline declarado (text-generation, conversational).
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- Capacidades multilingues limitadas al ingles segun los metadatos.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Analitica de autoservicio sobre DuckDB: un analista describe en ingles una metrica de negocio y el modelo genera la consulta SQL lista para ejecutar contra el almacen, aprovechando su entrenamiento especifico en OLAP para reducir errores de sintaxis y semantica.
- Generacion de informes automatizados: integrado en un pipeline que traduce preguntas de negocio a consultas DuckDB y alimenta dashboards, el modelo produce SQL valido en el 53,20% de los casos en el benchmark duro, con un consumo medio de 198 tokens por consulta.
- Asistente de BI embebido: desplegado en una aplicacion de inteligencia de negocio, el modelo convierte lenguaje natural en consultas sobre esquemas de datos tabulares, con la ventaja de su tamano contenido para ejecucion en servidores de gama media.
- Validacion y reparacion de SQL existente: dado un esquema y una consulta fallida, el modelo puede reformularla, aprovechando su entrenamiento con verificacion de ejecucion dual para detectar problemas de NULLs y divisiones por cero.
- Educacion y formacion en SQL analitico: como generador de ejemplos de consultas OLAP sobre DuckDB para materiales didacticos, con la ventaja de su licencia Apache-2.0 que permite redistribucion.
- Prototipado rapido de pipelines text-to-SQL: al ser un ajuste fino ligero sobre Qwen3.5-9B, sirve como punto de partida para equipos que quieran especializar aun mas el modelo con sus propios esquemas mediante LoRA adicional.
- Migracion de logica analitica: traduccion de descripciones de metricas a SQL DuckDB para sustituir consultas heredadas en entornos de datos locales o embebidos.

## Benchmarks y rendimiento

Evaluacion sobre PrismSQL-DuckDB-Hard (hard_test, n=500 tareas, 1.000 snapshots de DuckDB, 4 dominios no vistos), con temperature=0.0 y max_tokens=512, ejecucion real aislada contra el snapshot de muestra y un snapshot oculto de casos limite:

| Modelo | Both-DB Exec Pass@1 | Sample DB Exact | Valid SQL Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| flintglass/PrismSQL-DuckDB-9B (Ep 2) | 37,80% | 60,20% | 53,20% | 198,1 |
| Qwen/Qwen3.5-9B (base sin ajustar) | 27,60% | 40,40% | 50,40% | 247,5 |
| Gemma-4-31B-IT | 64,60% | 74,20% | 86,20% | 223,2 |
| Qwen3.8-27B | 56,00% | 65,60% | 84,20% | 237,4 |
| GPT-OSS-120B | 53,40% | 60,80% | 71,20% | 326,3 |
| DeepSeek-V3.2 | 52,20% | 63,00% | 82,00% | 238,9 |
| Qwen3.6-35B-A3B | 46,80% | 54,60% | 77,80% | 257,9 |

El ajuste fino aporta +10,20 puntos de Pass@1 en ejecucion dual y +19,80 puntos en coincidencia exacta sobre el snapshot de muestra respecto al modelo base, con una reduccion del 20,0% en tokens medios generados. Los baselines frontera se evaluaron zero-shot sin ajuste fino sobre este corpus.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 18 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 24 GB para inferencia comoda.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 9-10 GB; en 4 bits: alrededor de 5-6 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para BF16; RTX 4090 (24 GB) suficiente para BF16 con contexto moderado o para cuantizaciones GGUF.
- Cabe en GPU de consumo: si, en RTX 4090 con BF16 y en tarjetas de 8-12 GB mediante cuantizaciones GGUF del repositorio separado.
- Opciones de despliegue: vLLM o TGI para BF16 en servidor; llama.cpp u Ollama para los pesos GGUF; transformers para prototipado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Both-DB Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSQL-DuckDB-9B | ~8,95B | No disponible | 37,80% | Apache-2.0 | Hugging Face (BF16 + GGUF) |
| Qwen3.5-9B (base) | ~8,95B | No disponible | 27,60% | No disponible en la informacion | Hugging Face |
| Qwen3.6-35B-A3B | 35B totales (MoE) | No disponible | 46,80% | No disponible en la informacion | Hugging Face / OpenRouter |
| Gemma-4-31B-IT | 31B | No disponible | 64,60% | No disponible en la informacion | Hugging Face / OpenRouter |

Frente a su base, PrismSQL-DuckDB-9B mejora el rendimiento especifico en SQL analitico sin cambiar el tamano. Frente a alternativas mayores como Qwen3.6-35B-A3B o Gemma-4-31B-IT, pierde precision pero requiere entre tres y cuatro veces menos parametros, lo que reduce coste de despliegue e inferencia.

## Limitaciones y advertencias

- Rendimiento modesto en terminos absolutos: 37,80% de Pass@1 en ejecucion dual y 53,20% de SQL valido, insuficiente para produccion sin validacion y revision humana.
- Entrenado exclusivamente en ingles; no se garantiza comportamiento correcto en castellano u otros idiomas.
- Sesgo hacia el dominio DuckDB y hacia los 14 dominios analiticos del corpus sintetico; puede degradarse en otros dialectos SQL o esquemas muy distintos.
- Riesgo de alucinacion de columnas, tablas o funciones no presentes en el esquema proporcionado.
- El corpus de entrenamiento es 100% sintetico, generado por otro modelo, lo que puede introducir sesgos del generador y distribuciones poco realistas.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre exactitud ni idoneidad para entornos regulados.
- No se documenta la longitud de contexto soportada, lo que impide planificar consultas sobre esquemas muy extensos.
- El checkpoint publicado (epoca 2) fue seleccionado sobre validacion con un Pass@1 del 36,67%, ligeramente inferior al resultado de test, lo que sugiere variabilidad en la estimacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismSQL-DuckDB-9B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismSQL-DuckDB-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
