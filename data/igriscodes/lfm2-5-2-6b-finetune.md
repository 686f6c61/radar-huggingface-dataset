# Igriscodes/lfm2.5-2.6B-finetune

## Resumen

LFM2.5-2.6B-finetune es un ajuste fino completo («full merged weights») del modelo LiquidAI/LFM2.5-2.6B, publicado por el usuario Igriscodes el 21 de diciembre de 2026. Se trata de una adaptacion mediante rsLoRA sobre pesos fundidos, entrenada especificamente con datos de programacion y razonamiento para mejorar el rendimiento en tareas de codigo, con un total de aproximadamente 52,24 millones de tokens de entrenamiento.

El modelo resuelve la necesidad de disponer de un modelo pequeno y ligero (2,6B parametros) con capacidades de resolucion de problemas de programacion y generacion de codigo con traza de razonamiento, manteniendo la arquitectura original de LiquidAI y una licencia permisiva (MIT). Su relevancia actual radica en que puede ejecutarse en hardware modesto y en que el mismo autor indica una compatibilidad con endpoints (etiqueta «endpoints_compatible»), ademas de seguir disponibles las plantillas de chat de la familia LFM2.

Al estar construido sobre LFM2.5-2.6B, hereda las ventajas de la generacion LFM2.5 de LiquidAI: modelo compacto, adecuado para despliegue en produccion con recursos limitados y orientado a texto y generacion conversacional. No obstante, la informacion publicada no desglosa parametros activos, longitud de contexto ni idiomas soportados, por lo que esos datos figuran como «no disponible».

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LiquidAI LFM2.5 (base): transformer del autor original, no detallada en la ficha |
| Parametros totales | 2,6B (segun el nombre del modelo; no verificado en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de entrenamiento de hasta 16.384 tokens en los datos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-2.6B y se obtuvo mediante ajuste fino con rsLoRA de rango 32, alpha 32, dropout 0,05, aplicado a las proyecciones q_proj, k_proj, v_proj, out_proj, in_proj, w1, w2 y w3; posteriormente los adaptadores se fundieron en los pesos base para cierto stand-alone en formato safetensors. El entrenamiento se realizo en 2x NVIDIA T4 con DDP, autocast fp16 y perdida de entropia cruzada con chunk, lr=2e-4 con coseno y calentamiento, batch_size=1, grad_accum=16, durante 1 epoca.

La mezcla de datos asciende a unos 52,24 millones de tokens con 43.918 muestras repartidas en 43 fragmentos (shards), con secuencias de hasta 16.384 tokens y division entre cortas y largas con mascara de perdida solo sobre el asistente. Las fuentes son Modotte/CodeX-2M-Thinking (55% objetivo), nvidia/OpenCodeInstruct (25% objetivo, filtrado a average_test_score >= 0,999999), Modotte/CodeX-7M-Non-Thinking (15% objetivo) y open-r1/codeforces-cots (5% objetivo). No se menciona RLHF ni DPO en la informacion proporcionada.

## Capacidades

- Generacion de codigo y resolucion de problemas de programacion (Python y otros lenguajes segun los datasets de instrucciones).
- Razonamiento paso a paso: los datasets de entrenamiento incluyen trazas de razonamiento (Thinking y Non-Thinking), por lo que el modelo puede emitir razonamiento intermedio si se le solicita mediante la plantilla de chat.
- Conversacion de un solo turno y multi-turno mediante plantilla de chat (tokenizer.apply_chat_template).
- Formato de prompt compatible con el ecosistema transformers y endpoint-compatible.
- No se documenta soporte de tool calling ni function calling en la informacion proporcionada.
- No se documenta soporte de agentes, vision, audio ni otras modalidades.
- Capacidades multilingues: no disponibles (idiomas no especificados).

## Casos de uso

- Generacion de codigo en produccion para pipelines de CI/CD: el modelo produce funciones, tests y refactorizaciones sencillas a partir de una instruccion en la plantilla de chat; es adecuado por su tamano reducido y su licencia MIT.
- Asistente de programacion en editor o IDE: su formato de chat y su tamano de 2,6B lo hacen viable en local sobre GPU de consumo, sirviendo para autocompletar funciones o explicar fragmentos de codigo.
- Resolucion de problemas algorítmicos: el entrenamiento con open-r1/codeforces-cots orienta al modelo a problemas competitivos, por lo que puede usarse para generar soluciones y explicaciones en ese dominio.
- Generacion de trazas de razonamiento: al estar entrenado con datos Thinking y Non-Thinking, puede emplearse para tareas que requieren explicar el razonamiento intermedio antes de la respuesta final.
- Educacion y tutoria de programacion: puede generar explicaciones paso a paso de funciones cortas, adecuadas para un asistente de aprendizaje con coste de inferencia bajo.
- Prototipado de agentes conversacionales: al estar integrado en transformers y ser compatible con endpoints, puede desplegarse en vLLM o TGI para prototipos de chatbots de programacion.
- Evaluacion y benchmark interno: sus pesos fundidos y su licencia MIT lo hacen util como linea base en experimentos de ajuste fino de la familia LFM2.5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el tamano del repositorio es de 5,4 GB en safetensors; en fp16 el modelo ronda los 5,2 GB de pesos. En cuantizaciones derivadas (por ejemplo 8 bits o 4 bits) no se publican datos concretos, por lo que la estimacion exacta es no disponible.
- GPU recomendadas: el entrenamiento se realizo con 2x NVIDIA T4, lo que sugiere que una sola T4, A10G, L4 o RTX 3090/4090 con 16-24 GB es suficiente para inferencia sin cuantizar.
- Cabida en GPU de consumo: por debajo de 24 GB es viable en fp16; con cuantizacion adicional podria caber en RTX 3060/4060 de 12 GB o incluso en 8 GB, si bien no se documenta el formato cuantizado concreto.
- Opciones de despliegue: transformers (libreria oficial), vLLM y TGI no estan documentados pero el modelo se declara «endpoints_compatible»; llama.cpp y Ollama requeririan conversion a GGUF y no estan anunciados.
- Latencia y throughput estimados: no disponibles.
- Nota: los recuentos de parametros y los estimados de VRAM no estan verificados en la ficha del autor.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativos en la informacion proporcionada. A continuacion se recogen solo caracteristicas declaradas del modelo base y del ajuste:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Igriscodes/lfm2.5-2.6B-finetune | 2,6B (segun nombre) | no disponible | MIT | Hugging Face |
| LiquidAI/LFM2.5-2.6B | 2,6B (base) | no disponible | no disponible en la ficha | Hugging Face |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al entrenarse con fuentes de codigo y problemas competitivos puede reflejar sesgos de esos datasets.
- Riesgo de alucinacion: no se documenta; en tareas de codigo conviene validar el resultado con tests, ya que el modelo puede generar soluciones plausibles pero incorrectas.
- Limitaciones de contexto o idioma: la ventana de entrenamiento es de hasta 16.384 tokens, pero la longitud de contexto oficial es no disponible; los idiomas soportados no estan documentados.
- Restricciones de licencia: MIT es permisivo y permite uso comercial, con obligacion de conservar la nota de licencia; se recomienda revisar la licencia del modelo base LiquidAI/LFM2.5-2.6B.
- Caveat para produccion: se declara un ajuste de 1 epoca sobre 52,24M de tokens, por lo que el rendimiento puede degradarse en dominios fuera de programacion y razonamiento; no hay evaluaciones publicadas.
- El recuento de parametros y el tamano de pesos no estan verificados en la ficha, y no se ofrecen cuantizaciones oficiales.

## Enlaces

- [Hugging Face: Igriscodes/lfm2.5-2.6B-finetune](https://huggingface.co/Igriscodes/lfm2.5-2.6B-finetune)
- [Modelo base LiquidAI/LFM2.5-2.6B](https://huggingface.co/LiquidAI/LFM2.5-2.6B)
- [Dataset Modotte/CodeX-2M-Thinking](https://huggingface.co/datasets/Modotte/CodeX-2M-Thinking)
- [Dataset nvidia/OpenCodeInstruct](https://huggingface.co/datasets/nvidia/OpenCodeInstruct)
- [Dataset Modotte/CodeX-7M-Non-Thinking](https://huggingface.co/datasets/Modotte/CodeX-7M-Non-Thinking)
- [Dataset open-r1/codeforces-cots](https://huggingface.co/datasets/open-r1/codeforces-cots)
