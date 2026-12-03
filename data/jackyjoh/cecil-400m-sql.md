# JackyJoh/Cecil-400M-SQL

## Resumen

Cecil-400M-SQL es un modelo de lenguaje de 401 millones de parámetros especializado en generación y autocompletado de SQL para PostgreSQL y SQLite. Lo desarrolla JackyJoh como parte de una investigación de grado sobre umbrales de deduplicación MinHash, y es el motor que impulsa la herramienta de código abierto text2sql del mismo autor. El modelo cubre tres tareas concretas: autocompletar dentro de una consulta, rellenar un hueco en medio de una consulta y traducción de inglés a SQL.

La base es Cecil-400M, un transformer decoder de estilo Llama preentrenado desde cero sobre aproximadamente 60.000 millones de tokens de Common Crawl filtrados por calidad. Sobre esa base se aplicó un ajuste fino completo con unos 600.000 ejemplos SQL construidos a partir de conjuntos públicos de text-to-SQL y pares sintéticos sobre esquemas de estilo aplicación. El resultado se distribuye únicamente en formato GGUF BF16 (0,8 GB), pensado para ejecutarse localmente con llama.cpp.

Su relevancia es la de un modelo pequeño y ligero que puede correr en hardware muy modesto para asistencia SQL en el editor, sin depender de la nube. No obstante, sus propios resultados de evaluación (BIRD Mini-Dev) muestran un rendimiento modesto, especialmente en inglés a SQL sin pistas, por lo que encaja mejor como autocompletado contextual que como generador de consultas desde cero.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder de estilo Llama, 36 capas, hidden size 960, 15 cabezas de atención (5 KV heads) |
| Parámetros totales | 401.150.400 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | BF16 en el repo; el autor indica que puede cuantizarse con `llama-quantize` |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16) |

## Arquitectura y entrenamiento

La arquitectura es un decoder transformer de estilo Llama con 36 capas, dimensión oculta de 960 y 15 cabezas de atención con 5 cabezas KV (GQA). El tokenizador es el de SmolLM, con un vocabulario de 49.152 tokens. El preentrenamiento de la base Cecil-400M se realizó desde cero sobre unos 60.000 millones de tokens de Common Crawl filtrados por calidad, en el contexto de una investigación sobre umbrales de deduplicación MinHash.

El ajuste fino para la variante SQL se hizo de forma completa (full fine-tuning) sobre aproximadamente 600.000 ejemplos SQL provenientes de conjuntos públicos de text-to-SQL y de pares sintéticos generados sobre esquemas de estilo aplicación. El modelo no dispone de tokens FIM nativos, por lo que el autor reutiliza tokens existentes como marcadores: `<repo_name>`, `<file_sep>`, `<issue_start>` (prefijo), `<issue_comment>` (sufijo) y `<issue_closed>` (inicio de la respuesta). No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación posteriores.

## Capacidades

- Autocompletado de SQL dentro de una consulta en curso (continuación a partir de un prefijo).
- Relleno de un hueco en medio de una consulta (infilling) usando los marcadores de prefijo y sufijo.
- Traducción de inglés a SQL, aunque con resultados débiles según la propia evaluación del autor.
- Soporte de dos dialectos: PostgreSQL y SQLite, indicados en el prompt mediante un comentario `-- dialect: ...`.
- Generación de texto de propósito general como pipeline declarado (text-generation).
- Sin soporte documentado de tool calling, function calling, agentes, visión ni audio.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Autocompletado en el editor SQL: el modelo continúa una consulta a partir del prefijo ya escrito, útil para sugerencias de columnas, cláusulas WHERE y JOINs en esquemas pequeños que quepan en 2.048 tokens.
- Relleno de huecos en consultas existentes: permite insertar una condición o una subconsulta en un punto concreto de la query usando los marcadores de prefijo y sufijo, integrándose en flujos de edición tipo "inline completion".
- Asistente local dentro de la herramienta text2sql: el modelo está diseñado para ser descargado y ejecutado por esa herramienta, que construye automáticamente los prompts con el esquema y el fichero de consulta.
- Generación de consultas con comentario de intención: cuando la consulta incluye un comentario que describe su propósito, el modelo rinde mejor (41,7% frente a 28,7% en continuación), por lo que encaja en editores que fomentan documentar la intención.
- Prototipado y demos offline: al pesar 0,8 GB en BF16 y ejecutarse en llama.cpp, sirve para demostraciones de asistencia SQL en portátiles sin GPU dedicada.
- Filtrado o borrador inicial en pipelines de datos: puede proponer consultas de exploración sobre esquemas de aplicación sencillos que luego un humano revise, dado su bajo coste de ejecución.

## Benchmarks y rendimiento

Evaluación en BIRD Mini-Dev (SQLite), puntuada ejecutando el SQL generado y comparando resultados con la consulta de referencia. Los prompts de más de 2.048 tokens cuentan como fallo.

| Tarea | Puntuación |
|---|---|
| Continuar una consulta | 28,7% |
| Continuar una consulta con comentario de intención | 41,7% |
| Rellenar el medio de una consulta | 8,6% |
| Rellenar el medio con comentario de intención | 17,9% |
| Inglés a SQL (sin pistas) | 5,2% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero BF16 ocupa 0,8 GB; en cuantizaciones de 8 o 4 bits el peso baja aproximadamente a 0,4-0,2 GB, más la caché KV para 2.048 tokens (mínima con 5 KV heads y 36 capas).
- GPU recomendadas: cualquier GPU consumer moderna sirve; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter como A100 o H100, aunque estas últimas están sobredimensionadas para este modelo.
- Cabe en GPU consumer y también en CPU: al ser un modelo de 400M y 0,8 GB, es viable en inferencia solo-CPU con llama.cpp.
- Opciones de despliegue: llama.cpp y cualquier proyecto construido sobre él (por ejemplo, Ollama o bindings compatibles); el repo declara compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cecil-400M-SQL | 401M | 2.048 | SQL (Postgres/SQLite), autocompletado e infilling | Apache 2.0 | GGUF en HF |
| Qwen2.5-Coder-3B-SQL (del mismo autor) | ~3B | no disponible | SQL, versión "más fuerte" recomendada por el autor | no disponible | HF |
| Qwen2.5-Coder-1.5B | ~1,5B | 32.768 (según familia Qwen2.5-Coder) | Código general y SQL | Apache 2.0 | HF, múltiples formatos |

El propio autor remite a Qwen2.5-Coder-3B-SQL como alternativa de mayor calidad. Frente a modelos de código de propósito general de tamaño similar, Cecil-400M-SQL gana en ligereza y en el formato de prompt específico para SQL, pero pierde en contexto (2.048 tokens) y en capacidades generales.

## Limitaciones y advertencias

- Contexto muy corto (2.048 tokens): los esquemas grandes no caben y los prompts que lo exceden se contabilizan como fallo en la evaluación.
- Inglés a SQL débil: 5,2% sin pistas en BIRD Mini-Dev, por lo que no es fiable como generador de consultas desde cero.
- El infilling sin comentario de intención rinde muy bajo (8,6%), lo que limita su uso en ese modo.
- Solo inglés: no hay soporte documentado de otros idiomas.
- Riesgo de alucinación de columnas, tablas o dialectos en esquemas no vistos; conviene validar el SQL generado antes de ejecutarlo en producción.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye sin garantías y el autor no ofrece soporte.
- Dependencia del formato de prompt propietario (marcadores `<repo_name>`, `<file_sep>`, etc.); usarlo fuera de la herramienta text2sql requiere replicar ese formato manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackyJoh/Cecil-400M-SQL
- Herramienta text2sql: https://github.com/JackyJoh/text2sql
- Modelo alternativo recomendado por el autor: https://huggingface.co/JackyJoh/Qwen2.5-Coder-3B-SQL
