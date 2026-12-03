# flintglass/PrismSQL-8B

## Resumen

PrismSQL-8B es un modelo especializado en text-to-SQL desarrollado por flintglass, un fine-tune de Qwen3-8B orientado exclusivamente a la generación de consultas SQLite válidas y ejecutables. El modelo resuelve el problema de traducir lenguaje natural y esquemas de bases de datos relacionales a SQL correcto, un caso de uso crítico en herramientas de analítica, agentes de datos y automatización de BI. Su relevancia radica en que alcanza un 82,40% de precisión de ejecución verificada sobre 1.000 esquemas retenidos, superando según el autor a modelos de 27B y 35B-A3B del mismo stack, con solo 8.190 millones de parámetros.

La arquitectura subyacente es la de Qwen3-8B, un transformer denso de 8B parámetros con licencia Apache-2.0. El entrenamiento se realizó mediante RLVR (Reinforcement Learning with Verifiable Rewards) con ejecución real contra SQLite, sin etiquetas sintéticas ni destilación de modelos propietarios. El modelo está pensado para entornos de producción con recursos limitados: según el autor, funciona en GPUs de consumo de 8 GB y portátiles de 16 GB, y existe una familia de cuantizaciones GGUF publicada por el mismo autor.

El modelo está disponible en Hugging Face con licencia Apache-2.0, formato safetensors, y soporte para transformers y text-generation-inference. Su ámbito declarado es el inglés y su pipeline es text-generation conversacional. Es una opción especialmente interesante para equipos que necesitan un generador de SQL fiable sin depender de APIs externas ni de modelos de gran tamaño.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q6_K, Q8_0 (repo separado); BF16 nativo |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso de 8B parámetros. El fine-tune se realizó con RLVR (Reinforcement Learning with Verifiable Rewards) en modalidad on-policy, usando PPO-Clipped GRPO durante 50 pasos con K=8 rollouts por prompt. La particularidad del método es que cada rollout candidato de SQL se ejecuta en vivo contra una base de datos SQLite aislada y se verifica por equivalencia de conjuntos de resultados, sin etiquetas generadas por LLM ni destilación de modelos propietarios. El ajuste se aplicó mediante LoRA con r=64, fusionado limpiamente en los pesos BF16 nativos.

La innovación técnica principal es el bucle de recompensa verificable contra ejecución real: el modelo aprende de si la consulta generada produce el resultado correcto, no de si se parece a una referencia. Esto explica las mejoras reportadas en consultas complejas (joins múltiples, agregaciones, subconsultas). El modelo soporta el modo sin razonamiento explícito (`enable_thinking=False` en la plantilla de chat de Qwen3), que es el modo recomendado para la evaluación publicada.

## Capacidades

- Generación de consultas SQLite a partir de un esquema DDL y una pregunta en lenguaje natural.
- Producción de SQL limpio y conciso: 88,4% de SQL ejecutable en crudo con una media de 31,1 tokens por consulta.
- Manejo de consultas complejas: joins simples y múltiples, agregaciones y subconsultas.
- Salida restringida a una única consulta SQL sin explicaciones ni markdown, según el prompt de sistema recomendado.
- Soporte de plantilla de chat conversacional de Qwen3 (roles system/user/assistant).
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Asistentes de analítica de datos: el modelo traduce preguntas de negocio a SQLite sobre esquemas conocidos, con una tasa de ejecución correcta del 82,40% en la evaluación del autor, lo que permite integrarlo en interfaces de consulta en lenguaje natural.
- Agentes de datos autónomos: al generar SQL limpio y conciso (31,1 tokens de media), encaja en pipelines de agentes que encadenan generación, ejecución y validación de resultados con bajo coste por paso.
- Herramientas de BI embebidas: su tamaño de 8B y la disponibilidad de GGUF Q4_K_M permiten desplegarlo en portátiles de 16 GB o GPUs de consumo de 8 GB, ideal para aplicaciones de escritorio o entornos sin GPU de datacenter.
- Automatización de informes internos: dado un esquema de base de datos SQLite, el modelo genera consultas para extraer métricas recurrentes, reduciendo el trabajo manual de analistas.
- Generación de consultas para tests y fixtures: los equipos de ingeniería pueden usar el modelo para producir consultas de verificación sobre bases de datos de prueba, aprovechando su precisión en joins y agregaciones.
- Prototipado de productos text-to-SQL: sirve como baseline especializado y ligero frente a modelos generalistas de mayor tamaño, con licencia Apache-2.0 que permite uso comercial sin restricciones adicionales.
- Educación y formación en SQL: el modelo puede generar consultas de referencia sobre esquemas didácticos, con salida directa sin explicaciones que el usuario puede ejecutar y comprobar.

## Benchmarks y rendimiento

Evaluación del autor sobre 1.000 esquemas estrictamente retenidos, con temperatura 0,0 y `enable_thinking=False`, verificación por ejecución real en SQLite y comparación exacta de conjuntos de resultados:

| Modelo | Parametros | Overall Exec | Complex SQL (hard_sql) | Macro Complexity | Single Join | Multi-Join | Aggregation | Subqueries | Avg Tok |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3-8B (base) | 8B | 80,30% | 68,85% | 63,34% | 72,86% | 47,06% | 69,64% | 75,51% | 29,4 |
| flintglass/PrismSQL-8B | 8B | 82,40% | 74,07% | 65,67% | 81,43% | 52,94% | 74,55% | 77,55% | 31,1 |
| Delta vs base | — | +2,10 | +5,22 | +2,33 | +8,57 | +5,88 | +4,91 | +2,04 | +1,7 |

El autor afirma que estos resultados superan a modelos de 27B y 35B-A3B del mismo stack Flintglass, aunque no se incluyen en la información disponible las cifras concretas de esos modelos para verificar la comparación. Tampoco se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 16,4 GB de pesos, por lo que requiere unos 17-18 GB de VRAM para cargar el modelo completo; con cuantización GGUF Q4_K_M, en torno a 5 GB; Q5_K_M, unos 6 GB; Q6_K, unos 7 GB; Q8_0, unos 9 GB.
- GPU recomendadas: A100 40 GB o H100 para BF16 con contexto largo; RTX 4090 (24 GB) para BF16; RTX 3090/4080 para cuantizaciones altas.
- Cabe en GPU de consumo: sí, según el autor, en cualquier GPU de 8 GB con cuantización Q4_K_M y en portátiles de 16 GB de RAM.
- Opciones de despliegue: transformers (BF16), llama.cpp y Ollama mediante los GGUF publicados, text-generation-inference (TGI) y endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall Exec (SQLite) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| flintglass/PrismSQL-8B | 8B | no disponible | 82,40% | Apache-2.0 | Hugging Face, GGUF |
| Qwen/Qwen3-8B (base) | 8B | no disponible | 80,30% | Apache-2.0 | Hugging Face |
| Modelos del stack Flintglass de 27B y 35B-A3B | 27B / 35B-A3B | no disponible | inferiores según el autor (sin cifras publicadas) | no disponible | no disponible |

La comparación con alternativas externas al stack (por ejemplo, modelos text-to-SQL especializados de otros autores) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en SQLite; no se ha validado para otros dialectos SQL como PostgreSQL, MySQL o T-SQL.
- Idioma declarado únicamente inglés: el rendimiento en preguntas en castellano u otros idiomas no está documentado y puede degradarse.
- Riesgo de alucinación de tablas, columnas o funciones que no existen en el esquema; la verificación por ejecución es recomendable en producción.
- La longitud de contexto no está especificada en la información disponible, lo que dificulta planificar esquemas muy grandes.
- Los benchmarks publicados han sido generados por el propio autor del modelo, sin validación independiente; conviene tratarlos con cautela.
- El modelo base Qwen3 puede arrastrar sesgos presentes en sus datos de entrenamiento; no se documentan evaluaciones de sesgo específicas.
- Aunque la licencia Apache-2.0 permite uso comercial, el modelo no incluye garantías y el autor no documenta limitaciones de seguridad ni filtros de contenido.
- El modo `enable_thinking` de Qwen3 está desactivado en la evaluación publicada; activarlo puede alterar el formato de salida y romper la expectativa de SQL limpio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismSQL-8B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismSQL-8B-GGUF
- Colección Flintglass Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
