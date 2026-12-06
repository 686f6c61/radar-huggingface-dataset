# flintglass/GPT-OSS-20B-PrismSQL-v2

## Resumen

GPT-OSS-20B-PrismSQL-v2 es un ajuste fino especializado en text-to-SQL del modelo `openai/gpt-oss-20b`, desarrollado por Flintglass Labs. El modelo parte de la arquitectura MoE de GPT-OSS (20.914 millones de parámetros totales, aproximadamente 3.600 millones activos) y se entrena con RLVR (Reinforcement Learning with Verifiable Rewards) mediante GRPO on-policy, usando como recompensa la ejecución real de las consultas generadas en un motor SQLite en memoria. El objetivo es resolver el problema de generar SQL ejecutable y correcto para esquemas SQLite, incluyendo consultas analíticas complejas.

La relevancia del modelo reside en su metodología de verificación: cada predicción se ejecuta contra el DDL y las filas semilla, y se valida por equivalencia de conjunto de resultados frente al SQL de referencia, sin jueces LLM. Esto produce métricas de ejecución estrictas y reproducibles. El ajuste se aplica sobre BF16 nativo (dequantizado desde MXFP4) con LoRA fusionado en atención y los 32 expertos MoE.

Con solo 3.600 millones de parámetros activos, el modelo alcanza un 90,24% de precisión de ejecución en el benchmark OOD PrismSQL-Hard y un 86,07% de media en 1.717 tareas de ejecución SQLite, lo que lo posiciona como una opción eficiente para pipelines de generación de SQL en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), base `openai/gpt-oss-20b` |
| Parametros totales | 20.914.757.184 (20,9B) |
| Parametros activos | Aproximadamente 3,6B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (15 GB), Q5_K_M (16 GB); pesos BF16 nativos (39 GB, 10 shards) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (transformers), GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de `openai/gpt-oss-20b`: 20,9B parámetros totales con aproximadamente 3,6B activos por token. Los pesos se dequantizaron de MXFP4 a BF16 nativo (39 GB en 10 shards) y se fusionaron 336 tensores LoRA en las capas de atención y en los 32 expertos MoE, sin valores NaN ni Inf. El ajuste se realiza con LoRA de rango 32 y alpha 32 durante 40 pasos, con 8 rollouts por prompt.

El entrenamiento emplea GRPO on-policy con PPO clipping y recompensa de verificación por ejecución en SQLite en memoria. El pool de entrenamiento combina los esquemas originales de PrismSQL con el conjunto analítico PrismSQL-Hard, que cubre CTEs, funciones de ventana, subconsultas correlacionadas, operaciones de conjuntos y joins multi-tabla. La verificación se basa en equivalencia de conjunto de resultados normalizado contra el SQL de referencia, con temperatura 0 y `reasoning_effort="low"`, sin LLM-as-a-judge.

## Capacidades

- Generación de SQL ejecutable para SQLite a partir de esquema y pregunta en lenguaje natural.
- Consultas analíticas complejas: subconsultas correlacionadas, agregaciones complejas, funciones de ventana, CTEs multi-paso, operaciones de conjuntos y joins múltiples.
- Modo de razonamiento configurable mediante `reasoning_effort` (el ajuste se validó con `"low"`); la model card menciona etiquetas think.
- Salida de SQL crudo ejecutable con alta tasa (99,58% en PrismSQL-Hard, 100% en la verificación GPU de 60 tareas).
- Soporte de plantilla de chat conversacional vía `apply_chat_template`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües limitadas al inglés.
- No se documentan tool calling, function calling ni capacidades de visión o audio específicas para este ajuste.

## Casos de uso

- Generación de SQL en producción para SQLite: el modelo recibe DDL y pregunta y devuelve SQL ejecutable, con una tasa de SQL crudo del 99,58% en el benchmark Hard, lo que reduce la necesidad de post-procesado.
- Asistentes de análisis de datos: integrado en una interfaz de BI, traduce preguntas de negocio a consultas analíticas con funciones de ventana y CTEs, categorías donde alcanza entre el 85% y el 96,9% de ejecución correcta.
- Automatización de informes empresariales: consultas con subconsultas correlacionadas (96,9% de precisión) para métricas que dependen de filas relacionadas, habituales en informes financieros.
- Pipelines de CI/CD para validación de SQL: el modelo puede generar consultas candidatas que se ejecutan contra una base de datos de prueba en memoria, replicando el esquema de verificación usado en su entrenamiento.
- Herramientas de migración y refactorización de consultas: dado un esquema y una consulta objetivo, el modelo puede reescribirla en SQL compatible con SQLite, útil en migraciones desde otros motores.
- Despliegue en hardware limitado: con 3,6B parámetros activos y cuantizaciones GGUF de 15-16 GB, puede ejecutarse en una GPU de consumo para tareas de generación de SQL en local.
- Educación y prototipado: servir como motor de text-to-SQL en entornos de aprendizaje donde se necesita verificar la corrección ejecutando la consulta generada.

## Benchmarks y rendimiento

Resultados de ejecución verificada en SQLite (temperatura 0, `reasoning_effort="low"`, sin LLM-as-a-judge):

| Benchmark | Tareas | Base `openai/gpt-oss-20b` | v1 | PrismSQL-v2 | Delta vs v1 | Delta vs base |
|---|---:|---:|---:|---:|---:|---:|
| Media 2 benchmarks (Orig + Hard) | 1.717 | 84,16% | 83,99% | 86,07% | +2,08 pts | +1,91 pts |
| OOD PrismSQL-Hard | 717 | 88,01% | 85,77% | 90,24% | +4,47 pts | +2,23 pts |
| Orig esquemas retenidos (global ejecución) | 1.000 | 80,30% | 82,20% | 81,90% | -0,30 pts | +1,60 pts |
| Orig media macro por complejidad (7 categorías) | 1.000 | 60,87% | 63,89% | 64,60% | +0,71 pts | +3,73 pts |

Desglose por categoría en PrismSQL-Hard (717 consultas analíticas empresariales):

| Categoría SQL | Tareas | Base | v1 | PrismSQL-v2 | Delta vs v1 |
|---|---:|---:|---:|---:|---:|
| `correlated_subqueries` | 129 | 90,70% | 86,05% | 96,90% | +10,85 pts |
| `complex_aggregation` | 118 | 87,29% | 78,81% | 88,14% | +9,33 pts |
| `window_functions` | 122 | 83,61% | 81,97% | 88,52% | +6,55 pts |
| `cte_multi_step` | 120 | 81,67% | 81,67% | 85,00% | +3,33 pts |
| `set_operations` | 68 | 91,18% | 86,76% | 88,24% | +1,48 pts |
| `multiple_joins` | 160 | 93,13% | 96,25% | 92,50% | -3,75 pts |
| Global PrismSQL-Hard | 717 | 88,01% | 85,77% | 90,24% | +4,47 pts |
| Tasa de SQL crudo ejecutable | 717 | 97,21% | 100,0% | 99,58% | — |

Verificación puntual en GPU con BF16 fusionado: 55/60 (91,67%) con 100% de SQL crudo en las primeras 60 tareas de PrismSQL-Hard.

## Requisitos de hardware

- VRAM estimada: aproximadamente 15 GB con GGUF Q4_K_M, 16 GB con Q5_K_M y 39 GB con pesos BF16 nativos (10 shards).
- GPU recomendadas: para BF16, A100 40/80 GB o H100; para cuantizaciones GGUF, RTX 4090 (24 GB) o RTX 3090 (24 GB).
- Cabe en GPU de consumo: sí, con cuantización Q4_K_M o Q5_K_M en GPUs de 24 GB o superiores.
- Opciones de despliegue: `transformers` con `device_map="auto"` (documentado en la model card), llama.cpp u Ollama para GGUF, vLLM y TGI como alternativas no documentadas explícitamente en la información disponible.
- Latencia y throughput: no disponible. El modelo usa `reasoning_effort="low"` en las evaluaciones, lo que sugiere un modo de razonamiento reducido orientado a menor latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | PrismSQL-Hard (ejecución) | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| GPT-OSS-20B-PrismSQL-v2 | 20,9B | ~3,6B | No disponible | 90,24% | Apache-2.0 | Hugging Face + GGUF |
| GPT-OSS-20B-PrismSQL (v1) | 20,9B | ~3,6B | No disponible | 85,77% | Apache-2.0 | Hugging Face |
| openai/gpt-oss-20b (base) | 20,9B | ~3,6B | No disponible | 88,01% | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos text-to-SQL comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está ajustado exclusivamente para SQLite; no se garantiza su corrección en otros dialectos SQL (PostgreSQL, MySQL, etc.).
- Idioma limitado al inglés: las preguntas en otros idiomas pueden degradar la calidad de la generación.
- La longitud de contexto no está documentada; esquemas muy grandes o consultas con muchas tablas podrían superar la ventana disponible.
- Riesgo de alucinación: aunque la tasa de SQL crudo ejecutable es alta (99,58%), un 0,42% de las salidas en PrismSQL-Hard no fue SQL ejecutable, y la precisión de ejecución global es del 90,24%.
- La categoría `multiple_joins` empeora respecto a la versión base (92,50% frente a 93,13%) y respecto a v1 (96,25%), lo que indica una regresión en joins múltiples.
- El entrenamiento se realizó con solo 40 pasos de GRPO y 8 rollouts por prompt; el ajuste es acotado y puede no generalizar a esquemas muy alejados del pool de entrenamiento.
- Aunque la licencia es Apache-2.0, conviene revisar los términos del modelo base `openai/gpt-oss-20b` para uso comercial en producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.
- La verificación GPU se limitó a 60 tareas de PrismSQL-Hard, por lo que la validación fuera de ese conjunto es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/GPT-OSS-20B-PrismSQL-v2
- GGUF verificado: https://huggingface.co/flintglass/GPT-OSS-20B-PrismSQL-v2-GGUF
- Versión anterior (v1): https://huggingface.co/flintglass/GPT-OSS-20B-PrismSQL
- Colección Flintglass Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
