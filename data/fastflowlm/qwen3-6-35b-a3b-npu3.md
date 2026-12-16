# FastFlowLM/Qwen3.6-35B-A3B-NPU3

## Resumen

FastFlowLM/Qwen3.6-35B-A3B-NPU3 es una variante publicada por FastFlowLM del modelo Qwen3.6-35B-A3B de Alibaba Qwen, un modelo de lenguaje causal multimodal (texto e imagen) con arquitectura Mixture of Experts (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token. La variante NPU3 se distribuye en formato Hugging Face Transformers y esta orientada a la ejecucion en aceleradores NPU, manteniendo la licencia Apache 2.0 del modelo base.

El modelo base Qwen3.6-35B-A3B es la primera variante open-weight de la serie Qwen3.6, presentada tras la serie Qwen3.5 de febrero. Su propuesta principal es la mejora en "agentic coding": razonamiento a nivel de repositorio, flujos de trabajo de frontend y una nueva opcion de "thinking preservation" que conserva el contexto de razonamiento de mensajes historicos para reducir sobrecarga en desarrollo iterativo.

Su relevancia actual radica en la combinacion de una ventana de contexto nativa de 262.144 tokens (extensible hasta 1.010.000), un coste de inferencia bajo gracias a los 3B parametros activos y capacidades multimodales, lo que lo situa como candidato para agentes de codigo y despliegues en hardware con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con encoder de vision; capas hibridas Gated DeltaNet (atencion lineal) y Gated Attention; Mixture of Experts |
| Parametros totales | 35B |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Hugging Face Transformers (safetensors); compatible con vLLM, SGLang y KTransformers |
| Dimension oculta | 2048 |
| Capas | 40 |
| Layout de capas | 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Gated Attention -> MoE)) |
| Cabezas de atencion lineal (Gated DeltaNet) | 32 para V, 16 para QK; dimension de cabeza 128 |
| Cabezas de atencion (Gated Attention) | 16 para Q, 2 para KV; dimension de cabeza 256; RoPE dim 64 |
| Expertos | 256; 8 enrutados + 1 compartido; dimension intermedia 512 |
| Token embedding / LM output | 248.320 (padded) |
| MTP | Entrenado con multi-steps |
| Tamano del repo | 21,8 GB |

## Arquitectura y entrenamiento

El modelo es un lenguaje causal con encoder de vision, entrenado en dos fases: pre-entrenamiento y post-entrenamiento. La arquitectura combina capas de atencion lineal mediante Gated DeltaNet (32 cabezas para V y 16 para QK, dimension de cabeza 128) con capas de Gated Attention convencional (16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de 64 dimensiones). El layout repite 10 bloques de la forma 3 x (Gated DeltaNet -> MoE) seguido de 1 x (Gated Attention -> MoE), lo que da un total de 40 capas.

El bloque MoE cuenta con 256 expertos, de los cuales se activan 8 enrutados mas 1 compartido, con dimension intermedia de 512. El modelo incorpora MTP (multi-token prediction) entrenado con multi-steps, una tecnica que suele emplearse para decodificacion especulativa y aceleracion de inferencia. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO.

La innovacion destacada en la model card es la "thinking preservation", una opcion que permite retener el contexto de razonamiento de mensajes historicos, reduciendo el coste de desarrollo iterativo en tareas de codigo.

## Capacidades

- Generacion de texto y razonamiento en conversaciones multi-turno.
- Comprension de imagenes y texto (pipeline image-text-to-text).
- Codificacion agente: razonamiento a nivel de repositorio y flujos de frontend, con enfasis declarado en "agentic coding".
- Razonamiento iterativo con preservacion del contexto de razonamiento ("thinking preservation").
- Ventana de contexto larga: 262.144 tokens nativos, extensible hasta 1.010.000.
- Compatibilidad con tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte multilingue: no disponible en la informacion proporcionada (la model card incluye un benchmark SWE-bench Multilingual, pero no lista idiomas).
- Capacidades de audio: no disponible.

## Casos de uso

- Agentes de codigo sobre repositorios: el modelo puede resolver incidencias y tareas de modificacion de codigo a nivel de repositorio, con resultados declarados de 73,4 en SWE-bench Verified y 49,5 en SWE-bench Pro, lo que lo hace adecuado para pipelines de agentes que abren pull requests o aplican parches.
- Desarrollo frontend asistido: la model card destaca mejoras en flujos de frontend, por lo que puede integrarse en editores o herramientas que generan y modifican componentes de interfaz a partir de instrucciones en lenguaje natural.
- Asistente de terminal y automatizacion de operaciones: con 1.010.000 tokens de contexto extensible, puede mantener el estado de sesiones largas de terminal y ejecutar tareas multi-paso; la model card reporta resultados en Terminal-Bench 2.0.
- Analisis de documentos e imagenes: al ser un modelo image-text-to-text, permite extraer informacion de capturas, diagramas o documentos escaneados combinados con texto largo.
- Atencion al cliente con contexto largo: la ventana nativa de 262.144 tokens permite gestionar conversaciones multi-turno con historial extenso y documentos adjuntos sin truncar.
- Desarrollo iterativo con memoria de razonamiento: la opcion de thinking preservation reduce la repeticion de contexto en ciclos de depuracion, util en entornos de CI/CD donde el agente debe recordar decisiones previas.
- Despliegue en hardware con NPU: la variante NPU3 esta orientada a aceleradores NPU, adecuada para entornos de borde o estaciones de trabajo con este tipo de acelerador y presupuesto de memoria limitado.

## Benchmarks y rendimiento

Resultados publicados en la model card del modelo base Qwen3.6-35B-A3B:

| Benchmark | Qwen3.5-27B | Gemma4-31B | Qwen3.5-35BA3B | Gemma4-26BA4B | Qwen3.6-35BA3B |
|---|---|---|---|---|---|
| SWE-bench Verified | 75,0 | 52,0 | 70,0 | 17,4 | 73,4 |
| SWE-bench Multilingual | 69,3 | 51,7 | 60,3 | 17,3 | 67,2 |
| SWE-bench Pro | 51,2 | 35,7 | 44,6 | 13,8 | 49,5 |
| Terminal-Bench 2.0 | no disponible en el extracto | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo ocupa 21,8 GB en pesos Transformers, lo que da una referencia del orden de magnitud en precision de almacenamiento; el coste real dependera de la cuantizacion.
- GPU recomendadas: no disponible en la informacion proporcionada. La variante esta orientada a NPU (sufijo NPU3), por lo que el despliegue previsto es en aceleradores NPU.
- Cabe en GPU de consumo: no disponible; con 35B totales y 3B activos, el peso en memoria depende de la cuantizacion, dato no publicado.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y KTransformers, segun la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | 262.144 nativos, hasta 1.010.000 | 73,4 | Apache 2.0 | Hugging Face |
| Qwen3.5-35BA3B | 35B totales / 3B activos | no disponible | 70,0 | no disponible | Hugging Face |
| Qwen3.5-27B | 27B | no disponible | 75,0 | no disponible | Hugging Face |
| Gemma4-31B | 31B | no disponible | 52,0 | no disponible | no disponible |
| Gemma4-26BA4B | 26B totales / 4B activos | no disponible | 17,4 | no disponible | no disponible |

La variante FastFlowLM/Qwen3.6-35B-A3B-NPU3 hereda las capacidades del modelo base con licencia Apache 2.0; su diferencia respecto al base es el empaquetado para NPU.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la model card; como modelo generativo de codigo y texto, requiere validacion en produccion.
- Limitaciones de contexto o idioma: la lista de idiomas no esta disponible; el contexto nativo es de 262.144 tokens y la extension a 1.010.000 puede degradar la calidad si no se gestiona adecuadamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar el enlace de licencia del modelo base.
- Caveats para produccion: la variante NPU3 esta especializada en NPU; el rendimiento en GPU no esta documentado. El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de estabilidad. No se publican datos de cuantizacion ni de latencia.

## Enlaces

- Hugging Face (variante NPU3): https://huggingface.co/FastFlowLM/Qwen3.6-35B-A3B-NPU3
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Blog de Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Qwen Chat: https://chat.qwen.ai
