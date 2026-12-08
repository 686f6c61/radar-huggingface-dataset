# flintglass/PrismSQL-8B

## Resumen
PrismSQL-8B es un modelo especializado en text-to-SQL desarrollado por flintglass, construido mediante fine-tuning del modelo base Qwen/Qwen3-8B (8.190.735.360 parametros). Su proposito es convertir esquemas de bases de datos SQLite y preguntas en lenguaje natural en consultas SQL ejecutables, con especial enfasis en consultas complejas (joins multiples, subconsultas, agregaciones).

La relevancia del modelo radica en su metodo de entrenamiento: RLVR (Reinforcement Learning with Verifiable Rewards) on-policy con ejecucion real contra SQLite, usando GRPO con clipping tipo PPO. Cada rollout candidato se ejecuta contra una base de datos SQLite aislada y se verifica por equivalencia de conjuntos de resultados, sin etiquetas sinteticas de LLM ni destilacion de modelos propietarios.

Con 8B parametros, el modelo reporta superar a alternativas de 27B y 35B-A3B en precision de ejecucion global (82,40%) y en precision de complejidad macro (65,67%) segun la evaluacion del autor sobre 1.000 esquemas retenidos. Esta disponible en BF16 (safetensors) y en cuantizaciones GGUF Q4_K_M, Q5_K_M, Q6_K y Q8_0, lo que permite ejecutarlo en GPU de consumo con 8 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors); GGUF Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento
El modelo parte de la arquitectura transformer decoder-only de Qwen3-8B (Apache-2.0). El fine-tuning se realizo con RLVR on-policy puro sobre ejecucion real en SQLite, usando GRPO con clipping tipo PPO durante 50 pasos, K=8 rollouts por prompt y LoRA con r=64 fusionado limpiamente en los pesos nativos BF16. La recompensa se obtiene ejecutando cada SQL candidato contra una base de datos SQLite aislada y comprobando la equivalencia exacta del conjunto de resultados, sin etiquetas generadas por LLM ni destilacion de modelos propietarios.

Los datos de entrenamiento provienen estrictamente de conjuntos con licencia Apache-2.0: flintglass/PrismSQL-Hard-Corpus y/o gretelai/synthetic_text_to_sql. El autor advierte que el split de test de PrismSQL-Hard comparte el mismo pipeline generador sintetico que el split de entrenamiento (esquemas y consultas disjuntos, pero no son datos OOD redactados por humanos). No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades
- Generacion de consultas SQLite a partir de esquema y pregunta en lenguaje natural.
- Razonamiento sobre consultas complejas: joins simples y multiples, agregaciones y subconsultas.
- Salida concisa de SQL limpio y ejecutable (88,4% de SQL crudo ejecutable con una media de 31,1 tokens).
- Modo sin razonamiento explicito (enable_thinking=False) para respuestas directas de SQL.
- Soporte de plantilla de chat conversacional via apply_chat_template.
- Capacidad multilingue limitada al ingles (idioma declarado: en).
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso
- Generacion de SQL en asistentes de analitica: el modelo traduce preguntas de negocio sobre un esquema SQLite a consultas ejecutables, con salida directa sin explicaciones, adecuada para integrarse en interfaces de consulta.
- Automatizacion de informes ad-hoc: dado un esquema de tablas de pedidos y clientes, genera consultas de agregacion (top N por importe, totales por region) que pueden lanzarse contra la base de datos en produccion.
- Integracion en pipelines de BI: al producir SQL limpio y conciso (media de 31,1 tokens), reduce el postprocesado necesario antes de ejecutar la consulta en herramientas de visualizacion.
- Educacion y validacion de esquemas: sirve como generador de referencia de consultas correctas para comparar con las de estudiantes o sistemas, gracias a su verificacion por ejecucion.
- Despliegue en entornos con recursos limitados: con cuantizacion GGUF Q4_K_M puede ejecutarse en GPU de consumo de 8 GB o portatiles de 16 GB, lo que permite incorporar text-to-SQL en aplicaciones locales o de borde.
- Prototipado rapido de agentes de datos: su formato conversacional y su salida determinista (temperature=0.0) facilitan integrarlo como componente de generacion de SQL dentro de flujos de agentes que orquestan consultas.

## Benchmarks y rendimiento
Evaluacion del autor sobre 1.000 esquemas retenidos, ejecucion real en SQLite, temperature=0.0 y enable_thinking=False:

| Modelo | Parametros | Overall Exec | Complex SQL (hard_sql) | Macro Complexity | Single Join | Multi-Join | Aggregation | Subqueries | Avg Tok |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3-8B (base) | 8B | 80,30% | 68,85% | 63,34% | 72,86% | 47,06% | 69,64% | 75,51% | 29,4 |
| flintglass/PrismSQL-8B | 8B | 82,40% | 74,07% | 65,67% | 81,43% | 52,94% | 74,55% | 77,55% | 31,1 |
| Delta vs base | — | +2,10 | +5,22 | +2,33 | +8,57 | +5,88 | +4,91 | +2,04 | +1,7 |

Baselines del leaderboard.json verificados en PrismSQL-Hard segun el autor: GPT-OSS-120B 92,61%, Qwen3.8-27B 91,91%, Gemma-4-31B-IT 91,49%, Qwen3.6-35B-A3B 90,38%, DeepSeek-V3.2 89,68%. El autor advierte que el test de PrismSQL-Hard comparte pipeline generador con el entrenamiento, por lo que estos resultados no constituyen una evaluacion OOD independiente.

## Requisitos de hardware
- VRAM estimada: BF16 requiere aproximadamente 16,4 GB para los pesos; GGUF Q4_K_M alrededor de 5 GB, Q5_K_M unos 6 GB, Q6_K unos 7 GB y Q8_0 unos 9 GB (estimaciones segun el tamano del repo y la cuantizacion).
- GPU recomendadas: A100 o H100 para BF16 con throughput alto; RTX 4090 (24 GB) para BF16 o cuantizaciones altas; GPU de consumo con 8 GB para Q4_K_M.
- Cabe en GPU de consumo: si, con cuantizacion GGUF Q4_K_M en 8 GB de VRAM; portatiles de 16 GB segun el autor.
- Opciones de despliegue: transformers (BF16), llama.cpp u Ollama con los GGUF publicados, text-generation-inference (tag endpoints_compatible) y vLLM como opcion habitual para transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall Exec (PrismSQL-Hard) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| PrismSQL-8B | 8B | no disponible | 82,40% | Apache-2.0 | Hugging Face (BF16 y GGUF) |
| Qwen3-8B (base) | 8B | no disponible | 80,30% | Apache-2.0 | Hugging Face |
| Qwen3.8-27B | 27B | no disponible | 91,91% | no disponible | no disponible |
| Qwen3.6-35B-A3B | 35B (MoE, 3B activos) | no disponible | 90,38% | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 89,68% | no disponible | no disponible |

Nota: los resultados de los modelos comparados provienen del leaderboard.json citado por el autor del modelo; no se dispone de verificacion independiente.

## Limitaciones y advertencias
- El test de PrismSQL-Hard comparte el mismo pipeline generador sintetico que el split de entrenamiento; los resultados no son una evaluacion OOD redactada por humanos.
- Solo soporta el idioma ingles segun la model card; el rendimiento en otros idiomas no esta documentado.
- Especializado en SQLite: puede no generalizar correctamente a otros dialectos SQL (PostgreSQL, MySQL, etc.).
- Riesgo de alucinacion en esquemas desconocidos o consultas ambiguas; conviene validar la ejecucion contra la base de datos real.
- No se documentan sesgos especificos, pero al derivar de Qwen3-8B puede heredar sesgos del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre exactitud en produccion.
- No se documentan capacidades de tool calling, agentes ni contexto largo; la longitud de contexto no esta indicada.
- Entrenamiento con solo 50 pasos de RLVR; el ajuste es relativamente acotado y puede no cubrir todos los patrones SQL.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismSQL-8B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismSQL-8B-GGUF
- Coleccion Flintglass Prism Open Agent and RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de entrenamiento: flintglass/PrismSQL-Hard-Corpus (referenciado en la model card)
- Dataset de entrenamiento: gretelai/synthetic_text_to_sql (referenciado en la model card)
