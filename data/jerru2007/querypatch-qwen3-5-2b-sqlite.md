# jerru2007/QueryPatch-Qwen3.5-2B-SQLite

## Resumen

QueryPatch-Qwen3.5-2B-SQLite es un adaptador LoRA de tipo PEFT publicado por el usuario jerru2007 sobre el modelo base Qwen/Qwen3.5-2B. Su proposito es muy concreto: reparar consultas SQLite 3 de solo lectura. El adaptador recibe el esquema de la base de datos, el resultado esperado, la consulta candidata y, opcionalmente, el mensaje de error de SQLite, y devuelve un objeto JSON con los campos `status`, `corrected_sql`, `explanation` y `error_type`. Cuando falta algun dato imprescindible, puede responder con `needs_clarification` y `corrected_sql` a null.

El modelo se entrena en el marco de la HackCulture Adaptive Intelligence Challenge mediante Adaption AutoScientist. El conjunto de entrenamiento supervisado consta de 1.440 ejemplos de instrucciones en ingles generados a partir de 12 plantillas de reparacion SQLite escritas a mano, sin aumentacion de dominio ni de diversidad. Se trata, por tanto, de un adaptador de cobertura estrecha y orientado a una tarea acotada, no de un modelo generalista.

Su relevancia es limitada pero clara para un nicho: demuestra como un adaptador pequeno y barato de entrenar puede imponer un contrato de salida JSON estricto sobre un modelo de 2B y mejorar la validez estructural de las respuestas en tareas de reparacion de SQL. No obstante, los resultados publicados proceden de una suite de solo cinco casos, por lo que cualquier evaluacion debe tomarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-2B |
| Parametros totales | no disponible (adaptador LoRA con rango 16; el modelo base es de 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-2B) |
| Tipos de cuantizacion | no disponible (los pesos del adaptador se publican en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base Qwen3.5-2B, un transformer de 2.000 millones de parametros. La parte entrenada es un LoRA de rango 16 y alpha 32, exportado en formato PEFT. El entrenamiento se realizo durante tres epocas con una tasa de aprendizaje de 0,00005 sobre 1.440 ejemplos de instrucciones en ingles derivados de 12 plantillas de reparacion SQLite escritas a mano. No hubo aumentacion de dominio ni de diversidad, y se usaron las completaciones controladas originales.

El export registro el identificador del proveedor de entrenamiento como `togethercomputer/Qwen3.5-2B` sin revision, mientras que la configuracion de publicacion apunta al checkpoint publico de Qwen usado para inferencia local. Segun la model card, los pesos del adaptador publicados coinciden byte a byte con el export de Adaption (SHA-256 `7c87f88fe292408faac1bbd08b9b0a6af729ee568ba797a896dad4799eb34549`). No se documenta uso de RLHF ni DPO; el entrenamiento es puramente supervisado.

## Capacidades

- Reparacion de consultas SQLite 3 de solo lectura a partir de esquema, resultado esperado, consulta candidata y mensaje de error opcional.
- Generacion de una respuesta JSON con contrato fijo de cuatro campos: `status`, `corrected_sql`, `explanation` y `error_type`.
- Deteccion de informacion faltante mediante el estado `needs_clarification`, con `corrected_sql` a null.
- Clasificacion del tipo de error en el campo `error_type`.
- Generacion de explicaciones en lenguaje natural sobre la correccion aplicada (calidad sujeta a revision manual segun el autor).
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, thinking mode): no documentadas para el adaptador; el modelo base se carga con `AutoModelForImageTextToText`, pero el adaptador no declara capacidades multimodales.

## Casos de uso

- Reparacion automatica de consultas en herramientas de BI: el adaptador puede recibir el esquema de una base SQLite y una consulta fallida generada por un usuario o por otro modelo, y devolver una version corregida con explicacion, integrandose en un asistente de analitica.
- Validacion de SQL generado por LLM en pipelines de datos: tras la generacion de una consulta por un modelo mayor, QueryPatch actua como paso de correccion y normalizacion del contrato JSON antes de ejecutar contra la base de datos.
- Asistentes de soporte para analistas de datos: dado un error de SQLite y el resultado esperado, el adaptador propone una correccion y clasifica el tipo de fallo, reduciendo el tiempo de depuracion manual.
- Educacion y formacion en SQL: el campo `explanation` permite mostrar al estudiante por que su consulta era incorrecta y como se ha corregido, en un entorno controlado de solo lectura.
- Automatizacion de pruebas de regresion SQL: integrado en un arnes de evaluacion que compara resultados de consultas contra filas esperadas en bases de datos ficticias, el adaptador puede reparar casos que fallen el contrato de salida.
- Preprocesamiento en agentes de datos: como paso intermedio que garantiza una respuesta JSON valida y una consulta corregida antes de que un agente mayor decida si ejecutar o escalar la consulta.
- Clasificacion de errores SQL en telemetria: el campo `error_type` permite agregar y monitorizar los tipos de fallo mas frecuentes en un sistema que genera SQL de forma automatica.

## Benchmarks y rendimiento

Los unicos datos publicados proceden de una suite de cinco casos reservados (held-out) con esquemas escritos por separado, decodificacion determinista y la misma revision del modelo base para ambas variantes.

| Casos SQLite reservados | Qwen base publico | Adaptador QueryPatch |
|---|---:|---:|
| Resultado correcto y respuesta valida | 1/5 | 2/5 |
| Respuesta JSON valida de cuatro campos | 3/5 | 5/5 |

El autor indica ademas que AutoScientist mostro una mejora del 79,8 %, metrica de la plataforma. En la suite reservada, ambos modelos preservaron filas duplicadas en el caso de operaciones de conjunto; QueryPatch corrigio el caso de precedencia booleana, pero sus reparaciones de particion de ventana y de join con NULL devolvieron filas incorrectas, y el caso de consulta recursiva excedio el presupuesto de instrucciones del evaluador. La calidad de las explicaciones requiere revision manual. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica para el adaptador; al cargarse sobre Qwen3.5-2B en bfloat16, el modelo completo ronda los 4 GB de pesos, mas overhead de activaciones y contexto.
- GPU recomendadas: no documentadas por el autor. Por tamano del modelo base, una GPU consumer con 8 GB o mas deberia ser suficiente en bfloat16; para cuantizacion de 4 bits, 4-6 GB.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de 2B del modelo base, aunque el autor no lo confirma.
- Opciones de despliegue: Transformers + PEFT (metodo documentado en la model card). vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponibles. La evaluacion uso bfloat16, decodificacion greedy, thinking desactivado y un limite de 512 tokens de completacion.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables en la informacion proporcionada. Como referencia estructural, el adaptador se apoya en Qwen/Qwen3.5-2B (2B parametros, licencia del modelo base segun su propia model card) y se distingue de un modelo generalista por su especializacion en reparacion de SQLite y su contrato JSON fijo. No hay cifras de rendimiento comparables mas alla de la suite de cinco casos frente al modelo base.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QueryPatch-Qwen3.5-2B-SQLite | Adaptador LoRA sobre base de 2B | no disponible | Reparacion SQLite | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Generacion de texto general | segun model card del base | Hugging Face |
| Alternativas especializadas en SQL | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cobertura de entrenamiento muy estrecha: 12 plantillas y 1.440 ejemplos, sin aumentacion de dominio ni diversidad.
- Evaluacion sobre solo cinco casos reservados; los resultados no son estadisticamente significativos.
- La metrica del 79,8 % procede de la plataforma de entrenamiento y no es una evaluacion independiente.
- Fallos documentados en reparaciones de particion de ventana y de join con NULL, que devolvieron filas incorrectas.
- El caso de consulta recursiva excedio el presupuesto de instrucciones del evaluador.
- Solo soporta instrucciones en ingles; no se declaran otros idiomas.
- Disenado exclusivamente para SQLite 3 de solo lectura; no se documenta soporte para otros dialectos SQL.
- Riesgo de alucinacion: una consulta puede coincidir con los fixtures de prueba y fallar con otros datos, segun advierte el propio autor.
- La calidad de las explicaciones no esta evaluada de forma automatica y requiere revision manual.
- Recomendacion explicita del autor: revisar el SQL sugerido antes de usarlo contra una base de datos en produccion.
- Licencia apache-2.0 para el adaptador, pero el uso esta sujeto tambien a la licencia del modelo base Qwen3.5-2B.
- El identificador del proveedor de entrenamiento (`togethercomputer/Qwen3.5-2B`) no incluye revision, lo que introduce una posible ambiguedad sobre la procedencia exacta del base.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/jerru2007/QueryPatch-Qwen3.5-2B-SQLite
- Repositorio del proyecto: https://github.com/ANTOJERRIN/QueryPatch
- Model card y licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- HackCulture Adaptive Intelligence Challenge: https://hackculture.io/hackathons/adaptive-intelligence-challenge
- Bundle de evaluacion: https://huggingface.co/jerru2007/QueryPatch-Qwen3.5-2B-SQLite/blob/main/evaluation.zip
