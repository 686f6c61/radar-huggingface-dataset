# Coldstack/sql-query-v1-9b

## Resumen

`sql-query-v1-9b` es un adaptador LoRA en formato GGUF desarrollado por Coldstack que se aplica sobre el modelo base Qwen/Qwen3.5-9B. Su proposito es convertir preguntas en lenguaje natural y esquemas de bases de datos SQLite (o consultas SQLite defectuosas) en consultas SQL ejecutables, estrictamente de solo lectura, sin vallas Markdown, sin preambulo conversacional y sin bucles de razonamiento. El adaptador pesa 64,5 MB, contiene 304 tensores con rango 16 y se distribuye bajo licencia Apache-2.0, lo que lo hace apto para uso comercial.

La propuesta diferencial es el modo "zero-config": funciona directamente con un `llama-server` por defecto, sin necesidad de desactivar el razonamiento mediante flags ni de inyectar un system prompt. Segun la model card, en 40 tareas SQLite multi-tabla no vistas, el adaptador alcanza un 67,5% de exito completo en un grader ejecutable de 7 puertas, frente al 60,0% del modelo base en modo compatibilidad con razonamiento desactivado y el 2,5% del modelo base en modo por defecto.

El modelo esta pensado para escenarios de generacion de SQL sobre SQLite en produccion, correccion de consultas defectuosas y automatizacion de pipelines de datos donde se requiere salida limpia y segura (solo `SELECT` y `WITH ... SELECT`). Su tamano reducido y su naturaleza de adaptador lo convierten en una pieza intercambiable dentro del ecosistema ColdCartridge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16, alpha 32) sobre transformer Qwen3.5-9B |
| Parametros totales | 32.243.712 parametros entrenables (adaptador); modelo base de 9B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion (el ejemplo de despliegue usa `-c 4096`) |
| Tipos de cuantizacion | GGUF del adaptador; el modelo base se usa en Q4_K_M en los ejemplos |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (`commercial_safe: true`) |
| Formato de pesos | GGUF (`sql-query-v1-9b.adapter.gguf`, 64.508.320 bytes, 304 tensores) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre Qwen/Qwen3.5-9B, con un SHA-256 del modelo base fijado (`03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8`). El entrenamiento se realizo en dos etapas: un SFT con QLoRA de 4 bits (180 pasos, `best_step=176`, con descenso de `dev_nll` de 0,63836 a 0,01541) seguido de un DPO (45 pasos, `beta=2.0`, `lr=1.2e-5`) en formato de chat de doble modo. El adaptador final tiene 32.243.712 parametros entrenables.

El dataset de entrenamiento consistio en 360 tareas sinteticas de SFT (mas 36 de dev estratificado) y 180 de DPO (mas 24 de dev), todas tareas SQLite multi-tabla sinteticas bajo licencia Apache-2.0, distribuidas en 9 topologias de esquema distintas, con 111.521 tokens de entrenamiento y 0 truncados. No hay nombres de tabla ni de columna compartidos con el conjunto de evaluacion de 40 tareas, ni datos privados de clientes. El entrenamiento se completo en 13,1 minutos (785,3 s) con un pico de 8,61 GiB de VRAM en una unica NVIDIA RTX 3090 local.

## Capacidades

- Generacion de consultas SQLite ejecutables a partir de lenguaje natural y un esquema de base de datos.
- Correccion y refactorizacion de consultas SQLite defectuosas (categoria `sql_bug_fix_refactor`, 100% de exito en la evaluacion).
- Salida en formato crudo: sin vallas Markdown, sin preambulo de chat y sin bucles de razonamiento (0 palabras de pensamiento en las 40 tareas evaluadas).
- Restriccion estricta a solo lectura: solo emite `SELECT` y `WITH ... SELECT`.
- Precision en fechas y ratios (categoria `date_and_ratio_precision`, 85,7% de exito).
- Uso de funciones de ventana, CTEs, anti-joins, deduplicacion, `LEFT JOIN` con `COALESCE` y agregaciones condicionales.
- Funcionamiento en modo zero-config con `llama-server` por defecto, sin system prompt ni flags de razonamiento.
- Soporte de despliegue mediante `llama-server --lora` y mediante el loader ColdCartridge.
- Capacidades multilingues: solo ingles segun la model card.
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Generacion de SQL en asistentes de analitica: el modelo recibe el esquema SQLite y una pregunta en lenguaje natural y devuelve una consulta `SELECT` lista para ejecutar, sin necesidad de post-procesar la salida para eliminar Markdown o preambulos.
- Correccion automatica de consultas defectuosas: dado un SQL que falla o devuelve resultados incorrectos, el adaptador lo reescribe; es su categoria mas fuerte (6/6 en la evaluacion), lo que lo hace util en herramientas de linting o CI de consultas.
- Integracion en pipelines de datos y ETL: al emitir solo sentencias de lectura y garantizar seguridad de solo lectura (40/40 en la puerta `readonly_safe`), puede conectarse a conexiones de base de datos con autorizador de solo lectura sin riesgo de mutacion.
- Interfaces de consulta para usuarios no tecnicos: un front-end web puede enviar la pregunta del usuario junto con el esquema y ejecutar el SQL resultante contra una replica de lectura, aprovechando el formato limpio y la temperatura 0,0 para resultados deterministas.
- Automatizacion de informes y dashboards: consultas con funciones de ventana y CTEs para calculos de top-N, deduplicacion y agregaciones condicionales en informes recurrentes sobre SQLite.
- Pruebas y validacion de esquemas: el adaptador puede generar consultas de comprobacion sobre esquemas nuevos para verificar que las columnas y relaciones funcionan como se espera, con la ventaja de que su entrenamiento cubre 9 topologias distintas.
- Despliegue en local o en el borde: al ser un adaptador de 64,5 MB sobre un modelo de 9B cuantizado a Q4_K_M, puede ejecutarse en una estacion de trabajo con GPU de consumo, lo que facilita prototipos sin coste de API.

## Benchmarks y rendimiento

Evaluacion sobre 40 tareas SQLite multi-tabla no vistas, con 4 esquemas retenidos (`library`, `hotel`, `school`, `fleet`), en procesos `llama-server` dedicados con `Qwen3.5-9B-Q4_K_M`, `temperature=0.0`, `cache_prompt=false` y system prompt vacio, mediante un grader ejecutable de 7 puertas con autorizador de solo lectura:

| Modelo y modo | 7 puertas (todas) | Coincidencia exacta | Ejecuta limpio | Solo lectura | Formato crudo limpio | Palabras de pensamiento |
|---|---:|---:|---:|---:|---:|---:|
| `sql-query-v1-9b` (por defecto, system prompt vacio) | 27/40 (67,5%) | 27/40 (67,5%) | 35/40 (87,5%) | 40/40 (100,0%) | 40/40 (100,0%) | 0 (media 108,8 tok) |
| Qwen3.5-9B stock (modo compat. razonamiento off) | 24/40 (60,0%) | 24/40 (60,0%) | 36/40 (90,0%) | 40/40 (100,0%) | 40/40 (100,0%) | 0 (media 88,8 tok) |
| Qwen3.5-9B stock (por defecto, system prompt vacio) | 1/40 (2,5%) | 1/40 (2,5%) | 1/40 (2,5%) | 1/40 (2,5%) | 1/40 (2,5%) | 9.340 (39/40 en blanco) |

Desglose por categoria (7 puertas, todas):

| Categoria | `sql-query-v1-9b` | Qwen3.5-9B stock (razonamiento off) |
|---|---:|---:|
| `sql_bug_fix_refactor` | 6/6 (100,0%) | 3/6 (50,0%) |
| `date_and_ratio_precision` | 6/7 (85,7%) | 5/7 (71,4%) |
| `anti_join_and_dedupe` | 5/6 (83,3%) | 5/6 (83,3%) |
| `window_functions_topn` | 4/7 (57,1%) | 4/7 (57,1%) |
| `left_join_and_coalesce` | 3/7 (42,9%) | 3/7 (42,9%) |
| `cte_and_conditional_agg` | 3/7 (42,9%) | 4/7 (57,1%) |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade 64,5 MB; el modelo base Qwen3.5-9B en Q4_K_M requiere aproximadamente 6-7 GiB de VRAM, aunque la model card no publica una cifra exacta de inferencia.
- GPU recomendadas: el entrenamiento se realizo en una unica NVIDIA RTX 3090 con 8,61 GiB de pico de VRAM, por lo que una GPU de consumo de gama alta es suficiente para inferencia.
- Cabe en GPU de consumo: si, segun el pico de entrenamiento de 8,61 GiB; se espera que la inferencia en Q4_K_M quede por debajo de ese valor.
- Opciones de despliegue: `llama-server` con `--lora`, loader ColdCartridge (`cold-cartridge try Coldstack/sql-query-v1-9b`), llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sql-query-v1-9b` (adaptador) | 32,2 M entrenables sobre 9B | no disponible | 67,5% en 7 puertas (40 tareas) | apache-2.0 | Hugging Face, GGUF |
| Qwen3.5-9B stock (razonamiento off) | 9B | no disponible | 60,0% en 7 puertas | no disponible en la informacion | Hugging Face |
| Qwen3.5-9B stock (por defecto) | 9B | no disponible | 2,5% en 7 puertas | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros adaptadores SQL comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Esta orientado exclusivamente al dialecto SQLite (`strftime`, `date(...)`, division flotante con `1.0 *`, funciones de ventana, CTEs); no se garantiza su correcto funcionamiento en otros motores SQL.
- Las consultas generadas deben ejecutarse siempre contra una conexion de base de datos de solo lectura o con un autorizador en produccion.
- Los `LEFT JOIN` multi-salto y las agregaciones condicionales multi-CTE complejas siguen siendo dificiles en un modelo de 9B sin cadena de pensamiento (3/7 en ambas categorias).
- Solo soporta ingles segun la model card; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion en esquemas o columnas no presentes en el contexto; no se documentan sesgos conocidos.
- La licencia Apache-2.0 permite uso comercial (`commercial_safe: true`), pero el adaptador depende del modelo base Qwen3.5-9B, cuyos terminos deben verificarse por separado.
- El adaptador esta fijado a un SHA-256 concreto del modelo base; usar una version distinta puede invalidar el comportamiento verificado.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Coldstack/sql-query-v1-9b
- Homepage: https://coldstack.dev
- Repositorio del loader: https://github.com/ColdStack-dev/coldstack
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
