# AlbertSteenstrup/Ministral-3-8B-DualDB-SQL-LoRA

## Resumen

Ministral-3-8B-DualDB-SQL-LoRA es un adaptador LoRA de tipo PEFT desarrollado por AlbertSteenstrup que especializa el modelo base mistralai/Ministral-3-8B-Instruct-2512-BF16 en la generacion de consultas SQL de solo lectura para SQLite. El adaptador recibe un esquema de base de datos y una pregunta en lenguaje natural, y devuelve una unica consulta envuelta en las etiquetas final_sql. Su proposito es mejorar la precision en text-to-SQL bajo una evaluacion estricta: cada pregunta se valida sobre dos bases de datos con las mismas tablas pero filas distintas, y solo cuenta si la consulta acierta en ambas.

El adaptador se entrena con el metodo Diag-OPSD implementado en el framework Halo, desarrollado para la White Circle Halo Competition (pista ft-mistral). El entrenamiento combina 1.168 filas con pistas diagnosticas generadas a partir de intentos fallidos del modelo base sobre 12 dominios sinteticos, mas 399 filas de SQL general respondidas por el propio modelo base para preservar conocimiento previo. El resultado es un adaptador pequeno (0,4 GB) que se sirve junto al modelo base de 8.000 millones de parametros, con licencia Apache-2.0.

La relevancia de esta ficha radica en que documenta una tecnica de destilacion auto-supervisada orientada a corregir errores especificos (Diag-OPSD) aplicada a text-to-SQL, con un conjunto de benchmarks que incluye tanto la tarea objetivo como pruebas de regresion en capacidades generales (MMLU-Pro, IFBench, LiveCodeBench, GPQA, AIME25, BFCL_v3). Es un ejemplo de adaptacion eficiente de un modelo instruct de 8B para una tarea estructurada concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (modelo base Ministral-3-8B-Instruct) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (segun el ejemplo de despliegue con --max-model-len 16384) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Rango LoRA | 32 (alpha 64) |
| Capas adaptadas | atencion y MLP de las 34 capas de texto |
| Tamano del repositorio | 0,4 GB |
| Modelo base | mistralai/Ministral-3-8B-Instruct-2512-BF16 |
| Libreria | peft |
| Dataset de entrenamiento | AlbertSteenstrup/dualdb-sql-diag-opsd (config diag_opsd_12dom_rehearse, 1.567 filas) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre las capas de atencion y MLP de las 34 capas de texto del modelo base Ministral-3-8B-Instruct-2512-BF16. El entrenamiento se realizo durante 3 epocas, 294 pasos, con batch de 16 y tasa de aprendizaje 3e-5, sobre una H100 en Modal, con un coste de 29 a 49 minutos por semilla. El adaptador publicado corresponde a la semilla de entrenamiento 1001.

La innovacion tecnica es el metodo Diag-OPSD (destilacion auto-supervisada con diagnostico), implementado en Halo (scripts/training/distillation/self_distill.py). El procedimiento consta de cuatro pasos: primero el modelo base intenta cada pregunta de entrenamiento 8 veces y se conservan las que resuelve de forma intermitente o nunca; despues un script construye una pista a partir de un intento fallido, indicando el tipo de error, donde difiere el resultado del correcto y una regla sobre el escollo SQL subyacente; durante el entrenamiento el modelo aprende tanto de la respuesta correcta como de como respondería si pudiera ver la pista, de modo que aprende a evitar el error cuando no hay pista; finalmente se mezclan 399 preguntas generales de SQL respondidas por el propio modelo base para preservar el conocimiento previo. El conjunto de datos tiene 1.567 filas (1.168 con pistas de 12 dominios de entrenamiento, mas 399 generales). Los dominios de test no coinciden con los de entrenamiento.

## Capacidades

- Generacion de consultas SQL de solo lectura para SQLite a partir de un esquema y una pregunta en lenguaje natural.
- Salida estructurada: la consulta se devuelve dentro de las etiquetas final_sql.
- Razonamiento multi-turno: evaluado con hasta 4 turnos de conversacion.
- Manejo de esquemas nuevos y datos distintos: el adaptador se evalua en dominios no vistos durante el entrenamiento.
- Conservacion de capacidades generales del modelo base: evaluado en MMLU-Pro, IFBench, LiveCodeBench, GPQA Diamond, AIME25 y BFCL_v3.
- Soporte de tool calling heredado del modelo base (BFCL_v3 evaluado, con 224 aciertos de 250 frente a 227 del base).
- Capacidades multilingues limitadas al ingles (idioma declarado: en).
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Generacion de consultas analiticas sobre SQLite en herramientas internas: el adaptador recibe el esquema y la pregunta y devuelve una consulta de solo lectura, adecuado para entornos donde el acceso a la base de datos es de solo lectura y se necesita una capa de traduccion lenguaje natural a SQL.
- Asistentes de exploracion de datos para equipos no tecnicos: un usuario formula preguntas en ingles sobre tablas conocidas y el modelo genera la consulta, aprovechando la ventana de contexto de 16.384 tokens para incluir esquemas de varias tablas.
- Evaluacion de robustez en text-to-SQL: el diseno de doble base de datos (mismas tablas, filas distintas) permite usar el adaptador como referencia para medir si una consulta generaliza o se sobreajusta a los datos concretos.
- Integracion en pipelines de analitica con vLLM: el adaptador se sirve como modulo LoRA adicional junto al modelo base mediante --enable-lora y --max-lora-rank 32, lo que permite alternar entre el modelo general y el especializado sin duplicar pesos.
- Prototipado de agentes de bases de datos: el modelo puede encadenar turnos (hasta 4 en la evaluacion) para refinar una consulta a partir de aclaraciones del usuario, con la salida delimitada por final_sql para su parseo automatico.
- Investigacion sobre destilacion auto-supervisada: el adaptador y su receta (Diag-OPSD en Halo) sirven como caso reproducible para estudiar como las pistas diagnosticas mejoran el aprendizaje sin degradar capacidades generales.

## Benchmarks y rendimiento

Los resultados se expresan como porcentaje de exactitud dual-DB (la consulta solo cuenta si acierta en ambas bases de datos). Cada cifra es la media de 3 semillas de evaluacion a temperatura 0,2. "Este adaptador" es la semilla de entrenamiento 1001; "3 semillas" es la media sobre las semillas 1001, 1002 y 1003.

| Test | Modelo base | Este adaptador | 3 semillas |
|---|---:|---:|---:|
| Held-out SQL, hasta 4 turnos (312 preguntas, 6 dominios no vistos) | 35,69 | 68,37 | 74,39 (68,37 / 83,54 / 71,26) |
| Held-out SQL, un turno | 33,45 | 77,24 | 75,85 |
| Dominios nuevos, puntuados una vez (fresh_v2, 104 preguntas) | 58,34 | 68,58 | 71,79 (68,58 / 74,35 / 72,43) |
| Dominios nuevos usados en trabajo (fresh_v1, 104 preguntas) | 67,63 | 63,78 | 70,29 (63,78 / 66,98 / 80,12) |
| BIRD Mini-Dev execution accuracy (500) | 13,20 | 15,60 | 14,86 |
| MMLU-Pro (300) | 64,78 | 62,88 | 64,44 |
| IFBench prompt-strict (300) | 23,78 | 24,00 | 23,29 |
| BFCL_v3, aciertos de 250 (greedy) | 227 | 224 | 223,66 |

Pruebas de regresion de capacidades generales (greedy, comparacion pregunta a pregunta con el modelo base): MMLU-Pro (1.000) 64,70 a 64,00; IFBench 25,00 a 23,00; LiveCodeBench (175) 29,15 a 30,28; GPQA Diamond 45,96 a 44,94; AIME25 26,67 a 23,33. Ninguno de estos cambios es significativo con p < 0,05.

El efecto de las pistas es medible: la misma receta sobre 6 dominios sin pistas obtuvo 62,22 % en held-out frente a 68,80 % con pistas, sobre 3 semillas de entrenamiento cada una.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Ministral-3-8B-Instruct en BF16 (aproximadamente 16 GB de pesos) mas el adaptador LoRA de 0,4 GB.
- GPU recomendadas: el entrenamiento se realizo en una H100; para inferencia se recomienda una GPU con al menos 24 GB de VRAM para el modelo base en BF16, o menos si se cuantiza (no se documentan cuantizaciones del adaptador).
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el modelo base de 8B en BF16 requiere mas de 16 GB, por lo que una RTX 4090 (24 GB) seria el minimo razonable en BF16, y seria necesario cuantizar para GPUs con menos memoria.
- Opciones de despliegue: vLLM con soporte de LoRA (--enable-lora --max-lora-rank 32 --lora-modules dualdb=...). No se documentan otras opciones como llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.
- Coste de entrenamiento documentado: 29 a 49 minutos por semilla en una H100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-8B-DualDB-SQL-LoRA (este) | adaptador sobre 8B | 16.384 | LoRA text-to-SQL SQLite con Diag-OPSD | apache-2.0 | Hugging Face (31 descargas) |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 (base) | 8B | no disponible en la informacion | Modelo instruct general | apache-2.0 (heredada) | Hugging Face |
| Alternativas text-to-SQL especializadas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de otros adaptadores o modelos comparables de la misma categoria con los que establecer una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- Los dominios de evaluacion son sinteticos y escritos por un unico equipo; las preguntas de cada dominio provienen de 13 plantillas, por lo que la puntuacion held-out mide esquemas y datos nuevos, no tipos de pregunta nuevos.
- Alta varianza entre semillas de entrenamiento: 68,37 / 83,54 / 71,26 en held-out.
- En fresh_v1 este adaptador queda por debajo del modelo base (63,78 frente a 67,63); en ese conjunto los modelos ajustados aciertan aproximadamente la mitad de preguntas moderadas que el base.
- El adaptador nunca ejecuta una consulta de sondeo antes de responder; el modelo base a veces si lo hace.
- BFCL_v3 es 3 elementos inferior al modelo base (224 frente a 227).
- Las puntuaciones de BIRD son bajas para todos los modelos porque la revision del 26-10-2026 de BIRD Mini-Dev es mas dificil.
- Una fila de entrenamiento de SQL general comparte el nombre de tabla recipes con un dominio held-out, lo que puede introducir una fuga leve.
- Idioma limitado al ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion en esquemas o columnas no presentes: no se documenta una salvaguarda especifica mas alla de la validacion dual-DB durante la evaluacion.
- Licencia Apache-2.0, igual que el modelo base, por lo que el uso comercial esta permitido con las condiciones de dicha licencia.
- El adaptador requiere el modelo base completo para funcionar; no es un modelo autonomo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/AlbertSteenstrup/Ministral-3-8B-DualDB-SQL-LoRA
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/AlbertSteenstrup/dualdb-sql-diag-opsd
- Framework Halo: https://github.com/whitecircle/halo
- White Circle Halo Competition (pista ft-mistral): no disponible (no se proporciona URL directa)
- Paper o blog tecnico: no disponible en la informacion proporcionada
