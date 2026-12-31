# ArnavM05/text-to-sql-duckdb

## Resumen

ArnavM05/text-to-sql-duckdb es un paquete de tres modelos fine-tuneados por un autor individual (ArnavM05) para traducir preguntas en ingles sobre hojas de calculo a consultas SQL ejecutables en DuckDB. Los tres modelos derivan de la familia Qwen: dos de Qwen2.5-Coder-Instruct (0.5B y 1.5B) y uno de Qwen3.5-4B, todos distribuidos en formato GGUF con cuantizacion Q4_K_M y disenados para ejecutarse dentro de un navegador, de modo que los datos no salen del dispositivo.

El problema que aborda es el text-to-SQL de baja latencia y bajo coste sobre esquemas arbitrarios de hojas de calculo: el prompt de sistema incluye el DDL de la tabla y hasta tres valores de ejemplo por columna de texto. La propuesta es relevante ahora por su enfoque de despliegue en el cliente (0.5B en 398 MB, 1.5B en 986 MB, 4B en 2.7 GB) y por publicar una evaluacion honesta de 150 preguntas nuevas con margenes de error explicitos.

En la evaluacion declarada por el autor, el modelo de 4B acierta 132 de 150 preguntas (88%), el 1.5B acierta 117 (78%) y el 0.5B acierta 110 (73%), con un margen de error de 5 a 7 puntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-Coder-Instruct y Qwen3.5), fine-tuning con LoRA |
| Parametros totales | 494.032.768 en los pesos del repo (variante 0.5B); 1.5B y 4B para las otras dos variantes |
| Parametros activos | no disponible (no consta que sean MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); LoRA entrenado y fusionado antes de cuantizar |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en el repo) |

## Arquitectura y entrenamiento

Los tres modelos son transformers densos derivados de checkpoints ya instruidos de Qwen: Qwen2.5-Coder-0.5B-Instruct, Qwen2.5-Coder-1.5B-Instruct y Qwen3.5-4B. El ajuste se hizo con supervised fine-tuning mediante LoRA, posterior fusion de adaptadores y compresion a Q4_K_M. No se detallan hiperparametros de LoRA, tasa de aprendizaje ni duracion.

Los datos de entrenamiento combinan tres fuentes: preguntas generadas por el autor sobre hojas de calculo reales (12.482 ejemplos para 0.5B y 1.5B; 6.500 para el 4B), el dataset Spider escrito por personas (4.582 y 2.000 ejemplos respectivamente) y Gretel synthetic text-to-SQL (5.234 y 500 ejemplos). Se descartaron 64 y 28 ejemplos demasiado largos y se ejecuto cada consulta de entrenamiento en DuckDB antes de aceptarla, lo que actua como filtro de validez sintactica y semantica. La variante 1.5B recibio ademas una ronda corta de entrenamiento por recompensa basada en si la consulta devolvia la respuesta correcta.

El formato de interaccion es conversacional: un mensaje de sistema con la instruccion fija de devolver una unica consulta SQL junto al DDL de la tabla, con comentarios que incluyen hasta tres valores frecuentes por columna de texto, y un mensaje de usuario con la pregunta. En el 4B se indica desactivar el modo de razonamiento mediante `enable_thinking: false` en la plantilla de chat; todas las puntuaciones se obtuvieron con temperatura 0.

## Capacidades

- Traduccion de preguntas en ingles a consultas SQL para DuckDB sobre esquemas de una o varias tablas.
- Generacion de SQL condicionada por DDL y por valores de ejemplo de las columnas de texto.
- Generacion conversacional (formato de chat con mensaje de sistema y de usuario).
- Aprendizaje de rechazo: los modelos fueron entrenados para indicar cuando la tabla no contiene la respuesta, aunque no lo hacen siempre.
- Capacidad multilingue limitada al ingles.
- No se documentan tool calling, function calling, uso de agentes, vision, audio ni modo de razonamiento para las variantes 0.5B y 1.5B; en el 4B el modo de razonamiento existe pero se recomienda desactivarlo.
- La variante de 4B admite control del modo de pensamiento mediante la plantilla de chat (`enable_thinking`).

## Casos de uso

- Analisis de datos en el navegador: el modelo responde preguntas sobre un CSV o una hoja de calculo cargada en DuckDB-Wasm, de modo que el fichero nunca se sube a un servidor; la variante 0.5B (398 MB) es la mas adecuada por tamano.
- Asistente de BI embebido: integrado en un panel interno que construye el DDL de la tabla seleccionada y muestra la consulta generada antes de ejecutarla, con la variante 1.5B como compromiso entre calidad (78%) y tamano (986 MB).
- Limpieza y agregacion de hojas exportadas: tareas como agrupar, filtrar y hacer joins sencillos sobre datos de encuestas o ventas, donde las preguntas suelen afectar a una sola tabla y el esquema se conoce de antemano.
- Entorno educativo de SQL: el modelo sugiere una consulta y el estudiante la compara con la ejecucion real en DuckDB; la inclusion de valores de ejemplo en los comentarios del DDL ayuda a entender el dominio.
- Clasificacion y resumen previo a la consulta: para preguntas que no se pueden responder con el esquema disponible, el modelo intenta declararlo (acierto de 21, 30 y 25 sobre 35 casos en 0.5B, 1.5B y 4B).
- Prototipado de interfaces de consulta en lenguaje natural: con el 4B (88% de acierto, 2.7 GB) se pueden construir demos locales o en entornos de escritorio con llama.cpp u Ollama sin depender de una API.
- Extraccion de informes recurrentes: sobre plantillas de hoja fijas, se precompila el DDL y las preguntas frecuentes para reducir la variabilidad de las consultas generadas.

## Benchmarks y rendimiento

| Modelo | Base | Tamano GGUF | Acierto sobre 150 preguntas nuevas |
|---|---|---|---|
| text-to-sql-0.5b-q4_k_m.gguf | Qwen2.5-Coder-0.5B-Instruct | 398 MB | 110/150 (73%) |
| text-to-sql-1.5b-q4_k_m.gguf | Qwen2.5-Coder-1.5B-Instruct | 986 MB | 117/150 (78%) |
| text-to-sql-4b-q4_k_m.gguf | Qwen3.5-4B | 2.7 GB | 132/150 (88%) |
| Qwen3.5-4B sin entrenar (referencia) | Qwen3.5-4B | no disponible | 124/150 (83%) |

Otros datos declarados por el autor: margen de error de aproximadamente 5 a 7 puntos; la ganancia del 4B frente a su base sin entrenar es de 8 puntos, con p = 0,08. En un conjunto previo de 150 preguntas, el entrenamiento llevo al 0.5B de 77 a 102 aciertos y al 1.5B de 103 a 119. La metrica de acierto exige que la consulta devuelva el mismo resultado que la consulta de referencia. Las preguntas se escribieron para el proyecto con ayuda de un asistente de IA y proceden de 24 hojas de calculo no usadas en entrenamiento. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 0,4 GB para el 0.5B en Q4_K_M, 1 GB para el 1.5B y 2,7 GB para el 4B, mas el espacio de clave-valor que depende de la longitud de contexto (no publicada).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el 4B; las variantes de 0.5B y 1.5B caben en GPU integradas y en CPU.
- Consumer GPU: los tres modelos caben en tarjetas como RTX 3060, RTX 4060 o superiores; el 0.5B y el 1.5B funcionan incluso en moviles y navegadores.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes GGUF, ademas de ejecucion en navegador tipo llama.cpp WebAssembly segun el objetivo declarado por el autor; compatibilidad con endpoints marcada en las etiquetas del Hub.
- Latencia y throughput: no disponibles. El autor no publica tiempos por consulta; la inferencia se realizo con temperatura 0.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Acierto declarado | Licencia | Formato |
|---|---|---|---|---|---|
| ArnavM05/text-to-sql-duckdb (4B) | 4B | Text-to-SQL para DuckDB | 132/150 (88%) | Apache 2.0 | GGUF Q4_K_M |
| ArnavM05/text-to-sql-duckdb (1.5B) | 1.5B | Text-to-SQL para DuckDB | 117/150 (78%) | Apache 2.0 | GGUF Q4_K_M |
| ArnavM05/text-to-sql-duckdb (0.5B) | 0.5B | Text-to-SQL para DuckDB | 110/150 (73%) | Apache 2.0 | GGUF Q4_K_M |
| Qwen3.5-4B sin entrenar | 4B | Modelo general de codigo | 124/150 (83%) | Apache 2.0 | no disponible |
| Qwen2.5-Coder-0.5B-Instruct | 0.5B | Generacion de codigo general | 77/150 (en el conjunto previo del autor) | Apache 2.0 | safetensors, GGUF |
| Gretel synthetic text-to-SQL | no disponible | Dataset sintetico de SQL | no disponible | Apache 2.0 | no disponible |

La comparativa con otros proyectos de text-to-SQL especializados (por ejemplo, variantes afinadas sobre Spider o TabSQL) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Entre 1 y 3 respuestas de cada 10 son incorrectas segun la variante; el autor recomienda revisar la SQL antes de confiar en ella.
- Las preguntas que requieren varias tablas tienen peor resultado que las que afectan a una sola.
- La capacidad de declarar que un fichero no contiene la respuesta es imperfecta: 21 de 35 aciertos en el 0.5B, 30 de 35 en el 1.5B y 25 de 35 en el 4B.
- Solo se ha entrenado y evaluado en ingles; no hay garantia de comportamiento en castellano ni en otros idiomas.
- El esquema debe incluirse en el prompt de sistema; no hay deteccion automatica de esquema ni recuperacion de multiples tablas largas.
- No se documenta la longitudes de contexto soportada, lo que limita el uso con DDL extensos o tablas con muchas columnas.
- Riesgo de alucinacion de columnas o valores no presentes en el DDL, especialmente en la variante de 0.5B.
- El tamaño de la evaluacion (150 preguntas, 24 hojas) implica margenes de error de 5 a 7 puntos, por lo que las diferencias entre el 4B entrenado y su base sin entrenar no son estadisticamente concluyentes (p = 0,08).
- La licencia Apache 2.0 permite uso comercial y modificaciones, pero los datasets de origen imponen condiciones propias: Spider es CC BY-SA 4.0, Gretel es Apache 2.0, FiveThirtyEight Data es CC BY 4.0 y TidyTuesday es CC0; el uso de datos derivados de Spider puede requerir atencion a la clausula de compartir igual.
- El repositorio tiene 0 descargas y 0 likes en el momento del registro, y no hay pipeline ni informacion de versionado; conviene reproducir la evaluacion antes de adoptarlo en produccion.
- El repositorio ocupa 4,1 GB, muy por encima del tamano de un unico GGUF, porque incluye los tres ficheros y artefactos adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArnavM05/text-to-sql-duckdb
- Modelo base Qwen2.5-Coder-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Modelo base Qwen2.5-Coder-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Organizacion Qwen: https://huggingface.co/Qwen
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
- Dataset Gretel synthetic text-to-SQL: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
- Datos FiveThirtyEight: https://github.com/fivethirtyeight/data
- Datos TidyTuesday: https://github.com/rfordatascience/tidytuesday
