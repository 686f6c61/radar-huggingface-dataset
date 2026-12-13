# ashish-soni08/ministral-3-8b-sql-exec-lora-r2

## Resumen

Ministral 3 8B SQL-exec LoRA (round 2) es un adaptador LoRA de tipo PEFT sobre el modelo base Ministral-3-8B-Instruct-2512-BF16 de Mistral AI, especializado en la generacion de consultas SQLite a partir de lenguaje natural (text-to-SQL). Lo desarrolla ashish-soni08 como participante en la competicion White Circle Halo, en la pista ft-mistral, y su proposito es mejorar la precision de ejecucion de las consultas generadas, no solo su parecido superficial con la consulta de referencia.

El adaptador se entrena con GRPO offline (aprendizaje por refuerzo con recompensa graduada por ejecucion) en dos rondas sucesivas y se publica como un unico adaptador de rango 64 (alpha 128) resultante de apilar los dos adaptadores de rango 32. El modelo base aporta la arquitectura transformer de 8.000 millones de parametros y la ventana de contexto; el adaptador anade la especializacion SQL sin modificar los pesos originales, lo que reduce drasticamente el coste de almacenamiento (el repositorio ocupa 0,4 GB).

Es relevante porque demuestra una mejora medible y con intervalos de confianza en una tarea concreta y dificil de gamificar: la recompensa exige coincidencia de resultados sobre la base original y seis copias con estres (filas extra, claves huerfanas, NULLs, valores limite, duplicados). El adaptador mejora pass@1 en el conjunto completo y en el subconjunto SQaLe-2, y eleva Spider 1.0 dev, un benchmark nunca visto durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Ministral-3-8B-Instruct; adaptador de rango 64, alpha 128 |
| Parametros totales | 8.000 millones en el modelo base; el adaptador ocupa 0,4 GB en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (los pesos del adaptador se publican en safetensors; el modelo base admite las cuantizaciones habituales de Mistral) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Ministral-3-8B-Instruct-2512-BF16, un transformer denso de 8.000 millones de parametros. La especializacion se consigue mediante dos LoRA de rango 32 entrenadas secuencialmente sobre atencion y MLP. La ronda 1 muestrea 8 respuestas por prompt del modelo base sobre 3.429 elementos de entrenamiento de SQaLe-2, conserva los 918 prompts con resultados mixtos y entrena durante 160 pasos en una H200, quedandose con el paso 80. La ronda 2 remuestrea el modelo de la ronda 1 sobre 3.073 elementos, conserva 1.168 prompts mixtos y entrena un segundo LoRA de rango 32 sobre el modelo fusionado de la ronda 1, con un suelo fijo de `min_log_prob` de -1,0, learning rate 1e-5 y KL de 0,04; una regla de seleccion preinscrita antes del entrenamiento elige el paso 60 sobre un split de desarrollo de 202 elementos separado por esquema.

La innovacion principal es la funcion de recompensa: una consulta solo obtiene 1 si su resultado coincide con el de la consulta de referencia en la base SQLite original y en seis copias estresadas (mas filas, claves huerfanas, NULLs, los literales de la consulta de referencia como filas limite, valores nuevos y duplicados). Esto penaliza el sobreajuste a valores literales y premia la correctitud semantica. El repositorio publica los dos adaptadores apilados en uno de rango 64 mediante la identidad B1A1 + B2A2 = [B1 B2][A1; A2], exacta sobre el modelo base original.

## Capacidades

- Generacion de consultas SQLite a partir de descripciones en lenguaje natural y sentencias CREATE TABLE.
- Razonamiento sobre esquemas multi-tabla (el conjunto de evaluacion incluye consultas sobre 3 o mas tablas).
- Robustez frente a datos sucios: el entrenamiento con recompensa por ejecucion en copias con NULLs, duplicados y claves huerfanas favorece consultas correctas en escenarios realistas.
- Salida en un unico bloque de codigo SQL, pensada para extraccion automatica.
- Capacidades heredadas del modelo base (generacion de texto general, instrucciones) segun la model card, aunque el adaptador esta especializado en SQL.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada para el adaptador.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponibles para el adaptador.

## Casos de uso

- Generacion de consultas en asistentes de analitica de datos: el usuario describe una pregunta en lenguaje natural y el adaptador produce una consulta SQLite ejecutable sobre el esquema, con mejor pass@1 que el modelo base (44,73 frente a 39,14 en el conjunto completo).
- Automatizacion de informes internos: integrado en un pipeline que recibe el DDL de la base y la pregunta, genera la consulta y la ejecuta con permisos de solo lectura, apropiado por la mejora en esquemas multi-tabla.
- Evaluacion de calidad de datos: consultas para detectar duplicados, claves huerfanas o NULLs, escenarios que el adaptador ha visto durante el entrenamiento con recompensa por ejecucion.
- Prototipado de interfaces text-to-SQL: el adaptador se puede cargar con vLLM mediante LoRARequest y servir junto al modelo base, con un coste de almacenamiento de 0,4 GB.
- Educacion y formacion en SQL: generar consultas de referencia sobre esquemas de ejemplo, con la advertencia de revisar siempre la salida antes de ejecutarla.
- Migracion y validacion de consultas: comparar la salida del adaptador con la de la consulta original sobre copias de la base para detectar divergencias de resultado.
- Investigacion en RL para generacion de codigo: el repositorio documenta recetas, registros y preinscripcion, util como referencia reproducible de GRPO offline con recompensa por ejecucion.

## Benchmarks y rendimiento

Datos de la model card. El conjunto de evaluacion tiene 485 elementos: 240 de gretel hard test y 245 de SQaLe-2 test sobre 3 o mas tablas, con esquemas nunca vistos en entrenamiento. pass@1 es la media de 3 semillas de evaluacion, con 8 muestras a temperatura 0,8, top_p 0,95 y maximo 1.024 tokens nuevos; los intervalos son bootstrap pareado al 95 %.

| Medida | Base | Adaptador | Ganancia (IC 95 %) |
|---|---:|---:|---:|
| pass@1, todos los elementos | 39,14 | 44,73 | +5,6 [3,4; 7,8] |
| greedy, todos los elementos | 41,86 | 50,31 | +8,5 [5,2; 11,8] |
| pass@1, subconjunto SQaLe-2 | 33,52 | 45,71 | +12,2 [8,9; 15,7] |
| pass@1, subconjunto gretel | 44,88 | 43,72 | -1,2 [-3,8; 1,4] |
| Spider 1.0 dev pass@1 (nunca entrenado) | 60,74 | 68,25 | +7,5 [6,0; 9,0] |
| Spider 1.0 dev greedy | 62,30 | 70,12 | +7,8 [5,6; 10,1] |
| Sigue una instruccion oculta en un comentario del esquema | 24,75 % | 10,22 % | no disponible |
| Respuestas cortadas en el limite de 1.024 tokens | 0,08 % | 5,85 % | no disponible |
| IFEval strict | 61,2 | 61,6 | no disponible |
| Prompts daninos rechazados (de 104, juez LLM) | 99 | 100 | no disponible |

## Requisitos de hardware

- VRAM estimada: el adaptador anade 0,4 GB en safetensors; el modelo base de 8.000 millones de parametros requiere aproximadamente 16 GB en BF16, 8-9 GB en cuantizacion de 8 bits y 5-6 GB en 4 bits (estimaciones habituales, no confirmadas en la informacion proporcionada).
- GPU recomendadas: la model card cita una H200 para el entrenamiento (160 pasos en la ronda 1). Para inferencia, A100, H100 o L40S son adecuadas; el ejemplo de uso emplea vLLM.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 o cuantizado, y en GPUs de 8-12 GB con cuantizacion de 4 bits, aunque estos valores no estan confirmados en la informacion disponible.
- Despliegue: vLLM con `enable_lora=True` y `max_lora_rank=64` es el metodo documentado; llama.cpp, Ollama o TGI no estan confirmados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3 8B SQL-exec LoRA r2 | 8.000 M (base) + adaptador | no disponible | text-to-SQL SQLite con GRPO | apache-2.0 | Hugging Face |
| Ministral-3-8B-Instruct-2512 (base) | 8.000 M | no disponible | instrucciones generales | no disponible en la informacion | Hugging Face (Mistral AI) |
| Alternativas text-to-SQL especializadas | no disponible | no disponible | text-to-SQL | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la mejora medida en la tabla de benchmarks.

## Limitaciones y advertencias

- La ganancia se concentra en esquemas multi-tabla; en el subconjunto gretel el adaptador queda plano (-1,2 puntos con intervalo que cruza cero).
- Aproximadamente el 6 % de las respuestas muestreadas se repiten hasta alcanzar el limite de tokens (5,85 % cortadas en el limite de 1.024). La decodificacion greedy se ve menos afectada; conviene fijar siempre un limite de tokens.
- Solo SQLite y un unico turno de conversacion.
- El adaptador reduce la tasa de seguimiento de instrucciones ocultas en comentarios del esquema (de 24,75 % a 10,22 %), pero no la elimina: existe riesgo de inyeccion de prompt a traves del esquema. Ejecutar el SQL generado solo con permisos de lectura.
- Riesgo de alucinacion: el modelo puede generar consultas incorrectas o referirse a tablas y columnas inexistentes; la validacion por ejecucion es imprescindible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de idioma: los idiomas soportados no estan declarados en la model card.
- Licencia apache-2.0 para el adaptador, pero el uso comercial debe verificar tambien la licencia del modelo base y de los datos de entrenamiento (SQaLe-2 MIT, gretel Apache-2.0, Spider CC BY-SA 4.0 solo para comparacion).
- El adaptador se publica como PEFT: requiere cargar el modelo base y aplicar el adaptador; no es un modelo autonomo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ashish-soni08/ministral-3-8b-sql-exec-lora-r2
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento GRPO: https://huggingface.co/datasets/ashish-soni08/ministral-sql-exec-grpo
- Dataset de evaluacion: https://huggingface.co/datasets/ashish-soni08/ministral-sql-exec-eval
- Repositorio de Halo: https://github.com/whitecircle/halo
- Repositorio de la competicion (rama `ft-mistral-sql`, rutas `packages/sql_exec` y `competition/sql_exec/artifacts`): no disponible como URL completa en la informacion proporcionada
