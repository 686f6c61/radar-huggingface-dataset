# flintglass/Inkling-2-Mini-PrismSQL

## Resumen

Flintglass Inkling-2-Mini-PrismSQL es un modelo especializado en text-to-SQL desarrollado por Flintglass Labs a partir del modelo base thinkingmachines/Inkling-2-Mini. Se trata de un transformer con arquitectura MoE (mezcla de expertos) de tipo "looped-transformer" con 26.388.641.280 parámetros totales, ajustado mediante GRPO on-policy con verificación de ejecución real en SQLite. Su propósito es convertir lenguaje natural e instrucciones sobre esquemas de bases de datos en consultas SQL válidas, con énfasis en precisión de ejecución más que en similitud textual.

El modelo resuelve el problema de la generación de SQL fiable en entornos de producción: cada rollout de entrenamiento se ejecuta en un motor SQLite en memoria y se compara por equivalencia de conjuntos de resultados normalizados contra la consulta de referencia, sin uso de LLM-as-a-judge ni destilación de datos propietarios. Según la model card, alcanza un 81,00% de exactitud de ejecución global en su benchmark PrismSQL-Hard (1.000 consultas) y reduce los tokens de salida un 58% (de 266 a 113) respecto al modelo base, lo que lo hace relevante para pipelines donde el coste por consulta y la latencia importan.

La relevancia actual radica en su licencia Apache-2.0, su naturaleza de especialista ligero dentro de la familia PrismSQL y la disponibilidad de cuantizaciones GGUF y un adaptador LoRA independiente, lo que facilita su despliegue tanto en infraestructura de servidor como en entornos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE looped-transformer (familia Inkling-2) |
| Parametros totales | 26.388.641.280 (26,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (repositorio separado Inkling-2-Mini-PrismSQL-GGUF); cuantizaciones adicionales no disponibles |
| Idiomas soportados | en, multilingual (segun etiquetas de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio aparte; adaptador PEFT LoRA en carpeta lora/ |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, un transformer con mezcla de expertos y mecanismo de bucle (looped-transformer), y se especializa mediante un ajuste fino con GRPO (Group Relative Policy Optimization) con recorte PPO, dentro del paradigma RLVR (Reinforcement Learning with Verifiable Rewards). La innovación central del entrenamiento es que cada rollout se ejecuta en un motor SQLite en memoria aislado contra el DDL de las tablas, y la recompensa se calcula por equivalencia de conjuntos de resultados normalizados frente a la consulta de referencia. No se emplea LLM-as-a-judge ni destilación de modelos propietarios.

Los datos de entrenamiento son estrictamente Apache-2.0, procedentes de flintglass/PrismSQL-Hard-Corpus y/o gretelai/synthetic_text_to_sql. La model card advierte que el conjunto de test PrismSQL-Hard comparte el mismo pipeline generador sintético que el split de entrenamiento (esquemas y consultas disjuntos, pero no OOD de autoría humana independiente), lo que condiciona la interpretación de los resultados. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni detalles sobre la inicialización de los expertos.

## Capacidades

- Generación de consultas SQL a partir de lenguaje natural y de un esquema DDL proporcionado, con salida restringida a la consulta.
- Especialización en SQLite, incluyendo joins simples y múltiples, agregaciones, subconsultas y funciones de ventana.
- Ejecución verificada: el modelo está optimizado para producir SQL que se ejecuta correctamente, no solo que se parece al de referencia.
- Generación de texto y conversación multi-turno (pipeline text-generation, etiqueta conversational).
- Soporte multilingüe según las etiquetas de la model card (en y multilingual); el grado real de cobertura por idioma no está detallado.
- Capacidad image-text-to-text heredada del pipeline declarado en los tags de Hugging Face; no se documenta su alcance en la model card.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Asistentes de analítica de datos: el modelo traduce preguntas de negocio en SQL ejecutable sobre esquemas SQLite, lo que permite a usuarios no técnicos consultar datos sin escribir código y con salidas de pocos tokens (113 de media), reduciendo coste por consulta.
- Generación de SQL en pipelines de CI/CD: al producir consultas verificadas por ejecución, puede integrarse en flujos de validación automática de migraciones o de informes recurrentes, comparando resultados contra referencias.
- Herramientas de BI y cuadros de mando: la especialización en funciones de ventana (50,0% de acierto en la categoría, +13,6 puntos sobre la base) lo hace adecuado para consultas analíticas con rankings y particiones.
- Enriquecimiento de agentes de datos: puede actuar como componente text-to-SQL dentro de un agente mayor que reciba el esquema de la base de datos y devuelva la consulta para su ejecución posterior.
- Educación y formación en SQL: sirve como generador de ejemplos de consultas sobre esquemas docentes, con la ventaja de que las salidas son ejecutables y verificables.
- Prototipado local con GGUF: gracias a las cuantizaciones GGUF y al adaptador LoRA, puede desplegarse en entornos con recursos limitados para pruebas de concepto de asistentes SQL sin depender de la nube.
- Automatización de informes sobre bases SQLite embebidas: aplicaciones de escritorio o móviles que usan SQLite pueden incorporar el modelo para generar consultas bajo demanda con latencia contenida.

## Benchmarks y rendimiento

Evaluación de ejecución en SQLite en vivo sobre 1.000 consultas (temperatura 0, DDL + INSERT + SELECT con equivalencia de resultados). Datos de la model card:

| Modelo | Overall SQLite Exec | Complex SQL | Macro Complexity | Single Join | Multi-Join | Aggregation | Subqueries | Window Fns | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-4B (Base) | 78,80% | 68,41% | 61,84% | 70,0% | 58,8% | 71,0% | 71,4% | 45,5% | 31,2 |
| Qwen/Qwen3.5-9B (Base) | 80,00% | 68,85% | 64,44% | 75,0% | 64,7% | 68,8% | 69,4% | 40,9% | 30,1 |
| Inkling-2-Mini (Base) | 77,50% | 67,10% | 61,19% | 72,1% | 52,9% | 68,3% | 69,4% | 36,4% | 266,3 |
| flintglass/PrismSQL-4B (4,5B) | 80,60% | 71,24% | 63,64% | 77,9% | 64,7% | 71,4% | 73,5% | 40,9% | 28,1 |
| flintglass/Inkling-2-Mini-PrismSQL (26,4B MoE) | 81,00% | 71,68% | 66,00% | 78,6% | 58,8% | 71,4% | 71,4% | 50,0% | 113,0 |
| flintglass/PrismSQL-9B (9B) | 82,00% | 74,51% | 65,86% | 80,7% | 70,6% | 75,9% | 71,4% | 45,5% | 28,6 |

La model card también cita baselines verificados en leaderboard.json sobre PrismSQL-Hard: GPT-OSS-120B 92,61%, Qwen3.8-27B 91,91%, Gemma-4-31B-IT 91,49%, Qwen3.6-35B-A3B 90,38% y DeepSeek-V3.2 89,68%. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 52,8 GB solo para pesos (26,4B × 2 bytes), más overhead de activaciones y caché KV; se recomienda al menos 80 GB para margen.
- Cuantización GGUF: el repositorio GGUF permite reducir el requisito; en Q4 el peso ronda los 14-16 GB, aunque no se detallan los niveles exactos en la información disponible.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para bf16; en consumer GPU, una RTX 4090 (24 GB) solo es viable con cuantizaciones GGUF agresivas o con el adaptador LoRA sobre el modelo base cuantizado.
- Cabe en consumer GPU: probablemente en Q4/Q5 GGUF en GPUs de 16-24 GB, aunque el dato de VRAM exacto no está publicado.
- Opciones de despliegue: transformers (código de ejemplo incluido), llama.cpp, Ollama y LM Studio mediante GGUF; vLLM y TGI no se documentan explícitamente en la información disponible.
- Latencia y throughput: no disponibles; la reducción del 58% en tokens de salida (266 a 113) sugiere una mejora significativa frente al base, pero no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Overall SQLite Exec | Macro Complexity | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Inkling-2-Mini-PrismSQL | 26,4B MoE | no disponible | 81,00% | 66,00% | Apache-2.0 | HF (safetensors, GGUF, LoRA) |
| PrismSQL-9B | 9B | no disponible | 82,00% | 65,86% | Apache-2.0 | HF |
| PrismSQL-4B | 4,5B | no disponible | 80,60% | 63,64% | Apache-2.0 | HF |
| Qwen3.5-9B (Base) | 9B | no disponible | 80,00% | 64,44% | no disponible | HF |

Dentro de la propia familia PrismSQL, el modelo de 9B obtiene mejor exactitud global (82,00%) y mejor macro complejidad en joins, mientras que Inkling-2-Mini-PrismSQL destaca en funciones de ventana (50,0%) y su ventaja principal es el menor número de tokens de salida. La comparación con modelos de mayor tamaño (GPT-OSS-120B, DeepSeek-V3.2) muestra que estos superan al modelo en exactitud, aunque no se dispone de datos de tokens ni de contexto para una comparación completa.

## Limitaciones y advertencias

- La evaluación se realizó sobre PrismSQL-Hard, cuyo conjunto de test comparte el mismo pipeline generador sintético que el split de entrenamiento (esquemas y consultas disjuntos, pero no OOD de autoría humana independiente); los resultados pueden no generalizar a consultas reales.
- Especialización estrecha en SQLite: el rendimiento en otros dialectos (PostgreSQL, MySQL, T-SQL) no está documentado y probablemente sea inferior.
- Riesgo de alucinación de tablas, columnas o funciones no presentes en el esquema; el prompt debe incluir el DDL completo y validarse la consulta antes de ejecutarla en producción.
- No se documentan sesgos conocidos, pero al entrenarse sobre datos sintéticos puede heredar limitaciones de cobertura de esquemas y patrones de consulta poco comunes.
- Cobertura idiomática real no verificada: aunque la model card declara multilingüe, no se aportan métricas por idioma.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base thinkingmachines/Inkling-2-Mini y de los datasets empleados.
- El modelo tiene 57 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es muy limitada.
- No se documenta la longitud de contexto, lo que impide garantizar el manejo de esquemas de base de datos muy extensos.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/flintglass/Inkling-2-Mini-PrismSQL
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismSQL-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- PrismSQL-9B: https://huggingface.co/flintglass/PrismSQL-9B
- PrismSQL-4B: https://huggingface.co/flintglass/PrismSQL-4B
- Dataset PrismSQL-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismSQL-Hard-Corpus
- Dataset synthetic_text_to_sql: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
