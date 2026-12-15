# flintglass/Gemma-4-E4B-PrismPandas-GGUF

## Resumen
`Gemma-4-E4B-PrismPandas-GGUF` es la version cuantizada en formato GGUF del modelo `flintglass/Gemma-4-E4B-PrismPandas`, un ajuste fino orientado a la generacion de codigo analitico con `pandas` en Python. Lo desarrolla Flintglass Labs a partir de `google/gemma-4-e4b-it`, y se distribuye bajo licencia Apache-2.0. El modelo resuelve un problema concreto: la generacion de codigo de manipulacion de DataFrames fiable y ejecutable, donde los modelos generalistas fallan con frecuencia.

El ajuste se realizo sobre el corpus `flintglass/PrismPandas-Hard-Corpus` y, segun los datos del autor, mejora la tasa de ejecucion correcta en el benchmark `PrismPandas-Hard` desde el 43,20% del modelo base hasta el 69,80%, reduciendo ademas el numero medio de tokens generados un 29,2%. Su relevancia ahora radica en que ofrece una alternativa local y ligera (7,46 mil millones de parametros, cuantizaciones de 4,94 a 7,43 GB) para agentes de ciencia de datos que necesitan ejecutar codigo sobre datos tabulares sin depender de APIs externas.

La ficha cubre la version GGUF; los datos de arquitectura interna del modelo base no se detallan en la informacion disponible y se marcan como no disponibles cuando corresponde.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: `google/gemma-4-e4b-it`, transformer; detalles internos no disponibles) |
| Parametros totales | 7.463.013.674 (~7,46 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (GGUF) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama y endpoints compatibles) |

## Arquitectura y entrenamiento
El modelo deriva de `google/gemma-4-e4b-it` y se ha ajustado mediante LoRA sobre el corpus `flintglass/PrismPandas-Hard-Corpus`, segun la model card. La evaluacion del autor se realizo sobre el modelo fusionado en BF16, con 500 tareas y 1.000 fixtures de DataFrame en el benchmark `PrismPandas-Hard`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Las cuantizaciones GGUF publicadas (Q4_K_M, Q5_K_M y Q8_0) se validaron con `llama-cli` mediante pruebas basicas de humo, segun indica el autor. No se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades
- Generacion de codigo Python centrado en manipulacion de DataFrames con `pandas`.
- Generacion de codigo analitico ejecutable, con una tasa de codigo valido del 86,40% en el benchmark del autor.
- Razonamiento sobre tareas de ciencia de datos tabular (transformaciones, agregaciones, limpieza de datos).
- Conversacion multi-turno (etiqueta `conversational` en los metadatos del Hub).
- Compatibilidad con `llama.cpp`, Ollama y endpoints compatibles con la API de inferencia.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles (`en`).
- Vision, audio o modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso
- Generacion de codigo `pandas` en pipelines de datos: el modelo produce scripts de transformacion de DataFrames que pueden validarse automaticamente antes de ejecutarse, aprovechando su tasa de codigo valido del 86,40% medida en `PrismPandas-Hard`.
- Asistentes de notebook para analistas: integrado en un entorno Jupyter local via Ollama o `llama.cpp`, el modelo sugiere operaciones sobre el DataFrame cargado en memoria sin enviar datos a servicios externos, lo que resulta adecuado para datos sensibles.
- Agentes de ciencia de datos: el modelo puede actuar como generador de codigo dentro de un bucle de agente que ejecuta el script, comprueba el resultado y corrige errores, reduciendo el coste por tarea gracias a su menor longitud media de salida (293,5 tokens frente a 414,5 del base).
- Automatizacion de informes tabulares: generacion de codigo de agregacion y resumen sobre ficheros CSV o Parquet en procesos batch, desplegado con `llama.cpp` en servidores sin GPU dedicada mediante cuantizacion Q4_K_M.
- Educacion y formacion en analisis de datos: el modelo explica y escribe codigo `pandas` en ingles para tareas concretas, util en entornos de aprendizaje con recursos limitados.
- Prototipado rapido de ETL: generacion de funciones de limpieza y normalizacion de columnas que el equipo revisa y adapta, acelerando la escritura de codigo repetitivo.
- Evaluacion local sin conexion: al distribuirse en GGUF y con licencia Apache-2.0, puede desplegarse en estaciones de trabajo aisladas para tareas de generacion de codigo analitico.

## Benchmarks y rendimiento
Resultados publicados por el autor en `PrismPandas-Hard` (n = 500 tareas, 1.000 fixtures de DataFrame, evaluacion en BF16):

| Modelo | Both-DF Exec Pass@1 | Sample DF Exact | Valid Code Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| `Gemma-4-E4B-PrismPandas` (BF16) | 69,80% | 78,40% | 86,40% | 293,5 |
| `google/gemma-4-e4b-it` (base sin ajustar) | 43,20% | 50,60% | 54,80% | 414,5 |

La mejora reportada es de +26,60 puntos en ejecucion correcta y una reduccion del 29,2% en tokens medios. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 5 GB con Q4_K_M (4,94 GB de pesos), 5,3 GB con Q5_K_M (5,33 GB) y 7,4 GB con Q8_0 (7,43 GB), mas el margen de contexto y overhead del runtime.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070) para Q4_K_M y Q5_K_M; RTX 4080/4090 o GPUs de datacenter (A100, H100) para Q8_0 o mayor contexto.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores con cuantizacion Q4_K_M; en 6 GB puede requerir descarga parcial a CPU.
- Opciones de despliegue: `llama.cpp` (`llama-cli`), Ollama, endpoints compatibles con la API de inferencia; el autor valido las cuantizaciones con `llama-cli`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento en `PrismPandas-Hard` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Gemma-4-E4B-PrismPandas-GGUF` (este) | ~7,46 B | no disponible | 69,80% Exec Pass@1 (BF16) | Apache-2.0 | GGUF en Hugging Face |
| `google/gemma-4-e4b-it` | no disponible | no disponible | 43,20% Exec Pass@1 | no disponible en la informacion | modelo base |
| `flintglass/Gemma-4-E4B-PrismPandas` (BF16) | ~7,46 B | no disponible | 69,80% Exec Pass@1 | Apache-2.0 | pesos completos en Hugging Face |
| Otras alternativas de generacion de codigo `pandas` | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible en la informacion proporcionada; al estar ajustado solo en ingles, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinacion: el modelo genera codigo que puede ser sintacticamente valido pero incorrecto semanticamente; la tasa de codigo valido del 86,40% no garantiza correccion funcional, por lo que conviene ejecutar y validar el codigo antes de usarlo en produccion.
- Limitaciones de contexto o idioma: solo ingles (`en`); la longitud de contexto no esta documentada, lo que impide planificar tareas con DataFrames o conversaciones muy largas.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y conservacion del aviso de licencia; no se indican restricciones adicionales en la informacion disponible.
- Caveats para produccion: las cuantizaciones GGUF solo se validaron con pruebas de humo en `llama-cli`, no con la evaluacion completa del benchmark; el rendimiento real de las versiones cuantizadas puede diferir de los resultados BF16 publicados. El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que carece de validacion externa.
- El ajuste esta especializado en `pandas`: su rendimiento en tareas generales de codigo o conversacion puede ser inferior al del modelo base.

## Enlaces
- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismPandas-GGUF
- Modelo base ajustado (BF16): https://huggingface.co/flintglass/Gemma-4-E4B-PrismPandas
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPandas-Hard-Corpus
- Modelo base original: `google/gemma-4-e4b-it` (referenciado en la model card; sin URL directa en la informacion proporcionada)
