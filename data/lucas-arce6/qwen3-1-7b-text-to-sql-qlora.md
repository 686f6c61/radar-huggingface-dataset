# Lucas-Arce6/qwen3-1.7b-text-to-sql-qlora

## Resumen

`Lucas-Arce6/qwen3-1.7b-text-to-sql-qlora` es un adaptador QLoRA de 67 MB sobre el modelo base Qwen3-1.7B, desarrollado por Lucas Arce, que convierte preguntas en ingles en consultas SQL para bases de datos SQLite. El adaptador se aplica mediante la libreria PEFT y no redistribuye los pesos completos del modelo base: el repositorio ocupa aproximadamente 0.1 GB en total.

El problema que resuelve es acotado y practico: dada la definicion de una o varias tablas SQLite (con las primeras filas de ejemplo) y una pregunta en ingles, el modelo devuelve una unica consulta SQL. Segun las mediciones del propio autor, el adaptador eleva la tasa de aciertos del modelo base de 80/86 a 94 sobre 100 preguntas en el conjunto "Common" y de 71/79 a 89 en "Hard", siempre que quepa un modelo mayor en la GPU disponible.

Es relevante para la comunidad porque demuestra que un ajuste QLoRA de 64 minutos en una tarjeta consumer de 6 GB (RTX 2060) puede producir mejoras medibles y reproducibles en una tarea concreta, publicando el codigo, las pruebas y el evaluador de forma abierta. El entrenamiento uso 17,4 millones de parametros entrenables sobre el modelo base, con datos sinteticos y una licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3-1.7B; el modelo base es un transformer de Qwen |
| Parametros totales | 17,4 millones de parametros entrenables en el adaptador (67 MB); el modelo base tiene 1,7 B de parametros |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (depende del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | Lectura en 4 bits NF4 con doble cuantizacion (bitsandbytes); el adaptador se entrena con QLoRA |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es de tipo LoRA con rango 16 y alpha 32, aplicado a todas las capas lineales de cada bloque del modelo base. El entrenamiento empleo cuantizacion QLoRA: el modelo base en 4 bits (NF4 con doble cuantizacion) y los adaptadores en precision de entrenamiento, requiriendo unos 6 GB de memoria en una RTX 2060 y un tiempo de 64 minutos.

Los datos provienen de 15.000 ejemplos de `gretelai/synthetic_text_to_sql` (sintetico, Apache 2.0), leidos una sola vez. Solo se conservaron las consultas que leen datos, se ejecutan en SQLite y devuelven resultados, y se elimino cualquier ejemplo que repitiera una pregunta o una tabla de los exámenes de evaluacion. El elaborador del proyecto (Lucas Arce) no menciona una fase de RLHF ni DPO; el proceso descrito es un ajuste supervisado sobre el conjunto sintetico.

La inferencia se realiza directamente con `peft.PeftModel` sobre `Qwen/Qwen3-1.7B` (revision `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`), cargando el modelo base en 4 bits con `BitsAndBytesConfig` y desactivando el pensamiento extendido del modelo base (`enable_thinking=False` en la plantilla de chat).

## Capacidades

- Generacion de consultas SQLite a partir de un esquema con filas de ejemplo y una pregunta en ingles.
- Razonamiento sobre un esquema de base de datos: unir tablas, filtrar por fechas, agrupar y ordenar resultados.
- Capacidad de usar el adaptador o desactivarlo para comparar comportamientos (`disable_adapter()`).
- Instrucciones de formato estrictas: se le pide "one SQL query and nothing else" y responde con una consulta utilizable directamente.
- No se documenta soporte de tool calling, de agentes multi-paso, ni capacidades multimodales.
- Capacidad multilingue limitada al ingles (idioma declarado en la model card).

## Casos de uso

- Asistente de consultas para bases de datos SQLite locales: dada una base de datos como la de un comercio con tablas `customers` y `orders`, el modelo traduce preguntas como "How much did customers from each country spend in 2024?" en una consulta `SELECT` con `JOIN`, `WHERE` y `GROUP BY`, listo para ejecutar.
- Automatizacion de informes recurrentes: el adaptador puede generar consultas de agregacion sobre esquemas conocidos para informes diarios o semanales, siempre que se revisen antes o se ejecuten con acceso de solo lectura.
- Prototipado de interfaces en lenguaje natural sobre datos: permite construir un formulario donde un usuario formule preguntas en ingles y obtenga SQL, mucho antes de cuenta que el motor de base de datos es SQLite y que las bases son pequeñas.
- Evaluacion academica y reproducible de tecnicas QLoRA: el proyecto publica 300 respuestas de examen, el codigo del evaluador y el sandbox, lo que permite replicar el entrenamiento en una GPU consumer de 6 GB.
- Base para una investigacion de ajuste fino barato: el adaptador sirve como punto de partida para experimentos con otros esquemas o dominios de SQLite, con una receta concreta (rango 16, alpha 32, capas lineales, 15k ejemplos).
- Generacion de consultas para pruebas unitarias y datasets sinteticos: el modelo puede producir `SELECT` de ejemplo sobre una base de datos de prueba, aunque conviene revisar manualmente que no introduzca tablas innecesarias.
- Educacion en SQL: el estudiante puede comparar la consulta generada por el adaptador con la del modelo base para entender como el ajuste cambia el comportamiento.

## Benchmarks y rendimiento

Resultados medidos por el autor (aciertos sobre 100; entre parentesis, el score estricto con columnas y orden identicos):

| Modelo | Common | Hard | Coffee shop |
|---|---:|---:|---:|
| Qwen3-1.7B sin ajuste | 80 (66) | 71 (65) | 52 (49) |
| Qwen3-1.7B con 3 ejemplos resueltos en el prompt | 86 (78) | 79 (73) | 54 (52) |
| Qwen3-1.7B con este adaptador | 94 (93) | 89 (85) | 62 (61) |

Notas sobre la evaluacion:

- "Common" y "Hard" son 200 preguntas del split de test del conjunto de datos; segun la model card, Claude las reviso una a una por errores en el dataset. La ganancia es de +16 puntos, con un intervalo de confianza al 95% de +10 a +22.
- "Coffee shop" son 100 preguntas escritas para el proyecto sobre una base de datos distinta de las de entrenamiento; la ganancia de +10 podria deberse al azar (rango -3 a +22).
- El propio autor indica que, si cabe en tu tarjeta, use un modelo mayor: Qwen3-8B sin entrenamiento y con tres ejemplos en el prompt obtiene 92, 90 y 91.
- No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5 GB libres en una tarjeta NVIDIA, segun el autor, usando el modelo base en 4 bits (NF4) con bitsandbytes.
- GPU recomendadas: cualquier NVIDIA con al menos unos 6 GB para entrenar (confirmado con una RTX 2060) y unos 2,5 GB para inferencia; no se especifican modelos mayores.
- Cabe en GPU consumer: si, segun la informacion disponible; la RTX 2060 se ha usada tanto para entrenar como para inferir.
- Opciones de despliegue: `transformers` + `peft` + `bitsandbytes`. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Versionado medido: Python 3.13, torch 2.15.0, transformers 5.27.1, accelerate 1.16.0, bitsandbytes 0.51.0, peft 0.22.0.
- Latencia y throughput: no disponibles; la generacion se hace con `do_sample=False` y `max_new_tokens=256`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento text-to-SQL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3-1.7B + QLoRA) | 1,7 B base + 17,4 M entrenables | no disponible | 94/89/62 en sus examenes | Apache 2.0 | Hugging Face y GitHub |
| Qwen3-1.7B sin ajuste | 1,7 B | no disponible | 80/71/52 | Apache 2.0 (modelo base) | Hugging Face |
| Qwen3-1.7B con 3 ejemplos en el prompt | 1,7 B | no disponible | 86/79/54 | Apache 2.0 (modelo base) | Hugging Face |
| Qwen3-8B sin entrenamiento + 3 ejemplos | 8 B | no disponible | 92/90/91 | Apache 2.0 (segun el autor) | Hugging Face |

La comparativa se limita a las variantes documentadas en la model card; no se dispone de datos de otros modelos de text-to-SQL en la informacion proporcionada.

## Limitaciones y advertencias

- Une tablas que no puede necesitar: en 65 preguntas "Coffee shop" de una sola tabla, uso una tabla extra en 19 casos, frente a 10 antes del ajuste. Probablemente lo aprendio del conjunto de datos: cuando un ejemplo tiene varias tablas, el 89% de las soluciones las usan todas.
- Empeoro en agrupar por mes en SQLite: las cuatro preguntas "Coffee shop" que agregan por mes eran correctas antes y no despues del ajuste.
- Solo esta medido para preguntas en ingles, SQLite y bases de datos pequeñas; no hay resultados para otros idiomas ni otros motores.
- Riesgo de alucinacion de tablas o columnas inexistentes: la propia model card recomienda leer la consulta antes de confiar en ella y ejecutarla con acceso de solo lectura; el repositorio incluye un sandbox como ejemplo.
- No hay garantias de que el modelo respete una peticion de concurrencia o de rendimiento en produccion: no se publican latencias ni throughput.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-1.7B tiene sus propias condiciones (no detalladas en la informacion proporcionada); conviene revisar la licencia del modelo base antes de un despliegue comercial.
- El modelo devuelve solo la consulta SQL, sin explicacion; no implementa ejecucion ni validacion de sintaxis por si mismo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Lucas-Arce6/qwen3-1.7b-text-to-sql-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Esquema de examenes y resultados: https://lucas-arce6.github.io/text-to-sql-qlora/
- Codigo, examenes y evaluador: https://github.com/Lucas-Arce6/text-to-sql-qlora
- Reglas y lista de examenes: https://github.com/Lucas-Arce6/text-to-sql-qlora/tree/main/exams
- Sandbox de ejecucion: https://github.com/Lucas-Arce6/text-to-sql-qlora/blob/main/text2sql/sandbox.py
- Dataset de entrenamiento: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
