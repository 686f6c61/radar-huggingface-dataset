# MikeM10/Qwen3-4B-Instruct-2507-GGUF

## Resumen

Qwen3-4B-Instruct-2507 es la version actualizada en modo no-thinking del modelo Qwen3-4B de Alibaba Qwen, publicada en julio de 2025. Se trata de un modelo de lenguaje causal de 4.000 millones de parametros (3.600 millones sin contar los embeddings) con 36 capas y atencion con GQA (32 cabezas de query y 8 de key/value), disenado para instrucciones, razonamiento, codigo y uso de herramientas sin generar bloques de razonamiento.

El modelo destaca por su ventana de contexto nativa de 262.144 tokens, muy superior a la de modelos de su tamano, y por mejoras sustanciales frente a la version anterior en tareas de conocimiento, razonamiento, alineacion con preferencias y cobertura de conocimiento long-tail en multiples idiomas. La ficha que nos ocupa es una cuantizacion GGUF del modelo base `Qwen/Qwen3-4B-Instruct-2507`, distribuida por el usuario MikeM10 y generada con las herramientas de Unsloth (formato Dynamic 2.0).

Es relevante ahora porque ofrece capacidades de modelos mucho mayores (MMLU-Pro de 69,6 frente a 58,0 de la version previa, y GPQA de 62,0) en un paquete de 4B parametros que puede ejecutarse en GPU de consumo mediante llama.cpp, Ollama o vLLM, con licencia Apache 2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) con GQA: 32 cabezas Q, 8 cabezas KV, 36 capas |
| Parametros totales | 4.022.468.096 (4,0B); 3,6B sin embeddings |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativa |
| Tipos de cuantizacion | GGUF (cuantizaciones de Unsloth Dynamic 2.0); el modelo base admite otras cuantizaciones no detalladas en la informacion disponible |
| Idiomas soportados | No disponibles en la metadata; la model card menciona mejoras en conocimiento long-tail en multiples idiomas sin listarlos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 66,2 GB con multiples variantes); el modelo base en safetensors |

## Arquitectura y entrenamiento

Modelo de lenguaje causal de tipo transformer decoder-only con 36 capas y atencion con Grouped Query Attention (32 cabezas de query y 8 de key/value), lo que reduce el coste de memoria de la cache KV respecto a atencion multi-cabeza completa. Cuenta con 4,0B parametros totales, de los cuales 3,6B son no-embedding. La longitud de contexto nativa es de 262.144 tokens.

El entrenamiento consta de fase de preentrenamiento y fase de post-entrenamiento (segun la model card del modelo base). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO. La version 2507 corresponde al modo no-thinking: el modelo no genera bloques de razonamiento con etiquetas think y ya no es necesario pasar `enable_thinking=False`. Las mejoras declaradas frente a la version previa incluyen instrucciones, razonamiento logico, comprension de texto, matematicas, ciencia, codigo, uso de herramientas y alineacion con preferencias en tareas subjetivas y abiertas.

## Capacidades

- Generacion de texto conversacional en modo instruccion, sin bloques de razonamiento (no-thinking).
- Razonamiento logico y matematico: mejoras notables en AIME25, HMMT25 y ZebraLogic respecto a la version anterior.
- Generacion y comprension de codigo en multiples lenguajes (MultiPL-E, LiveCodeBench).
- Conocimiento general y cientifico (MMLU-Pro, GPQA, SuperGPQA).
- Uso de herramientas y function calling (la model card incluye una seccion de evaluacion de agente, aunque los datos no aparecen en la informacion proporcionada).
- Comprension de contexto largo de hasta 256K tokens.
- Capacidades multilingues con mejoras en conocimiento long-tail, aunque sin lista explicita de idiomas.
- Alineacion mejorada en tareas subjetivas y abiertas (Arena-Hard v2, Creative Writing v3, WritingBench).
- No soporta modo thinking: no emite etiquetas think en la salida.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales extensos gracias a su ventana de 262.144 tokens, manteniendo el contexto de incidencias previas sin truncar.
- Generacion de codigo en produccion: con buen rendimiento en LiveCodeBench v6 y MultiPL-E, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o explicacion de errores, y combinarse con tool calling para consultar APIs.
- Asistentes de documentacion tecnica: su contexto largo permite resumir o responder preguntas sobre repositorios completos o manuales extensos en una sola pasada.
- Razonamiento matematico y cientifico en entornos educativos: las mejoras en AIME25, HMMT25 y GPQA lo hacen adecuado para tutoria paso a paso y resolucion de problemas de nivel avanzado.
- Agentes autonomos de multiples pasos: la seccion de evaluacion de agente de la model card sugiere soporte para flujos con herramientas; puede orquestar llamadas a APIs y tareas encadenadas.
- Despliegue en local o edge: al ser un modelo de 4B en GGUF, puede ejecutarse en portatiles con GPU de consumo para asistentes personales, resumen de correos o generacion de textos sin depender de la nube.
- Generacion creativa y redaccion: los resultados en Creative Writing v3 y WritingBench indican buena calidad en textos abiertos, util para marketing, guiones o borradores.

## Benchmarks y rendimiento

Datos de la model card del modelo base (porcentajes):

| Benchmark | GPT-4.1-nano-2025-04-14 | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---|---|---|---|
| MMLU-Pro | 62,8 | 69,1 | 58,0 | 69,6 |
| MMLU-Redux | 80,2 | 84,1 | 77,3 | 84,2 |
| GPQA | 50,3 | 54,8 | 41,7 | 62,0 |
| SuperGPQA | 32,2 | 42,2 | 32,0 | 42,8 |
| AIME25 | 22,7 | 21,6 | 19,1 | 47,4 |
| HMMT25 | 9,7 | 12,0 | 12,1 | 31,0 |
| ZebraLogic | 14,8 | 33,2 | 35,2 | 80,2 |
| LiveBench 20241125 | 41,5 | 59,4 | 48,4 | 63,0 |
| LiveCodeBench v6 (25.02-25.05) | 31,5 | 29,0 | 26,4 | 35,1 |
| MultiPL-E | 76,3 | 74,6 | 66,6 | 76,8 |
| Aider-Polyglot | 9,8 | 24,4 | 13,8 | 12,9 |
| IFEval | 74,5 | 83,7 | 81,2 | 83,4 |
| Arena-Hard v2* | 15,9 | 24,8 | 9,5 | 43,4 |
| Creative Writing v3 | 72,7 | 68,1 | 53,6 | 83,5 |
| WritingBench | 66,9 | 72,2 | 68,5 | 83,4 |

La seccion de evaluacion de agente aparece en la model card pero los valores no estan incluidos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo de 4B, aproximadamente 4-5 GB en cuantizacion Q4_K_M, 5-6 GB en Q5/Q6 y 8-9 GB en Q8; en FP16 alrededor de 8-9 GB (estimacion orientativa, no confirmada en la informacion disponible).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para cuantizaciones Q4/Q5; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100, H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en modelos como RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores con cuantizacion GGUF Q4/Q5.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI (el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo Hugging Face Inference Endpoints), y Unsloth para fine-tuning.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 | 4,0B | 262.144 | Apache 2.0 | Modelo base de esta ficha; no-thinking |
| Qwen3-4B Non-Thinking (version previa) | 4,0B | no disponible | Apache 2.0 | Inferior en MMLU-Pro (58,0), GPQA (41,7) y Arena-Hard v2 (9,5) |
| Qwen3-30B-A3B Non-Thinking | 30B totales / 3B activos (MoE) | no disponible | Apache 2.0 | Superior en Aider-Polyglot (24,4) e IFEval (83,7); inferior en GPQA y AIME25 |
| GPT-4.1-nano-2025-04-14 | no disponible | no disponible | Propietaria | Inferior en casi todos los benchmarks mostrados salvo MultiPL-E (76,3) |

## Limitaciones y advertencias

- No soporta modo thinking: no genera bloques de razonamiento con etiquetas think; si se necesita razonamiento extendido, debe usarse otro modelo o la variante correspondiente de Qwen3.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 4B; no se han publicado tasas especificas en la informacion disponible.
- Sesgos conocidos: no se documentan en la informacion proporcionada; como modelo entrenado con datos web, es probable que herede sesgos de esos datos.
- Idiomas: la model card menciona mejoras multilingues pero no lista los idiomas soportados ni sus niveles de calidad.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion; conviene revisar el archivo LICENSE del modelo base.
- Esta ficha corresponde a una cuantizacion GGUF de terceros (MikeM10) generada con Unsloth; la calidad puede variar segun el nivel de cuantizacion elegido y no esta respaldada oficialmente por Qwen.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria de la cuantizacion.
- El tamano del repo es de 66,2 GB, lo que indica que incluye muchas variantes de cuantizacion; conviene descargar solo el archivo necesario.
- En produccion, verificar el comportamiento con prompts de sistema y tool calling, ya que la evaluacion de agente no esta detallada en la informacion disponible.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/MikeM10/Qwen3-4B-Instruct-2507-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- Coleccion de Unsloth con versiones Qwen3 (GGUF, 4-bit y 16-bit): https://huggingface.co/collections/unsloth/qwen3-680edabfb790c8c34a242f95
- Guia de Unsloth para Qwen3-2507: https://docs.unsloth.ai/basics/qwen3-2507
- Unsloth Dynamic 2.0 GGUF: https://docs.unsloth.ai/basics/unsloth-dynamic-v2.0-gguf
- Repositorio de Unsloth: https://github.com/unslothai/unsloth/
- Blog de Unsloth sobre Qwen3: https://unsloth.ai/blog/qwen3
- Notebooks de Unsloth: https://docs.unsloth.ai/get-started/unsloth-notebooks
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai
- Paper de Qwen3 (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
