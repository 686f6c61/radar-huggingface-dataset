# flintglass/Inkling-2-Mini-PrismSQL-v2

## Resumen

Inkling-2-Mini-PrismSQL-v2 es un ajuste fino especializado en text-to-SQL del modelo base thinkingmachines/Inkling-2-Mini, desarrollado por Flintglass Labs. El modelo parte de una arquitectura MoE con bucle (looped MoE) de 26.388.641.280 parámetros y se entrena mediante RLVR (refuerzo con recompensa verificable) usando ejecución real en SQLite como señal de recompensa, lo que permite optimizar directamente la corrección ejecutable de las consultas generadas.

El problema que resuelve es la generación de SQL analítico complejo (window functions, CTEs multi-paso, agregaciones complejas, subconsultas correlacionadas) a partir de esquemas y preguntas en lenguaje natural. Según la model card, el ajuste consigue una mejora de +25,53 puntos en el benchmark OOD PrismSQL-Hard (de 64,99% a 90,52%) y reduce un 40% los tokens de salida, manteniendo una tasa de SQL ejecutable del 99,3%.

Es relevante porque aplica entrenamiento on-policy con GRPO sobre un motor de ejecución real en lugar de sobre coincidencia textual, y porque se distribuye bajo licencia Apache-2.0 con pesos en safetensors y versiones GGUF verificadas, lo que facilita su despliegue en entornos de producción de análisis de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (looped MoE), base thinkingmachines/Inkling-2-Mini |
| Parametros totales | 26.388.641.280 (26,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (17 GB), GGUF Q6_K (22 GB); pesos base en BF16; cuantizaciones NVFP4/MXFP8 en el modelo base original |
| Idiomas soportados | en, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF, LoRA PEFT standalone |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base thinkingmachines/Inkling-2-Mini, descrita en la model card como un MoE con bucle de 26,4B parámetros. El proceso de ajuste implicó dequantizar los 432 tensores LoRA de Tinker desde NVFP4/MXFP8 a FP32 y luego a BF16 nativo en 13 shards, preservando además el LoRA PEFT standalone en el directorio `lora/`.

El entrenamiento utiliza PPO-Clipped GRPO on-policy con r=32, alpha=32, 40 pasos y K=8 rollouts por prompt. La recompensa se calcula ejecutando cada predicción en un motor SQLite en memoria contra el DDL y las filas semilla, y verificando la equivalencia del conjunto de resultados normalizado frente al SQL de referencia, sin LLM-as-a-judge. El corpus de entrenamiento combina los esquemas originales de PrismSQL con el corpus analítico empresarial PrismSQL-Hard, ambos bajo licencias Apache-2.0 (flintglass/PrismSQL-Hard-Corpus y gretelai/synthetic_text_to_sql).

## Capacidades

- Generación de SQL ejecutable para SQLite a partir de esquema y pregunta en lenguaje natural.
- SQL analítico avanzado: window functions, agregaciones complejas, CTEs multi-paso, operaciones de conjuntos, subconsultas correlacionadas y joins múltiples.
- Modo de razonamiento controlable mediante el parámetro `reasoning_effort` en la plantilla de chat (la model card usa 0.0 para inferencia directa).
- Salida restringida a SQL sin explicaciones cuando se indica en el system prompt.
- Soporte multilingüe declarado (en, multilingual), aunque el entrenamiento y la evaluación se centran en inglés.
- Compatibilidad con el pipeline text-generation de transformers y con endpoints compatibles.
- Capacidad image-text-to-text heredada del base según los tags del repo, no evaluada en esta ficha.

## Casos de uso

- Generación de consultas analíticas en herramientas BI: el modelo traduce preguntas de negocio a SQL con window functions y CTEs, categorías donde la model card reporta 92,62% y 88,33% de precisión ejecutable respectivamente.
- Asistentes de datos para equipos no técnicos: se integra en un chat que recibe el DDL de la base y devuelve SQL listo para ejecutar, con un 99,3% de SQL ejecutable que reduce los errores en producción.
- Automatización de pipelines ETL: genera transformaciones SQLite/SQL a partir de descripciones de negocio, con un 40% menos de tokens de salida que el base, lo que abarata el coste por consulta.
- Evaluación y auditoría de esquemas: el modelo puede generar consultas de validación (conteos, agregaciones, comprobaciones de integridad) sobre tablas concretas para tareas de calidad de datos.
- Agentes de análisis multi-paso: al soportar CTEs y subconsultas correlacionadas, encaja en flujos donde un agente descompone una pregunta en varias consultas encadenadas.
- Despliegue local en estaciones de trabajo: las versiones GGUF Q4_K_M (17 GB) y Q6_K (22 GB) permiten ejecutar el modelo en hardware de consumo para prototipos y entornos con requisitos de privacidad.
- Fine-tuning posterior: el LoRA standalone incluido en `lora/` permite adaptar el modelo a dominios específicos sin reentrenar los 26,4B parámetros.

## Benchmarks y rendimiento

Resultados de ejecución verificada en SQLite en vivo (1.717 tareas, temperature=0, reasoning_effort=0.0):

| Benchmark | Tareas | Base Inkling-2-Mini | PrismSQL-v2 | Delta |
|---|---:|---:|---:|---:|
| Media 2 benchmarks (Orig + Hard) | 1.717 | 71,25% | 85,26% | +14,01 pts |
| OOD PrismSQL-Hard (analítico empresarial) | 717 | 64,99% | 90,52% | +25,53 pts |
| OOD PrismSQL-Hard macro (6 categorías) | 717 | 64,59% | 90,39% | +25,80 pts |
| OOD PrismSQL-Hard SQL ejecutable | 717 | 75,31% | 99,30% | +23,99 pts |
| Orig esquemas held-out (ejecución global) | 1.000 | 77,50% | 80,00% | +2,50 pts |
| Orig SQL complejo (no básico) | 459 | 67,10% | 70,59% | +3,49 pts |
| Orig media macro de complejidad (7 categorías) | 1.000 | 61,19% | 65,33% | +4,14 pts |

Desglose por categoría en OOD PrismSQL-Hard (717 consultas):

| Categoría | Tareas | Base | PrismSQL-v2 | Delta |
|---|---:|---:|---:|---:|
| window_functions | 122 | 45,08% | 92,62% | +47,54 pts |
| complex_aggregation | 118 | 47,46% | 76,27% | +28,81 pts |
| cte_multi_step | 120 | 63,33% | 88,33% | +25,00 pts |
| set_operations | 68 | 73,53% | 94,12% | +20,59 pts |
| correlated_subqueries | 129 | 77,52% | 95,35% | +17,83 pts |
| multiple_joins | 160 | 80,63% | 95,63% | +15,00 pts |

Baselines del leaderboard PrismSQL-Hard citados en la model card: GPT-OSS-120B 92,61%, Qwen3.8-27B 91,91%, Gemma-4-31B-IT 91,49%, Qwen3.6-35B-A3B 90,38%, DeepSeek-V3.2 89,68%. La propia model card advierte que el conjunto de test PrismSQL-Hard comparte el pipeline generador sintético con el split de entrenamiento (esquemas y consultas disjuntos, pero no OOD humano independiente).

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 53 GB solo para pesos, más overhead de activaciones y KV cache; requiere GPUs de 80 GB o multi-GPU.
- GGUF Q4_K_M: 17 GB, viable en una RTX 4090 (24 GB) con contexto moderado.
- GGUF Q6_K: 22 GB, al límite de una RTX 4090 y cómodo en RTX 5090 o A6000.
- El repo incluye un mmproj de 613 MB para las capacidades multimodales del base.
- GPU recomendadas: A100 80 GB o H100 para BF16; RTX 4090, RTX 5090 o A6000 para cuantizaciones GGUF.
- Opciones de despliegue: transformers (con trust_remote_code), llama.cpp/Ollama para GGUF, y servidores compatibles con endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PrismSQL-Hard (exec) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-PrismSQL-v2 | 26,4B (MoE) | no disponible | 90,52% | Apache-2.0 | HF (safetensors, GGUF, LoRA) |
| GPT-OSS-120B | 120B | no disponible | 92,61% | no disponible | no disponible |
| Qwen3.8-27B | 27B | no disponible | 91,91% | no disponible | no disponible |
| Gemma-4-31B-IT | 31B | no disponible | 91,49% | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 89,68% | no disponible | no disponible |

Los datos de los competidores proceden del leaderboard citado en la model card; no se dispone de sus especificaciones completas en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de test PrismSQL-Hard comparte pipeline generador sintético con el split de entrenamiento; no es un benchmark OOD humano independiente, por lo que la cifra de 90,52% puede sobreestimar la generalización a esquemas reales.
- El entrenamiento se centra en SQLite; el rendimiento en dialectos como PostgreSQL, BigQuery o Snowflake no está evaluado.
- El corpus de entrenamiento es mayoritariamente en inglés; el soporte multilingüe declarado no está cuantificado.
- Riesgo de alucinación de tablas, columnas o funciones no presentes en el esquema, aunque la tasa de SQL ejecutable reportada es del 99,3%.
- El ajuste se realizó con 40 pasos de GRPO sobre un corpus sintético; puede presentar sobreajuste a los patrones de PrismSQL-Hard.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base thinkingmachines/Inkling-2-Mini y de los datasets empleados.
- El modelo tiene solo 38 descargas y 0 likes en el momento de la ficha; no hay validación comunitaria independiente de los resultados.
- Las capacidades multimodales heredadas del base no están evaluadas en esta versión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Inkling-2-Mini-PrismSQL-v2
- Versiones GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismSQL-v2-GGUF
- Versión anterior: https://huggingface.co/flintglass/Inkling-2-Mini-PrismSQL
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Colección Flintglass Prism: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Corpus de entrenamiento: https://huggingface.co/flintglass/PrismSQL-Hard-Corpus
- Dataset auxiliar: https://huggingface.co/gretelai/synthetic_text_to_sql
