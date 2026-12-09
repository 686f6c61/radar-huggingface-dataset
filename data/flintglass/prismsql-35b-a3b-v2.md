# flintglass/PrismSQL-35B-A3B-v2

## Resumen

PrismSQL-35B-A3B-v2 es un modelo especializado en text-to-SQL desarrollado por flintglass, un fine-tune del modelo base Qwen/Qwen3.6-35B-A3B. Está entrenado específicamente para generar consultas SQLite ejecutables a partir de un esquema de base de datos y una pregunta en lenguaje natural, con especial énfasis en consultas analíticas complejas: CTEs multi-paso, funciones de ventana, subconsultas correlacionadas, joins múltiples, operaciones de conjuntos y agregaciones complejas.

El modelo emplea una arquitectura MoE (mixture of experts) con 35.951.822.704 parámetros totales y aproximadamente 3B parámetros activos por token, lo que le permite mantener una velocidad de decodificación propia de un modelo de 3B mientras ofrece calidad de un modelo de 35B. Se entrenó mediante RLVR (reinforcement learning with verifiable rewards) on-policy, con verificación de ejecución real sobre SQLite usando PPO-clipped GRPO, partiendo exclusivamente de datasets con licencia Apache-2.0.

Su relevancia actual radica en que combina una precisión de ejecución del 88,28% en el benchmark OOD PrismSQL-Hard (717 consultas analíticas complejas) con un coste de inferencia de un modelo de 3B parámetros activos, lo que lo hace atractivo para despliegues de generación de SQL en producción donde la latencia y el coste por token importan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), familia Qwen3.5-MoE |
| Parametros totales | 35.951.822.704 |
| Parametros activos | ~3B (aproximado, segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q5_K_M (repositorio separado); bfloat16 en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen/Qwen3.6-35B-A3B, un transformer con arquitectura MoE de 35.951.822.704 parámetros totales y aproximadamente 3B activos por token. La modalidad declarada en los tags es image-text-to-text, aunque la model card y el pipeline lo orientan a text-generation y text-to-SQL; la carga se realiza con `AutoModelForImageTextToText`. El entrenamiento se llevó a cabo mediante RLVR (reinforcement learning with verifiable rewards) on-policy con verificación de ejecución real sobre SQLite, usando PPO-clipped GRPO. El dataset de entrenamiento combina flintglass/PrismSQL-Hard-Corpus y/o gretelai/synthetic_text_to_sql, ambos con licencia Apache-2.0. La innovación principal es el bucle de recompensa basado en ejecución real de la consulta generada contra una base SQLite y comparación de result sets, lo que penaliza SQL no ejecutable o semánticamente incorrecto.

La model card advierte explícitamente que el split de test de PrismSQL-Hard comparte el mismo pipeline generador sintético que el split de entrenamiento (esquemas y consultas disjuntos, pero no OOD humano independiente), por lo que las cifras de PrismSQL-Hard deben interpretarse como evaluación sobre datos sintéticos del mismo generador, no como generalización a consultas humanas fuera de distribución.

## Capacidades

- Generación de consultas SQLite ejecutables a partir de esquema y pregunta en lenguaje natural.
- Razonamiento SQL analítico: CTEs multi-paso, funciones de ventana, subconsultas correlacionadas, joins múltiples, operaciones de conjuntos y agregaciones complejas.
- Salida de SQL puro y ejecutable (100% de SQL crudo ejecutable en las suites evaluadas), con una media de 26,4 tokens en la suite original y 106,4 tokens en la suite Hard.
- Modo thinking desactivable mediante `enable_thinking=False` en la plantilla de chat (etiquetas think gestionadas por la plantilla).
- Soporte de conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Capacidades multimodales declaradas por la arquitectura base (image-text-to-text), aunque la model card no documenta uso de visión para text-to-SQL.
- No se documenta soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Generación de SQL en asistentes de BI: el modelo recibe el esquema de la base SQLite y una pregunta de negocio ("top 3 regiones por importe total en 2025") y devuelve la consulta ejecutable, con 97,50% de precisión en consultas con joins múltiples.
- Automatización de informes analíticos: consultas con funciones de ventana y CTEs multi-paso (83,61% y 85,00% de precisión respectivamente) permiten generar informes periódicos sin intervención manual.
- Integración en pipelines de CI/CD de datos: al producir SQL 100% ejecutable y con baja latencia (3B activos), puede validarse en tests automáticos contra una SQLite de staging antes de desplegar.
- Herramienta de autocompletado y revisión de SQL en editores: el modelo puede generar la consulta completa o sugerir reescrituras para consultas con subconsultas correlacionadas (88,37% de precisión).
- Enseñanza y documentación de SQL: genera consultas de referencia para preguntas en lenguaje natural sobre esquemas docentes, con salida limpia y sin explicaciones (system prompt orientado a solo SQL).
- Migración y prototipado de consultas: dado un esquema nuevo, el modelo produce consultas analíticas iniciales que el equipo de datos puede revisar y optimizar, reduciendo el tiempo de arranque en proyectos de analítica.
- Despliegue en GPU de consumo: gracias a los 3B parámetros activos y a las cuantizaciones GGUF Q4_K_M/Q5_K_M, puede ejecutarse en estaciones de trabajo con GPU de gama alta para entornos de desarrollo y pruebas.

## Benchmarks y rendimiento

Evaluación con decodificación greedy (`temperature=0.0`, `enable_thinking=False`) y ejecución real en SQLite comparando result sets:

| Suite | Consultas | Exec accuracy | SQL crudo ejecutable | Tokens medios |
|---|---:|---:|---:|---:|
| PrismSQL test suite original | 1.000 | 81,90% (+0,80 vs base) | 100,0% | 26,4 |
| PrismSQL-Hard (OOD) | 717 | 88,28% | 100,0% | 106,4 |
| Media macro 2 suites | 1.717 | 85,09% | 100,0% | — |

Desglose por categoría en PrismSQL-Hard (717 consultas OOD):

| Categoría | Exec accuracy |
|---|---:|
| multiple_joins (160) | 97,50% |
| set_operations (68) | 91,18% |
| correlated_subqueries (129) | 88,37% |
| cte_multi_step (120) | 85,00% |
| window_functions (122) | 83,61% |
| complex_aggregation (118) | 82,20% |

Baselines verificados en PrismSQL-Hard según `leaderboard.json` citado en la model card: GPT-OSS-120B 92,61%, Qwen3.8-27B 91,91%, Gemma-4-31B-IT 91,49%, Qwen3.6-35B-A3B 90,38%, DeepSeek-V3.2 89,68%. El modelo base Qwen3.6-35B-A3B obtiene 81,10% en la suite original, frente al 81,90% de este fine-tune.

## Requisitos de hardware

- VRAM estimada en bfloat16: el repositorio ocupa 71,9 GB, por lo que la inferencia completa requiere aproximadamente 72 GB de VRAM (no cabe en una sola GPU de consumo).
- GPU recomendadas para bfloat16: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con device_map="auto".
- Cuantizaciones GGUF Q4_K_M y Q5_K_M disponibles en flintglass/PrismSQL-35B-A3B-v2-GGUF para reducir requisitos de VRAM y permitir despliegue en GPU de consumo de gama alta (no se especifican cifras exactas de VRAM por cuantización en la información disponible).
- Opciones de despliegue: transformers (carga con AutoModelForImageTextToText), llama.cpp/Ollama vía GGUF, y endpoints compatibles (tag endpoints_compatible). No se documenta soporte explícito de vLLM o TGI.
- Latencia y throughput: no disponible. La model card destaca velocidad de decodificación de clase 3B activos, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PrismSQL-Hard (exec acc) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| PrismSQL-35B-A3B-v2 | 35,95B totales / ~3B activos | no disponible | 88,28% | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| PrismSQL-9B-v2 | ~9B | no disponible | 77,68% | no disponible | Hugging Face |
| Qwen3.6-35B-A3B (base) | 35,95B totales / ~3B activos | no disponible | 90,38% | no disponible | Hugging Face |
| Qwen3.8-27B | ~27B | no disponible | 91,91% | no disponible | no disponible |
| GPT-OSS-120B | ~120B | no disponible | 92,61% | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 89,68% | no disponible | no disponible |

Nota: las cifras de PrismSQL-Hard proceden del `leaderboard.json` citado en la model card; el modelo base Qwen3.6-35B-A3B obtiene 90,38% en PrismSQL-Hard pero 81,10% en la suite original, mientras que este fine-tune logra 88,28% y 81,90% respectivamente. El fine-tune mejora la suite original pero rinde por debajo del base en PrismSQL-Hard según esos datos.

## Limitaciones y advertencias

- El split de test de PrismSQL-Hard comparte el pipeline generador sintético con el split de entrenamiento (esquemas y consultas disjuntos, pero no OOD humano independiente); las cifras de PrismSQL-Hard no deben interpretarse como generalización a consultas humanas reales.
- El modelo solo soporta inglés (`language: en`); no se documenta soporte multilingüe.
- Especializado exclusivamente en SQLite; no se documenta soporte de otros dialectos (PostgreSQL, MySQL, etc.).
- Riesgo de alucinación de tablas o columnas inexistentes en el esquema, aunque el 100% de SQL crudo ejecutable en las suites evaluadas reduce el riesgo de sintaxis inválida.
- Rendimiento inferior al modelo base en PrismSQL-Hard (88,28% vs 90,38%), lo que sugiere un posible trade-off entre la suite original y la suite Hard.
- No se documenta longitud de contexto máxima; el uso con esquemas muy grandes puede superar la ventana disponible.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda validar el modelo en el dominio propio antes de producción, dado el carácter sintético del corpus de evaluación.
- No se documenta soporte de tool calling ni de razonamiento agéntico multi-paso, pese a la arquitectura base multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismSQL-35B-A3B-v2
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismSQL-35B-A3B-v2-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQL-Hard-Corpus
- Dataset complementario: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Modelo hermano (código): https://huggingface.co/flintglass/PrismCode-35B-A3B-v2
- Colección Flintglass Prism: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
