# flintglass/PrismSQL-8B-GGUF

## Resumen

PrismSQL-8B-GGUF es la versión cuantizada en formato GGUF del modelo PrismSQL-8B, desarrollado por flintglass. Se trata de un modelo especializado en traducción de lenguaje natural a SQL (text-to-SQL), afinado a partir del modelo Apache-2.0 Qwen/Qwen3-8B. Su propósito es generar consultas SQLite válidas y de alta precisión a partir de un esquema de base de datos y una pregunta en lenguaje natural, un problema clásico en el desarrollo de aplicaciones con bases de datos y asistentes analíticos.

El modelo base cuenta con 8.190.735.360 parámetros (aproximadamente 8,2 mil millones) y se distribuye con licencia Apache-2.0, lo que permite uso comercial. Esta variante GGUF está pensada para inferencia local mediante llama.cpp y Ollama, con cuatro niveles de cuantización que van desde Q4_K_M (~5,0 GB) hasta Q8_0 (~8,7 GB), lo que permite desplegarlo en GPUs de consumo e incluso en equipos con memoria unificada de Apple Silicon.

El modelo es relevante ahora porque ofrece un rendimiento declarado de 82,40 % en ejecución global (Overall Exec) y 74,07 % en SQL complejo sobre un conjunto de evaluación de 1.000 esquemas, según la model card. Está orientado exclusivamente al idioma inglés y su formato conversacional sigue la plantilla de chat de Qwen (etiquetas im_start/im_end), con soporte para un modo de razonamiento previo mediante etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen/Qwen3-8B) |
| Parametros totales | 8.190.735.360 (~8,2 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura de Qwen/Qwen3-8B, un transformer decoder-only de aproximadamente 8,2 mil millones de parámetros. Sobre esa base, flintglass ha realizado un ajuste fino orientado específicamente a la tarea text-to-SQL para SQLite, con un formato conversacional que emplea la plantilla de chat de Qwen (etiquetas im_start e im_end) y un bloque de razonamiento previo delimitado por etiquetas think antes de emitir la consulta SQL final.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se menciona que el modelo se evaluó sobre 1.000 esquemas, lo que sugiere un conjunto de validación amplio y diverso, pero no se especifican los datos exactos de entrenamiento ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal. Toda esa información debe considerarse no disponible.

## Capacidades

- Generación de consultas SQLite a partir de un esquema y una pregunta en lenguaje natural.
- Manejo de consultas SQL complejas (joins, agregaciones, subconsultas), con un rendimiento declarado del 74,07 % en la categoría de SQL complejo.
- Modo de razonamiento previo mediante etiquetas think antes de la respuesta final.
- Formato conversacional compatible con la plantilla de chat de Qwen (im_start/im_end).
- Salida restringida a una única consulta SQLite válida cuando se usa el prompt de sistema recomendado.
- Soporte de inferencia local mediante llama.cpp y Ollama.
- Capacidades multilingües: no disponibles; el modelo está declarado únicamente para inglés.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Visión o audio: no disponible.

## Casos de uso

- Asistentes de análisis de datos: el modelo traduce preguntas de negocio en lenguaje natural a consultas SQLite sobre un esquema dado, lo que permite a usuarios no técnicos consultar bases de datos locales sin escribir SQL.
- Integración en aplicaciones de escritorio y móviles con SQLite: al ser un modelo GGUF de entre 5 y 8,7 GB, puede ejecutarse localmente junto a la base de datos, sin depender de servicios en la nube.
- Generación de consultas en pipelines de CI/CD: se puede usar para validar o autogenerar consultas de prueba sobre esquemas SQLite en entornos de integración continua, aprovechando su formato de salida restringido a SQL.
- Herramientas de BI y dashboards: el modelo puede alimentar un campo de "pregunta en lenguaje natural" que genere la consulta subyacente para un gráfico o informe, reduciendo la fricción para analistas.
- Educación y formación en SQL: sirve como generador de ejemplos de consultas a partir de enunciados, útil en plataformas de aprendizaje que necesitan retroalimentación inmediata.
- Automatización de tareas de migración o auditoría: dado un esquema, el modelo puede producir consultas de verificación o extracción de datos para scripts de mantenimiento.
- Prototipado rápido de APIs de datos: permite exponer un endpoint que reciba una pregunta y devuelva la consulta SQL lista para ejecutar sobre una base SQLite embebida.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Overall Exec | 82,40 % |
| Complex SQL | 74,07 % (+5,22 pts) |
| Macro | 65,67 % |

Los datos proceden de la model card del autor y se refieren a la evaluación sobre 1.000 esquemas. No se proporcionan resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, por lo que no se incluyen comparaciones con otros modelos en esta sección.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5,0 GB (Q4_K_M), ~5,8 GB (Q5_K_M), ~6,7 GB (Q6_K) y ~8,7 GB (Q8_0).
- GPU recomendadas: RTX 4090, A100 o H100 para las cuantizaciones más altas; GPUs de consumo con 8 GB o más para Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo: sí, Q4_K_M en GPUs de 6-8 GB y Apple Silicon de 8 GB; Q5_K_M en GPUs de 8 GB o portátiles con 16 GB; Q6_K y Q8_0 requieren más memoria.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSQL-8B-GGUF | ~8,2 B | no disponible | Text-to-SQL (SQLite) | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-8B (base) | ~8,2 B | no disponible | Propósito general | Apache-2.0 | Safetensors y GGUF |
| Alternativas text-to-SQL de 7-8 B | no disponible | no disponible | Text-to-SQL genérico | varía | varía |

La comparación con alternativas específicas de text-to-SQL no está disponible en la información proporcionada. El modelo base Qwen3-8B es la referencia directa más cercana, pero no se han publicado métricas comparativas en la documentación consultada.

## Limitaciones y advertencias

- El modelo está entrenado y declarado únicamente para inglés; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- Especializado en SQLite: puede no generar SQL válido para otros dialectos (PostgreSQL, MySQL, etc.) sin ajuste o validación adicional.
- Riesgo de alucinación: puede producir consultas sintácticamente válidas pero semánticamente incorrectas si el esquema o la pregunta son ambiguos.
- No se dispone de información sobre sesgos conocidos ni sobre el dataset de entrenamiento, lo que dificulta evaluar su comportamiento en dominios sensibles.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda validar las consultas generadas antes de ejecutarlas en producción.
- El contexto máximo no está documentado; conviene limitar el tamaño del esquema y de la pregunta para evitar truncamientos.
- El formato de salida depende del prompt de sistema recomendado; sin él, el modelo podría devolver texto adicional en lugar de solo SQL.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismSQL-8B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/flintglass/PrismSQL-8B
- Modelo Qwen3-8B (base original): https://huggingface.co/Qwen/Qwen3-8B
