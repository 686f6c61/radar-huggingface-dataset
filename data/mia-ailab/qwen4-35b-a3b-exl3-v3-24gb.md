# Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-24GB

## Resumen

Qwen4-35B-A3B-EXL3-v3-24GB es una cuantización en formato EXL3 (ExLlamaV3) del modelo multimodal Qwen4-35B-A3B, publicada por Mia-AiLab. El modelo base es un transformer MoE (Mixture of Experts) de Qwen con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (según la denominación A3B), diseñado para tareas de texto e imagen (pipeline image-text-to-text) en inglés y chino.

El repositorio ofrece una build de 4,0 bits por peso (bpw) pensada para caber en una GPU de 24 GB de VRAM, con los pesos de texto ocupando 17,65 GiB en GPU y un tamaño total de 29,18 GiB incluyendo la tabla Engram cuantizada en RAM del host (~9,8 GiB), el módulo de visión y el módulo MTP de decodificación especulativa. La evaluación del autor reporta una divergencia KL de 0,01375 nats frente al modelo base en BF16 sobre 123 conversaciones de 4K tokens y un 96,65 % de acuerdo Top-1, lo que sitúa la pérdida por cuantización en un rango muy bajo para uso en producción.

Su relevancia radica en que permite ejecutar un modelo MoE multimodal de 35B con soporte de tool calling, razonamiento multi-paso y decodificación especulativa en hardware de consumo de gama alta (24 GB), algo que el modelo en BF16 no permite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal (texto + imagen) |
| Parametros totales | 35B (modelo base); pesos completos reportados en metadatos del Hub: 10.339.633.648 |
| Parametros activos | ~3B (denominación A3B del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada (la evaluación cubre hasta 4.096 tokens) |
| Tipos de cuantizacion | EXL3 (ExLlamaV3), 4,0 bpw en esta build; la serie incluye 3,5 bpw, 3,0 bpw, 2,5 bpw y 2,0 bpw |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato EXL3 para ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 35B parámetros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso de tamaño equivalente. El pipeline es image-text-to-text, por lo que integra un codificador visual junto al modelo de lenguaje. La model card menciona además dos componentes específicos: MTP (Multi-Token Prediction) para decodificación especulativa y una tabla Engram almacenada en RAM del host, cuantizada en esta build a ~9,8 GiB frente a ~40 GiB en BF16.

La cuantización EXL3 v3 se ha evaluado con teacher forcing sobre el vocabulario completo (248.320 tokens) en 123 conversaciones reservadas de 4K tokens (255.894 tokens totales, 128.946 tokens de asistente puntuados) distribuidas en 11 dominios, con 43.409 tokens de contexto largo disperso más allá de la posición 2.051 y sin solapamiento con datos de calibración. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Comprensión de imágenes (pipeline image-text-to-text) con soporte de visión integrado.
- Generación y edición de código, con dominios evaluados específicamente (Code Generation, Code Editing, Agentic Coding).
- Razonamiento matemático (dominio Mathematics evaluado con 26.820 tokens puntuados).
- Tool calling y function calling, incluyendo llamadas paralelas (Parallel Tool Calls) y abstención de herramientas (Tool Abstention).
- Razonamiento multi-paso con herramientas (Multi-Step Tools) y flujos agénticos (Agentic Coding).
- Conversación multi-turno con contexto largo (evaluado hasta 4K tokens, con métricas específicas para posiciones >2.051).
- Decodificación especulativa mediante MTP (Multi-Token Prediction).
- Tabla Engram cuantizada en RAM del host para ampliar capacidad sin consumir VRAM de GPU.

## Casos de uso

- Asistente de programación en IDE: el modelo puede generar y editar código con tool calling, integrándose en extensiones que invocan herramientas (compilador, linter, tests) mediante llamadas estructuradas. Los dominios Code Generation y Code Editing muestran KL de 0,01377 y 0,01154 respectivamente, lo que indica degradación mínima por cuantización.
- Agentes autónomos de resolución de tareas: con soporte de Multi-Step Tools y Agentic Coding, puede encadenar llamadas a herramientas en varios pasos. La build está pensada para servirse con TabbyAPI y ExLlamaV3, lo que facilita exponerlo como backend de agentes.
- Atención al cliente multilingüe (inglés/chino): conversaciones multi-turno con contexto de hasta 4K tokens y métricas de fidelidad específicas para posiciones largas (KL de 0,00954 más allá de 2.051 tokens).
- Análisis de documentos con imágenes: al ser un modelo image-text-to-text, puede procesar capturas, gráficos o documentos escaneados junto a texto, útil en pipelines de extracción de información.
- Asistente matemático y educativo: el dominio Mathematics obtiene 97,11 % de Top-1 con KL de 0,01264, adecuado para resolución de problemas paso a paso.
- Despliegue en estación de trabajo con GPU de 24 GB: los pesos de texto ocupan 17,65 GiB, dejando margen para el contexto KV y el módulo de visión en una RTX 4090 o similar, con la tabla Engram en RAM del host.
- Evaluación comparativa de cuantizaciones: la serie de 5 niveles (24GB, 3.5bpw, 3.0bpw, 16GB, 12GB) permite elegir el punto de la frontera de Pareto entre VRAM y calidad según el hardware disponible.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K), pero sí una evaluación de fidelidad de cuantización frente al modelo base en BF16:

| Metrica | EXL3 v3 (por defecto) | EXL3 v3 (kernels FP16) | EXL3 v2 previo |
|---|---:|---:|---:|
| KL global vs BF16 (nats) | 0,01375 | 0,01230 | 0,01478 |
| Acuerdo Top-1 global | 96,65 % | 96,74 % | 96,40 % |
| PPL cuantizada (BF16: 1,9880) | 1,9866 | 1,9852 | — |
| KL contexto largo disperso (>2.051) | 0,00954 | 0,00885 | — |
| VRAM pesos de texto / tamano total | 17,65 GiB / 29,18 GiB | 17,65 GiB / 29,18 GiB | — |

Resultados por dominio (build 24GB / 4,0 bpw):

| Dominio | Tokens puntuados | KL por defecto | Top-1 por defecto |
|---|---:|---:|---:|
| Parallel Tool Calls | 6.109 | 0,00978 | 98,53 % |
| General Chat | 13.472 | 0,01092 | 96,29 % |
| Code Editing | 13.420 | 0,01154 | 97,97 % |
| Multi-Step Tools | 9.423 | 0,01194 | 94,69 % |
| Mathematics | 26.820 | 0,01264 | 97,11 % |
| Code Generation | 23.425 | 0,01377 | 96,12 % |
| Short Chat | 6.803 | 0,01383 | 96,69 % |
| Multi-Turn Chat | 10.134 | 0,01576 | 95,59 % |
| Tool Abstention | 8.586 | 0,01609 | 95,64 % |
| Single Tool Calls | 5.719 | 0,01610 | 98,69 % |
| Agentic Coding | 5.035 | 0,03034 | 97,04 % |

Fidelidad por posición de contexto (build 24GB):

| Rango de posicion | Tokens puntuados | KL por defecto | Top-1 por defecto | Deriva PPL |
|---|---:|---:|---:|---:|
| 1 – 512 | 18.708 | 0,02082 | 96,07 % | -0,20 % |
| 513 – 2.048 | 66.750 | 0,01451 | 96,58 % | -0,17 % |
| 2.049 – 4.096 | 43.488 | 0,00955 | 97,02 % | +0,14 % |
| >2.051 (QSA disperso) | 43.409 | 0,00954 | 97,01 % | +0,14 % |

## Requisitos de hardware

- VRAM para pesos de texto en GPU: 17,65 GiB (build 4,0 bpw). Tamaño total del repositorio: 31,3 GB; tamaño total reportado incluyendo Engram/MTP/Visión: 29,18 GiB.
- RAM del host: ~9,8 GiB para la tabla Engram cuantizada.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para la build 24GB; para las builds inferiores, 3,5 bpw (15,78 GiB de texto) y 3,0 bpw (13,90 GiB) caben en GPUs de 16 GB; 2,5 bpw (12,03 GiB) y 2,0 bpw (10,15 GiB) en GPUs de 12 GB.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con la build 24GB, dejando margen para contexto KV y visión.
- Opciones de despliegue: ExLlamaV3 v1.7.1+ y TabbyAPI. No es compatible con llama.cpp, Ollama ni vLLM al usar el formato EXL3.
- Latencia y throughput: no disponibles en la información proporcionada. La decodificación especulativa MTP está soportada y puede mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-v3-24GB (este) | 35B MoE (~3B activos) | No disponible | Apache-2.0 | EXL3, 4,0 bpw | 17,65 GiB texto en GPU, visión + MTP + Engram |
| Qwen4-35B-A3B-EXL3-v3-3.5bpw | 35B MoE (~3B activos) | No disponible | Apache-2.0 | EXL3, 3,5 bpw | 15,78 GiB texto, KL 0,01751, Top-1 96,09 % |
| Qwen4-35B-A3B-EXL3-v3-3.0bpw | 35B MoE (~3B activos) | No disponible | Apache-2.0 | EXL3, 3,0 bpw | 13,90 GiB texto, KL 0,02274, Top-1 95,48 % |
| Qwen4-35B-A3B-EXL3-v3-16GB (2,5 bpw) | 35B MoE (~3B activos) | No disponible | Apache-2.0 | EXL3, 2,5 bpw | 12,03 GiB texto, KL 0,03576, Top-1 94,49 % |
| Qwen4-35B-A3B-EXL3-v3-12GB (2,0 bpw) | 35B MoE (~3B activos) | No disponible | Apache-2.0 | EXL3, 2,0 bpw | 10,15 GiB texto, KL 0,06111, Top-1 92,73 % |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B MoE (~3B activos) | No disponible | Apache-2.0 | safetensors BF16 | Referencia de calidad; requiere mucha más VRAM |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo entrenado principalmente en inglés y chino, el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación: no evaluado en la model card; la evaluación se centra en fidelidad de cuantización, no en corrección factual.
- Limitaciones de contexto: la evaluación cubre hasta 4.096 tokens; la longitud máxima de contexto del modelo base no se indica.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- Compatibilidad restringida: solo funciona con ExLlamaV3 v1.7.1+ y TabbyAPI; no es utilizable con llama.cpp, Ollama o vLLM.
- El formato EXL3 es específico de ExLlamaV3 y requiere esa versión mínima del motor.
- La build 24GB necesita ~9,8 GiB de RAM del host adicionales para la tabla Engram; sin esa RAM el modelo no carga correctamente.
- El dominio Agentic Coding presenta la mayor degradación (KL 0,03034, casi el doble del global), por lo que conviene validar ese caso de uso en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-24GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- ExLlamaV3 (motor): https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Build 3.5 bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-3.5bpw
- Build 3.0 bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-3.0bpw
- Build 16GB (2.5 bpw): https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-16GB
- Build 12GB (2.0 bpw): https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-12GB
