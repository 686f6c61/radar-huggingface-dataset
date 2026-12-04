# Mar4i/Qwen3.5-9B

## Resumen

Qwen3.5-9B es un modelo de lenguaje causal con codificador de vision desarrollado por el equipo Qwen de Alibaba. Este repositorio concreto (Mar4i/Qwen3.5-9B) es una publicacion de los pesos del modelo post-entrenado en formato Hugging Face Transformers, derivado del modelo base Qwen/Qwen3.5-9B-Base. El modelo integra una arquitectura hibrida que combina Gated DeltaNet (atencion lineal) con atencion con compuertas (gated attention) en un esquema de 32 capas, con 9.653 millones de parametros totales y una dimension oculta de 4096.

La propuesta central de Qwen3.5 es la fusion temprana de tokens multimodales para lograr paridad con la generacion Qwen3 en razonamiento, codigo, agentes y comprension visual, superando ademas a los modelos Qwen3-VL. Incorpora soporte nativo para 262.144 tokens de contexto, extensible hasta 1.010.000, y entrenamiento con multi-token prediction (MTP). La licencia Apache 2.0 facilita su adopcion comercial.

Es relevante ahora porque ofrece capacidades multimodales y de contexto largo en un tamano de 9B parametros, lo que lo hace desplegable en infraestructura moderada, y porque su arquitectura hibrida busca reducir el coste de inferencia manteniendo el rendimiento en tareas de razonamiento y agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; hibrida Gated DeltaNet + Gated Attention, layout 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 9.653.104.368 (9B) |
| Parametros activos | no disponible (no se indica configuracion MoE activa para esta variante de 9B) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | 201 idiomas y dialectos (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida de 32 capas con dimension oculta de 4096. El layout intercala bloques de Gated DeltaNet (atencion lineal con 32 cabezas para V y 16 para QK, dimension de cabeza 128) con bloques de Gated Attention (16 cabezas para Q y 4 para KV, dimension de cabeza 256, dimension de RoPE 64). La red feed-forward tiene dimension intermedia de 12288. El vocabulario es de 248.320 tokens (con padding) tanto en embedding como en salida. Se entrena con multi-token prediction (MTP) en multiples pasos.

Segun la model card, el entrenamiento combina pre-entrenamiento y post-entrenamiento con fusion temprana sobre tokens multimodales, logrando una eficiencia de entrenamiento multimodal cercana al 100 % respecto al entrenamiento solo de texto. Incluye un escalado de reinforcement learning sobre entornos multi-agente con distribuciones de tareas progresivamente complejas, y una infraestructura de RL asincrona para orquestacion a gran escala. No se detalla en la informacion proporcionada el numero exacto de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento en dominios de conocimiento y STEM.
- Comprension de imagenes y texto (pipeline image-text-to-text) gracias al codificador de vision con fusion temprana.
- Codigo y matematicas, con rendimiento reportado en benchmarks de conocimiento y STEM.
- Soporte de tool calling / function calling (integracion con agentes, segun la orientacion de la model card hacia agentes y entornos multi-agente).
- Razonamiento multi-paso y despliegue en entornos de agentes.
- Capacidades multilingues ampliadas a 201 idiomas y dialectos.
- Contexto largo para conversaciones y documentos extensos (hasta 262.144 tokens nativos).
- Compatibilidad con vLLM, SGLang, KTransformers y Transformers.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 262.144 tokens de ventana, manteniendo el hilo de la conversacion y el historial de casos.
- Generacion de codigo en produccion: soporta integracion en pipelines mediante tool calling y despliegue en vLLM o SGLang para servir peticiones de autocompletado y refactorizacion.
- Analisis de documentos extensos con imagenes: al combinar vision y contexto largo, permite procesar informes con tablas, graficos y texto en una sola pasada.
- Agentes autonomos multi-paso: su entrenamiento en entornos multi-agente y su soporte de razonamiento multi-paso lo hacen adecuado para orquestar tareas encadenadas con llamadas a herramientas.
- Asistencia en investigacion STEM: razonamiento sobre problemas de matematicas y ciencia, con capacidad de incorporar figuras y diagramas como entrada.
- Traduccion y localizacion multilingue: cobertura de 201 idiomas para generar y adaptar contenido regional.
- Extraccion de informacion de imagenes y texto combinados (por ejemplo, digitalizacion de formularios o tickets).

## Benchmarks y rendimiento

La model card incluye una tabla de resultados parcial (seccion Language) con las siguientes cifras para Qwen3.5-9B frente a modelos comparables. Solo se dispone de las filas mostradas en la informacion proporcionada:

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80.8 | 74.8 | 82.7 | 80.9 | 82.5 | 79.1 |
| MMLU-Redux | 91.0 | 87.8 | 92.5 | 91.4 | no disponible (tabla truncada) | no disponible |

El resto de filas de la tabla de benchmarks (otras categorias y tareas) no estan disponibles en la informacion proporcionada. No se han publicado en la informacion disponible resultados de HumanEval, GSM8K ni otros benchmarks mas alla de los indicados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9.653 millones de parametros, en precision completa (fp16/bf16) se requieren aproximadamente 19,3 GB solo para pesos, mas memoria para KV cache y activaciones.
- GPU recomendadas: no especificadas en la informacion; por tamano, GPUs de datacenter como A100 o H100 son adecuadas, y GPUs consumer de gama alta (por ejemplo, RTX 4090 con 24 GB) podrian alojar el modelo en bf16 ajustadamente, dependiendo de la longitud de contexto.
- Cabe en consumer GPU: probable en GPUs con 24 GB o mas en bf16, y mas holgado con cuantizacion (tipos de cuantizacion no disponibles en la informacion).
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, KTransformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia |
|---|---|---|---|---|
| Qwen3.5-9B | 9B | 262.144 (ext. 1.010.000) | 82.5 | Apache 2.0 |
| Qwen3.5-4B | 4B | no disponible | 79.1 | no disponible |
| Qwen3-Next-80B-A3B-Thinking | 80B (A3B) | no disponible | 82.7 | no disponible |
| Qwen3-30BA3B-Thinking-2507 | 30B (A3B) | no disponible | 80.9 | no disponible |
| GPT-OSS-20B | 20B | no disponible | 74.8 | no disponible |

Qwen3.5-9B iguala o supera en MMLU-Pro a modelos de mayor tamano como Qwen3-30BA3B-Thinking-2507 (80.9) y GPT-OSS-120B (80.8), quedando ligeramente por debajo de Qwen3-Next-80B-A3B-Thinking (82.7). Los datos de contexto y licencia de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada; la cobertura de 201 idiomas no garantiza calidad uniforme en todos ellos.
- Limitaciones de contexto: aunque el contexto nativo es de 262.144 tokens, el rendimiento en ventanas muy largas (hasta 1.010.000) puede degradarse y no se aportan metricas de recuperacion en contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el enlace de licencia del modelo base para condiciones adicionales.
- Este repositorio concreto (Mar4i/Qwen3.5-9B) tiene muy pocas descargas (29) y cero likes; su procedencia y verificacion deben contrastarse con el repositorio oficial de Qwen antes de usarlo en produccion.
- No se detallan los tipos de cuantizacion disponibles ni el soporte oficial de herramientas de cuantizacion para esta publicacion.
- El pipeline declarado es image-text-to-text; el uso solo de texto debe validarse segun la configuracion del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mar4i/Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
