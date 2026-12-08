# flintglass/PrismSQL-9B-v2

## Resumen

PrismSQL-9B-v2 es un modelo de generación de texto especializado en text-to-SQL desarrollado por Flintglass Labs, un fine-tune del modelo base Qwen/Qwen3.5-9B. Su propósito es convertir esquemas de bases de datos SQLite y preguntas en lenguaje natural en consultas SQL ejecutables, con especial énfasis en consultas analíticas complejas (joins múltiples, agregaciones, subconsultas correlacionadas, CTEs y funciones de ventana). El modelo se entrenó mediante GRPO on-policy con verificación de ejecución real sobre SQLite (RLVR), lo que significa que las recompensas se basan en si la consulta generada se ejecuta y devuelve el resultado correcto, no en similitud textual.

Con 8.953.803.264 parámetros (aproximadamente 9B), el modelo se posiciona como una alternativa de tamaño medio que, según la model card, supera a modelos mucho mayores en la tarea específica de text-to-SQL sobre SQLite. La versión v2 incorpora un nuevo corpus de entrenamiento (PrismSQL-Hard-Corpus, con 4.843 consultas analíticas multi-tabla verificadas por doble modelo) y mejora los resultados de la v1 en todas las métricas reportadas, incluyendo un incremento de 7,40 puntos en consultas complejas.

La relevancia actual del modelo radica en su enfoque de evaluación por ejecución real (live-SQLite execution accuracy) y en su licencia Apache-2.0, que permite uso comercial sin restricciones. Además, se distribuyen cuantizaciones GGUF para despliegue en llama.cpp, Ollama y LM Studio, lo que facilita su uso en entornos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5; tag `qwen3_5_text`) |
| Parámetros totales | 8.953.803.264 (aproximadamente 9B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF: Q4_K_M, Q5_K_M, Q6_K, Q8_0 (verificados con llama-cli); pesos originales en bfloat16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF (llama.cpp/Ollama/LM Studio) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer decoder-only de la familia Qwen3.5. Sobre esa base, Flintglass aplica un entrenamiento de refuerzo on-policy con GRPO (Group Relative Policy Optimization) y verificación por ejecución real en SQLite (RLVR, Reinforcement Learning with Verifiable Rewards). La recompensa se deriva de la ejecución efectiva de la consulta generada contra la base de datos, lo que alinea el entrenamiento con la métrica de exactitud de ejecución en lugar de con la coincidencia textual con una referencia.

El pool de entrenamiento combina el conjunto original de PrismSQL con el nuevo flintglass/PrismSQL-Hard-Corpus, compuesto por 4.843 consultas analíticas multi-tabla verificadas por dos modelos. Todos los datos de entrenamiento son de licencia Apache-2.0 (PrismSQL-Hard-Corpus y/o gretelai/synthetic_text_to_sql). La model card advierte que el conjunto de test PrismSQL-Hard comparte el mismo pipeline generador sintético que el split de entrenamiento (esquemas y consultas disjuntos, pero no es un conjunto OOD redactado por humanos). No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de estas fuentes.

Como innovación destacable, el modelo genera consultas SQL muy concisas (30,0 tokens de media) manteniendo alta exactitud, y produce SQL 100% ejecutable en el benchmark PrismSQL-Hard (raw executable SQL del 100,0%). La model card menciona el uso de `enable_thinking=False` en la plantilla de chat, lo que sugiere soporte de un modo de razonamiento opcional (etiquetas think) heredado de la familia Qwen3.5.

## Capacidades

- Generación de consultas SQLite ejecutables a partir de esquema y pregunta en lenguaje natural.
- Manejo de consultas analíticas complejas: joins simples y múltiples, agregaciones, subconsultas (incluidas correlacionadas), CTEs multi-paso, operaciones de conjuntos (set ops) y funciones de ventana.
- Salida concisa: aproximadamente 30 tokens por consulta, con instrucción de sistema para emitir solo SQL sin explicaciones.
- Formato conversacional mediante plantilla de chat (roles system/user/assistant).
- Soporte de modo de razonamiento opcional (etiquetas think) heredado del modelo base, desactivable con `enable_thinking=False`.
- Capacidades multilingües: limitadas al inglés según la model card (idioma declarado: en).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el modelo está orientado a generación de una única consulta por turno.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistentes de analytics conversacional: el modelo traduce preguntas de negocio en lenguaje natural a SQLite sobre esquemas dados, permitiendo a usuarios no técnicos consultar bases de datos analíticas sin escribir SQL. Su alta exactitud en agregaciones (76,8%) y joins simples (85,0%) lo hace adecuado para dashboards interactivos.
- Generación de SQL en pipelines de BI: integración en herramientas de business intelligence que reciben una pregunta y un esquema y necesitan una consulta ejecutable; la salida concisa (30 tokens) reduce latencia y coste de inferencia en comparación con modelos que generan explicaciones largas.
- Automatización de informes periódicos: generación de consultas con CTEs multi-paso y funciones de ventana para calcular rankings, totales acumulados o comparativas por región, un patrón habitual en informes financieros y de ventas.
- Enriquecimiento de aplicaciones de consulta sobre SQLite embebido: aplicaciones de escritorio o móviles que usan SQLite como motor local pueden emplear el modelo (en cuantización GGUF Q4_K_M o Q5_K_M) para ofrecer búsqueda en lenguaje natural sobre datos locales sin depender de la nube.
- Evaluación y test de esquemas: el modelo puede generar consultas de validación sobre un esquema para comprobar que las tablas, columnas y relaciones están correctamente definidas, útil en tareas de migración o QA de bases de datos.
- Educación y formación en SQL: como generador de consultas de referencia para ejercicios, con la ventaja de que las consultas son ejecutables y cubren patrones avanzados (subconsultas correlacionadas, set ops) que los estudiantes pueden estudiar y ejecutar.
- Prototipado rápido de agentes de datos: al ser un modelo de 9B con licencia Apache-2.0 y cuantizaciones GGUF, puede desplegarse en una sola GPU consumer para prototipar pipelines de text-to-SQL antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 1.717 consultas verificadas por ejecución en SQLite.

PrismSQL Live-SQLite Test (1.000 consultas):

| Modelo | Exactitud global | SQL complejo difícil | Join simple | Multi-join | Agregación | Subconsultas | Funciones ventana | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-9B (base) | 80,00% | 68,85% | 75,0% | 64,7% | 68,8% | 69,4% | 40,9% | 30,1 |
| flintglass/PrismSQL-9B (v1) | 82,00% | 74,51% | 80,7% | 70,6% | 75,9% | 71,4% | 45,5% | 28,6 |
| flintglass/PrismSQL-9B-v2 | 82,70% | 76,25% | 85,0% | 70,6% | 76,8% | 73,5% | 45,5% | 30,0 |

PrismSQL-Hard OOD (717 consultas multi-tabla):

| Modelo | Exactitud global | Multi-join | Set ops | Agregación compleja | Subconsultas correlacionadas | CTEs multi-paso | Funciones ventana | SQL ejecutable |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-9B (base) | 74,62% | — | — | — | — | — | — | — |
| flintglass/PrismSQL-9B-v2 | 77,68% | 86,25% | 82,35% | 76,27% | 75,19% | 74,17% | 71,31% | 100,0% |

Baselines de referencia en PrismSQL-Hard citados en la model card (leaderboard.json): GPT-OSS-120B 92,61%, Qwen3.8-27B 91,91%, Gemma-4-31B-IT 91,49%, Qwen3.6-35B-A3B 90,38%, DeepSeek-V3.2 89,68%. Nota: estos baselines corresponden al benchmark PrismSQL-Hard y no son directamente comparables con los resultados del test Live-SQLite de 1.000 consultas.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 18 GB para los pesos (17,9 GB de repo), por lo que requiere GPU con al menos 24 GB para margen de activaciones y KV cache.
- Cuantizaciones GGUF: Q4_K_M aproximadamente 5,5-6 GB; Q5_K_M aproximadamente 6,5-7 GB; Q6_K aproximadamente 7,5-8 GB; Q8_0 aproximadamente 9,5-10 GB (estimaciones orientativas según el tamaño de parámetros; no confirmadas en la información disponible).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16; RTX 3090/4090, RTX 4070 Ti o GPUs con 8-12 GB para cuantizaciones GGUF Q4_K_M a Q8_0.
- Cabe en GPU consumer: sí, en RTX 4090 (bfloat16) y en GPUs de 8-12 GB con cuantización GGUF.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), vLLM (mencionado en la model card), llama.cpp, Ollama y LM Studio (cuantizaciones GGUF verificadas con llama-cli).
- Latencia y throughput: no disponibles en la información proporcionada. La salida media de 30 tokens por consulta sugiere baja latencia en generación, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Exactitud text-to-SQL (Live-SQLite) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismSQL-9B-v2 | 8,95B | no disponible | 82,70% global; 76,25% complejo | Apache-2.0 | Hugging Face, GGUF |
| Qwen/Qwen3.5-9B (base) | aproximadamente 9B | no disponible | 80,00% global; 68,85% complejo | según modelo base (no confirmada) | Hugging Face |
| flintglass/PrismSQL-9B (v1) | aproximadamente 9B | no disponible | 82,00% global; 74,51% complejo | Apache-2.0 | Hugging Face |
| flintglass/PrismSQL-27B | no disponible | no disponible | 82,40% (citado en la model card) | no disponible | Hugging Face |

La comparativa se limita a la familia PrismSQL y al modelo base, ya que no se dispone de datos de otros modelos text-to-SQL especializados en SQLite en la información proporcionada. Los baselines de PrismSQL-Hard (GPT-OSS-120B, Qwen3.8-27B, Gemma-4-31B-IT, DeepSeek-V3.2) corresponden a otro benchmark y no se incluyen en esta tabla por no ser directamente comparables.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado exclusivamente sobre SQLite; no se garantiza su rendimiento en otros dialectos SQL (PostgreSQL, MySQL, etc.).
- Idioma declarado: solo inglés. El rendimiento en preguntas en castellano u otros idiomas no está documentado y probablemente sea inferior.
- Riesgo de alucinación: aunque el entrenamiento con verificación de ejecución reduce errores, el modelo puede generar SQL sintácticamente válido pero semánticamente incorrecto, especialmente en esquemas ambiguos o preguntas mal formuladas.
- La model card advierte que el test PrismSQL-Hard comparte el pipeline generador sintético con el split de entrenamiento (esquemas y consultas disjuntos, pero no es un conjunto OOD redactado por humanos), por lo que los resultados pueden sobreestimar el rendimiento en escenarios reales.
- Los resultados de benchmarks son autodeclarados por el autor y no han sido verificados de forma independiente.
- Longitud de contexto no documentada; para esquemas de bases de datos muy grandes puede ser necesario truncar o resumir el esquema.
- Licencia Apache-2.0 permite uso comercial sin restricciones, pero el modelo base Qwen3.5-9B puede tener sus propios términos que conviene revisar.
- El modelo genera solo la consulta SQL; no incluye validación de seguridad (por ejemplo, prevención de inyección SQL o consultas destructivas), que debe implementarse en la capa de aplicación.
- El uso de `trust_remote_code=True` implica ejecutar código del repositorio del modelo; conviene auditar dicho código antes de desplegarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismSQL-9B-v2
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismSQL-9B-v2-GGUF
- Dataset PrismSQL-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismSQL-Hard-Corpus
- Dataset gretelai/synthetic_text_to_sql: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo v1 flintglass/PrismSQL-9B: https://huggingface.co/flintglass/PrismSQL-9B
- Paper, blog o repositorio adicional: no disponible en la información proporcionada.
