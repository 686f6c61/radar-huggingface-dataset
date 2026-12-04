# asif-chowdhury/Qwen3.5-4B-GGUF

## Resumen

Qwen3.5-4B es un modelo de lenguaje causal multimodal desarrollado por Alibaba Qwen, publicado originalmente como `Qwen/Qwen3.5-4B` y distribuido en este repositorio por el usuario asif-chowdhury en formato GGUF (cuantizado con la herramienta Unsloth). Con 4.205.751.296 parámetros totales y una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000, el modelo combina un encoder de visión con un backbone de lenguaje híbrido que alterna capas de atención lineal (Gated DeltaNet) y atención completa con compuertas (Gated Attention).

La relevancia de esta ficha radica en que se trata de un modelo pequeño (4B) pero con capacidades multimodales (image-text-to-text) y de razonamiento, pensado para despliegue en hardware de consumo. La cuantización GGUF permite ejecutarlo con llama.cpp u Ollama, aunque el repositorio ocupa 71,3 GB debido a que incluye múltiples variantes de cuantización en un mismo espacio.

El modelo base incorpora entrenamiento con fusión temprana de tokens multimodales, arquitectura híbrida eficiente y soporte para 201 idiomas y dialectos según la model card. Este repositorio concreto tiene solo 6 descargas y 0 likes, lo que indica que es una réplica no oficial de la cuantización original de Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con encoder de visión; backbone híbrido Gated DeltaNet + Gated Attention con FFN |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (la model card no especifica configuracion MoE para esta variante de 4B) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic 2.0); variantes concretas no detalladas en la informacion disponible |
| Idiomas soportados | 201 idiomas y dialectos (segun model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio); safetensors en el modelo base original |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida poco convencional: 32 capas organizadas en 8 bloques de la forma `3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)`. Las capas Gated DeltaNet usan atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128. Las capas de Gated Attention usan 16 cabezas para Q y 4 para KV, dimensión de cabeza 256 y dimensión de RoPE de 64. La dimensión oculta es 2560, la dimensión intermedia del FFN es 9216 y el embedding de tokens es 248320 (con padding), atado a la salida LM. Incluye entrenamiento con multi-token prediction (MTP) en varios pasos.

El entrenamiento combina pre-entrenamiento y post-entrenamiento, con fusión temprana de tokens multimodales (texto e imagen) y escalado de reinforcement learning sobre entornos multiagente según la model card. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición del dataset. La model card menciona paridad cruzada con Qwen3 y superación de Qwen3-VL en razonamiento, código, agentes y comprensión visual, pero no aporta cifras concretas de tokens.

## Capacidades

- Generación de texto y razonamiento multi-paso.
- Comprensión de imágenes (pipeline image-text-to-text): el modelo integra un encoder de visión con fusión temprana.
- Generación de código y tareas de matemáticas y STEM (segun benchmarks de la model card).
- Soporte multilingüe amplio: 201 idiomas y dialectos.
- Capacidades de agente y razonamiento multi-paso, con entrenamiento RL en entornos multiagente.
- Modo thinking: la model card del modelo base referencia variantes Thinking en la comparativa, aunque no se detalla explícitamente el modo para esta variante de 4B.
- Tool calling / function calling: no confirmado explícitamente en la información disponible.
- Compatibilidad con vLLM, SGLang, KTransformers y Transformers (segun model card del modelo base).

## Casos de uso

- Asistente multimodal en local: al ser un modelo de 4B en GGUF, se puede ejecutar en un portátil con GPU de consumo para responder preguntas sobre imágenes (capturas, diagramas, fotos) sin enviar datos a la nube.
- Procesamiento de documentos largos: con 262.144 tokens de contexto nativo, permite resumir o extraer información de contratos, informes o código fuente extensos en una sola pasada.
- Generación de código asistida en IDE: el modelo base reporta resultados en benchmarks de código; la variante GGUF permite integrarlo en editores locales con llama.cpp.
- Atención al cliente multilingüe: los 201 idiomas declarados permiten desplegar un chatbot que atienda consultas en varios idiomas sin modelos separados.
- Análisis de imágenes en pipelines de accesibilidad: describir imágenes automáticamente o extraer texto de capturas para usuarios con discapacidad visual.
- Prototipado rápido de agentes: el entrenamiento RL multiagente y el contexto largo facilitan experimentos con flujos de varios pasos en entornos de desarrollo.
- Fine-tuning local: la model card de Unsloth indica que el modelo se puede afinar localmente con Unsloth, útil para adaptar el modelo a dominios específicos con recursos limitados.

## Benchmarks y rendimiento

La model card del modelo base incluye una tabla comparativa con GPT-OSS-120B, GPT-OSS-20B, Qwen3-Next-80B-A3B-Thinking, Qwen3-30BA3B-Thinking-2507, Qwen3.5-9B y Qwen3.5-4B. Sin embargo, en la información proporcionada la tabla aparece truncada y no se incluyen los valores numéricos de MMLU-Pro ni del resto de métricas. Por tanto:

No se han publicado resultados de benchmarks completos en la informacion disponible. La model card referencia una figura externa (`qwen3.5_small_size_score.png`) y un blog post, pero los valores concretos no están accesibles en el texto extraído.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo de 4B en cuantización Q4, aproximadamente 2,5-3 GB; en Q8, unos 4,5 GB; en FP16, unos 8,5 GB. Estas cifras son estimaciones estándar para 4B y no provienen de la información proporcionada.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para cuantizaciones altas o contexto largo; A100/H100 para despliegue en servidor con contexto completo de 262K.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4/Q5 en GPUs con 6-8 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, SGLang, KTransformers, Transformers (los tres últimos confirmados para el modelo base en la model card).
- Latencia y throughput: no disponibles en la información proporcionada. La arquitectura híbrida con Gated DeltaNet está diseñada para alto throughput y baja latencia según la model card, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B (este repo) | 4,2B | 262K (ext. 1M) | Apache 2.0 | GGUF | Multimodal, híbrido |
| Qwen3.5-9B | 9B (aprox.) | no disponible | Apache 2.0 (presumible) | safetensors/GGUF | Misma familia, mayor tamaño |
| Qwen3-30BA3B-Thinking-2507 | 30B (MoE, 3B activos) | no disponible | no disponible | no disponible | Referencia en benchmarks de la model card |
| GPT-OSS-20B | 20B (aprox.) | no disponible | no disponible | no disponible | Referencia en benchmarks de la model card |

No se dispone de datos de rendimiento numérico comparativo en la información proporcionada para completar la comparativa con cifras.

## Limitaciones y advertencias

- Repositorio no oficial: solo 6 descargas y 0 likes; el autor no es Qwen. Conviene verificar la integridad de los pesos frente a la cuantización oficial de Unsloth.
- Tamaño del repositorio de 71,3 GB: incluye múltiples variantes GGUF, lo que puede confundir al descargar; hay que seleccionar el archivo concreto.
- Riesgo de alucinación inherente a modelos de 4B; la model card no aporta tasas de error ni evaluaciones de fidelidad.
- Sesgos no documentados en la información disponible; los 201 idiomas declarados no implican calidad uniforme en todos ellos.
- La tabla de benchmarks aparece truncada en la información proporcionada; no se pueden verificar los resultados declarados.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base original enlazada en la model card.
- Contexto extensible a 1M de tokens: la extensión más allá de 262K puede degradar la calidad y requiere técnicas de escalado no detalladas.
- No se confirma soporte explícito de tool calling en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/asif-chowdhury/Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Guía Unsloth para Qwen3.5: https://unsloth.ai/docs/models/qwen3.5
- Guía de fine-tuning Unsloth: https://unsloth.ai/docs/models/qwen3.5/fine-tune
- Documentación Unsloth Dynamic 2.0 GGUF: https://unsloth.ai/docs/basics/unsloth-dynamic-v2.0-gguf
- Repositorio Unsloth: https://github.com/unslothai/unsloth/
- Discord Unsloth: https://discord.gg/unsloth
