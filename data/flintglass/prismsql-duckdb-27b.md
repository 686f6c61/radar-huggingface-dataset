# flintglass/PrismSQL-DuckDB-27B

## Resumen

PrismSQL-DuckDB-27B es un ajuste fino (SFT con LoRA de rango 32 mediante Tinker) del modelo Qwen/Qwen3.8-27B, desarrollado por Flintglass Labs. Está especializado en generación de SQL analítico (OLAP) para DuckDB, es decir, resuelve el problema de traducir consultas en lenguaje natural a SQL complejo con agregaciones, particiones, ventanas y casos límite propios de motores analíticos. El modelo se entrenó exclusivamente sobre el corpus sintético flintglass/PrismSQL-DuckDB-Hard-Corpus, con verificación de ejecución dual sobre instantáneas de base de datos.

La relevancia actual radica en que los modelos generalistas suelen fallar en SQL analítico cuando aparecen NULLs, empates, denominadores cero, particiones vacías o fechas en los límites. Este ajuste incrementa la tasa de éxito de ejecución dual en 12,6 puntos porcentuales respecto a su modelo base, manteniendo una licencia Apache-2.0 permisiva y un tamaño de 27B parámetros que cabe en infraestructura de una sola GPU de gama alta con cuantización.

El modelo se distribuye en formato safetensors BF16 (56,5 GB en el repositorio) y cuenta con cuantizaciones GGUF publicadas en un repositorio hermano. Su pipeline es text-generation con soporte conversacional y su idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.8-27B; detalles internos no disponibles) |
| Parametros totales | 27B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en el repositorio principal; cuantizaciones GGUF en flintglass/PrismSQL-DuckDB-27B-GGUF (tipos concretos no disponibles) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B y se ajusta mediante LoRA SFT de rango 32 usando la infraestructura Tinker. El entrenamiento se realizó exclusivamente sobre flintglass/PrismSQL-DuckDB-Hard-Corpus, un corpus 100% sintético de SQL analítico OLAP verificado por ejecución dual en DuckDB, distribuido en 14 dominios de entrenamiento. La verificación dual implica ejecutar cada consulta generada contra dos instantáneas de base de datos: una muestra visible y una instantánea oculta con casos límite (NULLs, empates, denominadores cero, particiones vacías y fechas en los límites).

El corpus fue sintetizado mediante un pipeline oráculo de ejecución DuckDB con dos modelos (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) bajo licencia Apache-2.0. El checkpoint seleccionado corresponde a la época 2, elegido estrictamente sobre validation.jsonl (300 tareas, mejor val Both-DB Pass@1 de 65,00%). No se mencionan técnicas de RLHF, DPO ni decodificación especulativa en la información disponible.

## Capacidades

- Generación de SQL analítico (OLAP) para DuckDB, incluyendo consultas con agregaciones, funciones de ventana, particiones y expresiones condicionales.
- Traducción de lenguaje natural a SQL (text-to-SQL) en el dominio analítico.
- Manejo de casos límite: NULLs, empates, denominadores cero, particiones vacías y fechas en los límites.
- Generación conversacional (pipeline_tag: conversational).
- Evaluación verificada por ejecución real en DuckDB, no solo por coincidencia textual.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades de visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente de analítica de datos en producción: el modelo traduce preguntas de negocio en lenguaje natural a consultas SQL ejecutables sobre DuckDB, con una tasa de validez SQL del 89,80% y una tasa de éxito de ejecución dual del 68,40%, lo que reduce la intervención manual en pipelines de BI.
- Generación de consultas OLAP complejas: adecuado para informes con funciones de ventana, agregaciones condicionales y particiones, donde los modelos generalistas fallan por casos límite (NULLs, denominadores cero) que este ajuste ha cubierto explícitamente en el corpus de entrenamiento.
- Integración en herramientas de self-service analytics: el modelo puede incrustarse en un editor SQL asistido para sugerir consultas DuckDB a analistas, con menor consumo de tokens (201,3 de media frente a 239,9 del base) y, por tanto, menor coste por consulta.
- Validación y corrección de SQL existente: el modelo puede recibir una consulta y un esquema y proponer una versión corregida, aprovechando su entrenamiento sobre instantáneas con datos sucios y casos límite.
- Automatización de pruebas de regresión SQL: en un pipeline de CI/CD, el modelo puede generar consultas de prueba y variantes que cubran casos límite (empates, particiones vacías) para validar cambios en el esquema o en el motor.
- Documentación y explicación de consultas: el modelo puede generar explicaciones en inglés de consultas SQL analíticas complejas, útil para onboarding de equipos de datos.
- Prototipado rápido de cuadros de mando: al generar SQL DuckDB válido en la mayoría de los casos, acelera la construcción de métricas y agregados en entornos de desarrollo.

## Benchmarks y rendimiento

Evaluación sobre PrismSQL-DuckDB-Hard (hard_test, n = 500 tareas / 1.000 instantáneas DuckDB, 4 dominios no vistos), con temperature=0.0, max_tokens=512 y ejecución real aislada contra instantánea visible y oculta:

| Modelo | Both-DB Exec Pass@1 | Sample DB Exact | Valid SQL Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| flintglass/PrismSQL-DuckDB-27B (Ep 2) | 68,40% | 80,00% | 89,80% | 201,3 |
| Qwen/Qwen3.8-27B (base sin ajustar) | 55,80% | 67,60% | 83,60% | 239,9 |
| Gemma-4-31B-IT | 64,60% | 74,20% | 86,20% | 223,2 |
| Qwen3.8-27B | 56,00% | 65,60% | 84,20% | 237,4 |
| GPT-OSS-120B | 53,40% | 60,80% | 71,20% | 326,3 |
| DeepSeek-V3.2 | 52,20% | 63,00% | 82,00% | 238,9 |
| Qwen3.6-35B-A3B | 46,80% | 54,60% | 77,80% | 257,9 |

El ajuste mejora al base en 12,60 puntos en Both-DB Exec Pass@1 y reduce el consumo medio de tokens un 16,1%. Los baselines frontier se evaluaron zero-shot sin ajuste sobre este corpus.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio BF16 ocupa 56,5 GB, por lo que la inferencia en BF16 requiere del orden de 54-60 GB de VRAM (estimación basada en el tamaño del repo, no en el recuento verificado de parámetros).
- GPU recomendadas: para BF16, A100 80GB, H100 80GB o configuraciones multi-GPU; para cuantizaciones GGUF de menor precisión, GPUs de 24-48 GB (RTX 4090, A6000, L40S) podrían ser suficientes según el tipo de cuantización, dato no confirmado en la información disponible.
- Cabe en consumer GPU: probablemente con cuantizaciones GGUF agresivas en GPUs de 24 GB, aunque no se confirma en la información proporcionada.
- Opciones de despliegue: llama.cpp y Ollama mediante el repositorio GGUF; vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Both-DB Exec Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSQL-DuckDB-27B | 27B | No disponible | 68,40% | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | 55,80% | Apache-2.0 (según base) | Hugging Face |
| Gemma-4-31B-IT | 31B | No disponible | 64,60% | No disponible | Hugging Face |
| GPT-OSS-120B | 120B | No disponible | 53,40% | No disponible | Hugging Face |
| DeepSeek-V3.2 | No disponible | No disponible | 52,20% | No disponible | Hugging Face |

La comparativa se limita al benchmark PrismSQL-DuckDB-Hard; no hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en SQL analítico para DuckDB; su rendimiento en otras tareas de generación de texto o en otros dialectos SQL (PostgreSQL, MySQL, T-SQL) no está evaluado y probablemente sea inferior al de su base.
- Idioma limitado al inglés: no se garantiza calidad en consultas o explicaciones en castellano u otros idiomas.
- El corpus de entrenamiento es 100% sintético y generado por dos modelos (gemma-4-26b-a4b-it y gpt-oss-120b); puede heredar sesgos o patrones de esos generadores y no cubrir distribuciones reales de esquemas empresariales.
- La evaluación se realizó sobre dominios no vistos, pero dentro de la misma distribución sintética; el rendimiento en esquemas reales de producción podría degradarse.
- Riesgo de alucinación de columnas, tablas o funciones SQL no presentes en el esquema; se recomienda validación por ejecución antes de usar en producción.
- La tasa de validez SQL es del 89,80%, lo que implica que aproximadamente 1 de cada 10 consultas generadas no es SQL válido y requiere filtrado o reintento.
- El recuento de parámetros de 27B no está verificado según la propia ficha de Hugging Face; el tamaño del repositorio (56,5 GB) es coherente con BF16 pero no confirma el dato.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.8-27B debe verificarse por separado para confirmar compatibilidad de licencias en despliegues comerciales.
- No hay información sobre soporte de tool calling, agentes ni contexto largo; no asumir estas capacidades en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismSQL-DuckDB-27B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismSQL-DuckDB-27B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
