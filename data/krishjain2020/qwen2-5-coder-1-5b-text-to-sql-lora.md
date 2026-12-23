# krishjain2020/qwen2.5-coder-1.5b-text-to-sql-lora

## Resumen

`krishjain2020/qwen2.5-coder-1.5b-text-to-sql-lora` es un adaptador LoRA de PEFT que convierte una pregunta en lenguaje natural junto con un esquema de base de datos en una consulta SQLite. No es un modelo completo: son pesos adicionales que se cargan sobre `Qwen/Qwen2.5-Coder-1.5B-Instruct` (revision `2e1fd397ee46e1388853d2af2c993145b0f1098a`). Lo publica el usuario krishjain2020 como proyecto de aprendizaje para medir cuánto mejora el ajuste fino QLoRA a un modelo pequeño de 1.500 millones de parámetros.

El adaptador se entrenó con 6.450 preguntas sobre 126 bases de datos del conjunto Spider y se evaluó en 1.034 preguntas de 20 bases de datos no vistas, donde alcanza un 72,1 % de exactitud de ejecución frente al 65,2 % del modelo base sin ajustar con prompt simple. Es relevante porque demuestra que un adaptador de 0,1 GB entrenado en una sola Tesla T4 durante 114 minutos aporta una mejora medible de 7,0 puntos en una tarea estructurada concreta, y porque documenta de forma transparente sus fallos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen2.5-Coder 1.5B Instruct) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 1,5 mil millones |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Base entrenada en 4-bit NF4; el adaptador se distribuye en safetensors |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); tamano del repo 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de la familia Qwen2.5-Coder. El entrenamiento emplea QLoRA: el modelo base se carga cuantizado en 4 bits NF4 y se entrenan adaptadores LoRA de rango 16 y alpha 32 en todas las capas lineales. Se realizaron 2 pasadas sobre el conjunto de datos, con una tasa de aprendizaje de 0,0002 y 16 ejemplos por actualización. El cómputo total fue de 114 minutos en una única Tesla T4.

Los datos son 6.450 preguntas sobre 126 bases de datos procedentes de Spider (Yu et al., EMNLP 2018). La tarea es de generación condicionada: el prompt incluye el esquema DDL y la pregunta, y el modelo debe emitir la consulta SQLite. El autor advierte de que el modelo base podría haber visto Spider antes del ajuste, lo que afecta a ambos lados de la comparativa.

## Capacidades

- Generación de consultas SQLite a partir de un esquema DDL y una pregunta en inglés.
- Razonamiento sobre relaciones entre tablas (claves primarias y foráneas incluidas en el esquema).
- Formato de chat mediante `apply_chat_template` con mensaje de sistema y de usuario.
- Generación determinista recomendada (`do_sample=False`) con `repetition_penalty=1.0`.
- No soporta tool calling, agentes, visión ni audio.
- Capacidad multilingüe no disponible: solo inglés.

## Casos de uso

- Asistente de consultas internas para analistas: el adaptador traduce preguntas en inglés sobre un esquema SQLite a SQL ejecutable, útil en herramientas de BI donde el usuario no escribe SQL y el esquema es pequeño.
- Generación de consultas en pipelines de datos: integrado tras un componente que extrae el DDL de la base de datos, produce consultas de solo lectura para informes periódicos.
- Prototipado de interfaces de chat sobre bases de datos: con 1.500 millones de parámetros cabe en una GPU de consumo, lo que permite desplegar una demo local sin infraestructura dedicada.
- Educación sobre SQL: el modelo sirve para comparar la consulta generada con la escrita por un estudiante, siempre con revisión humana.
- Evaluación de técnicas QLoRA: el repositorio y los splits están publicados en GitHub, por lo que sirve como referencia reproducible para medir el efecto del ajuste en modelos pequeños.
- Filtros y agregaciones sencillas en catálogos: preguntas del tipo "total de ventas por tienda" se resuelven con un esquema de dos tablas como el del ejemplo de la model card.

## Benchmarks y rendimiento

Exactitud de ejecución en 1.034 preguntas de 20 bases de datos del conjunto de desarrollo de Spider (una copia por base de datos):

| Modelo | Correctas | Intervalo 95 % |
|---|---|---|
| Base sin ajustar, prompt simple | 65,2 % | 57,2 % a 73,7 % |
| Base sin ajustar, prompt con seis ejemplos | 66,4 % | 58,9 % a 74,6 % |
| Adaptador, prompt simple | 72,1 % | 63,0 % a 82,2 % |

La mejora del adaptador es de 7,0 puntos (intervalo 95 %: 3,1 a 11,6) sobre el modelo base con prompt simple y de 5,7 puntos (0,9 a 11,0) sobre el prompt con ejemplos. El autor advierte de que estos números no son comparables directamente con los resultados publicados de Spider, que usan varias copias por base de datos y criterios más estrictos.

## Requisitos de hardware

- VRAM estimada: el modelo base en fp16 ocupa aproximadamente 3 GB; el adaptador añade unas decenas de megabytes. En 4 bits, el conjunto cabe en torno a 1,5-2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; una Tesla T4 fue suficiente para el entrenamiento.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Despliegue: `transformers` + `peft` según el ejemplo de la model card. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y el formato LoRA en safetensors no es directamente cargable por llama.cpp sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Este adaptador + Qwen2.5-Coder 1.5B | 1,5 mil millones (base) | No disponible | LoRA text-to-SQL sobre Spider | Apache 2.0 |
| Qwen2.5-Coder 1.5B Instruct (base) | 1,5 mil millones | No disponible | Modelo general de código | Apache 2.0 |
| Adaptadores text-to-SQL publicados en Hugging Face | No disponible | No disponible | LoRA sobre bases similares | Variable |

No se dispone de datos de benchmarks de terceros comparables en la información proporcionada; la única comparativa documentada es la del propio autor frente al modelo base.

## Limitaciones y advertencias

- Falla en más de una cuarta parte de las preguntas de evaluación; toda consulta debe revisarse antes de usarse.
- No está entrenado para rechazar peticiones dañinas: ejecutar el SQL en una conexión de solo lectura y con límite de tiempo.
- No ve los datos reales de la base de datos, por lo que puede buscar `'Cat'` cuando la tabla almacena `'cat'`.
- A veces referencia columnas de la tabla equivocada; el autor documenta veinte fallos aleatorios en `docs/failures.md`.
- Solo inglés y solo SQLite; esquemas más largos que los de Spider no están probados.
- Solo se entrenó el rango 16 de LoRA; otros rangos podrían funcionar mejor.
- El modelo base podría haber visto Spider antes del ajuste, lo que sesga la comparativa.
- La licencia Apache 2.0 cubre el adaptador, pero los datos de Spider están bajo CC BY-SA 4.0, con obligaciones de atribución y compartición.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/krishjain2020/qwen2.5-coder-1.5b-text-to-sql-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Repositorio con código, splits y respuestas: https://github.com/Krish-jain20/Fine-tuning
- Documento de decisiones de entrenamiento: https://github.com/Krish-jain20/Fine-tuning/blob/main/docs/decisions.md
- Análisis de fallos: https://github.com/Krish-jain20/Fine-tuning/blob/main/docs/failures.md
- Conjunto Spider: https://yale-lily.github.io/spider
- Artículo de Spider (EMNLP 2018): https://aclanthology.org/D18-1425/
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
