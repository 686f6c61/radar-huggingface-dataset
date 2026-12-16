# Lelouch404/sql-r1-mini-qwen3-4b

## Resumen

sql-r1-mini-qwen3-4b es un adaptador LoRA publicado por el usuario Lelouch404 sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, especializado en la tarea de text-to-SQL: a partir de una pregunta en lenguaje natural y un esquema de base de datos SQLite, genera una consulta SQL que responde a la pregunta. El adaptador se entrenó exclusivamente mediante aprendizaje por refuerzo con GRPO, sin fase previa de ajuste supervisado, usando como recompensa la ejecución real de la consulta generada y la comparación del conjunto de filas devueltas con el de la consulta de referencia.

El modelo es relevante porque demuestra que el RL con recompensa de ejecución puede mejorar el rendimiento de un modelo instruct pequeño (4B parámetros) en una tarea estructurada y verificable, alcanzando un 62,7 % de exactitud de ejecución en el conjunto de desarrollo de BIRD frente al 60,6 % del modelo base. El adaptador ocupa 0,3 GB, tiene 66 millones de parámetros entrenables (1,6 % del total) y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Instruct-2507) con adaptador LoRA (r=32, alpha=64, todas las capas lineales) |
| Parametros totales | No disponible (modelo base Qwen3-4B; adaptador con 66 M de parametros entrenables, 1,6 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (configuracion de inferencia indicada en la model card); prompts de entrenamiento limitados a 4.096 tokens |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parámetros. El LoRA tiene rango 32, alpha 64, cubre todas las capas lineales y suma 66 millones de parámetros entrenables (1,6 % del total). No hubo ajuste supervisado previo: el entrenamiento fue íntegramente con GRPO (TRL 1.20), 8 respuestas por pregunta, 8 preguntas por paso, 290 pasos (2 épocas), tasa de aprendizaje 1e-5 constante tras 10 pasos de calentamiento, coeficiente KL 0,001, temperatura 1,0 y hasta 1.024 tokens por respuesta. Todo el entrenamiento se completó en una H100 en 3 h 45 min.

La recompensa se define por ejecución: 1,0 si la consulta devuelve el mismo conjunto de filas que la referencia, 0,1 si se ejecuta pero devuelve filas distintas, y 0,0 si no hay SQL, hay error o se supera el tiempo límite de 5 s. Las consultas se ejecutan en modo solo lectura. Los datos provienen de BIRD train (69 bases de datos), excluyendo una retención de 300 preguntas y los prompts de más de 4.096 tokens. Antes del entrenamiento, el modelo base respondió 8 veces cada pregunta y solo se conservaron las 1.156 preguntas que resolvió entre 1 y 7 veces (16 % del total), ya que las que siempre o nunca resuelve no aportan señal de aprendizaje a GRPO. El checkpoint final es el paso 250 de 290, seleccionado sobre una partición de retención de 300 preguntas de BIRD train.

## Capacidades

- Generacion de consultas SQLite a partir de una pregunta en lenguaje natural y un esquema `CREATE TABLE` con filas de ejemplo.
- Razonamiento previo a la respuesta: el modelo produce una cadena de razonamiento breve y después emite la consulta en un bloque de código `sql`.
- Aprovechamiento de conocimiento externo opcional (campo `evidence` en el prompt), tal como se usa en BIRD.
- Aprendizaje por refuerzo con recompensa de ejecución (GRPO), orientado a la exactitud de ejecución y no a la coincidencia textual con la consulta de referencia.
- Formato conversacional con roles system/user.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni otros idiomas distintos del inglés.

## Casos de uso

- Asistente de analítica de datos en producción: el modelo recibe el esquema de una base SQLite y una pregunta de negocio y devuelve una consulta ejecutable; su ventana de 8.192 tokens permite incluir esquemas con varias tablas y filas de ejemplo.
- Generación automática de consultas en herramientas de BI: integrado como paso previo a la ejecución, con validación de sintaxis y de filas devueltas, reduce el tiempo de escritura manual de SQL para analistas no técnicos.
- Evaluación y benchmarking de pipelines text-to-SQL: el adaptador sirve como referencia reproducible de un enfoque de RL con recompensa de ejecución sobre BIRD, con código y resultados publicados en el repositorio del autor.
- Enseñanza e investigación de RL para modelos de lenguaje: el repositorio incluye configuraciones y ficheros de resultados que permiten reproducir el entrenamiento GRPO en una sola H100 en menos de 4 horas.
- Prototipado de agentes de datos sobre SQLite: el modelo puede encadenarse con un ejecutor de consultas en modo solo lectura para responder preguntas sobre bases de datos locales en entornos de desarrollo.
- Generación de consultas en entornos con recursos limitados: al ser un adaptador de 0,3 GB sobre un modelo de 4B, puede desplegarse en una GPU de consumo con cuantización del modelo base, a diferencia de alternativas de mayor tamaño.

## Benchmarks y rendimiento

Resultados en BIRD dev (1.534 preguntas, decodificación greedy, hasta 1.024 tokens nuevos, exactitud de ejecución):

| Conjunto | Qwen3-4B-Instruct-2507 base | + adaptador sql-r1-mini |
|---|---|---|
| Overall | 60,6 % | 62,7 % |
| Simple (925) | 67,9 % | 69,5 % |
| Moderate (464) | 50,0 % | 53,2 % |
| Challenging (145) | 48,3 % | 49,7 % |
| Consulta ejecuta sin error | 95,4 % | 97,1 % |

Comparación por pregunta: 105 preguntas pasaron de incorrectas a correctas y 73 de correctas a incorrectas (test de signos bilateral, p = 0,020). La mejora global es estadísticamente significativa; las mejoras por nivel de dificultad no lo son por separado. Como referencia, el ajuste supervisado solo con el SQL de referencia (sin razonamiento en los objetivos) redujo la exactitud en dev al 56,6 %.

## Requisitos de hardware

- VRAM estimada: el adaptador suma 0,3 GB; el modelo base Qwen3-4B en bf16 requiere aproximadamente 8-9 GB de VRAM, y en cuantización de 4 bits alrededor de 3-4 GB.
- GPU recomendadas: el entrenamiento se realizó en una H100; para inferencia son suficientes GPU como A100, H100, L40S o RTX 4090.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 y en tarjetas de 8-12 GB con cuantización del modelo base.
- Opciones de despliegue: vLLM con `enable_lora=True` (ejemplo incluido en la model card), PEFT (`PeftModel.from_pretrained`), y en principio cualquier runtime que soporte LoRA sobre el modelo base (no se documentan otras opciones).
- Latencia y throughput: no disponibles. La model card indica que las respuestas ocupan unos 300 tokens de media y que un límite de 768 tokens truncaba aproximadamente el 1 % de ellas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BIRD dev (exactitud de ejecucion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sql-r1-mini-qwen3-4b | 4B (base) + 66 M LoRA | 8.192 | 62,7 % | Apache 2.0 | Hugging Face (adaptador) |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | 60,6 % | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 + SFT (gold SQL) | 4B | No disponible | 56,6 % | Apache 2.0 | No disponible como checkpoint publicado |

No se dispone de datos de otros modelos text-to-SQL comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo SQLite: no se ha entrenado ni evaluado con otros dialectos (PostgreSQL, MySQL, etc.).
- Dominio restringido: entrenado únicamente con las bases de datos y el estilo de preguntas de BIRD; el rendimiento fuera de ese dominio no está medido.
- El modelo razona antes de responder, por lo que cada consulta consume unos 300 tokens de salida de media; hay que reservar margen en `max_tokens` (un límite de 768 truncaba cerca del 1 %).
- La exactitud de ejecución compara el conjunto de filas devueltas, no si la consulta es la óptima; las consultas de referencia de BIRD contienen algunos errores que afectan tanto al entrenamiento como a la puntuación.
- Prompts con esquemas muy anchos (más de unos 4.000 tokens) no se vieron durante el entrenamiento.
- El formato de prompt es único: usar otro formato reduce la precisión.
- Riesgo de alucinación en nombres de tablas o columnas no presentes en el esquema; el system prompt pide explícitamente usar solo las tablas y columnas del esquema.
- Licencia Apache 2.0 para el adaptador (la del modelo base); BIRD se distribuye bajo CC BY-SA 4.0, lo que puede afectar a la redistribución de datos derivados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Lelouch404/sql-r1-mini-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de código, configuraciones y resultados: https://github.com/perxifier/sql-r1-mini
- Dataset BIRD: https://huggingface.co/datasets/birdsql/bird
