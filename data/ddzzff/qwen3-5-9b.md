# DDZZFF/Qwen3.5-9B

## Resumen

Qwen3.5-9B es un modelo multimodal de tipo imagen-texto-a-texto que forma parte de la familia Qwen3.5, desarrollada por Alibaba Qwen. Este repositorio concreto, publicado por el usuario DDZZFF con el identificador `DDZZFF/Qwen3.5-9B`, contiene una copia o redistribución de los pesos del modelo post-entrenado `Qwen/Qwen3.5-9B-Base`, empaquetados en formato Hugging Face Transformers y compatibles con vLLM, SGLang y KTransformers.

El modelo combina un codificador de visión con un modelo de lenguaje causal de 9.653.104.368 parámetros (aproximadamente 9,65 mil millones) y una arquitectura híbrida que alterna capas de atención lineal (Gated DeltaNet) con capas de atención con compuertas (Gated Attention), junto con una red de mezcla dispersa de expertos (MoE). Su ventana de contexto es de 262.144 tokens de forma nativa, extensible hasta 1.010.000 tokens, y declara soporte para 201 idiomas y dialectos.

Es relevante ahora porque integra visión y lenguaje mediante fusión temprana, alcanza paridad con Qwen3 en razonamiento y supera a los Qwen3-VL en tareas de razonamiento, código, agentes y comprensión visual, todo con una licencia Apache 2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), con codificador de visión y MoE disperso |
| Parametros totales | 9.653.104.368 (9,65B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 201 idiomas y dialectos (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Hugging Face Transformers) |

## Arquitectura y entrenamiento

El modelo es un modelo de lenguaje causal con codificador de visión, entrenado en dos fases: pre-training y post-training. La columna vertebral del lenguaje se compone de 32 capas organizadas en un patrón repetido 8 veces, donde cada bloque alterna tres subcapas de Gated DeltaNet con una subcapa de Gated Attention, cada una seguida de una feed forward network de dimensión intermedia 12.288. La dimensión oculta es 4.096 y el vocabulario tiene 248.320 tokens (con padding). Las Gated DeltaNet emplean 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128; las Gated Attention usan 16 cabezas para Q y 4 para KV, con dimensión de cabeza 256 y RoPE de dimensión 64. El modelo está entrenado con multi-steps de MTP (multi-token prediction).

La model card destaca tres innovaciones: fusión temprana multimodal sobre tokens de imagen y texto con eficiencia de entrenamiento cercana al 100 % respecto a solo texto; escalado de reinforcement learning sobre entornos de millones de agentes con distribuciones de tareas progresivamente más complejas; y una infraestructura de RL asíncrona que soporta andamiajes de agentes a gran escala. El modelo fue post-entrenado y se distribuye en formato Transformers.

## Capacidades

- Generación de texto y razonamiento multi-paso.
- Comprensión visual y respuesta a partir de imágenes (pipeline image-text-to-text, con fusión temprana).
- Generación y comprensión de código.
- Razonamiento matemático y de dominio STEM.
- Soporte multilingüe amplio (201 idiomas y dialectos).
- Capacidades de agente y seguimiento de instrucciones complejas.
- Multi-token prediction (MTP) entrenado con múltiples pasos.
- Compatibilidad de despliegue con Hugging Face Transformers, vLLM, SGLang y KTransformers.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Analisis de imagenes en produccion: el modelo recibe imágenes y texto en el mismo prompt gracias a su codificador de visión y fusión temprana, lo que permite clasificar, describir o responder preguntas sobre capturas, documentos escaneados o fotografías en un pipeline de visión por computador.
- Razonamiento sobre documentos largos: con 262.144 tokens de contexto nativo (y hasta 1.010.000 extendido), puede resumir contratos, informes técnicos o bases de código extensas en una sola pasada sin trocear.
- Asistente de código multimodal: al combinar generación de código con comprensión de imágenes y 201 idiomas, sirve para explicar diagramas de arquitectura, convertir capturas de interfaz en código o revisar errores adjuntos.
- Agentes automatizados multi-paso: su entrenamiento con reinforcement learning sobre entornos de agentes y MTP lo orienta a tareas encadenadas con planificación y ejecución de acciones.
- Atencion al cliente multilingue: el soporte de 201 idiomas y la ventana de contexto larga permiten gestionar conversaciones multi-turno con historial extenso y clientes de múltiples regiones.
- Investigacion en IA: la arquitectura híbrida Gated DeltaNet + Gated Attention con MoE disperso y la licencia Apache 2.0 lo hacen adecuado como base para experimentos de post-entrenamiento, fine-tuning y evaluación comparativa.

## Benchmarks y rendimiento

Según la información de la model card, se han publicado resultados parciales para Qwen3.5-9B comparados con GPT-OSS-120B, GPT-OSS-20B, Qwen3-Next-80B-A3B-Thinking, Qwen3-30BA3B-Thinking-2507 y Qwen3.5-4B:

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80,8 | 74,8 | 82,7 | 80,9 | 82,5 | 79,1 |
| MMLU-Redux | 91,0 | 87,8 | 92,5 | 91,4 | no disponible (truncado) | no disponible (truncado) |

La información proporcionada está truncada y no incluye el resto de filas de benchmarks (código, matemáticas, visión u otros). No se inventan valores adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9,65B parámetros totales, en FP16 se requieren aproximadamente 19-20 GB de VRAM más overhead; en cuantización de 8 bits, unos 10-11 GB; en 4 bits, unos 6-8 GB. Estas cifras son estimaciones basadas en el número de parámetros y no están confirmadas en la información proporcionada.
- GPU recomendadas: una GPU con 24 GB (RTX 4090, L40S) permite FP16; GPU de centro de datos como A100 40/80 GB y H100 para FP16 y contextos largos; en cuantizado cabe en GPUs consumer de 12-16 GB.
- Cabe en consumer GPU: sí, en cuantización de 4 bits (RTX 3060 12 GB, RTX 4070, RTX 4090) y en 8 bits con 16 GB.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y KTransformers, según la model card; llama.cpp, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro | Licencia |
|---|---|---|---|---|
| Qwen3.5-9B | 9,65B (híbrido MoE) | 262.144 nativo | 82,5 | Apache 2.0 |
| Qwen3.5-4B | no disponible (4B nominal) | no disponible | 79,1 | Apache 2.0 |
| Qwen3-30BA3B-Thinking-2507 | 30B (3B activos, nominal) | no disponible | 80,9 | Apache 2.0 |
| Qwen3-Next-80B-A3B-Thinking | 80B (3B activos, nominal) | no disponible | 82,7 | Apache 2.0 |
| GPT-OSS-120B | 120B (nominal) | no disponible | 80,8 | no disponible |
| GPT-OSS-20B | 20B (nominal) | no disponible | 74,8 | no disponible |

La model card indica que Qwen3.5-9B supera a los GPT-OSS de mayor tamaño y a modelos Qwen3 más grandes en MMLU-Pro, manteniendo un tamaño de 9,65B.

## Limitaciones y advertencias

- Este repositorio (`DDZZFF/Qwen3.5-9B`) tiene 0 descargas y 0 likes: no está validado por la comunidad y conviene preferir el repositorio oficial `Qwen/Qwen3.5-9B` para producción.
- Riesgo de alucinación: no se documentan tasas; aplican las advertencias habituales de modelos generativos, especialmente en contenido factual y código.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Idiomas: aunque se declaran 201 idiomas, no se especifica la cobertura ni la calidad por idioma.
- Licencia: Apache 2.0 permite uso comercial con obligaciones de atribución y aviso de licencia; la model card enlaza la licencia oficial del repositorio Qwen/Qwen3.5-9B.
- Parámetros activos: aunque la model card menciona MoE disperso, no indica el número de parámetros activos, lo que dificulta estimar el coste real de inferencia.
- La información de benchmarks está truncada, por lo que no se puede verificar el rendimiento en código, matemáticas ni visión.
- La fecha de creación del repositorio (2026-12-30) y el hecho de ser una redistribución de terceros implican que su procedencia debe verificarse antes de desplegarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DDZZFF/Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Licencia oficial referenciada: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Imagen de benchmarks: https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
