# kamal-ahmed/qwen2.5-1.5b-text-to-sql-qlora

## Resumen

`qwen2.5-1.5b-text-to-sql-qlora` es un adaptador LoRA entrenado por el usuario kamal-ahmed sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Su tarea concreta es transformar un esquema de tabla SQL y una pregunta en ingles en una consulta SQL valida. El adaptador se publica con la libreria PEFT y no contiene los pesos completos del modelo base, por lo que debe cargarse junto a este.

El modelo resuelve el problema de traducir lenguaje natural a SQL en entornos con recursos limitados: al apoyarse en un transformer de 1,5 mil millones de parametros, puede ejecutarse en GPU de consumo. La relevancia practica reside en que ofrece una alternativa ligera a modelos mucho mayores para tareas acotadas de text-to-SQL, entrenada mediante SFT con QLoRA sobre el dataset sintetico gretelai/synthetic_text_to_sql.

El repositorio se creo y actualizo el 30 de diciembre de 2026, tiene un tamano declarado de 0,0 GB (solo contiene los pesos del adaptador), 0 descargas y 0 likes en el momento de la consulta. La licencia declarada es Apache 2.0, heredada del modelo base Qwen2.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-1.5B-Instruct (transformador decoder-only) |
| Parametros totales | 1,5 mil millones en el modelo base; el adaptador LoRA usa r=16, alpha=32 sobre q_proj y v_proj (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Entrenamiento con QLoRA (base en 4 bits); cuantizaciones de inferencia no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 aplicado a las proyecciones `q_proj` y `v_proj` de Qwen/Qwen2.5-1.5B-Instruct. El entrenamiento se realizo con TRL mediante SFT y QLoRA, cargando el modelo base en precision de 4 bits. Hiperparametros: tasa de aprendizaje 2e-4, batch size 8, acumulacion de gradiente 2. El prompt de entrenamiento sigue el formato `Context: {schema}\n Question: {pregunta} \n SQL:`, que debe reproducirse en inferencia.

Los datos provienen del dataset gretelai/synthetic_text_to_sql (licencia Apache 2.0). Se reportan perdidas de entrenamiento y validacion tras 200 y 400 pasos: la perdida de entrenamiento baja de 0,2782 a 0,2495 y la de validacion de 0,2757 a 0,2584, con precision por token entre 0,9162 y 0,9193. No se menciona RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de consultas SQL a partir de un esquema de tabla y una pregunta en ingles.
- SFT con formato de prompt fijo (Contexto + Pregunta + etiqueta SQL).
- Generacion de texto conversacional heredada del modelo base (pipeline text-generation).
- Razonamiento y codigo generales del modelo base, no evaluados en el adaptador.
- No se indica soporte de tool calling, function calling, agentes ni modo de razonamiento especifico.
- Solo ingles.

## Casos de uso

- Asistentes de consulta interna: el modelo recibe el esquema de una tabla o vista y una pregunta en ingles y devuelve una consulta SQL lista para revisar. Es adecuado por su tamano reducido y su entrenamiento especifico en text-to-SQL.
- Generacion de SQL en notebooks y prototipos de analisis de datos: permite a analistas sin experiencia en SQL obtener consultas iniciales sobre tablas sinteticas o de prueba con una GPU de consumo.
- Enseñanza de SQL: como ejemplo de traduccion de lenguaje natural a SQL con un modelo pequeno, util para demostrar tecnicas de QLoRA y SFT.
- Generacion de consultas en entornos de pruebas con SQLite: el autor reporta una precision de ejecucion del 66,6% sobre SQLite, lo que lo hace util para datos de test masno para produccion sin revision.
- Automatizacion de informes sobre bases de datos sinteticas: integrar el modelo en pipelines de generacion de informes donde el esquema se construye dinamicamente y las consultas se validan antes de ejecutarse.
- Asistencia a equipos de desarrollo para escribir consultas `SELECT` basicas sobre tablas documentadas, siempre con permisos de solo lectura y revision humana.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 500 ejemplos del split de test:

| Metrica | Valor |
|---|---|
| Precision de ejecucion (SQLite) | 66,6% (sobre 302 ejemplos cuya consulta de referencia se ejecuto en SQLite y devolvio filas) |
| Coincidencia exacta | 23,0% (500 ejemplos, ignorando mayusculas, espacios extra y punto y coma final) |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base tiene 1,5 mil millones de parametros. En 4 bits (QLoRA) el peso ocupa aproximadamente 1-1,2 GB; en bf16/fp16 alrededor de 3 GB; en fp32 unos 6 GB. El adaptador LoRA anade solo unos pocos MB.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para cuantizacion en 4 u 8 bits; GPU de datacenter (A100, H100) no son necesarias. Se puede ejecutar en RTX 3060, RTX 4060, RTX 4090 y similares.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM, y tambien en CPU con cuantizacion (no documentado por el autor).
- Opciones de despliegue: Hugging Face `transformers` (ejemplo incluido en la model card con `pipeline`), PEFT para cargar el adaptador; vLLM, llama.cpp, Ollama y TGI no estan documentados ni verificados por el autor en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento text-to-SQL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-1.5b-text-to-sql-qlora | 1,5B (adaptador LoRA) | No disponible | 66,6% precision de ejecucion (SQLite), 23,0% exact match | Apache 2.0 | Hugging Face (0 descargas en la fecha de consulta) |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,5B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Modelos text-to-SQL de mayor tamano (p. ej. codellama, sqlcoder) | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

Solo se dispone del modelo base y del adaptador; no hay datos verificables de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las consultas generadas pueden ser incorrectas aunque parezcan validas; deben revisarse antes de ejecutarse.
- No ejecutar SQL generado sobre bases de datos reales sin permisos de solo lectura.
- Los datos de entrenamiento son sinteticos y exclusivamente en ingles; el rendimiento sobre bases de datos reales no ha sido probado.
- El adaptador no es un modelo autonomo: requiere Qwen/Qwen2.5-1.5B-Instruct y PEFT para cargarse.
- Se desconoce el comportamiento ante esquemas con nombres en otros idiomas o con sintaxis SQL distinta de SQLite.
- El repositorio tiene 0 descargas y 0 likes en la fecha de consulta; no hay validacion externa independiente.
- Riesgo de alucinacion de tablas, columnas o funciones inexistentes no cuantificado.
- Licencia Apache 2.0 heredada del modelo base; no se indican restricciones adicionales del autor.

## Enlaces

- Repositorio del modelo: https://huggingface.co/kamal-ahmed/qwen2.5-1.5b-text-to-sql-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
- TRL: https://github.com/huggingface/trl
