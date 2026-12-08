# flintglass/PrismSQL-27B

## Resumen

PrismSQL-27B es un modelo especializado en traducción de lenguaje natural a SQL (text-to-SQL) desarrollado por el usuario flintglass. Se construye como un ajuste fino del modelo base Qwen/Qwen3.8-27B mediante aprendizaje por refuerzo, concretamente un algoritmo GRPO con recorte tipo PPO y muestreo totalmente on-policy. El objetivo es claro: generar consultas SQLite ejecutables y correctas a partir de un esquema de base de datos y una pregunta en lenguaje natural, reduciendo además la verbosidad de la salida.

Con 27.781 millones de parámetros y pesos en safetensors, el modelo se distribuye bajo licencia Apache-2.0, lo que lo hace atractivo para uso comercial. Su principal reclamo es una mejora medible sobre el modelo base en precisión de ejecución SQLite (81,90 % frente a 79,50 %) y, sobre todo, un salto enorme en la tasa de SQL limpio generado (88,5 % frente al 4,0 %), con una reducción del 27 % en tokens de salida.

El modelo forma parte de una familia denominada "Flagship Flintglass 27B Trio", junto con PrismAgent-27B y PrismVerify-27B, y cuenta con cuantizaciones GGUF publicadas de forma separada. Está pensado para integrarse en pipelines de analítica, asistentes de datos y herramientas de consulta sobre SQLite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.8-27B) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q6_K (repo separado); bfloat16 en safetensors |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible en repo aparte |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer decoder-only de aproximadamente 27.800 millones de parámetros. Sobre esa base se aplica un ajuste fino con refuerzo: un algoritmo GRPO con recorte tipo PPO, configuración r=32, 25 pasos y K=8 rollouts por prompt. La recompensa se obtiene ejecutando la consulta generada contra una base de datos SQLite en memoria y verificando la equivalencia del conjunto de resultados frente al SQL de referencia.

El entrenamiento es puramente on-policy, sin SFT sintético ni destilación de modelos propietarios. Los datos de entrenamiento provienen de conjuntos con licencia Apache-2.0 (flintglass/PrismSQL-Hard-Corpus y/o gretelai/synthetic_text_to_sql). El modelo base conserva la arquitectura multimodal image-text-to-text de Qwen3.8, aunque el ajuste se centra en la tarea text-to-SQL. No se especifica el número total de tokens de entrenamiento.

## Capacidades

- Generación de consultas SQLite a partir de esquema DDL y pregunta en lenguaje natural.
- Ejecución verificada: el modelo está optimizado para producir SQL directamente ejecutable.
- Salida limpia: alta tasa de SQL sin texto adicional (88,5 % en la evaluación reportada).
- Razonamiento sobre estructuras de datos relacionales: agregaciones, joins, operaciones de conjuntos, subconsultas y funciones de ventana.
- Modo sin razonamiento explícito (enable_thinking=False) para respuestas directas y concisas.
- Soporte de plantilla de chat conversacional mediante apply_chat_template.
- Capacidad multimodal heredada del modelo base (image-text-to-text), aunque no se documenta su uso en esta ficha.
- Compatible con endpoints (tag endpoints_compatible).

## Casos de uso

- Asistentes de analítica de datos: el modelo traduce preguntas de negocio a SQL ejecutable sobre SQLite, adecuado para herramientas de BI ligeras o prototipos.
- Generación de consultas en pipelines ETL: produce SQL limpio y conciso (27 tokens medios), lo que reduce coste y latencia en la integración con motores de ejecución.
- Interfaces de lenguaje natural sobre bases de datos embebidas: aplicaciones de escritorio o móviles que usan SQLite pueden incorporar búsqueda conversacional.
- Automatización de informes: dado un esquema de tablas de ventas o clientes, genera consultas de agregación para informes recurrentes.
- Educación y formación en SQL: sirve como generador de ejemplos de consultas correctas sobre esquemas didácticos.
- Validación y generación de tests: al producir SQL ejecutable, puede emplearse para crear casos de prueba de motores SQL o de capas de acceso a datos.
- Herramientas de desarrollo con function calling: integrable en agentes que necesiten consultar datos estructurados de forma fiable.

## Benchmarks y rendimiento

Resultados de ejecución verificada en SQLite sobre 1.000 esquemas retenidos (enable_thinking=False, decodificación greedy):

| Categoria SQL | Tareas | Qwen3.8-27B (base) | PrismSQL-27B | Delta |
|---|---:|---:|---:|---:|
| Precision global de ejecucion | 1.000 | 79,50 % | 81,90 % | +2,40 pts |
| SQL complejo (no basico) | 459 | 68,85 % | 73,86 % | +5,01 pts |
| Media de complejidad macro (7 cat.) | 1.000 | 61,01 % | 65,03 % | +4,02 pts |
| aggregation | 224 | 67,41 % | 75,00 % | +7,59 pts |
| set operations | 7 | 28,57 % | 42,86 % | +14,29 pts |
| multiple_joins | 17 | 52,94 % | 58,82 % | +5,88 pts |
| single join | 140 | 79,29 % | 83,57 % | +4,28 pts |
| basic SQL | 541 | 88,54 % | 88,72 % | +0,18 pts |
| window functions | 22 | 40,91 % | 40,91 % | 0,00 pts |
| subqueries | 49 | 69,39 % | 65,31 % | -4,08 pts |
| Tasa de SQL limpio | 1.000 | 4,0 % | 88,5 % | +84,5 pts |
| Tokens de salida medios | 1.000 | 37,1 | 27,0 | -27 % |

Baselines verificados en el leaderboard sobre PrismSQL-Hard: GPT-OSS-120B 92,61 %, Qwen3.8-27B 91,91 %, Gemma-4-31B-IT 91,49 %, Qwen3.6-35B-A3B 90,38 %, DeepSeek-V3.2 89,68 %. Nota del autor: el conjunto de test PrismSQL-Hard comparte pipeline sintético con el split de entrenamiento (esquemas y consultas disjuntos, pero no OOD humano independiente).

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 55-56 GB (tamaño del repo 55,6 GB), por lo que requiere GPU de 80 GB o múltiples GPU.
- Cuantizaciones GGUF: Q4_K_M, Q5_K_M y Q6_K disponibles en flintglass/PrismSQL-27B-GGUF; Q4_K_M permite inferencia en GPU consumer de 24 GB (RTX 3090/4090) con margen limitado.
- GPU recomendadas: A100 80GB, H100 80GB para bfloat16; RTX 4090/3090 para cuantización Q4.
- Despliegue: transformers (dtype bfloat16, device_map="auto"), llama.cpp/Ollama con GGUF, y potencialmente vLLM o TGI (no confirmado explícitamente en la información disponible).
- Latencia y throughput: no disponibles. Se reporta una media de 27,0 tokens de salida por consulta, lo que reduce el coste de generación frente al base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision SQLite (global) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSQL-27B | 27,8B | No disponible | 81,90 % | Apache-2.0 | Hugging Face |
| Qwen3.8-27B (base) | 27,8B | No disponible | 79,50 % | Apache-2.0 | Hugging Face |
| Qwen3.6-35B-A3B | 35B (MoE) | No disponible | 90,38 % (PrismSQL-Hard) | No disponible | Hugging Face |
| DeepSeek-V3.2 | No disponible | No disponible | 89,68 % (PrismSQL-Hard) | No disponible | Hugging Face |

Nota: las cifras de PrismSQL-Hard corresponden a baselines del leaderboard reportado por el autor y no son directamente comparables con la evaluación de 1.000 esquemas de la tabla de benchmarks.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta capacidad multilingüe.
- Especializado en SQLite; el rendimiento en otros dialectos (PostgreSQL, MySQL) no está verificado.
- El conjunto de evaluación PrismSQL-Hard comparte pipeline sintético con el entrenamiento, por lo que la generalización a consultas humanas OOD no está demostrada.
- Retroceso de -4,08 pts en subqueries respecto al modelo base.
- Sin mejoras en window functions (40,91 % en ambos).
- Riesgo de alucinación en esquemas complejos o no vistos; se recomienda validar la ejecución en producción.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B.
- Capacidad multimodal heredada sin documentación específica de uso.
- Longitud de contexto no especificada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismSQL-27B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismSQL-27B-GGUF
- Modelo hermano PrismAgent-27B: https://huggingface.co/flintglass/PrismAgent-27B
- Modelo hermano PrismVerify-27B: https://huggingface.co/flintglass/PrismVerify-27B
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset flintglass/PrismSQL-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismSQL-Hard-Corpus
- Dataset gretelai/synthetic_text_to_sql: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
