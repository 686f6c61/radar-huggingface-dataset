# flintglass/PrismSQL-9B-v2

## Resumen

PrismSQL-9B-v2 es un modelo de generación de texto especializado en text-to-SQL desarrollado por Flintglass Labs. Se construye mediante un ajuste fino del modelo base Qwen/Qwen3.5-9B (arquitectura transformer densa de la familia Qwen3.5) utilizando GRPO on-policy con verificación de ejecución real contra SQLite (RLVR, Reinforcement Learning with Verifiable Rewards). El objetivo es traducir esquemas de bases de datos y preguntas en lenguaje natural a consultas SQL ejecutables, con especial énfasis en consultas analíticas complejas sobre SQLite.

El modelo cuenta con 8.953.803.264 parámetros totales (aproximadamente 9B) y se distribuye en formato safetensors bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales. Su relevancia radica en que mejora al modelo base en las dos suites de evaluación held-out publicadas: +2,70 puntos en el test general de 1.000 consultas y +7,40 puntos en la categoría Complex Hard SQL, manteniendo una salida concisa (30 tokens de media) y un 100% de SQL crudo ejecutable en el benchmark OOD.

La especialización es estrecha: no es un modelo de propósito general, sino una herramienta de generación de SQL para analítica sobre SQLite, con soporte declarado únicamente en inglés. Está pensado para integrarse en pipelines de datos, asistentes de BI o herramientas de consulta conversacional sobre bases de datos relacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q5_K_M, Q6_K, Q8_0 (repo separado); bfloat16 en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en `flintglass/PrismSQL-9B-v2-GGUF` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de la familia Qwen3.5, y se especializa mediante entrenamiento por refuerzo on-policy con GRPO (Group Relative Policy Optimization) y recompensas verificables por ejecución (RLVR). La señal de recompensa se obtiene ejecutando la consulta generada contra una base de datos SQLite real y comprobando la corrección del resultado, lo que alinea directamente el objetivo de entrenamiento con la métrica de evaluación (execution accuracy).

El pool de entrenamiento combina el conjunto original de PrismSQL con el nuevo corpus `flintglass/PrismSQL-Hard-Corpus`, compuesto por 4.843 consultas analíticas multi-tabla verificadas por dos modelos. El ajuste se centra en consultas con joins, agregaciones, subconsultas, operaciones de conjuntos, CTEs y funciones de ventana. No se detalla en la información disponible el número total de tokens de entrenamiento ni la composición completa del dataset más allá de estas cifras.

## Capacidades

- Generación de consultas SQL ejecutables para SQLite a partir de un esquema y una pregunta en lenguaje natural.
- Consultas analíticas complejas: joins simples y múltiples, agregaciones, subconsultas correlacionadas, operaciones de conjuntos, CTEs multi-paso y funciones de ventana.
- Salida concisa orientada a SQL puro (media de 30 tokens), con 100% de SQL crudo ejecutable en el benchmark OOD.
- Modo conversacional mediante plantilla de chat; soporta desactivación del modo de razonamiento (`enable_thinking=False` en la plantilla).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y despliegue en vLLM y transformers.
- Capacidades multilingües limitadas al inglés.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión o audio.

## Casos de uso

- Asistentes de BI conversacional: el modelo traduce preguntas de negocio en lenguaje natural a SQL ejecutable sobre SQLite, permitiendo que usuarios no técnicos consulten datos sin escribir SQL, gracias a su alta precisión en agregaciones y joins.
- Generación de informes analíticos automatizados: dado un esquema y una pregunta sobre métricas (ventas por región, ranking de clientes), produce consultas con funciones de ventana y CTEs listas para ejecutar en pipelines de reporting.
- Integración en herramientas de data exploration: se puede incrustar en un IDE de datos o notebook para sugerir consultas a partir de descripciones, aprovechando su salida concisa y su 100% de SQL ejecutable.
- Automatización de ETL y validación de datos: genera consultas de comprobación sobre SQLite para detectar anomalías o resumir tablas, con bajo coste de tokens por consulta.
- Chatbots de soporte a analistas: como componente de un asistente interno que responde preguntas sobre bases de datos SQLite, con contexto de esquema en el prompt de sistema.
- Prototipado rápido de aplicaciones data-centric: al ser Apache-2.0 y caber en cuantizaciones GGUF, permite desplegar un generador de SQL local en entornos con recursos limitados o requisitos de privacidad.
- Educación y formación en SQL: sirve como generador de ejemplos de consultas complejas (window functions, subconsultas) para materiales didácticos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 1.717 consultas Live-SQLite verificadas por ejecución.

PrismSQL Live-SQLite Test (1.000 consultas):

| Modelo | Overall Exec Acc | Complex Hard SQL | Single Join | Multi-Join | Aggregation | Subqueries | Window Funcs | Avg Tok |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-9B (base) | 80,00% | 68,85% | 75,0% | 64,7% | 68,8% | 69,4% | 40,9% | 30,1 |
| flintglass/PrismSQL-9B (v1) | 82,00% | 74,51% | 80,7% | 70,6% | 75,9% | 71,4% | 45,5% | 28,6 |
| PrismSQL-9B-v2 | 82,70% | 76,25% | 85,0% | 70,6% | 76,8% | 73,5% | 45,5% | 30,0 |

OOD PrismSQL-Hard (717 consultas multi-tabla):

| Modelo | Overall Exec Acc | Multiple Joins | Set Ops | Complex Agg | Correlated Subqueries | Multi-Step CTEs | Window Funcs | Raw SQL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-9B (base) | 74,62% | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| PrismSQL-9B-v2 | 77,68% | 86,25% | 82,35% | 76,27% | 75,19% | 74,17% | 71,31% | 100,0% |

El autor indica que v2 supera también a PrismSQL-8B (82,40%) y PrismSQL-27B en el test general. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 18 GB para los pesos (repo de 17,9 GB), más overhead de activaciones y KV cache.
- Cuantizaciones GGUF: Q4_K_M en torno a 5-6 GB, Q5_K_M en torno a 6-7 GB, Q6_K en torno a 7-8 GB, Q8_0 en torno a 9-10 GB (estimaciones según tamaño de parámetros; no confirmadas en la información disponible).
- GPU recomendadas: A100 40/80 GB, H100 para bfloat16 en producción; RTX 4090 (24 GB) suficiente para bfloat16 ajustado o cuantizaciones Q8_0.
- Cabe en GPU de consumo: sí, en cuantizaciones GGUF Q4_K_M a Q8_0 en GPUs de 8-12 GB o superiores; en bfloat16 requiere 24 GB o más.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), vLLM, llama.cpp, Ollama y LM Studio (a través del repo GGUF).
- Latencia y throughput: no disponibles en la información proporcionada; la salida media de 30 tokens por consulta sugiere tiempos de generación cortos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exec Acc (Live-SQLite) | Complex Hard SQL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PrismSQL-9B-v2 | ~9B | no disponible | 82,70% | 76,25% | Apache-2.0 | HF (safetensors + GGUF) |
| PrismSQL-9B (v1) | ~9B | no disponible | 82,00% | 74,51% | Apache-2.0 (según repo) | HF |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | 80,00% | 68,85% | según modelo base | HF |
| PrismSQL-8B | ~8B | no disponible | 82,40% | no disponible | no disponible | HF |
| PrismSQL-27B | ~27B | no disponible | inferior a 82,70% (según autor) | no disponible | no disponible | HF |

Los datos de PrismSQL-8B y PrismSQL-27B provienen únicamente de las afirmaciones del autor en la model card; no se dispone de sus fichas técnicas en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: está entrenado para text-to-SQL sobre SQLite; su rendimiento en otros dialectos (PostgreSQL, MySQL, BigQuery) no está documentado y probablemente sea inferior.
- Idioma: solo se declara soporte en inglés; las preguntas en castellano pueden degradar la precisión.
- Sesgos: no se documentan análisis de sesgos; al derivar de Qwen3.5-9B puede heredar sesgos del modelo base y de los datos de entrenamiento.
- Alucinación: aunque el entrenamiento verifica ejecución, el modelo puede generar SQL sintácticamente válido pero semánticamente incorrecto ante esquemas ambiguos o preguntas mal formuladas; se recomienda validación en producción.
- Contexto: la longitud de contexto no está publicada; esquemas de bases de datos muy grandes podrían exceder la ventana útil.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B de las que deriva.
- Madurez: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, y fue publicado recientemente; no hay validación independiente de los benchmarks reportados por el autor.
- En producción, conviene ejecutar las consultas generadas en un entorno aislado con permisos de solo lectura para evitar operaciones destructivas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismSQL-9B-v2
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismSQL-9B-v2-GGUF
- Dataset PrismSQL-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismSQL-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de PrismSQL-9B (v1): https://huggingface.co/flintglass/PrismSQL-9B
- No se han encontrado papers, blogs o demos adicionales en la información proporcionada.
