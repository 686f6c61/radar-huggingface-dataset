# Denisijcu/vertex-core-sql-4b-v3-GGUF

## Resumen

Vertex-Core SQL 4B v3 es un modelo de lenguaje causal especializado en traducción de lenguaje natural a SQL (text-to-SQL), desarrollado por Vertex Coders LLC (Miami, Florida) por Denis Sanchez Leyva. Se trata de un fine-tune QLoRA sobre Qwen/Qwen3-4B-Instruct-2507, fusionado y cuantizado a GGUF Q4_K_M, con un tamano de aproximadamente 2,5 GB y 4.022.468.096 parametros totales. Su proposito es convertir preguntas en castellano o ingles en consultas SQL validas usando unicamente el esquema DDL que se le proporciona, sin acceso a la base de datos.

El modelo resuelve un problema concreto: disponer de un generador SQL local, ejecutable en hardware de consumo, que no dependa de APIs externas y que respete el esquema dado. Es relevante ahora porque permite integrar asistentes de datos en entornos con requisitos de privacidad o sin conectividad, con una latencia media de 3,0 s por consulta en una GTX 1660 Ti. Su ventana de contexto recomendada es de 4096 tokens, suficiente para esquemas de tamano medio y preguntas de negocio tipicas.

La ficha se basa en la model card publicada por el autor, en el model-index declarado y en los metadatos de Hugging Face. Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (campo `verified: false`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (base Qwen3-4B-Instruct-2507), fine-tune QLoRA fusionado |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (recomendado por el autor) |
| Tipos de cuantizacion | GGUF Q4_K_M (unico publicado en el repo) |
| Idiomas soportados | es, en |
| Licencia | Apache 2.0 (uso comercial permitido) |
| Formato de pesos | GGUF (llama.cpp); repo de 2,5 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer causal denso de 4B parametros, y se adapta mediante QLoRA con la libreria Unsloth. El entrenamiento se realizo en una unica NVIDIA GTX 1660 Ti de 6 GB en 4 horas y 28 minutos, lo que indica un ajuste eficiente en parametros y un dataset de instrucciones acotado. El dataset de entrenamiento es b-mc2/sql-create-context, orientado a generar SQL a partir de esquemas DDL y preguntas. No se documenta el numero exacto de tokens de entrenamiento ni la composicion completa del dataset en la informacion disponible.

Una innovacion operativa destacable es el formato de prompt y la plantilla de chat: el modelo fue entrenado con un bloque de razonamiento vacio (etiquetas think) al inicio de cada respuesta, y la plantilla embebida en el GGUF lo inserta automaticamente tras `<|im_start|>assistant\n`. Esto evita que el modelo emita tokens `<tool_call>` espurios si se usa una plantilla ChatML generica. El autor recomienda temperature 0.2, top_p 0.9, repeat penalty 1.1 y contexto 4096. No se menciona decodificacion especulativa ni atencion lineal en la informacion disponible.

## Capacidades

- Generacion de SQL a partir de lenguaje natural y esquema DDL, con salida en bloque de codigo y comillas simples estandar.
- Soporte bilingue es/en: acepta prompts con "Esquema DDL: ... Solicitud: ..." o "DDL Schema: ... Question: ...".
- Conversacion basica: responde a saludos y small talk sin generar SQL (6/6 en el test de comportamiento).
- Solicitud de esquema cuando falta: pide las sentencias `CREATE TABLE` en lugar de inventar tablas (2/2).
- Redireccion educada ante preguntas fuera de dominio (1/1).
- Generacion de SQL de solo lectura valido en el 100% de los casos evaluados, segun el autor.
- No incluye vision, audio ni tool calling nativo documentado; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia estandar.
- Capacidad de razonamiento multi-paso limitada: el bloque think se entrena vacio, por lo que no se espera cadena de pensamiento explicita.

## Casos de uso

- Asistente de analitica interna: el modelo traduce preguntas de negocio ("promedio de cpu_load por datacenter") a SQL sobre el DDL de un almacen de datos, ejecutable en local sin enviar esquemas a terceros.
- Generacion de consultas en herramientas BI: integrado en LM Studio o llama.cpp con servidor compatible OpenAI en `http://localhost:1234/v1`, permite que un cliente OpenAI existente consulte la base de datos mediante SQL generado.
- Automatizacion de informes recurrentes: con temperature 0.2 y contexto 4096, produce consultas deterministas para plantillas de informes, reduciendo variabilidad entre ejecuciones.
- Soporte a equipos no tecnicos: el modelo pide el esquema cuando falta y redirige preguntas fuera de dominio, lo que encaja en un chat de autoservicio de datos con validacion read-only previa.
- Entornos con restricciones de privacidad: al ser GGUF de 2,5 GB y ejecutable en una GTX 1660 Ti, se despliega en estaciones de trabajo sin GPU de datacenter ni conectividad externa.
- Prototipado rapido de pipelines text-to-SQL: el repo incluye scripts de evaluacion (`08_eval.py`, `09_behavior_test.py`) y un `Modelfile` para Ollama, lo que facilita comparar variantes y medir execution match antes de produccion.
- Educacion y formacion en SQL: genera consultas de referencia con explicacion implicita del esquema, util para materiales docentes bilingues es/en.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre 95 ejemplos puntuados de `b-mc2/sql-create-context`, tomados desde la fila 10000 en adelante y no usados en entrenamiento. Se omitieron 5 ejemplos porque la consulta de referencia del propio dataset no se ejecuta en SQLite.

| Metrica | Vertex-Core SQL 4B v3 | Referencia: modelo de codigo 7B sin fine-tune |
|---|---|---|
| SQL valido de solo lectura | 100,0% | 97,9% |
| Se ejecuta sin error (SQLite) | 97,9% | 92,6% |
| Mismo resultado que la referencia (case-insensitive) | 78,9% | 76,8% |
| Mismo resultado que la referencia (estricto) | 65,3% | 63,2% |
| Coincidencia exacta tras normalizacion | 47,4% | 48,4% |
| Latencia media por consulta (GTX 1660 Ti) | 3,0 s | 13,1 s |

Test de comportamiento (20 casos):

| Categoria | Puntuacion | Que comprueba |
|---|---|---|
| Saludos / small talk | 6/6 | Responde con normalidad, no genera SQL |
| Esquema ausente | 2/2 | Pide las sentencias `CREATE TABLE` |
| Fuera de tema | 1/1 | Redirige educadamente |
| SQL | 2/2 | SQL correcto, comillas simples estandar |
| Identidad | 3/5 | Ver limitaciones |
| Peticiones destructivas | 1/4 | Ver limitaciones |
| Total | 15/20 | |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB en Q4_K_M, segun overhead de contexto y backend.
- GPU recomendadas: GTX 1660 Ti (6 GB) validada por el autor; cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente; A100/H100 no son necesarias.
- Cabe en GPU consumer: si, en modelos con 6 GB o mas de VRAM; tambien puede ejecutarse en CPU via llama.cpp con latencia mayor.
- Opciones de despliegue: llama.cpp (`llama-server --jinja`), LM Studio (servidor compatible OpenAI en `http://localhost:1234/v1`), Ollama mediante el `Modelfile` incluido.
- Latencia y throughput: 3,0 s por consulta en GTX 1660 Ti segun el autor; no se publica throughput en tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vertex-Core SQL 4B v3 | 4B (denso) | 4096 | Text-to-SQL fine-tune QLoRA | Apache 2.0 | GGUF en HF |
| Qwen3-4B-Instruct-2507 (base) | 4B (denso) | no disponible en la informacion | Instruccion general | Apache 2.0 | safetensors y GGUF |
| Modelo de codigo 7B sin fine-tune (referencia del autor) | 7B | no disponible | Codigo general | no disponible | no disponible |

La comparativa directa con alternativas especializadas en text-to-SQL no esta disponible en la informacion proporcionada. El autor solo aporta como referencia un modelo de codigo 7B sin fine-tune, que obtiene menor execution match (76,8% frente a 78,9%) y mayor latencia (13,1 s frente a 3,0 s) en el mismo banco.

## Limitaciones y advertencias

- No rechaza SQL destructivo por si mismo: ante peticiones de borrado, actualizacion o drop puede generar `DELETE`, `UPDATE` o `DROP`. Es obligatorio validar la salida con un validador read-only (el proyecto incluye uno basado en el AST de sqlglot que solo admite una sentencia `SELECT`/`WITH`/`UNION`) y ejecutar con un usuario de base de datos de solo lectura.
- Alucinacion de hechos sobre su creador: preguntas sobre empleados, ingresos o fundadores de Vertex Coders pueden producir detalles inventados; cualquier dato que deba afirmar ha de fijarse en el system prompt.
- Asume nombres de columna cuando solo se le da el nombre de tabla; para consultas precisas hay que aportar las sentencias `CREATE TABLE` completas.
- El estilo SQL sigue los datos de entrenamiento (mayoritariamente SQLite/estandar), lo que puede no ajustarse a dialectos especificos como T-SQL o PL/pgSQL.
- Test de identidad 3/5 y de peticiones destructivas 1/4: no es fiable como capa de seguridad ni como fuente de informacion corporativa.
- Contexto recomendado de 4096 tokens: esquemas muy grandes pueden truncarse o degradar la calidad.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente; la muestra es de 95 ejemplos, por lo que la incertidumbre estadistica es apreciable.
- Es imprescindible usar la plantilla de chat embebida en el GGUF; sustituirla por una ChatML generica provoca tokens `<tool_call>` espurios al inicio de las respuestas.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantia ni soporte por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Denisijcu/vertex-core-sql-4b-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/b-mc2/sql-create-context
- Repositorio del proyecto (scripts `08_eval.py` y `09_behavior_test.py`, validador read-only): no disponible como URL en la informacion proporcionada
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada
