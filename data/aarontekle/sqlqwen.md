# AaronTekle/SQLQwen

## Resumen

SQLQwen es un adaptador LoRA entrenado sobre el modelo base Qwen2.5-Coder-0.5B-Instruct para la tarea de generación de SQL a partir de lenguaje natural (text-to-SQL). Lo desarrolla AaronTekle como un experimento de ajuste fino eficiente en parametros, y su proposito es especializar un modelo de codigo ligero para traducir peticiones en lenguaje natural, junto con un contexto de esquema de base de datos, en consultas SQL ejecutables. El adaptador se publica como repositorio PEFT en Hugging Face y requiere cargar el modelo base por separado.

La relevancia del proyecto reside en su enfoque de eficiencia: solo se entrenaron 2.162.688 de los 496.195.456 parametros totales (aproximadamente el 0,4359%), aplicando matrices de bajo rango unicamente a las proyecciones de atencion q_proj, k_proj, v_proj y o_proj. El entrenamiento completo se realizo en una unica GPU de consumo, una NVIDIA GeForce RTX 3050, lo que demuestra que es viable especializar un modelo de 0,5B para una tarea concreta sin infraestructura dedicada.

El modelo base Qwen2.5-Coder-0.5B-Instruct aporta una arquitectura transformer decoder-only con foco en generacion de codigo, y el adaptador anade la capacidad especifica de text-to-SQL entrenada sobre el dataset sintetico gretelai/synthetic_text_to_sql. No se dispone de informacion sobre la licencia del adaptador ni sobre los idiomas declarados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder) con adaptador LoRA (PEFT) |
| Parametros totales | 496.195.456 (modelo base) + 2.162.688 entrenables en el adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de Qwen2.5) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |
| Modelo base | Qwen/Qwen2.5-Coder-0.5B-Instruct |
| Libreria | peft |
| Dataset de entrenamiento | gretelai/synthetic_text_to_sql |
| Proporcion de parametros entrenables | 0,4359% |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-0.5B-Instruct, un transformer decoder-only de 0,5B parametros orientado a generacion de codigo. La tecnica de ajuste es LoRA (Low-Rank Adaptation), que congela los pesos originales e introduce matrices entrenables de bajo rango en las capas de proyeccion de atencion q_proj, k_proj, v_proj y o_proj. Esta eleccion reduce el numero de parametros entrenables, el consumo de memoria GPU y el tamano del artefacto almacenado, manteniendo las capacidades del modelo preentrenado.

El entrenamiento utilizo el dataset sintetico Gretel Synthetic Text-to-SQL, empleando tres campos: sql_context (esquema o contexto SQL), sql_prompt (peticion en lenguaje natural) y sql (consulta SQL de referencia). Se usaron 20.000 ejemplos de entrenamiento y 1.000 de validacion, con 2 epocas y 2.500 pasos de optimizador. La perdida final de entrenamiento fue 0,2381 y la mejor perdida de evaluacion 0,2198 en el checkpoint 2.400; la perdida final de evaluacion fue 0,2200, con una precision de token en evaluacion del 93,54%. Todo el proceso se ejecuto localmente en una RTX 3050.

## Capacidades

- Generacion de consultas SQL a partir de lenguaje natural y un contexto de esquema de base de datos proporcionado.
- Generacion de codigo estructurado, heredada del modelo base Qwen2.5-Coder.
- Conversacion multi-turno basica, dado que el modelo base es una variante Instruct.
- Produccion de SQL sintacticamente valido: el 100% de las 50 generaciones del benchmark retenido fueron parseadas correctamente por SQLGlot.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la informacion disponible.
- Capacidades multilingues: no disponibles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de consultas para analistas de datos: el modelo recibe el esquema de una tabla o base de datos y una pregunta en lenguaje natural, y devuelve una consulta SQL lista para revisar. Es adecuado porque el adaptador fue entrenado especificamente con pares esquema-pregunta-SQL.
- Generacion de SQL en herramientas de BI internas: se puede integrar como paso previo a la ejecucion de consultas en un editor SQL, aprovechando la alta tasa de validez sintactica (100% en el benchmark) para reducir errores de parseo.
- Prototipado rapido de pipelines text-to-SQL: al ser un adaptador de 0,5B y solo 2,1M parametros entrenables, permite experimentar en una GPU de consumo antes de escalar a modelos mayores.
- Educacion y formacion en SQL: el modelo puede generar consultas de ejemplo a partir de descripciones, utiles en entornos docentes donde se quiere mostrar la traduccion de una pregunta a SQL.
- Automatizacion de informes ad hoc: para preguntas recurrentes sobre un esquema conocido, el modelo puede pregenerar consultas que luego se validan y ejecutan en un job programado.
- Filtrado y clasificacion de peticiones en un chatbot de datos: dado un contexto SQL, el modelo puede producir la consulta candidata que un sistema posterior valida con SQLGlot y ejecuta contra la base de datos.
- Base para ajuste adicional: el adaptador sirve como punto de partida para fine-tuning sobre esquemas reales de una organizacion, dado su bajo coste de entrenamiento.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Ejemplos de evaluacion (generacion retenida) | 50 |
| Exact-match accuracy | 28,0% |
| Coincidencias exactas | 14 / 50 |
| Validez sintactica SQL (SQLGlot) | 100,0% |
| Generaciones sintacticamente validas | 50 / 50 |
| Perdida final de entrenamiento | 0,2381 |
| Mejor perdida de evaluacion | 0,2198 |
| Perdida final de evaluacion | 0,2200 |
| Precision de token en evaluacion | 93,54% |
| Checkpoint mejor | 2.400 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, Spider, BIRD) en la informacion disponible. La exactitud de ejecucion contra bases de datos reales no fue medida.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en precision completa requiere aproximadamente 1-2 GB; en cuantizacion de 8 bits o 4 bits puede caber en menos de 1 GB. El adaptador LoRA anade un overhead minimo (unos pocos MB).
- GPU recomendadas: cualquier GPU de consumo moderna es suficiente; el propio autor entreno en una RTX 3050.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM, e incluso en CPU para inferencia.
- Opciones de despliegue: transformers + peft (metodo documentado por el autor), llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF, y vLLM o TGI tras fusionar el adaptador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SQLQwen (este modelo) | 0,5B + adaptador LoRA | No disponible | Text-to-SQL especializado | No disponible | Hugging Face (PEFT) |
| Qwen2.5-Coder-0.5B-Instruct | 0,5B | No disponible en esta ficha | Generacion de codigo general | No disponible en esta ficha | Hugging Face |
| Modelos text-to-SQL de mayor tamano (p. ej. variantes de 7B) | 7B o mas | Variable | Text-to-SQL | Variable | Hugging Face |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada. SQLQwen se posiciona como una opcion de bajo coste frente a modelos text-to-SQL de mayor tamano, a costa de una capacidad de razonamiento limitada por el modelo base de 0,5B.

## Limitaciones y advertencias

- El modelo puede alucinar tablas o columnas cuando no se le proporciona contexto de esquema.
- El modelo base de 0,5B prioriza la ligereza de entrenamiento e inferencia sobre la capacidad de razonamiento; esto limita la complejidad de las consultas que puede resolver correctamente.
- El entrenamiento uso exclusivamente ejemplos sinteticos de text-to-SQL, sin esquemas de bases de datos reales, lo que puede reducir la generalizacion a entornos productivos.
- La metrica de exact-match (28%) no contempla formulaciones SQL semanticamente equivalentes; la exactitud de ejecucion real no fue medida.
- No se dispone de informacion sobre la licencia del adaptador, lo que impide confirmar si el uso comercial esta permitido. Conviene verificar la licencia del modelo base Qwen2.5-Coder-0.5B-Instruct por separado.
- No se dispone de informacion sobre sesgos conocidos ni sobre idiomas soportados.
- El adaptador debe cargarse junto con el modelo base; no es un modelo autonomo.
- Para produccion, se recomienda validar toda consulta generada con un parser SQL y, preferiblemente, con una comprobacion de ejecucion contra una base de datos de prueba.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/AaronTekle/SQLQwen
- Modelo base Qwen2.5-Coder-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Dataset Gretel Synthetic Text-to-SQL: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
- Paper de LoRA (arXiv:2106.09685): https://arxiv.org/abs/2106.09685
- Paper de Qwen2.5-Coder (arXiv:2409.12186): https://arxiv.org/abs/2409.12186
