# bhargavis/duckdb-text2sql-qwen3.5-0.8b-grpo

## Resumen

DuckDB text-to-SQL (Qwen3.5-0.8B, LoRA + GRPO) es un adaptador LoRA publicado por bhargavis sobre el modelo base Qwen/Qwen3.5-0.8B. Su función es convertir una pregunta en inglés junto con un esquema de base de datos (sentencias `CREATE TABLE`) en una consulta SQL válida para DuckDB. El adaptador se distribuye como pesos PEFT y se carga directamente sobre el modelo base sin necesidad de adaptadores intermedios.

El modelo resuelve un problema acotado y muy práctico: la traducción automática de lenguaje natural a SQL específico de DuckDB, un dialecto con tipos propios como listas y structs que los modelos genéricos suelen manejar mal. Se entrenó en dos fases: primero un ajuste supervisado (run 2) y después un refinamiento con aprendizaje por refuerzo mediante GRPO, donde el modelo genera 8 consultas por pregunta, las ejecuta en un sandbox de solo lectura y recibe recompensa según si el resultado coincide con la consulta de referencia.

Con solo 0,8 mil millones de parámetros, el modelo es relevante por su eficiencia: se entrenó en una única GPU T4 de Kaggle en 74 minutos y está pensado para desplegarse en entornos con recursos limitados. La ganancia del refinamiento GRPO es modesta pero medible: +2,4 puntos de exactitud de ejecución en el conjunto de validación de Spider-DuckDB (de 66,0 % a 68,4 %).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5) con adaptador LoRA; el modelo base usa atención completa y atención lineal en sus proyecciones |
| Parámetros totales | 0,8 mil millones (modelo base); el adaptador LoRA es de rango 16, alpha 32 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la información proporcionada (existe una versión GGUF publicada aparte) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (la del modelo base); datos de entrenamiento CC BY-SA 4.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-0.8B, un transformer decoder-only. El LoRA tiene rango 16 y alpha 32, y se inserta en las proyecciones de atención, atención lineal y MLP. El entrenamiento parte del adaptador supervisado del run 2 y lo refina con GRPO usando `GRPOTrainer` de TRL: 8 muestras por pregunta a temperatura 1,0, sin penalización KL (beta 0) y una recompensa escalonada (1,0 si la consulta devuelve las filas de referencia, 0,1 si ejecuta pero devuelve otras filas, 0 si falla). Las consultas se ejecutan en un sandbox de solo lectura con tiempo límite.

Los datos de entrenamiento son 553 preguntas de entrenamiento de Spider-DuckDB v2 seleccionadas de un escaneo de 1.000: aquellas en las que las 8 muestras del run 2 discrepaban (393 eran siempre correctas y 54 nunca). El entrenamiento consistió en una pasada de 138 pasos con 4 preguntas por paso (32 muestras), tasa de aprendizaje 1e-5 y precisión mixta fp16; 131 de los 138 pasos tuvieron gradientes finitos. Todo el proceso se ejecutó en una sola GPU T4 de Kaggle en 74 minutos. La recompensa media por paso subió de 0,68 en el primer cuarto a 0,77 en el último.

## Capacidades

- Generación de consultas SQL para el dialecto DuckDB a partir de una pregunta en inglés y un esquema en `CREATE TABLE`.
- Razonamiento sobre esquemas: identifica tablas y columnas relevantes y construye la consulta con la sintaxis correcta.
- Manejo de tipos específicos de DuckDB, como listas (`VARCHAR[]`) y structs, aunque con debilidades reconocidas en algunos subtipos.
- Salida estructurada: responde con una única consulta dentro de un bloque de código `sql`.
- Modo de razonamiento desactivado por diseño: el prompt exige `enable_thinking=False`; el modelo no está pensado para modo thinking.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Asistente de consultas para analistas: un usuario escribe una pregunta en lenguaje natural sobre un almacén de datos en DuckDB y el modelo devuelve la consulta lista para ejecutar, reduciendo la curva de aprendizaje de SQL.
- Generación de SQL en pipelines de BI: integrado como paso previo a la ejecución en herramientas de informes, traduce preguntas de negocio a consultas sobre tablas de hechos y dimensiones.
- Automatización de tareas de exploración de datos: dado un esquema recién descubierto, el modelo produce consultas de agregación y filtrado para perfilar tablas sin escribir SQL a mano.
- Herramienta educativa de SQL: sirve para mostrar a estudiantes cómo se traduce una pregunta a una consulta DuckDB concreta, con la ventaja de que el modelo es pequeño y desplegable en local.
- Prototipado rápido de interfaces de consulta: al ser un adaptador de 0,1 GB sobre un modelo de 0,8B, se puede montar un servicio de text-to-SQL en una GPU de consumo para demos y pruebas de concepto.
- Generación de consultas en entornos con recursos limitados: su tamaño permite ejecutarlo en portátiles o instancias pequeñas donde modelos mayores no caben, con la contrapartida de una precisión inferior en esquemas no vistos.
- Evaluación de dialectos SQL: sirve como referencia para comparar el rendimiento de distintos modelos en la tarea text-to-SQL específica de DuckDB.

## Benchmarks y rendimiento

Exactitud de ejecución: una predicción cuenta solo si ejecuta y devuelve las mismas filas que la consulta de referencia. Evaluación en precisión completa, decodificación greedy y thinking desactivado.

| Conjunto de evaluación | Preguntas | Run 2 | GRPO (este adaptador) | Ganadas | Perdidas |
|---|---|---|---|---|---|
| Preguntas escritas a mano sobre 4 bases DuckDB | 50 | 60,0 % | 60,0 % | 0 | 0 |
| Spider-DuckDB validación v2 (20 bases no vistas) | 895 | 66,0 % | 68,4 % | 48 | 27 |
| Validación específica DuckDB v2 (base `repos` reservada) | 220 | 85,5 % | 85,9 % | 5 | 4 |

En las 75 preguntas donde ambos adaptadores discrepan, una prueba exacta de McNemar da p = 0,02, lo que hace improbable que la mejora en Spider sea ruido de esa evaluación. El entrenamiento usó una sola semilla, por lo que no se midió la variabilidad entre ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,8B en fp32 ocupa aproximadamente 3,2 GB; en fp16 unos 1,6 GB. El adaptador LoRA añade una cantidad mínima (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM es suficiente; el entrenamiento se realizó en una T4 de 16 GB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU con la versión GGUF publicada.
- Opciones de despliegue: transformers + PEFT (como en el ejemplo de la model card), llama.cpp u Ollama mediante la versión GGUF, y vLLM o TGI para servir con mayor throughput.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento de 138 pasos tardó 74 minutos en una T4, lo que da una idea del orden de magnitud del coste computacional.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3.5-0.8B + LoRA GRPO) | 0,8B | No disponible | Text-to-SQL para DuckDB | Apache 2.0 | Hugging Face |
| Run 2 del mismo proyecto (LoRA supervisado) | 0,8B | No disponible | Text-to-SQL para DuckDB | Apache 2.0 | Hugging Face |
| Modelos genéricos de text-to-SQL de mayor tamaño | No disponible | No disponible | Text-to-SQL general | Variable | No disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada; la única comparación cuantitativa disponible es con el adaptador del run 2 del mismo proyecto.

## Limitaciones y advertencias

- Los nombres de columna inventados son el error más frecuente en esquemas no vistos y el refinamiento GRPO no los redujo (de 92 a 91 errores en la validación de Spider).
- Algunos tipos de pregunta sobre listas y structs de DuckDB son más débiles que en el run 1.
- El conjunto de validación específico de DuckDB comparte plantillas con su conjunto de entrenamiento, por lo que su resultado (85,9 %) puede estar sobreestimado.
- El conjunto de preguntas escritas a mano tiene solo 50 preguntas, de modo que 2 puntos equivalen a una sola pregunta.
- El entrenamiento usó una única semilla; no se midió la variabilidad entre ejecuciones.
- El modo thinking debe estar desactivado; el modelo no está entrenado para razonamiento extendido.
- Solo soporta inglés; no hay capacidades multilingües.
- Riesgo de alucinación de tablas y columnas inexistentes, especialmente en esquemas nuevos.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento son CC BY-SA 4.0 (Spider-DuckDB), lo que conviene revisar si se redistribuye el modelo o se derivan obras del conjunto de datos.
- No se han publicado datos de sesgos; al ser un modelo especializado en SQL, el riesgo principal es la incorrección de las consultas generadas, no la generación de contenido sensible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bhargavis/duckdb-text2sql-qwen3.5-0.8b-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Versión GGUF: https://huggingface.co/bhargavis/duckdb-text2sql-qwen3.5-0.8b-gguf
- Demo en el navegador: https://huggingface.co/spaces/bhargavis/duckdb-text2sql
- Adaptador del run 2: https://huggingface.co/bhargavis/duckdb-text2sql-qwen3.5-0.8b-lora
- Repositorio del proyecto: https://github.com/bhargaviHQ/huggingface-projects/tree/main/duckdb-text2sql
- Conjunto de datos: https://huggingface.co/datasets/bhargavis/spider-duckdb
