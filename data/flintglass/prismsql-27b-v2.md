# flintglass/PrismSQL-27B-v2

## Resumen

PrismSQL-27B-v2 es un modelo de generación de SQL (text-to-SQL) desarrollado por flintglass, afinado a partir de Qwen/Qwen3.8-27B mediante aprendizaje por refuerzo con verificación de ejecución (RLVR) sobre SQLite real. Su propósito es convertir pares de esquema de base de datos y pregunta en lenguaje natural en consultas SQLite ejecutables, con especial énfasis en consultas analíticas complejas: CTEs encadenadas, funciones de ventana, subconsultas correlacionadas, joins múltiples y operaciones de conjuntos.

El modelo se entrena con una variante de GRPO con recorte tipo PPO aplicada en política (on-policy), donde la recompensa proviene de ejecutar la consulta generada contra bases de datos SQLite reales y comparar el conjunto de resultados. Según la model card, esta es la primera iteración de la familia que supera el 90 % de precisión en el conjunto OOD PrismSQL-Hard (90,38 %) y alcanza un 82,00 % en el conjunto original PrismSQL, con una media macro de dos suites del 86,19 % sobre 1.717 consultas.

Con 27.781.427.952 parámetros y un repositorio de 55,6 GB en safetensors, es un modelo denso de gran tamaño orientado a producción de SQL de alta precisión más que a propósito general. La licencia Apache-2.0 y la disponibilidad de cuantizaciones GGUF (Q4_K_M, Q5_K_M, Q6_K) facilitan su despliegue tanto en servidores como en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B, familia qwen3_5) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (original); GGUF Q4_K_M, Q5_K_M, Q6_K en repo separado |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors; GGUF en flintglass/PrismSQL-27B-v2-GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de aproximadamente 27,8 mil millones de parámetros. Sobre esa base se aplica un proceso de RLVR (reinforcement learning with verifiable rewards) puramente on-policy con PPO-Clipped GRPO: en cada paso se generan consultas SQL, se ejecutan contra bases de datos SQLite y la recompensa se calcula comparando el conjunto de resultados obtenido con el esperado. Esto entrena al modelo directamente contra la métrica de ejecución, no contra coincidencia textual.

Los datos de entrenamiento provienen de conjuntos con licencia Apache-2.0: flintglass/PrismSQL-Hard-Corpus y gretelai/synthetic_text_to_sql. El corpus cubre cargas analíticas estándar de SQLite y consultas complejas (CTEs multi-paso, funciones de ventana, subconsultas correlacionadas, joins de varias tablas, operaciones de conjuntos y agregaciones complejas). La model card advierte que el split de test de PrismSQL-Hard comparte el mismo pipeline generador sintético que el split de entrenamiento (esquemas y consultas disjuntos, pero no OOD humano independiente), lo que conviene tener en cuenta al interpretar las cifras. El modelo se invoca con AutoModelForImageTextToText y admite el parámetro enable_thinking en la plantilla de chat; con enable_thinking=False produce SQL directo.

## Capacidades

- Generación de consultas SQLite ejecutables a partir de esquema y pregunta en lenguaje natural.
- Razonamiento analítico SQL: CTEs encadenadas, funciones de ventana, subconsultas correlacionadas, joins múltiples, operaciones de conjuntos y agregaciones complejas.
- Salida de SQL puro: 100 % de SQL ejecutable en bruto en PrismSQL-Hard, sin envoltorios ni explicaciones cuando se le indica.
- Modo sin razonamiento (enable_thinking=False) para respuestas cortas y de baja latencia (media de 27,9 tokens en el conjunto original).
- Conversacional multi-turno mediante plantilla de chat.
- Capacidades multilingües: limitadas al inglés según la model card.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Visión/audio: no disponible en la información proporcionada (a pesar del pipeline image-text-to-text declarado).

## Casos de uso

- Asistentes de analítica de datos internos: el modelo traduce preguntas de negocio en SQL sobre esquemas SQLite, con 82,00 % de precisión de ejecución en el conjunto original, adecuado para consultas ad hoc sobre réplicas de datos.
- Generación de informes automatizados: consultas con funciones de ventana y agregaciones complejas (83,61 % y 89,83 % de precisión por categoría) permiten construir informes periódicos sin intervención manual.
- Integración en pipelines de BI y ETL: dado su 100 % de SQL en bruto ejecutable y su baja longitud de salida, puede encadenarse en flujos que validan y ejecutan la consulta contra la base de datos.
- Educación y asistencia a analistas: el modelo responde con SQL limpio y ejecutable, útil como referencia para aprender patrones de CTEs y subconsultas correlacionadas.
- Migración y refactorización de consultas: al dominar joins múltiples (96,88 %) y operaciones de conjuntos (94,12 %), puede reescribir consultas legadas en SQLite o adaptar esquemas.
- Agentes de datos conversacionales: con plantilla de chat y modo sin razonamiento, encaja en asistentes multi-turno que resuelven preguntas sucesivas sobre el mismo esquema.
- Validación de esquemas y pruebas de consultas: su alta tasa de SQL ejecutable permite generar casos de prueba para pipelines de datos y suites de validación.

## Benchmarks y rendimiento

Evaluación con decodificación greedy (temperature=0.0, enable_thinking=False) ejecutando cada consulta contra SQLite real:

| Modelo | PrismSQL original (1.000) | PrismSQL-Hard OOD (717) | Media 2 suites | Tokens medios en Hard |
|---|---:|---:|---:|---:|
| Qwen/Qwen3.8-27B (base, sin thinking) | 79,50 % | 90,52 % | 85,01 % | 152,2 |
| flintglass/PrismSQL-27B (v1) | 81,90 % | 89,26 % | 85,58 % | 103,8 |
| **flintglass/PrismSQL-27B-v2** | **82,00 %** | **90,38 %** | **86,19 %** | **106,4** |

Desglose por categoría en PrismSQL-Hard (717 consultas OOD):

| Categoría | Precisión de ejecución |
|---|---:|
| multiple_joins (160) | 96,88 % |
| set_operations (68) | 94,12 % |
| correlated_subqueries (129) | 91,47 % |
| complex_aggregation (118) | 89,83 % |
| cte_multi_step (120) | 85,00 % |
| window_functions (122) | 83,61 % |

Líneas base verificadas del leaderboard en PrismSQL-Hard: GPT-OSS-120B 92,61 %, Qwen3.8-27B 91,91 %, Gemma-4-31B-IT 91,49 %, Qwen3.6-35B-A3B 90,38 %, DeepSeek-V3.2 89,68 %.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 55,6 GB de pesos, más overhead de activaciones y caché KV; se recomienda 64-80 GB de VRAM para inferencia cómoda.
- Cuantización GGUF: Q6_K ronda los 22-24 GB, Q5_K_M los 19-20 GB y Q4_K_M los 16-17 GB, aptos para GPUs de consumo de gama alta.
- GPUs recomendadas: A100 80 GB o H100 80 GB para bfloat16 sin cuantizar; RTX 4090 (24 GB) o RTX 5090 para Q4_K_M/Q5_K_M; configuraciones multi-GPU para bfloat16 en consumer.
- Cabe en GPU de consumo: sí, con cuantizaciones GGUF Q4_K_M y Q5_K_M en tarjetas de 24 GB o superiores.
- Opciones de despliegue: transformers (referencia en la model card), llama.cpp/Ollama para GGUF, vLLM y TGI para servicio de alto rendimiento.
- Latencia y throughput: no disponible en la información proporcionada. La longitud media de salida de 27,9 tokens en el conjunto original y 106,4 en Hard sugiere respuestas cortas y latencia baja por consulta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PrismSQL-Hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSQL-27B-v2 | 27,8 B | no disponible | 90,38 % | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.8-27B (base) | 27,8 B | no disponible | 90,52 % | Apache-2.0 | Hugging Face |
| PrismSQL-27B (v1) | 27,8 B | no disponible | 89,26 % | Apache-2.0 | Hugging Face |
| GPT-OSS-120B | 120 B (MoE) | no disponible | 92,61 % | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 89,68 % | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al entrenarse con datos sintéticos de SQL, puede heredar sesgos de los generadores del corpus.
- Riesgo de alucinación: puede producir SQL sintácticamente válido pero semánticamente incorrecto; la validación por ejecución sigue siendo recomendable en producción.
- Limitación de idioma: solo inglés según la model card; las preguntas en castellano pueden degradar la precisión.
- Limitación de dominio: especializado en SQLite; no garantiza corrección en PostgreSQL, MySQL u otros dialectos.
- Caveat de evaluación: el test de PrismSQL-Hard comparte pipeline generador sintético con el entrenamiento, por lo que las cifras no equivalen a un OOD humano independiente.
- Contexto máximo no documentado: conviene validar empíricamente la longitud máxima de esquema y pregunta admitida.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3.8-27B impone sus propios términos que deben revisarse.
- Modelo de nicho: no es un modelo de propósito general; su uso fuera de text-to-SQL no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismSQL-27B-v2
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismSQL-27B-v2-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQL-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Leaderboard PrismBench: https://huggingface.co/spaces/flintglass/PrismBench-Leaderboard
- Colección Flintglass Prism Open Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Dataset auxiliar: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
