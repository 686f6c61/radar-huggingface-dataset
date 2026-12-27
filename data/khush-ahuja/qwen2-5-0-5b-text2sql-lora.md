# khush-ahuja/qwen2.5-0.5b-text2sql-lora

## Resumen

`qwen2.5-0.5b-text2sql-lora` es un adaptador LoRA (PEFT) publicado por khush-ahuja que convierte preguntas en lenguaje natural en consultas SQLite, tomando como entrada el esquema de la tabla en formato `CREATE TABLE`. Se ha entrenado sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parámetros desarrollado por Alibaba Qwen, y utiliza el conjunto de datos b-mc2/sql-create-context (20.000 ejemplos de entrenamiento).

El adaptador entrena solo 8,8 millones de parámetros (el 1,75 % del total del modelo base) con rango 16 y alpha 32 sobre todas las proyecciones de atención y MLP, manteniendo congelado el modelo base. Según la model card, alcanza un 84,9 % de exactitud de ejecución y un 98,8 % de SQL válido en 489 preguntas de evaluación, frente al 50,7 % del modelo base sin ejemplos y el 60,9 % de Qwen2.5-3B-Instruct con 8 ejemplos en el prompt.

Su relevancia práctica radica en que demuestra que un adaptador de menos de 9 millones de parámetros puede superar en una tarea estrecha de generación de SQL a modelos base diez veces más grandes, con un coste de entrenamiento de 18,7 minutos en una única GPU T4. Es un caso representativo de especialización eficiente mediante LoRA para tareas de text-to-SQL en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre atención y MLP |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | No aplica (no es MoE); 8,8 millones de parámetros entrenables en el adaptador LoRA (1,75 %) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (safetensors fp16/fp32 para el adaptador; la cuantizacion depende del modelo base) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), librería `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parámetros. La configuración LoRA usa rango 16 y alpha 32 sobre todas las proyecciones de atención y MLP, con el modelo base congelado y una pérdida calculada únicamente sobre los tokens de la respuesta SQL (los tokens del prompt están enmascarados). El entrenamiento se realizó durante 1 época con tasa de aprendizaje 0,0002 y programación coseno, usando pesos maestros en fp32 con autocast fp16 y checkpointing de gradientes en una sola GPU T4, durante 18,7 minutos, hasta una pérdida final de entrenamiento de 0,072.

Los datos provienen de b-mc2/sql-create-context, con 20.000 ejemplos de entrenamiento y una partición train/test por hash de pregunta más esquema, de modo que ningún ejemplo aparece en ambos conjuntos. En las 463 preguntas de test cuyo esquema no aparece nunca en entrenamiento, el adaptador obtiene un 85,3 % de exactitud de ejecución, lo que según el autor indica que no está memorizando los esquemas. El formato de prompt esperado es un mensaje de sistema que instruye a traducir preguntas a SQLite y un mensaje de usuario con el esquema (`CREATE TABLE ...`) y la pregunta; el adaptador se entrenó con ese formato.

## Capacidades

- Generacion de consultas SQLite a partir de preguntas en lenguaje natural y un esquema `CREATE TABLE`.
- Traducción fiable de preguntas de una sola tabla con esquemas cortos, con un 98,8 % de SQL sintácticamente válido en la evaluación del autor.
- Salida de una única consulta SQL sin explicaciones adicionales, según el formato de prompt usado en el entrenamiento.
- Generación de texto conversacional heredada del modelo base Qwen2.5-0.5B-Instruct.
- Evaluación con decodificación greedy recomendada por el autor para reproducir los resultados reportados.
- Sin soporte verificado de tool calling, agentes, razonamiento multi-paso, visión ni modo thinking.
- Capacidad multilingüe limitada al inglés (`en`), según la model card.

## Casos de uso

- Consultas analíticas ad hoc sobre bases de datos SQLite de una sola tabla: el adaptador traduce preguntas de negocio del tipo "¿Qué departamento tiene el salario medio más alto?" a SQL ejecutable dado el esquema, con un formato de prompt fijo y salida directa sin texto explicativo.
- Asistencia en herramientas internas de BI o cuadros de mando: los usuarios escriben preguntas en lenguaje natural y el adaptador genera la consulta SQLite que la aplicación ejecuta de forma controlada, con revisión previa de la consulta generada.
- Integración en pipelines de datos de bajo coste: al ocupar el adaptador menos de 9 millones de parámetros entrenables sobre una base de 0,5 mil millones, puede desplegarse en una GPU de consumo o en CPU con cuantización del modelo base, sirviendo como capa de traducción pregunta-SQL en scripts de ETL o validación de datos.
- Evaluación y experimentación académica sobre text-to-SQL: el repositorio asociado y las métricas de exactitud de ejecución (84,9 %) frente a Qwen2.5-0.5B-Instruct sin ejemplos (50,7 %) y Qwen2.5-3B-Instruct con 8 ejemplos (60,9 %) permiten reproducir el experimento como referencia de especialización mediante LoRA.
- Prototipado rápido de interfaces pregunta-respuesta sobre CSV o SQLite cargados en memoria: el modelo genera la consulta y el sistema anfitrión ejecuta el SQL y muestra los resultados, siendo útil en demos o entornos educativos.
- Aplicaciones de análisis de datos en entornos con hardware limitado: el autor documenta entrenamiento en una sola T4 (18,7 minutos) y la inferencia puede ejecutarse con el modelo base en fp16 o cuantizado, lo que facilita prototipos locales sin infraestructura de servidor.

## Benchmarks y rendimiento

Evaluación del autor sobre 500 preguntas de retención (489 puntuadas; 11 omitidas porque su SQL de referencia no se ejecuta), con las mismas preguntas y decodificación greedy para todos los modelos:

| Modelo | Exactitud de ejecución | Exactitud exacta (EM) | SQL válido |
|---|---|---|---|
| Qwen2.5-0.5B-Instruct, sin ejemplos | 50,7 % | 44,6 % | 94,3 % |
| Qwen2.5-0.5B-Instruct, 8 ejemplos en el prompt | 56,0 % | 49,1 % | 93,9 % |
| Qwen2.5-3B-Instruct, sin ejemplos | 57,3 % | 57,7 % | 97,1 % |
| Qwen2.5-3B-Instruct, 8 ejemplos en el prompt | 60,9 % | 58,5 % | 97,5 % |
| Este adaptador (8,8M parámetros entrenados, 1,75 %) | 84,9 % | 74,0 % | 98,8 % |

La exactitud de ejecución se calcula ejecutando la consulta predicha y la de referencia sobre tres bases SQLite con semillas distintas construidas a partir del esquema, y contando como acierto solo si los resultados coinciden en las tres. El match exacto de cadena se muestra solo como referencia. En las 463 preguntas de test cuyos esquemas no aparecen en entrenamiento, el adaptador obtiene un 85,3 % de exactitud de ejecución. El autor advierte de que parte de la mejora proviene de aprender convenciones del conjunto de datos (como copiar valores literales tal cual aparecen en la pregunta), que transfieren menos a otras bases de datos, y que muchos fallos restantes corresponden a ruido en el SQL de referencia derivado de WikiSQL.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con el modelo base de 0,5 mil millones de parámetros en fp16 el espacio de pesos ronda 1 GB, y el adaptador LoRA añade su tamaño en parámetros (8,8 millones), por lo que en la práctica conviene reservar memoria adicional para el contexto según la ventana de generación.
- GPU recomendadas: el entrenamiento del adaptador se realizó en una sola NVIDIA T4 (18,7 minutos). Para inferencia, cualquier GPU con al menos 2 GB de VRAM es suficiente en fp16; no aparece una recomendación explícita de GPU en la informacion proporcionada.
- Cabe en GPU de consumo: sí, en tarjetas de gama media y básica (por ejemplo GTX 1650/RTX 2060 o superiores); la información proporcionada no incluye mediciones de rendimiento en estas tarjetas.
- Opciones de despliegue: la model card muestra el uso con `transformers` + `peft` (`PeftModel.from_pretrained` del adaptador sobre `Qwen/Qwen2.5-0.5B-Instruct`), con `device_map="auto"`. No se documenta soporte verificado para vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Licencia | Ajuste al dominio | Resultado del autor |
|---|---|---|---|---|
| Este adaptador (LoRA sobre Qwen2.5-0.5B-Instruct) | 0,5B base + 8,8M entrenables (1,75 %) | Apache 2.0 | LoRA específico para text-to-SQL | 84,9 % de exactitud de ejecución |
| Qwen2.5-0.5B-Instruct (base, sin ejemplos) | 0,5B | Apache 2.0 | Base generalista | 50,7 % de exactitud de ejecución |
| Qwen2.5-0.5B-Instruct (base, 8 ejemplos en el prompt) | 0,5B | Apache 2.0 | Few-shot en el prompt | 56,0 % de exactitud de ejecución |
| Qwen2.5-3B-Instruct (sin ejemplos) | 3B | Apache 2.0 | Base generalista de mayor tamaño | 57,3 % de exactitud de ejecución |
| Qwen2.5-3B-Instruct (8 ejemplos en el prompt) | 3B | Apache 2.0 | Few-shot en el prompt | 60,9 % de exactitud de ejecución |

No se han encontrado otros modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado solo con preguntas de una sola tabla y esquemas cortos; no se ha evaluado con joins entre varias tablas ni con esquemas largos.
- No se ha evaluado con dialectos SQL distintos de SQLite, por lo que no cabe esperar buenos resultados en PostgreSQL, MySQL, T-SQL u otros.
- Solo inglés (`en`): las preguntas y los valores literales deben estar en inglés para el rendimiento observado.
- Según el autor, parte de la mejora refleja convenciones del conjunto de datos (copiar valores literales tal cual se escriben en la pregunta) que transfieren menos a bases de datos con convenciones diferentes.
- Riesgo de alucinación en identificadores, nombres de tabla o literales fuera de la distribución de sql-create-context; muchos fallos restantes en la evaluación se deben a ruido en el SQL de referencia de WikiSQL.
- Riesgo de sesgo del conjunto de train (sql-create-context, derivado de WikiSQL): dominios, estilos de esquema y tipos de pregunta limitados.
- El autor indica que no debe apuntarse a una base de datos en producción sin revisión del SQL generado; se recomienda validar las consultas antes de ejecutarlas.
- La licencia del adaptador es Apache 2.0, pero el uso debe respetar también la licencia del modelo base Qwen2.5-0.5B-Instruct.
- El formato de prompt (mensaje de sistema + mensaje de usuario con el esquema y la pregunta) debe seguirse tal como se usó en el entrenamiento; otros formatos pueden degradar el rendimiento.
- El repositorio aparece con tamaño 0,0 GB en la información de Hugging Face; conviene verificar el contenido real de los ficheros antes de usarlo.

## Enlaces

- [Ficha del modelo en Hugging Face](https://huggingface.co/khush-ahuja/qwen2.5-0.5b-text2sql-lora)
- [Código, entrenamiento y evaluación en GitHub](https://github.com/khush-ahuja/Text2SQL-LoRA)
- [Modelo base Qwen/Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct)
- [Conjunto de datos b-mc2/sql-create-context](https://huggingface.co/datasets/b-mc2/sql-create-context)
