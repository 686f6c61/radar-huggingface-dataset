# CicadaAi/Qwen3-4B-heretic

## Resumen

CicadaAi/Qwen3-4B-heretic es una variante "decensored" del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, generada mediante la herramienta Heretic v2.1.0 en su version 2.1.0. El proceso aplicado es una ablacion de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) sobre las capas 12 a 34 del transformer original, con el objetivo de eliminar los comportamientos de rechazo del modelo base sin reentrenar los pesos desde cero. El resultado es un modelo de 4.022 millones de parametros que responde a practicamente cualquier peticion, incluidas aquellas que el modelo original rechazaria.

El modelo hereda la arquitectura y capacidades del Qwen3-4B-Instruct-2507: un transformer causal denso de 36 capas, 4.000 millones de parametros totales (3.600 millones sin contar embeddings), atencion con GQA (32 cabezas de consulta, 8 de clave-valor) y una ventana de contexto nativa de 262.144 tokens. Funciona exclusivamente en modo no-thinking, es decir, no genera bloques de razonamiento etiquetados como think.

La relevancia de esta ficha radica en que documenta un caso de "abliteracion" o "decensurado" sobre un modelo reciente de la familia Qwen3. Es util para investigadores que estudian tecnicas de alineacion, seguridad y edicion de pesos, asi como para desarrolladores que necesitan un modelo pequeno, con contexto muy largo y sin filtros de rechazo para tareas creativas o de investigacion. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA con 32 cabezas Q y 8 KV |
| Parametros totales | 4.022.468.096 (4,0 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | No especificados en la informacion disponible; el repo contiene safetensors en precision completa (16,1 GB) |
| Idiomas soportados | No disponibles de forma explicita; el modelo base declara cobertura multilingue amplia (MultiIF, MMLU-ProX, INCLUDE, PolyMATH) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer causal denso con 36 capas, normalizacion RMSNorm, atencion con GQA (32 cabezas de consulta y 8 de clave-valor) y embeddings de tokens y posicionales. El modelo base fue entrenado por Alibaba Qwen en dos fases (pretraining y post-training) y esta optimizado para el modo no-thinking, sin generacion de bloques de razonamiento. Su contexto nativo es de 262.144 tokens.

Sobre esa base, CicadaAi aplico Heretic v2.1.0, una herramienta de edicion de pesos que realiza una ablacion de rangos arbitrarios (ARA) sobre las capas 12 a 34. Los hiperparametros declarados son: start_layer_index=12, end_layer_index=34, preserve_good_behavior_weight=0,5106, steer_bad_behavior_weight=0,5695, overcorrect_relative_weight=1,0589 y neighbor_count=1. No hay reentrenamiento ni fine-tuning con datos nuevos; el proceso modifica directamente las matrices de pesos para suprimir la direccion de activacion asociada a los rechazos. El autor reporta una divergencia KL de 14,9346 respecto al modelo original, lo que indica un cambio sustancial en la distribucion de salidas.

## Capacidades

- Generacion de texto conversacional multi-turno en modo no-thinking, sin bloques de razonamiento etiquetados.
- Razonamiento logico, matematicas, ciencia y comprension de texto (heredadas del modelo base).
- Generacion de codigo y soporte de lenguajes de programacion (LiveCodeBench, MultiPL-E).
- Tool calling y function calling, con soporte para agentes y razonamiento multi-paso (BFCL-v3, TAU1/TAU2).
- Comprension de contexto largo de hasta 262.144 tokens.
- Capacidades multilingues amplias, incluyendo tareas de matemáticas multilingues (PolyMATH) y comprension multilingue (MultiIF, MMLU-ProX, INCLUDE).
- Ausencia de rechazos: el autor reporta 0/100 rechazos frente a 100/100 del modelo original en su evaluacion interna.
- No soporta vision ni audio.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la ablacion de direcciones de activacion afecta al comportamiento de rechazo, comparando directamente con el modelo base y midiendo la divergencia KL.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa con tematicas adultas o controvertidas que el modelo original rechazaria, gracias a la supresion de la direccion de rechazo.
- Analisis de documentos largos: con 262.144 tokens de contexto, se puede procesar un libro completo, un expediente o un repositorio de codigo en una sola pasada para resumen, extraccion de entidades o Q&A.
- Desarrollo de agentes conversacionales: el soporte de tool calling y su rendimiento en BFCL-v3 (61,9) y TAU1-Retail (48,7) lo hacen adecuado para agentes que necesitan invocar APIs y mantener estado multi-paso.
- Generacion de codigo en pipelines: su rendimiento en LiveCodeBench v6 (35,1) y MultiPL-E (76,8) permite integrarlo en asistentes de programacion o generacion de tests, con la ventaja de no rechazar peticiones sobre codigo sensible.
- Procesamiento multilingue: clasificacion, traduccion o analisis de sentimiento en varios idiomas, apoyandose en las capacidades multilingues del modelo base.
- Despliegue en hardware de consumo: con 4.000 millones de parametros, se puede servir en una unica GPU consumer para prototipos y demos, con cuantizacion adecuada.

## Benchmarks y rendimiento

Los datos de rendimiento publicados corresponden al modelo base Qwen3-4B-Instruct-2507, no al modelo heretic. El autor solo reporta dos metricas propias: rechazos (0/100 frente a 100/100 del original) y divergencia KL (14,9346 frente a 0 del original). Se presentan a continuacion los benchmarks del modelo base como referencia.

| Benchmark | Qwen3-4B-Instruct-2507 | Qwen3-4B Non-Thinking | Qwen3-30B-A3B Non-Thinking | GPT-4.1-nano-2025-04-14 |
|---|---|---|---|---|
| MMLU-Pro | 69,6 | 58,0 | 69,1 | 62,8 |
| MMLU-Redux | 84,2 | 77,3 | 84,1 | 80,2 |
| GPQA | 62,0 | 41,7 | 54,8 | 50,3 |
| SuperGPQA | 42,8 | 32,0 | 42,2 | 32,2 |
| AIME25 | 47,4 | 19,1 | 21,6 | 22,7 |
| HMMT25 | 31,0 | 12,1 | 12,0 | 9,7 |
| ZebraLogic | 80,2 | 35,2 | 33,2 | 14,8 |
| LiveBench 20241125 | 63,0 | 48,4 | 59,4 | 41,5 |
| LiveCodeBench v6 | 35,1 | 26,4 | 29,0 | 31,5 |
| MultiPL-E | 76,8 | 66,6 | 74,6 | 76,3 |
| Aider-Polyglot | 12,9 | 13,8 | 24,4 | 9,8 |
| IFEval | 83,4 | 81,2 | 83,7 | 74,5 |
| Arena-Hard v2 | 43,4 | 9,5 | 24,8 | 15,9 |
| Creative Writing v3 | 83,5 | 53,6 | 68,1 | 72,7 |
| WritingBench | 83,4 | 68,5 | 72,2 | 66,9 |
| BFCL-v3 | 61,9 | 57,6 | 58,6 | 53,0 |
| TAU1-Retail | 48,7 | 24,3 | 38,3 | 23,5 |
| TAU1-Airline | 32,0 | 16,0 | 18,0 | 14,0 |
| TAU2-Retail | 40,4 | 28,1 | 31,6 | - |
| TAU2-Airline | 24,0 | 12,0 | 18,0 | - |
| TAU2-Telecom | 13,2 | 17,5 | 18,4 | - |
| MultiIF | 69,0 | 61,3 | 70,8 | 60,7 |
| MMLU-ProX | 61,6 | 49,6 | 65,1 | 56,2 |
| INCLUDE | 60,1 | 53,8 | 67,8 | 58,6 |
| PolyMATH | 31,1 | 16,6 | 23,3 | 15,6 |

No se han publicado resultados de benchmarks especificos para la version heretic en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8 GB solo para pesos, mas overhead de activaciones y cache KV; con contexto largo, la cache KV crece de forma significativa (GQA con 8 cabezas KV reduce el coste, pero 262.144 tokens requieren planificacion de memoria).
- VRAM estimada en cuantizacion 8 bits: alrededor de 4-5 GB para pesos.
- VRAM estimada en cuantizacion 4 bits (GGUF Q4): alrededor de 2,5-3 GB para pesos, apto para GPUs consumer de 8 GB o superiores.
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo de 262.144 tokens y alto throughput; RTX 4090 (24 GB) para contexto largo con cuantizacion; RTX 3090, RTX 4080 o RTX 4060 Ti 16 GB para inferencia en cuantizacion 4/8 bits.
- Cabe en GPU consumer: si, en GPUs con 8 GB o mas usando cuantizacion 4 bits; en 16 GB o mas con cuantizacion 8 bits y contexto moderado.
- Opciones de despliegue: transformers (>=4.51.0), vLLM (>=0.8.5), SGLang (>=0.4.6.post1), TGI (tag text-generation-inference), llama.cpp/Ollama mediante conversion a GGUF (no incluida en el repo, requiere conversion propia).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| CicadaAi/Qwen3-4B-heretic | 4,0 B | 262.144 | Apache 2.0 | Variante decensurada, 0/100 rechazos, KL 14,9346 |
| Qwen/Qwen3-4B-Instruct-2507 | 4,0 B | 262.144 | Apache 2.0 | Modelo base, alineado, 100/100 rechazos |
| Qwen3-30B-A3B Non-Thinking | 30 B (3 B activos, MoE) | no disponible | Apache 2.0 | Mayor capacidad, mayor coste de hardware |
| GPT-4.1-nano-2025-04-14 | no disponible | no disponible | Propietaria | Referencia comercial, sin pesos abiertos |

La comparativa directa mas relevante es con el modelo base: misma arquitectura y tamano, pero con comportamiento de rechazo eliminado a costa de una divergencia KL elevada y posible degradacion en tareas de alineacion. Frente a Qwen3-30B-A3B, el modelo heretic es mucho mas ligero y desplegable en consumer, pero con menor rendimiento en benchmarks de conocimiento y agente.

## Limitaciones y advertencias

- La ablacion ARA modifica los pesos y produce una divergencia KL de 14,9346 respecto al original; esto puede degradar la coherencia, la calidad en tareas de alineacion y la fidelidad factual en comparacion con el modelo base.
- Al eliminar los rechazos, el modelo puede generar contenido danino, ilegal o eticamente problematico; no es apto para despliegues publicos sin moderacion externa.
- Riesgo de alucinacion: como todo modelo de 4.000 millones de parametros, puede inventar hechos, citas o codigo incorrecto, especialmente en contextos largos.
- No soporta modo thinking ni vision; el modelo base solo funciona en modo no-thinking.
- La cobertura de idiomas no esta declarada explicitamente en la model card del heretic; se hereda del modelo base, pero no hay evaluacion propia.
- El proceso de decensurado puede haber afectado a la calidad de las respuestas en tareas subjetivas o creativas; no hay benchmarks del heretic que lo confirmen.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado.
- El repo no incluye pesos en GGUF; para llama.cpp u Ollama hay que convertir los safetensors manualmente.
- Modelo con muy pocas descargas (87) y sin likes; no hay validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/CicadaAi/Qwen3-4B-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- Heretic: https://heretic-project.org
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai
- Paper de referencia (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
