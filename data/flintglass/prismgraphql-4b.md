# flintglass/PrismGraphQL-4B

## Resumen

PrismGraphQL-4B es un adaptador LoRA PEFT de ajuste fino supervisado (SFT) desarrollado por flintglass sobre el modelo base Qwen/Qwen3.5-4B. Su propósito es la generación de consultas GraphQL válidas y ejecutables contra esquemas de API reales, un dominio históricamente problemático para los modelos de lenguaje generalistas debido a la necesidad de respetar tipos, directivas, uniones e interfaces definidas en un SDL (Schema Definition Language).

El modelo se entrena exclusivamente con el corpus sintético PrismGraphQL-Hard-Corpus, compuesto por consultas GraphQL validadas contra esquema y ejecutadas contra resolvers reales en 14 dominios de API durante el entrenamiento. El repositorio ocupa 0,4 GB y contiene únicamente los pesos del adaptador LoRA (adapter_model.safetensors), no el modelo completo fusionado.

Su relevancia radica en que, según la evaluación publicada por el autor, un modelo de 4B parámetros ajustado con LoRA supera en tareas de generación GraphQL a modelos frontera mucho mayores como GPT-OSS-120B, DeepSeek-V3.2 o Gemma-4-31B-IT, lo que demuestra que el ajuste fino especializado con datos verificados por ejecución puede compensar una diferencia de escala de más de un orden de magnitud en dominios estructurados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) con adaptador LoRA PEFT |
| Parametros totales | 4B (modelo base); tamano del adaptador LoRA no disponible |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (flintglass/PrismGraphQL-4B-GGUF); niveles concretos no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA SFT sobre Qwen/Qwen3.5-4B, un transformer decoder-only denso de 4.000 millones de parámetros. No se trata de un modelo MoE ni de una arquitectura híbrida. El adaptador se distribuye en formato PEFT (adapter_model.safetensors) y requiere cargar el modelo base para su uso con la librería peft de Hugging Face, o bien emplear la versión GGUF fusionada para inferencia local con llama.cpp u Ollama.

El entrenamiento se realizó exclusivamente sobre el dataset sintético flintglass/PrismGraphQL-Hard-Corpus, generado mediante un pipeline dual-model con oráculo de ejecución basado en graphql-core (los modelos generadores citados en la model card son google/gemma-4-26b-a4b-it y openai/gpt-oss-120b). Cada consulta se validó contra el esquema SDL y se ejecutó contra resolvers reales en 14 dominios de API durante el entrenamiento. La evaluación se realizó sobre 500 tareas (1.500 ejecuciones GraphQL) en cuatro dominios no vistos, con validación SDL mediante graphql-core y ejecución contra resolvers en un fixture visible y dos fixtures ocultos con variables cambiadas, directivas invertidas, valores nulos y tipos unión/interfaz. El checkpoint seleccionado fue la época 3, elegida estrictamente por mejor Pass@1 All-3 en validation.jsonl (300 tareas, 84,00 %). No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generación de consultas GraphQL válidas contra esquemas SDL, incluyendo tipos unión, interfaces, directivas y variables.
- Razonamiento estructurado orientado a esquemas de API y backend.
- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Especialización en dominios de API backend: según la model card, cubre 14 dominios durante entrenamiento y generaliza a dominios no vistos en evaluación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo thinking: no disponible en la información proporcionada.
- Visión o audio: no disponible.

## Casos de uso

- Generación automática de consultas GraphQL en herramientas de desarrollo: el modelo produce consultas validadas contra el SDL del esquema, lo que permite integrarlo en asistentes de IDE o generadores de clientes GraphQL que necesitan consultas sintácticamente correctas y ejecutables contra el resolver.
- Validación y reparación de consultas en pipelines de CI/CD: dado que el modelo fue entrenado con validación por ejecución contra resolvers, puede emplearse para generar consultas de prueba que se ejecutan contra un entorno de staging y detectar roturas de esquema antes del despliegue.
- Migración de APIs REST a GraphQL: el modelo puede traducir operaciones de negocio descritas en lenguaje natural o en especificaciones OpenAPI a consultas GraphQL equivalentes sobre el esquema destino, reduciendo el trabajo manual de definición de queries.
- Documentación interactiva de APIs: integrado en portales de desarrollador, puede generar ejemplos de consultas para cada campo del esquema a partir de la descripción del SDL, con la ventaja de producir consultas que pasan validación.
- Automatización de pruebas de integración: el modelo puede generar baterías de consultas que cubren tipos unión, interfaces y directivas, útiles para probar la cobertura de resolvers en entornos de test.
- Asistencia en plataformas low-code o BFF (backend for frontend): en herramientas donde el usuario describe los datos que necesita, el modelo traduce esa descripción a una query GraphQL concreta contra el esquema expuesto, con un tamaño de modelo (4B) que permite despliegue en infraestructura modesta.
- Generación de operaciones en entornos con recursos limitados: al ser un adaptador LoRA sobre un modelo de 4B con versión GGUF, es viable ejecutarlo en GPUs de consumo o incluso CPU para tareas de generación de consultas en herramientas locales de desarrollo.

## Benchmarks y rendimiento

Evaluación sobre PrismGraphQL-Hard (hard_test, n = 500 tareas / 1.500 ejecuciones GraphQL, 4 dominios no vistos), con temperature=0.0 y max_tokens=512, validación SDL con graphql-core y ejecución contra resolvers en un fixture visible y dos ocultos.

| Modelo | All-3-Fixture Pass@1 | Sample Exact | Hidden-2 Exact | Schema-Valid | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismGraphQL-4B (Ep 3) | 88,40 % | 91,60 % | 89,60 % | 96,00 % | 136,0 |
| Qwen/Qwen3.5-4B (base sin ajustar) | 40,60 % | 42,40 % | 41,00 % | 51,60 % | 159,1 |
| GPT-OSS-120B | 81,60 % | 84,40 % | 82,60 % | 88,00 % | 287,7 |
| DeepSeek-V3.2 | 81,00 % | 84,00 % | 83,00 % | 91,80 % | 150,7 |
| Gemma-4-31B-IT | 79,80 % | 81,80 % | 81,80 % | 94,80 % | 160,9 |
| Qwen3.8-27B | 78,60 % | 81,40 % | 80,00 % | 86,20 % | 152,0 |
| Qwen3.6-35B-A3B | 60,00 % | 62,00 % | 61,20 % | 68,40 % | 153,2 |

Nota del autor: los baselines frontera se evaluaron zero-shot sin ajuste fino sobre este corpus. Todos los splits usan dominios de API estrictamente disjuntos sintetizados por el mismo pipeline dual-model con oráculo de ejecución graphql-core.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como referencia orientativa para un modelo denso de 4B, la inferencia en fp16 requiere aproximadamente 8-9 GB de VRAM, y en cuantización de 4 bits alrededor de 3-4 GB; estos valores son estimaciones generales para modelos de este tamaño y no cifras publicadas por el autor.
- GPU recomendadas: no disponibles en la información proporcionada. Un modelo de 4B en fp16 cabe en GPUs de consumo como RTX 3090, RTX 4080 o RTX 4090; en cuantización 4-bit cabe en GPUs con 6-8 GB de VRAM.
- Cabe en consumer GPU: sí, previsiblemente en GPUs de consumo con 8 GB o más en cuantización, y en 16 GB o más en fp16, según el tamaño del modelo base.
- Opciones de despliegue: PEFT + transformers para el adaptador LoRA; llama.cpp u Ollama para la versión GGUF fusionada (flintglass/PrismGraphQL-4B-GGUF). vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-3 Pass@1 (PrismGraphQL-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismGraphQL-4B | 4B (LoRA sobre Qwen3.5-4B) | No disponible | 88,40 % | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | 40,60 % | No disponible | Hugging Face |
| GPT-OSS-120B | 120B | No disponible | 81,60 % | No disponible | Hugging Face / OpenRouter |
| DeepSeek-V3.2 | No disponible | No disponible | 81,00 % | No disponible | OpenRouter |
| Gemma-4-31B-IT | 31B | No disponible | 79,80 % | No disponible | Hugging Face / OpenRouter |
| Qwen3.8-27B | 27B | No disponible | 78,60 % | No disponible | OpenRouter |
| Qwen3.6-35B-A3B | 35B (MoE, 3B activos) | No disponible | 60,00 % | No disponible | OpenRouter |

La comparativa muestra que el ajuste LoRA sobre un modelo de 4B supera en esta tarea especializada a modelos densos y MoE de 27B a 120B evaluados zero-shot. La comparación es válida únicamente para el dominio GraphQL evaluado y no implica superioridad general del modelo en otras tareas.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento es 100 % sintético y generado por un pipeline dual-model (gemma-4-26b-a4b-it + gpt-oss-120b); los sesgos de esos modelos generadores pueden propagarse al corpus y al ajuste.
- Riesgo de alucinación: aunque la evaluación reporta un 96 % de Schema-Valid, existe un 4 % de consultas que no pasan validación SDL en el conjunto de test; en producción conviene validar siempre contra el esquema antes de ejecutar.
- Limitación de idioma: el modelo solo está etiquetado para inglés; su comportamiento en castellano u otros idiomas no está documentado.
- Restricción de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe verificarse; la información disponible no detalla la licencia del modelo base.
- Dominio estrecho: el ajuste está especializado en GraphQL; su rendimiento en otras tareas de generación de texto o código puede degradarse respecto al modelo base.
- Distribución sintética: todos los splits usan dominios de API sintéticos generados por el mismo pipeline, por lo que la generalización a esquemas GraphQL reales de producción no está verificada en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación independiente por terceros.
- El adaptador LoRA no es un modelo autónomo: requiere el modelo base Qwen/Qwen3.5-4B para funcionar con PEFT, o la versión GGUF fusionada para llama.cpp/Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGraphQL-4B
- Versión GGUF: https://huggingface.co/flintglass/PrismGraphQL-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGraphQL-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
