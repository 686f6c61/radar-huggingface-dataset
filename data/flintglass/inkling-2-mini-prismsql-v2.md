# flintglass/Inkling-2-Mini-PrismSQL-v2

## Resumen

Inkling-2-Mini-PrismSQL-v2 es un ajuste fino especializado en text-to-SQL sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer MoE con 26.388.641.280 parametros totales y arquitectura "looped" (inkling2_loop). Lo desarrolla Flintglass Labs y su proposito es convertir lenguaje natural en consultas SQLite ejecutables de alta precision, especialmente en consultas analiticas complejas (window functions, CTEs, agregaciones y subconsultas correlacionadas). El modelo se distribuye bajo licencia Apache-2.0.

La relevancia de este ajuste radica en su metodologia de entrenamiento: RLVR (Reinforcement Learning with Verifiable Rewards) mediante GRPO on-policy, donde la recompensa es la ejecucion real de cada prediccion contra un motor SQLite en memoria y la comparacion del conjunto de resultados con el SQL de referencia. Segun la model card, este enfoque eleva la precision ejecutable en el benchmark OOD PrismSQL-Hard del 64,99% al 90,52% (+25,53 puntos) sobre el modelo base, manteniendo el 99,3% de SQL ejecutable en bruto.

El modelo conserva las capacidades multimodales del base (pipeline image-text-to-text) y esta pensado para integraciones en pipelines de agentes y RAG. Se ofrece en formato safetensors completo (repo de 54,9 GB) y en versiones GGUF cuantizadas publicadas por el mismo autor, ademas de un LoRA independiente en el directorio lora/.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (inkling2_loop) |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; GGUF Q4_K_M (17 GB) y Q6_K (22 GB); base dequantizado desde NVFP4/MXFP8 a BF16 |
| Idiomas soportados | en, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (13 shards), GGUF, LoRA PEFT en lora/ |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, un MoE "looped" de 26,4B parametros con capacidades multimodales (image-text-to-text). El ajuste se realizo dequantizando los 432 tensores LoRA de Tinker desde NVFP4/MXFP8 a FP32 y luego a BF16 nativo, preservando el LoRA PEFT independiente. Sobre esa base se aplico un entrenamiento de refuerzo puro on-policy con PPO-Clipped GRPO (r=32, alpha=32, 40 pasos, K=8 rollouts por prompt), usando como recompensa la ejecucion real en SQLite en memoria contra el DDL y las filas semilla, con verificacion por equivalencia normalizada de conjuntos de resultados.

El corpus de entrenamiento mezcla los esquemas originales de PrismSQL con el corpus analitico empresarial PrismSQL-Hard. La innovacion principal es el uso de recompensas verificables por ejecucion (sin LLM-as-a-judge) y la evaluacion estricta held-out sobre 1.717 tareas, que mide tanto la correccion como la eficiencia en tokens de salida (reduccion del 40%).

## Capacidades

- Generacion de SQL ejecutable para SQLite a partir de esquema y pregunta en lenguaje natural.
- Razonamiento analitico avanzado: window functions, agregaciones complejas, CTEs multi-paso, operaciones de conjuntos, subconsultas correlacionadas y joins multiples.
- Salida orientada a ejecucion: 99,3% de SQL ejecutable en bruto en PrismSQL-Hard.
- Eficiencia de tokens: reduccion del 40% en tokens de salida respecto al base.
- Soporte multimodal heredado del base (image-text-to-text), aunque el ajuste se centra en texto.
- Capacidades multilingues segun los idiomas declarados (en, multilingual).
- Compatibilidad con endpoints y despliegue via transformers con trust_remote_code.
- Soporte de plantilla de chat con parametro reasoning_effort (0.0 en las evaluaciones).

## Casos de uso

- Generacion de SQL en produccion para aplicaciones de BI: el modelo traduce preguntas de negocio a consultas SQLite ejecutables con alta tasa de exito, adecuado para dashboards y herramientas de autoservicio.
- Agentes de analitica conversacional: integrado en un agente que recibe esquemas y preguntas multi-turno, genera SQL, lo ejecuta y devuelve resultados; su formato de salida limpio facilita el parseo.
- Migracion y refactorizacion de consultas: dado un esquema y una consulta objetivo, puede reescribir logica analitica compleja (window functions, CTEs) en SQL compatible con SQLite.
- Testing automatizado de bases de datos: genera consultas de verificacion para suites de pruebas, aprovechando la ejecucion real como criterio de validacion.
- Pipelines RAG sobre datos estructurados: actua como capa text-to-SQL dentro de un stack de agentes y RAG, convirtiendo preguntas de usuario en consultas sobre tablas.
- Educacion y formacion en SQL: produce consultas analiticas correctas y concisas que sirven como referencia para aprender patrones avanzados.
- Integracion en CI/CD de datos: validacion automatica de esquemas y consultas en pipelines, con salida ejecutable y bajo consumo de tokens.

## Benchmarks y rendimiento

Resultados de ejecucion verificada en SQLite en vivo sobre 1.717 tareas estrictamente held-out (temperature=0, reasoning_effort=0.0, sin LLM-as-a-judge):

| Suite | Tareas | Base | PrismSQL-v2 | Delta |
|---|---:|---:|---:|---:|
| Media de 2 benchmarks (Orig + Hard) | 1.717 | 71,25% | 85,26% | +14,01 pts |
| OOD PrismSQL-Hard (analitico empresarial) | 717 | 64,99% | 90,52% | +25,53 pts |
| OOD PrismSQL-Hard macro (6 categorias) | 717 | 64,59% | 90,39% | +25,80 pts |
| OOD PrismSQL-Hard SQL ejecutable en bruto | 717 | 75,31% | 99,30% | +23,99 pts |
| Orig held-out schemas (ejecucion global) | 1.000 | 77,50% | 80,00% | +2,50 pts |
| Orig SQL complejo (no basico) | 459 | 67,10% | 70,59% | +3,49 pts |
| Orig macro complejidad (7 categorias) | 1.000 | 61,19% | 65,33% | +4,14 pts |

Desglose de PrismSQL-Hard por categoria analitica:

| Categoria | Tareas | Base | PrismSQL-v2 | Delta |
|---|---:|---:|---:|---:|
| window_functions | 122 | 45,08% | 92,62% | +47,54 pts |
| complex_aggregation | 118 | 47,46% | 76,27% | +28,81 pts |
| cte_multi_step | 120 | 63,33% | 88,33% | +25,00 pts |
| set_operations | 68 | 73,53% | 94,12% | +20,59 pts |
| correlated_subqueries | 129 | 77,52% | 95,35% | +17,83 pts |
| multiple_joins | 160 | 80,63% | 95,63% | +15,00 pts |
| Global PrismSQL-Hard | 717 | 64,99% | 90,52% | +25,53 pts |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 52,8 GB solo para pesos (26,4B parametros x 2 bytes), mas overhead de activaciones y KV cache; se recomienda 80 GB o mas.
- GGUF Q6_K: unos 22 GB de pesos, viable en GPUs de 24 GB (RTX 3090/4090) con contexto moderado.
- GGUF Q4_K_M: unos 17 GB de pesos, cabe en GPUs consumer de 24 GB e incluso en configuraciones de 16-20 GB con contexto reducido; incluye mmproj de 613 MB para la parte multimodal.
- GPU recomendadas: A100 80 GB o H100 para BF16; RTX 4090/3090 para GGUF Q4_K_M y Q6_K.
- Opciones de despliegue: transformers con trust_remote_code, llama.cpp/Ollama para GGUF, vLLM/TGI para safetensors en servidor.
- Latencia y throughput: no disponible; la model card solo reporta reduccion del 40% en tokens de salida, lo que reduce coste de inferencia frente al base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-PrismSQL-v2 | 26,4B (MoE) | no disponible | Text-to-SQL con RLVR/GRPO | Apache-2.0 | HF safetensors + GGUF |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B (MoE) | no disponible | Modelo generalista multimodal | Apache-2.0 | HF |
| Inkling-2-Mini-PrismSQL (v1) | 26,4B (MoE) | no disponible | Text-to-SQL (version anterior) | Apache-2.0 | HF |

No se dispone de datos de benchmarks de modelos text-to-SQL de terceros en la informacion proporcionada para una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Especializado en SQLite: el ajuste se entrena y evalua sobre SQLite; el rendimiento en otros dialectos (PostgreSQL, MySQL, BigQuery) no esta verificado.
- Riesgo de alucinacion de esquemas o columnas: aunque la tasa de SQL ejecutable es alta (99,3%), una consulta puede ejecutarse y devolver resultados incorrectos si la logica no coincide con la intencion.
- Sesgos heredados del modelo base, no documentados especificamente en la model card.
- Idiomas: declarados en y multilingual, pero los benchmarks solo cubren ingles; el rendimiento en castellano no esta medido.
- Longitud de contexto no especificada; esquemas muy grandes pueden requerir truncado o seleccion de tablas.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y sus dependencias deben revisarse por separado.
- Repo de 54,9 GB y 13 shards: requiere almacenamiento y ancho de banda considerables para el despliegue en BF16.
- Fecha de publicacion (diciembre de 2026) y ausencia de descargas/likes: ecosistema de validacion externa limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Inkling-2-Mini-PrismSQL-v2
- GGUF verificados: https://huggingface.co/flintglass/Inkling-2-Mini-PrismSQL-v2-GGUF
- Version anterior: https://huggingface.co/flintglass/Inkling-2-Mini-PrismSQL
- Coleccion Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
