# ankitpokhrel/nanoSQL-Coder-1.5B-RL

## Resumen

nanoSQL-Coder-1.5B-RL es un adaptador LoRA para Qwen2.5-Coder-1.5B especializado en text-to-SQL, desarrollado por ankitpokhrel como proyecto final del repositorio nanoSQL. El objetivo es traducir preguntas en ingles a consultas SQL ejecutables a partir de un esquema de base de datos dado (tablas, columnas y claves foraneas). El modelo base tiene 1.54B parametros y el adaptador anade 18.5M parametros entrenables (1.2% del total, 74 MB en disco).

La relevancia tecnica reside en el pipeline de entrenamiento en dos fases: primero un fine-tuning supervisado con perdida de siguiente token sobre el SQL, usando el split de entrenamiento de Spider (8.656 preguntas, 146 bases de datos) mas preguntas sinteticas sobre una base de datos de tienda; despues una fase de reinforcement learning con GRPO (300 pasos, 8 muestras por pregunta, recompensa 1 si la consulta devuelve las mismas filas que la referencia, con penalizacion KL respecto al paso 1). Los resultados en Spider test son 69.0% de exactitud de ejecucion con una sola respuesta y 70.9% con votacion sobre 8 consultas.

Se distribuye en dos formatos: el adaptador PEFT (safetensors, libreria peft) y un GGUF cuantizado en Q8_0 de 1.65 GB que no requiere torch y funciona con llama.cpp. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-1.5B) con adaptador LoRA |
| Parametros totales | 1.54B (modelo base); 18.5M parametros entrenables en el adaptador (1.2%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el ejemplo de llama.cpp usa n_ctx=8192) |
| Tipos de cuantizacion | Q8_0 (GGUF, 1.65 GB) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre todas las proyecciones de atencion y MLP de Qwen2.5-Coder-1.5B, un transformer decoder-only de 1.54B parametros. El adaptador pesa 74 MB y representa un 1.2% del total de parametros del modelo base.

El entrenamiento se dividio en dos fases. La primera consistio en un fine-tuning con perdida de siguiente token calculada unicamente sobre el SQL generado, usando 8.656 preguntas del split de entrenamiento de Spider (146 bases de datos) mas preguntas adicionales sobre una base de datos sintetica de tienda. La segunda fase aplico GRPO (Shao et al., 2024) durante 300 pasos, generando 8 muestras por pregunta y asignando recompensa 1 si la consulta devuelve exactamente las mismas filas que la consulta de referencia, con una penalizacion KL hacia el modelo del paso 1. Las preguntas con respuesta vacia se excluyeron del entrenamiento porque una consulta vacia obtendria recompensa en esos casos.

El prompt esperado tiene un formato fijo: seccion `### Schema` con tablas, columnas y claves foraneas, seccion `### Question` con la pregunta en ingles y seccion `### SQL` como prefijo de generacion. El modelo produce SQL estilo SQLite en una sola linea. El repositorio nanoSQL incluye la aplicacion completa que lee el esquema desde SQLite, Postgres o MySQL, ejecuta toda consulta en modo solo lectura (el propio motor de base de datos rechaza escrituras), traduce el SQL al dialecto del motor destino y puede aplicar votacion.

## Capacidades

- Generacion de SQL a partir de lenguaje natural en ingles, con el esquema de la base de datos como contexto.
- Generacion de consultas SQL estilo SQLite en una sola linea.
- Razonamiento sobre joins, agrupaciones y subconsultas, aunque con rendimiento decreciente segun complejidad.
- Votacion sobre multiples muestras: genera 8 consultas adicionales, las ejecuta y devuelve el resultado mayoritario.
- Modo de generacion determinista (temperatura 0) para produccion.
- Capacidad de rechazo de operaciones destructivas (DROP, DELETE) segun el ejemplo de la demo, aunque la proteccion real reside en la ejecucion en solo lectura.
- No soporta tool calling, agentes, vision, audio ni modo thinking.
- Capacidades multilingues limitadas al ingles en preguntas.

## Casos de uso

- Consultas ad-hoc sobre bases de datos internas: el modelo recibe el esquema de SQLite, Postgres o MySQL y la pregunta del usuario, y devuelve una consulta ejecutable que la aplicacion lanza en modo solo lectura. Es adecuado porque el prompt esta disenado para esquemas compactos y la ejecucion controlada mitiga alucinaciones.
- Generacion de SQL en herramientas de BI y dashboards: integrable en un backend que expone un campo de lenguaje natural y traduce a SQL antes de enviarlo al motor, con validacion previa de la consulta generada.
- Asistente de exploracion de datos para analistas no tecnicos: el modelo traduce preguntas de negocio ("cuantos libros escribieron autores de Nigeria") a SQL, reduciendo la barrera de entrada a bases relacionales.
- Prototipado rapido de pipelines de datos: generacion de consultas de agregacion y agrupacion en entornos de desarrollo donde la latencia y el coste importan, al caber en una GPU de consumo.
- Educacion y formacion en SQL: el modelo sirve como referencia para mostrar como se traduce una pregunta en una consulta concreta, con la advertencia de que las consultas deben revisarse.
- Despliegue en entornos sin GPU dedicada: la version GGUF Q8_0 de 1.65 GB funciona con llama.cpp en CPU, adecuada para demos o herramientas locales.
- Evaluacion de esquemas: generar consultas candidatas para validar que un esquema dado soporta cierto tipo de preguntas de negocio.

## Benchmarks y rendimiento

Exactitud de ejecucion (una consulta correcta solo si devuelve las mismas filas que la referencia). "Voting" genera 8 consultas adicionales, las ejecuta y conserva el resultado mayoritario.

| Modelo | Spider test (una / voting) | Spider dev (una / voting) | 100 preguntas de tienda (una / voting) |
|---|---|---|---|
| Tras paso 1 (SFT) | 64.6 / 69.6 | 64.1 / 67.1 | 90 / 92 |
| nanoSQL-Coder-1.5B-RL | 69.0 / 70.9 | 67.9 / 70.3 | 85 / 86 |

Desglose por dificultad en Spider test (una respuesta): una tabla 86%, agrupacion 76%, un join 62%, varios joins o anidamiento 49%.

Comparativa de la version GGUF Q8_0 frente al adaptador completo (una respuesta):

| Version | Spider dev | 100 preguntas de tienda | 22 simples |
|---|---|---|---|
| Modelo completo (adaptador) | 67.9 | 85 | 95.5 |
| GGUF 8-bit | 67.6 | 84 | 95.5 |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador completo en fp32 ocupa aproximadamente 6 GB segun la model card; la version GGUF Q8_0 ocupa 1.65 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para la version Q8_0; para el adaptador en fp32 se necesitan unos 6 GB, por lo que cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 sin problemas.
- Cabe en GPU de consumo: si, tanto en GPUs con 6 GB o mas para el adaptador como en cualquier GPU con 2 GB para el GGUF Q8_0.
- Opciones de despliegue: transformers + peft (adaptador), llama.cpp / llama-cpp-python (GGUF Q8_0), y cualquier runtime compatible con GGUF. La model card no menciona vLLM, TGI ni Ollama de forma explicita.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card indica que la demo publica en Streamlit ejecuta el GGUF Q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nanoSQL-Coder-1.5B-RL | 1.54B + 18.5M LoRA | no disponible | Text-to-SQL con GRPO | apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen2.5-Coder-1.5B (base) | 1.54B | no disponible | Generacion de codigo general | apache-2.0 | Hugging Face |
| Otros modelos text-to-SQL especializados | no disponible | no disponible | Text-to-SQL | no disponible | no disponible |

El modelo base Qwen2.5-Coder-1.5B es la referencia directa: nanoSQL anade un adaptador de 18.5M parametros que especializa el modelo en text-to-SQL con un pipeline de RL, manteniendo la licencia Apache 2.0. No se dispone de datos de benchmarks de otros modelos text-to-SQL comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Exactitud aproximada del 70% en bases de datos no vistas: aproximadamente 7 de cada 10 preguntas se resuelven correctamente en Spider test. Hay que revisar el SQL antes de confiar en el resultado.
- Entrenado con preguntas en ingles y esquemas estilo Spider; los esquemas largos o desordenados y las consultas anidadas son su punto debil (49% de exactitud en la categoria de varios joins o anidamiento).
- El rendimiento en las 100 preguntas de tienda baja tras la fase de RL (de 90 a 85 con una respuesta), lo que sugiere cierto sobreajuste a Spider en la fase de GRPO.
- La salida debe tratarse como no confiable: ejecutar siempre en modo solo lectura, como hace la aplicacion del autor, porque el propio modelo puede generar operaciones destructivas si no hay proteccion en el motor.
- La traduccion al dialecto de la base de datos destino la realiza la aplicacion del repositorio, no el modelo; el SQL generado es estilo SQLite.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-Coder-1.5B impone sus propios terminos, que deben verificarse.
- El modelo es un adaptador LoRA: para usarlo con transformers hay que cargar el modelo base y aplicar el adaptador (o usar la version GGUF ya fusionada).
- No se han publicado datos sobre sesgos, seguridad frente a prompt injection ni comportamiento fuera del dominio text-to-SQL.

## Enlaces

- Hugging Face: https://huggingface.co/ankitpokhrel/nanoSQL-Coder-1.5B-RL
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Repositorio nanoSQL: https://github.com/ankitpokhrel08/nanoSQL
- Demo en Streamlit: https://nanosql.streamlit.app/
- Dataset nanoSQL-data: https://huggingface.co/datasets/ankitpokhrel/nanoSQL-data
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
- Paper GRPO (Shao et al., 2024): https://arxiv.org/abs/2402.03300
