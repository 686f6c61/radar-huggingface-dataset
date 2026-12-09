# flintglass/PrismSQL-9B

## Resumen

PrismSQL-9B es un modelo especializado en text-to-SQL desarrollado por Flintglass Labs, obtenido mediante ajuste fino del modelo base Qwen/Qwen3.5-9B. Su objetivo es convertir instrucciones en lenguaje natural, junto con un esquema de base de datos SQLite, en consultas SQL correctas y ejecutables. El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para integrarse en pipelines donde la precision de ejecucion SQL es critica.

La propuesta tecnica principal es su metodo de entrenamiento: GRPO on-policy con verificacion de ejecucion real en un motor SQLite en memoria. Cada rollout de entrenamiento se ejecuta contra el DDL e INSERTs del esquema y se compara por equivalencia de conjunto de resultados con la consulta de referencia, sin jueces LLM ni destilacion de modelos propietarios. El modelo reporta un 82,00% de precision de ejecucion SQLite en 1.000 consultas de evaluacion y un 74,51% en consultas SQL complejas, con una media de 28,6 tokens generados por consulta.

El modelo tiene 9.653.104.368 parametros en formato safetensors, un repositorio de 20 GB y se publica junto con una version GGUF y un adaptador LoRA PEFT independiente. Es relevante ahora porque demuestra que un modelo de 9B puede acercarse a baselines de mayor tamano en tareas de generacion SQL verificable, manteniendo un coste de inferencia bajo y una licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, familia qwen3_5) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en flintglass/PrismSQL-9B-GGUF (niveles no especificados) |
| Idiomas soportados | en, multilingual (sin listado detallado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado; adaptador PEFT LoRA en lora/ |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 9,65 mil millones de parametros. Sobre esa base se aplica un ajuste fino con GRPO (variante de PPO con clipping) en regimen on-policy y con recompensa verificada por ejecucion (RLVR). La innovacion central es que cada rollout se ejecuta en un motor SQLite en memoria aislado, usando el DDL y los INSERT del esquema, y la recompensa se calcula comparando el conjunto de resultados normalizado con el de la consulta de referencia. No se emplea LLM-as-a-judge ni destilacion de modelos propietarios.

Los datos de entrenamiento provienen de conjuntos Apache 2.0: flintglass/PrismSQL-Hard-Corpus y gretelai/synthetic_text_to_sql. El autor advierte que el split de test de PrismSQL-Hard comparte el mismo pipeline generador sintetico que el split de entrenamiento (esquemas y consultas disjuntos, pero no OOD humano independiente), lo que debe tenerse en cuenta al interpretar los resultados. No se detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de consultas SQLite a partir de lenguaje natural y un esquema DDL.
- Razonamiento sobre estructuras relacionales: joins simples y multiples, agregaciones, subconsultas y funciones de ventana.
- Salida concisa: media de 28,6 tokens por consulta, lo que reduce latencia y coste.
- Soporte de conversacion multi-turno mediante plantilla de chat (apply_chat_template).
- Capacidad multimodal declarada por el tag image-text-to-text del modelo base, aunque no se documenta su uso en la model card.
- Soporte multilingue declarado (en y multilingual), sin listado de idiomas concreto.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Asistentes de analitica para bases SQLite: el modelo traduce preguntas de negocio a consultas ejecutables sobre el esquema, con verificacion previa en un entorno de pruebas antes de lanzarlas en produccion.
- Generacion de consultas en herramientas BI internas: integrado como endpoint de text-to-SQL, permite a usuarios no tecnicos obtener resultados sin escribir SQL, con la ventaja de su alta precision en joins y agregaciones.
- Automatizacion de tests de datos: el modelo puede generar consultas de validacion (conteos, comprobaciones de integridad, agregaciones) a partir de descripciones, reduciendo el trabajo manual en pipelines de calidad de datos.
- Migracion y refactorizacion de consultas: dado un esquema y una consulta de referencia en lenguaje natural, produce SQL compatible con SQLite para reemplazar consultas legadas o adaptar logica entre entornos.
- Educacion y formacion en SQL: sirve como generador de ejemplos y soluciones sobre esquemas didacticos, con salidas cortas y faciles de revisar.
- Copiloto en editores y notebooks: al ser un modelo de 9B con salida breve, puede desplegarse en local o en GPU consumer para autocompletar consultas mientras el analista escribe el esquema.
- Generacion de datos sinteticos de consultas: util para crear pares pregunta-SQL sobre esquemas propios y ampliar conjuntos de evaluacion internos.

## Benchmarks y rendimiento

Evaluacion de ejecucion SQLite en memoria sobre 1.000 consultas (temperature=0, equivalencia de conjunto de resultados):

| Modelo | Overall SQLite Exec | Complex SQL | Macro Complexity | Single Join | Multi-Join | Aggregation | Subqueries | Window Fns | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-4B (Base) | 78,80% | 68,41% | 61,84% | 70,0% | 58,8% | 71,0% | 71,4% | 45,5% | 31,2 |
| Qwen/Qwen3.5-9B (Base) | 80,00% | 68,85% | 64,44% | 75,0% | 64,7% | 68,8% | 69,4% | 40,9% | 30,1 |
| Inkling-2-Mini (Base) | 77,50% | 67,10% | 61,19% | 72,1% | 52,9% | 68,3% | 69,4% | 36,4% | 266,3 |
| flintglass/PrismSQL-4B (4,5B) | 80,60% | 71,24% | 63,64% | 77,9% | 64,7% | 71,4% | 73,5% | 40,9% | 28,1 |
| flintglass/Inkling-2-Mini-PrismSQL (26,4B MoE) | 81,00% | 71,68% | 66,00% | 78,6% | 58,8% | 71,4% | 71,4% | 50,0% | 113,0 |
| flintglass/PrismSQL-9B (9B) | 82,00% | 74,51% | 65,86% | 80,7% | 70,6% | 75,9% | 71,4% | 45,5% | 28,6 |

Baselines adicionales citados en leaderboard.json sobre PrismSQL-Hard: GPT-OSS-120B 92,61%, Qwen3.8-27B 91,91%, Gemma-4-31B-IT 91,49%, Qwen3.6-35B-A3B 90,38%, DeepSeek-V3.2 89,68% (marcados con daga en la model card; metodologia no detallada).

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 19-20 GB de pesos, mas overhead de activaciones y KV cache; se recomienda 24 GB o mas.
- En cuantizacion GGUF de 8 bits: en torno a 10-11 GB; en 4 bits: en torno a 6-7 GB (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090/4080 y GPUs de 12-16 GB para cuantizaciones GGUF.
- Cabe en GPU consumer: si, en RTX 4090 a bf16 y en GPUs de 8-16 GB con GGUF cuantizado.
- Opciones de despliegue: transformers (documentado), llama.cpp, Ollama y LM Studio mediante el repositorio GGUF; vLLM y TGI no estan documentados explicitamente.
- Latencia y throughput: no disponibles; la salida media de 28,6 tokens por consulta sugiere baja latencia en generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall SQLite Exec | Complex SQL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PrismSQL-9B | 9,65B | no disponible | 82,00% | 74,51% | Apache 2.0 | HF (safetensors, GGUF, LoRA) |
| PrismSQL-4B | 4,5B | no disponible | 80,60% | 71,24% | Apache 2.0 | HF |
| Inkling-2-Mini-PrismSQL | 26,4B MoE | no disponible | 81,00% | 71,68% | Apache 2.0 | HF |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | 80,00% | 68,85% | Apache 2.0 | HF |

## Limitaciones y advertencias

- El conjunto de evaluacion PrismSQL-Hard comparte pipeline generador sintetico con el split de entrenamiento; los resultados pueden no reflejar rendimiento en consultas SQL escritas por humanos fuera de distribucion.
- Los baselines de leaderboard.json (GPT-OSS-120B, Qwen3.8-27B, Gemma-4-31B-IT, etc.) no detallan metodologia ni condiciones de evaluacion en la informacion disponible.
- Especializado en SQLite; no se garantiza correccion en otros dialectos SQL (PostgreSQL, MySQL, T-SQL) sin validacion adicional.
- Riesgo de alucinacion en nombres de tablas, columnas o funciones no presentes en el esquema; se recomienda validar la consulta contra el DDL antes de ejecutarla.
- No se documentan sesgos especificos ni evaluaciones de robustez multilingue, pese a declarar soporte multilingual.
- La longitud de contexto no esta publicada; consultas con esquemas muy grandes pueden superar la ventana efectiva.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; verificar la licencia del modelo base Qwen3.5-9B y de los datasets de entrenamiento antes de un despliegue en produccion.
- El tag image-text-to-text del modelo base no implica que PrismSQL-9B conserve capacidades de vision utiles; no se documentan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismSQL-9B
- GGUF: https://huggingface.co/flintglass/PrismSQL-9B-GGUF
- PrismSQL-4B: https://huggingface.co/flintglass/PrismSQL-4B
- Inkling-2-Mini-PrismSQL: https://huggingface.co/flintglass/Inkling-2-Mini-PrismSQL
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQL-Hard-Corpus
- Dataset complementario: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
