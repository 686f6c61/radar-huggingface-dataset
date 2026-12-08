# flintglass/PrismSQL-4B

## Resumen

PrismSQL-4B es un modelo especializado en text-to-SQL desarrollado por Flintglass Labs, construido mediante un ajuste fino del modelo base Qwen/Qwen3.5-4B. Su proposito es convertir lenguaje natural, junto con un esquema de base de datos SQLite, en consultas SQL ejecutables, con un enfoque particular en la precision de ejecucion real sobre el motor SQLite en lugar de la similitud textual con la consulta de referencia.

El modelo tiene 4.659.865.088 parametros (aproximadamente 4,5B) y se distribuye bajo licencia Apache 2.0, lo que lo hace apto para uso comercial sin restricciones adicionales. Su principal argumento es la eficiencia: alcanza un 80,60% de precision de ejecucion en SQLite y un 71,24% en SQL complejo, superando al modelo base Qwen3.5-9B (80,00% y 68,85%) pese a tener menos de la mitad de parametros, y todo ello en un paquete cuantizado Q4_K_M de solo 2,7 GB.

La relevancia actual del modelo radica en su metodologia de entrenamiento: GRPO on-policy con verificacion de ejecucion real en SQLite (RLVR), sin destilacion de modelos propietarios ni uso de LLM-as-a-judge, y entrenado exclusivamente con datos Apache 2.0. Esto lo posiciona como una alternativa compacta y reproducible para integrar generacion de SQL en pipelines de datos, asistentes de analitica o herramientas de BI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-4B, familia qwen3_5) |
| Parametros totales | 4.659.865.088 (~4,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (2,7 GB) disponible en repo separado; pesos originales en safetensors (bf16) |
| Idiomas soportados | Ingles y multilingue (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF via llama.cpp/Ollama/LM Studio; adaptador PEFT LoRA incluido en `lora/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de la familia qwen3_5, y se ajusta mediante GRPO (Group Relative Policy Optimization) con clipping estilo PPO, dentro de un esquema de RLVR (Reinforcement Learning with Verifiable Rewards). La innovacion clave es que cada rollout de entrenamiento se ejecuta en un motor SQLite en memoria aislado contra el DDL de las tablas, y la recompensa se calcula comparando la equivalencia de conjuntos de resultados normalizados frente a la consulta de referencia. No se emplea LLM-as-a-judge ni destilacion de modelos propietarios.

Los datos de entrenamiento provienen estrictamente de conjuntos Apache 2.0: `flintglass/PrismSQL-Hard-Corpus` y/o `gretelai/synthetic_text_to_sql`. El autor advierte que el conjunto de test de PrismSQL-Hard comparte el mismo pipeline generador sintetico que el split de entrenamiento (esquemas y consultas disjuntos, pero no son datos OOD escritos por humanos), lo que conviene tener en cuenta al interpretar las cifras. El modelo tambien incluye soporte de vision (tag image-text-to-text) heredado del modelo base, aunque la model card no detalla su uso en el contexto SQL.

## Capacidades

- Generacion de consultas SQL a partir de lenguaje natural y un esquema SQLite (DDL) proporcionado.
- Razonamiento sobre esquemas relacionales, incluyendo joins simples y multiples, agregaciones, subconsultas y funciones de ventana.
- Salida orientada a ejecucion: el modelo esta entrenado para producir SQL valido y ejecutable, no solo textualmente similar.
- Soporte conversacional multi-turno (tag conversational).
- Capacidades multilingues heredadas del modelo base (la model card declara ingles y multilingue).
- Soporte de vision segun el tag image-text-to-text del modelo base (no documentado en la model card para tareas SQL).
- No se documenta soporte explicito de tool calling ni de modo thinking en la informacion disponible.

## Casos de uso

- Asistentes de analitica de datos: el modelo traduce preguntas de negocio en lenguaje natural a consultas SQLite ejecutables sobre un esquema dado, adecuado para integrarse en herramientas de BI o notebooks interactivos.
- Generacion de SQL en pipelines de datos: con un 80,60% de precision de ejecucion y un paquete Q4_K_M de 2,7 GB, puede desplegarse como microservicio de traduccion NL-a-SQL en entornos con recursos limitados.
- Automatizacion de informes: generar consultas de agregacion (promedio, ranking, agrupaciones) para informes recurrentes, donde el modelo muestra un 71,4% en tareas de agregacion.
- Educacion y formacion en SQL: servir como tutor que propone consultas correctas sobre esquemas de ejemplo y las explica, aprovechando su capacidad conversacional.
- Prototipado rapido en aplicaciones low-code: permitir a usuarios no tecnicos consultar bases de datos SQLite mediante lenguaje natural, con validacion de ejecucion antes de mostrar resultados.
- Agentes de datos multi-paso: integrar el modelo como componente de generacion de consultas dentro de un agente mayor que planifica, ejecuta y valida consultas sobre una base de datos, dado su bajo coste de inferencia y su formato compacto.
- Despliegue en el borde (edge): su tamano reducido y su cuantizacion Q4_K_M permiten ejecutarlo en dispositivos con poca memoria, como portatiles o entornos embebidos, para consultas SQL locales sin conexion.

## Benchmarks y rendimiento

Evaluacion de ejecucion en SQLite en memoria sobre 1.000 consultas (temperature=0, DDL + INSERT + SELECT con equivalencia de resultados):

| Modelo | Overall SQLite exec | SQL complejo | Macro complejidad | Single join | Multi-join | Agregacion | Subconsultas | Window fns | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-4B (base) | 78,80% | 68,41% | 61,84% | 70,0% | 58,8% | 71,0% | 71,4% | 45,5% | 31,2 |
| Qwen/Qwen3.5-9B (base) | 80,00% | 68,85% | 64,44% | 75,0% | 64,7% | 68,8% | 69,4% | 40,9% | 30,1 |
| Inkling-2-Mini (base) | 77,50% | 67,10% | 61,19% | 72,1% | 52,9% | 68,3% | 69,4% | 36,4% | 266,3 |
| flintglass/PrismSQL-4B | 80,60% | 71,24% | 63,64% | 77,9% | 64,7% | 71,4% | 73,5% | 40,9% | 28,1 |
| flintglass/Inkling-2-Mini-PrismSQL (26,4B MoE) | 81,00% | 71,68% | 66,00% | 78,6% | 58,8% | 71,4% | 71,4% | 50,0% | 113,0 |
| flintglass/PrismSQL-9B | 82,00% | 74,51% | 65,86% | 80,7% | 70,6% | 75,9% | 71,4% | 45,5% | 28,6 |

Baselines adicionales citados en `leaderboard.json` sobre PrismSQL-Hard: GPT-OSS-120B 92,61%, Qwen3.8-27B 91,91%, Gemma-4-31B-IT 91,49%, Qwen3.6-35B-A3B 90,38% y DeepSeek-V3.2 89,68% (marcados con daga en la model card, lo que sugiere alguna salvedad metodologica no detallada). No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9-10 GB en bf16 (pesos safetensors de ~9,3 GB); aproximadamente 3-4 GB con cuantizacion Q4_K_M (2,7 GB de pesos).
- GPU recomendadas: A100, H100 o L40S para despliegue en bf16 con alta concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 de instancia unica.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando Q4_K_M o cuantizaciones menores; en bf16 requiere al menos 12-16 GB de VRAM.
- Opciones de despliegue: transformers (referencia), llama.cpp, Ollama y LM Studio mediante el repo GGUF; vLLM y TGI para servir en produccion; el adaptador PEFT LoRA permite cargarlo sobre el modelo base.
- Latencia y throughput: no disponibles de forma oficial; la model card reporta una media de 28,1 tokens generados por consulta, lo que sugiere respuestas cortas y baja latencia en hardware moderno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall SQLite exec | SQL complejo | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| flintglass/PrismSQL-4B | ~4,5B | No disponible | 80,60% | 71,24% | Apache 2.0 | HF + GGUF + LoRA |
| Qwen/Qwen3.5-4B (base) | ~4B | No disponible | 78,80% | 68,41% | Apache 2.0 | HF |
| Qwen/Qwen3.5-9B (base) | ~9B | No disponible | 80,00% | 68,85% | Apache 2.0 | HF |
| flintglass/PrismSQL-9B | ~9B | No disponible | 82,00% | 74,51% | Apache 2.0 | HF |

PrismSQL-4B supera a su modelo base y al Qwen3.5-9B en precision de ejecucion con menos de la mitad de parametros, y se queda a 1,4 puntos del PrismSQL-9B a costa de un paquete mucho menor (2,7 GB en Q4_K_M frente al 9B). Frente a modelos generalistas grandes como GPT-OSS-120B o DeepSeek-V3.2, las cifras del leaderboard son superiores, pero corresponden a la evaluacion propia PrismSQL-Hard y no son directamente comparables con benchmarks publicos.

## Limitaciones y advertencias

- El conjunto de test de PrismSQL-Hard comparte el pipeline generador sintetico con el split de entrenamiento; no es un conjunto OOD escrito por humanos, por lo que las cifras pueden sobreestimar el rendimiento en dominios reales.
- El modelo esta especializado en SQLite; su comportamiento en otros dialectos (PostgreSQL, MySQL, T-SQL) no esta documentado y probablemente degrade.
- No se documenta la longitud de contexto soportada, lo que limita la planificacion de esquemas muy grandes o conversaciones largas.
- Riesgo de alucinacion en consultas complejas: el 71,24% en SQL complejo implica que aproximadamente 3 de cada 10 consultas complejas no se ejecutan correctamente; se recomienda validacion de ejecucion en produccion.
- Las capacidades de vision heredadas del modelo base no estan documentadas ni evaluadas para tareas SQL.
- No hay informacion sobre sesgos conocidos ni sobre evaluaciones de seguridad.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar la procedencia de los datos de entrenamiento (`PrismSQL-Hard-Corpus`, `gretelai/synthetic_text_to_sql`) para cumplir con las obligaciones de atribucion.
- El modelo tiene pocas descargas (68) y cero likes en el momento de la ficha, lo que indica una validacion comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismSQL-4B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismSQL-4B-GGUF
- Modelo hermano PrismSQL-9B: https://huggingface.co/flintglass/PrismSQL-9B
- Modelo hermano Inkling-2-Mini-PrismSQL: https://huggingface.co/flintglass/Inkling-2-Mini-PrismSQL
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQL-Hard-Corpus
- Dataset auxiliar: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
