# flintglass/PrismGraphQL-9B

## Resumen

PrismGraphQL-9B es un adaptador LoRA PEFT de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por flintglass. Su objetivo es especializar al modelo en la generacion de consultas GraphQL validas contra esquemas (SDL) y ejecutables por resolvers reales, entrenado exclusivamente sobre el corpus sintetico PrismGraphQL-Hard-Corpus, que cubre 14 dominios de API de entrenamiento. El modelo resuelve el problema de producir GraphQL sintacticamente correcto pero semanticamente invalido, un fallo frecuente en modelos generalistas cuando se enfrentan a esquemas complejos con directivas, tipos union/interface y variables.

La relevancia actual reside en su evaluacion: supera al modelo base sin ajustar en +27 puntos porcentuales de Pass@1 en la tarea All-3-Fixture, y supera tambien a modelos frontier de mayor tamano como GPT-OSS-120B, DeepSeek-V3.2, Gemma-4-31B-IT y Qwen3.8-27B en el benchmark especifico PrismGraphQL-Hard, con un promedio de 134,7 tokens por respuesta (13,6 % menos que el base). El adaptador se distribuye bajo licencia Apache-2.0 y tambien existe una version GGUF para inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3.5-9B) con adaptador LoRA PEFT |
| Parametros totales | 9B (modelo base); el repositorio contiene solo el adaptador LoRA (0,5 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en flintglass/PrismGraphQL-9B-GGUF; cuantizaciones concretas no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, adaptador PEFT); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo es un ajuste fino con LoRA (PEFT) sobre Qwen/Qwen3.5-9B, un transformer decoder-only de 9.000 millones de parametros. El entrenamiento es SFT puro sobre el dataset sintetico flintglass/PrismGraphQL-Hard-Corpus, generado por un pipeline dual-model con oraculo de ejecucion basado en graphql-core (google/gemma-4-26b-a4b-it + openai/gpt-oss-120b). El corpus contiene consultas GraphQL validadas contra esquema y ejecutadas por resolvers, distribuidas en 14 dominios de API de entrenamiento y con tres fixtures por tarea (fixture visible mas dos fixtures ocultos con variables cambiadas, directivas invertidas, nulos y tipos union/interface).

El checkpoint seleccionado es el Epoch 2, elegido estrictamente sobre validation.jsonl (300 tareas, mejor val All-3 Pass@1 de 86,67 %). No se menciona uso de RLHF ni DPO. La evaluacion se realizo con temperature=0.0 y max_tokens=512, usando validacion SDL de graphql-core y ejecucion de resolvers en vivo sobre el fixture visible y los dos ocultos.

## Capacidades

- Generacion de consultas GraphQL validas contra esquemas SDL, incluyendo directivas, variables, tipos union e interface y valores nulos.
- Razonamiento sobre esquemas de API y backend: el modelo interpreta el esquema y produce consultas ejecutables por resolvers reales.
- Generacion de texto conversacional y text-generation en ingles.
- Salidas mas concisas que el modelo base (134,7 tokens de media frente a 155,9, una reduccion del 13,6 %).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion automatica de consultas GraphQL para clientes frontend: el modelo recibe el esquema SDL y una descripcion en lenguaje natural y devuelve una consulta validada contra el esquema y ejecutable, reduciendo errores de sintaxis y de seleccion de campos en integraciones con APIs GraphQL.
- Validacion y reparacion de consultas en pipelines de CI/CD: se puede integrar el modelo para reescribir o corregir consultas que fallan la validacion SDL o la ejecucion contra resolvers, aprovechando su entrenamiento con oraculo de ejecucion.
- Asistencia a desarrolladores de backend: generacion de queries de prueba y fixtures para esquemas con tipos union/interface y directivas, escenarios donde los modelos generalistas fallan con frecuencia.
- Migracion entre dominios de API: el modelo fue entrenado sobre 14 dominios y evaluado en 4 dominios no vistos, lo que lo hace adecuado para adaptarse a esquemas nuevos sin reentrenamiento.
- Documentacion tecnica interactiva: generacion de ejemplos de consultas GraphQL a partir de la documentacion de un esquema, con salidas concisas (media de 134,7 tokens) adecuadas para interfaces de chat.
- Evaluacion comparativa de calidad de APIs: uso del modelo como generador de referencia en benchmarks internos de validacion de consultas, dado que supera a modelos frontier en la tarea PrismGraphQL-Hard.
- Despliegue local en entornos con recursos limitados: el adaptador GGUF permite ejecutar el modelo en hardware consumer mediante llama.cpp u Ollama, sin depender de APIs externas.

## Benchmarks y rendimiento

Evaluacion en PrismGraphQL-Hard (hard_test, n = 500 tareas / 1.500 ejecuciones GraphQL, 4 dominios no vistos), temperature=0.0, max_tokens=512, validacion SDL con graphql-core y ejecucion de resolvers en el fixture visible y dos fixtures ocultos.

| Modelo | All-3-Fixture Pass@1 | Sample Exact | Hidden-2 Exact | Schema-Valid | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismGraphQL-9B (Trained, Ep 2) | 87,80 % | 90,80 % | 89,20 % | 95,80 % | 134,7 |
| Qwen/Qwen3.5-9B (Untuned Base) | 60,80 % | 63,00 % | 62,00 % | 71,20 % | 155,9 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 81,60 % | 84,40 % | 82,60 % | 88,00 % | 287,7 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 81,00 % | 84,00 % | 83,00 % | 91,80 % | 150,7 |
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 79,80 % | 81,80 % | 81,80 % | 94,80 % | 160,9 |
| Qwen3.8-27B (qwen/qwen3.8-27b) | 78,60 % | 81,40 % | 80,00 % | 86,20 % | 152,0 |
| Qwen3.6-35B-A3B (qwen/qwen3.6-35b-a3b) | 60,00 % | 62,00 % | 61,20 % | 68,40 % | 153,2 |

Nota del autor: todas las particiones usan dominios de API estrictamente disjuntos sintetizados por el mismo pipeline Apache-2.0 con oraculo de ejecucion graphql-core. Los baselines frontier de OpenRouter se evaluaron zero-shot sin ajuste fino sobre este corpus.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA pesa 0,5 GB y debe cargarse sobre el modelo base Qwen/Qwen3.5-9B. Con cuantizacion de 4 bits, el modelo base requiere aproximadamente 5-6 GB de VRAM; con 8 bits, aproximadamente 9-10 GB; en fp16, aproximadamente 18-20 GB. Estimaciones orientativas, no publicadas por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano del modelo base (9B), GPUs consumer de gama alta como RTX 4090 (24 GB) pueden ejecutar el modelo en fp16 o cuantizado; GPUs de datacenter como A100 u H100 no son necesarias para el modelo base.
- Cabe en consumer GPU: si, en GPUs con 8 GB o mas de VRAM usando cuantizacion GGUF de 4 bits.
- Opciones de despliegue: PEFT + transformers para el adaptador LoRA (codigo de carga incluido en la model card), llama.cpp u Ollama para la version GGUF (flintglass/PrismGraphQL-9B-GGUF). vLLM y TGI no estan mencionados en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-3-Fixture Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismGraphQL-9B | 9B (adaptador LoRA sobre Qwen3.5-9B) | no disponible | 87,80 % | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| Qwen/Qwen3.5-9B (base sin ajustar) | 9B | no disponible | 60,80 % | no disponible | Hugging Face |
| GPT-OSS-120B | 120B | no disponible | 81,60 % | no disponible | openai/gpt-oss-120b |
| DeepSeek-V3.2 | no disponible | no disponible | 81,00 % | no disponible | deepseek/deepseek-v3.2 |
| Gemma-4-31B-IT | 31B | no disponible | 79,80 % | no disponible | google/gemma-4-31b-it |

## Limitaciones y advertencias

- Entrenamiento exclusivamente sintetico: el corpus PrismGraphQL-Hard-Corpus es 100 % sintetico y generado por dos modelos (gemma-4-26b-a4b-it y gpt-oss-120b), lo que puede introducir sesgos de distribucion propios del generador y limitar la generalizacion a esquemas GraphQL reales fuera de esa distribucion.
- Solo ingles: el modelo esta etiquetado con language: en; no hay evidencia de soporte multilingue.
- Riesgo de alucinacion en esquemas fuera de dominio: aunque fue evaluado en 4 dominios no vistos, el rendimiento puede degradarse en esquemas con convenciones muy distintas a las del corpus de entrenamiento.
- Dependencia del modelo base: el repositorio contiene solo el adaptador LoRA; es obligatorio cargar Qwen/Qwen3.5-9B y sus terminos de licencia aplican adicionalmente.
- Contexto no documentado: la longitud de contexto del modelo base no se indica en la informacion disponible; no conviene asumir ventanas largas para esquemas extensos.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B tiene su propia licencia que debe verificarse antes de produccion.
- Sin datos de tool calling ni de agentes: no hay evidencia publicada de soporte para function calling o razonamiento multi-paso, por lo que no debe asumirse en produccion.
- Repositorio sin descargas ni likes en el momento de la consulta (0 descargas, 0 likes), lo que implica ausencia de validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGraphQL-9B
- Version GGUF: https://huggingface.co/flintglass/PrismGraphQL-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGraphQL-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
