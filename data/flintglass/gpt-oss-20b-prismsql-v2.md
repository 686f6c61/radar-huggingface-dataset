# flintglass/GPT-OSS-20B-PrismSQL-v2

## Resumen

GPT-OSS-20B-PrismSQL-v2 es un ajuste fino del modelo abierto de OpenAI `openai/gpt-oss-20b`, desarrollado por Flintglass Labs y especializado en generación de SQL para SQLite (text-to-SQL). Parte de una arquitectura Mixture of Experts (MoE) de 21.000 millones de parámetros totales con solo 3.600 millones activos por token, lo que permite ejecutar un modelo de esta escala con un coste computacional por inferencia comparable al de un modelo denso de ~3,6B. El modelo se distribuye bajo licencia Apache-2.0 y está publicado en formato safetensors BF16 (41,9 GB de repositorio), con variantes GGUF verificadas por el autor.

El problema que aborda es la traducción fiable de preguntas en lenguaje natural y esquemas de bases de datos a consultas SQL ejecutables, con especial énfasis en consultas analíticas complejas: subconsultas correlacionadas, funciones de ventana, CTEs encadenadas, operaciones de conjuntos y joins múltiples. El ajuste se realizó mediante RLVR (Reinforcement Learning with Verifiable Rewards) con GRPO on-policy y un verificador de ejecución real en SQLite en memoria, de modo que la recompensa mide equivalencia de conjuntos de resultados contra el SQL de referencia y no similitud textual.

Su relevancia actual radica en el rendimiento reportado por el autor: 90,24% de precisión de ejecución en el benchmark out-of-distribution `PrismSQL-Hard` (717 tareas) y 86,07% de media en dos benchmarks con 1.717 tareas ejecutadas en SQLite, con una tasa de SQL ejecutable en bruto del 99,58%. Son cifras que el autor sitúa por encima de modelos mucho mayores en la misma prueba, aunque conviene leerlas con las cautelas metodológicas que se detallan en la sección de limitaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), base `openai/gpt-oss-20b` |
| Parámetros totales | 20.914.757.184 (~21B) |
| Parámetros activos | ~3,6B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 nativo en el modelo base; BF16 (pesos publicados); GGUF Q4_K_M (15 GB) y Q5_K_M (16 GB) verificados por el autor |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 10 shards, ~39 GB); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del GPT-OSS-20B de OpenAI: 21B parámetros totales con enrutamiento a expertos que activa aproximadamente 3,6B por token. El autor indica que los pesos se dequantizaron limpiamente de MXFP4 a BF16 nativo, con 336/336 tensores LoRA fusionados sobre atención y los 32 expertos MoE, sin valores NaN ni Inf. Esta conversión permite ejecutar el modelo con `transformers` en BF16 y facilita el despliegue en GPUs con soporte estándar, a cambio de un footprint de pesos notablemente mayor que la versión MXFP4 original.

El ajuste se realizó con PPO-Clipped GRPO puramente on-policy, con rango y alpha de 32, 40 pasos y K=8 rollouts por prompt. La innovación clave es el esquema de recompensa RLVR: cada predicción se ejecuta en un motor SQLite en memoria aislado contra el DDL y las filas semilla, y se verifica por equivalencia normalizada del conjunto de resultados frente al SQL de referencia, sin jueces LLM. El corpus de entrenamiento combina los esquemas originales de PrismSQL y un pool analítico propio (`PrismSQL-Hard`) que cubre CTEs, funciones de ventana, subconsultas correlacionadas, operaciones de conjuntos y joins multi-tabla. El autor declara entrenamiento exclusivo sobre datasets Apache-2.0 (`flintglass/PrismSQL-Hard-Corpus` y `gretelai/synthetic_text_to_sql`).

## Capacidades

- Generación de SQL ejecutable para SQLite a partir de esquema DDL y pregunta en lenguaje natural, con salida restringida a la consulta (sin explicaciones) si se usa el prompt de sistema recomendado.
- Consultas analíticas complejas: subconsultas correlacionadas, funciones de ventana, CTEs multi-paso, operaciones de conjuntos y joins múltiples.
- Razonamiento de ejecución verificado: el entrenamiento con verificador real reduce la tasa de SQL sintácticamente inválido (99,58% de SQL ejecutable en bruto en `PrismSQL-Hard`).
- Modo de razonamiento configurable mediante el parámetro `reasoning_effort` del chat template (el autor evalúa con `"low"`).
- Generación de texto general y conversación, heredadas del modelo base GPT-OSS-20B.
- Capacidades multilingües: limitadas al inglés según la model card.
- Soporte de tool calling / function calling: no documentado específicamente para este ajuste (el modelo base lo soporta; el ajuste no lo declara).
- Capacidades de agente multi-paso: no documentadas como tales; el foco es la generación de una consulta por turno.

## Casos de uso

- Asistentes de análisis de datos sobre SQLite: el modelo traduce preguntas de negocio a consultas ejecutables contra una base de datos SQLite embebida, lo que encaja en aplicaciones de escritorio, móviles o herramientas internas que usan SQLite como motor.
- Generación de informes analíticos: consultas con funciones de ventana y CTEs para calcular acumulados, rankings y participaciones porcentuales, un caso donde el autor reporta 88,52% en `window_functions` y 96,90% en `correlated_subqueries`.
- Integración en pipelines de BI y ETL: dado un esquema, el modelo produce la consulta de extracción o transformación, y el verificador de ejecución del entrenamiento se traduce en una menor tasa de fallos en producción.
- Herramientas de desarrollo y autocompletado SQL: generación de consultas a partir de descripciones en lenguaje natural dentro de IDEs o notebooks, con salida limpia y directamente ejecutable.
- Automatización de QA de datos: generación de consultas de validación y comprobación sobre esquemas de test, aprovechando la capacidad de manejar joins múltiples y operaciones de conjuntos.
- Despliegue en hardware modesto: con solo 3,6B parámetros activos y GGUF Q4_K_M de 15 GB, puede ejecutarse en una única GPU de consumo para servir text-to-SQL en local sin depender de APIs externas.
- Educación y prototipado: generación de ejemplos de SQL analítico a partir de esquemas didácticos, útil para materiales de formación en bases de datos.

## Benchmarks y rendimiento

Resultados reportados por el autor, con ejecución real en SQLite en memoria, `temperature=0`, `reasoning_effort="low"` y verificación por equivalencia de conjuntos de resultados:

| Suite | Tareas | Base `gpt-oss-20b` | v1 | v2 |
|---|---:|---:|---:|---:|
| Media 2 benchmarks (Orig + Hard) | 1.717 | 84,16% | 83,99% | 86,07% |
| OOD `PrismSQL-Hard` | 717 | 88,01% | 85,77% | 90,24% |
| Orig held-out (ejecución global) | 1.000 | 80,30% | 82,20% | 81,90% |
| Orig macro complejidad (7 categorías) | 1.000 | 60,87% | 63,89% | 64,60% |

Desglose por categoría en `PrismSQL-Hard` (v2): subconsultas correlacionadas 96,90%, agregación compleja 88,14%, funciones de ventana 88,52%, CTEs multi-paso 85,00%, operaciones de conjuntos 88,24%, joins múltiples 92,50%. Tasa de SQL ejecutable en bruto: 99,58%. Verificación puntual en GPU sobre las primeras 60 tareas de `PrismSQL-Hard`: 55/60 (91,67%) con 100% de SQL ejecutable.

Baselines de referencia citados por el autor en `PrismSQL-Hard` (verificados en `leaderboard.json` según la model card): GPT-OSS-120B 92,61%, Qwen3.8-27B 91,91%, Gemma-4-31B-IT 91,49%, Qwen3.6-35B-A3B 90,38%, DeepSeek-V3.2 89,68%.

## Requisitos de hardware

- Pesos BF16 publicados: ~39 GB en 10 shards; el repositorio completo ocupa 41,9 GB. Para inferencia en BF16 se necesita una GPU con al menos ~40-48 GB de VRAM (A100 80GB, H100 80GB, L40S 48GB) o descarga por capas con `device_map="auto"`.
- GGUF Q4_K_M (15 GB): cabe en GPUs de consumo con 16 GB de VRAM (RTX 4060 Ti 16GB, RTX 4070 Ti Super, RTX 4080) o en 24 GB (RTX 4090, RTX 3090) con margen para contexto.
- GGUF Q5_K_M (16 GB): requiere 24 GB de VRAM para contexto cómodo; en 16 GB puede requerir offload parcial a CPU.
- Despliegue: `transformers` (soporte nativo del chat template y `reasoning_effort`), llama.cpp / Ollama con los GGUF verificados, y servidores compatibles con la API de OpenAI (el tag `endpoints_compatible` sugiere compatibilidad con endpoints estándar). vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles. La arquitectura MoE con 3,6B activos reduce el coste por token frente a un denso de 21B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | `PrismSQL-Hard` | Licencia |
|---|---|---:|---|---:|---|
| GPT-OSS-20B-PrismSQL-v2 | 21B | 3,6B | no disponible | 90,24% | Apache-2.0 |
| GPT-OSS-120B (base) | 120B | no disponible | no disponible | 92,61% | Apache-2.0 |
| Qwen3.8-27B | 27B | denso | no disponible | 91,91% | no disponible |
| Gemma-4-31B-IT | 31B | denso | no disponible | 91,49% | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | no disponible | 89,68% | no disponible |

La comparación se limita al benchmark del propio autor; no hay datos independientes que permitan contrastar estos resultados con otros benchmarks de text-to-SQL como Spider o BIRD.

## Limitaciones y advertencias

- Sesgo de evaluación: el autor reconoce que las consultas de test de `PrismSQL-Hard` comparten el mismo pipeline de generación sintética que el split de entrenamiento (esquemas y consultas disjuntos, pero no out-of-distribution humano). Los resultados pueden sobreestimar el rendimiento en SQL real escrito por personas.
- Especialización estrecha: el ajuste está orientado a SQLite y a la tarea text-to-SQL; el rendimiento en otros dialectos (PostgreSQL, MySQL, T-SQL) no está documentado y probablemente sea inferior.
- Idioma: la model card declara únicamente inglés; el rendimiento en castellano no está evaluado.
- Regresión en joins múltiples: en `PrismSQL-Hard`, v2 baja de 96,25% a 92,50% frente a v1 en la categoría `multiple_joins`, y en el conjunto Orig held-out cae 0,30 puntos frente a v1. El ajuste no mejora de forma monótona en todas las categorías.
- Riesgo de alucinación de esquema: como cualquier modelo text-to-SQL, puede inventar columnas o tablas no presentes en el DDL; se recomienda validar la consulta contra el esquema antes de ejecutarla en producción.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base GPT-OSS-20B de OpenAI debe revisarse por si incorpora condiciones adicionales de uso aceptable.
- Tamaño del repositorio: 41,9 GB en BF16 frente a la versión MXFP4 original; para despliegues con VRAM limitada conviene usar los GGUF.
- Divulgación responsable: al ser un modelo de generación de SQL, debe limitarse el acceso a bases de datos de producción mediante permisos de solo lectura y validación de consultas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/GPT-OSS-20B-PrismSQL-v2
- Versión anterior (v1): https://huggingface.co/flintglass/GPT-OSS-20B-PrismSQL
- GGUF verificados: https://huggingface.co/flintglass/GPT-OSS-20B-PrismSQL-v2-GGUF
- Colección Flintglass Prism Open Agent and RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento: `flintglass/PrismSQL-Hard-Corpus` (referenciado en la model card; no se proporciona URL directa)
- Dataset complementario: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
