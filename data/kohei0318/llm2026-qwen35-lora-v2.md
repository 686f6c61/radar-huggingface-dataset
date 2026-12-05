# Kohei0318/llm2026-qwen35-lora-v2

## Resumen

Kohei0318/llm2026-qwen35-lora-v2 es un ajuste fino (LoRA) publicado por el usuario Kohei0318 sobre el modelo base Qwen/Qwen3.5-0.8B-Base. Se trata de un modelo multimodal de tipo imagen-texto-a-texto (image-text-to-text) que hereda la arquitectura de la familia Qwen3.5, caracterizada por una combinación de Gated DeltaNet (atención lineal) y Gated Attention (atención completa) con un encoder de visión. El repositorio contiene pesos en formato safetensors compatibles con transformers, vLLM, SGLang y KTransformers.

El modelo resuelve tareas de generación de texto y comprensión de imágenes con un tamaño reducido (873 millones de parámetros reales según safetensors), lo que lo hace adecuado para prototipado, ajuste fino específico de tarea y desarrollo en entornos con recursos limitados. Su relevancia radica en que ofrece capacidades multimodales y una ventana de contexto nativa de 262.144 tokens en un rango de parámetros que cabe en GPUs de consumo.

Al ser un LoRA sobre el modelo base de Qwen, hereda la licencia Apache 2.0 y las capacidades del modelo original, aunque la model card no documenta el dataset de ajuste, los hiperparámetros del LoRA ni los resultados específicos tras el fine-tuning. El número de descargas (7) y la ausencia de likes indican que es un modelo de investigación reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrida Gated DeltaNet + Gated Attention |
| Parametros totales | 873.438.784 (según safetensors) |
| Parametros activos | no disponible (no se especifica si es MoE en esta variante) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | no disponible (la model card del base menciona 201 idiomas, pero no se confirma para este ajuste) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura híbrida con 24 capas organizadas en un patrón de 6 bloques, cada uno compuesto por 3 subcapas de Gated DeltaNet (atención lineal) seguidas de 1 subcapa de Gated Attention (atención completa). La dimensión oculta es de 1024, el FFN tiene dimensión intermedia de 3584 y el embedding de tokens es de 248.320 (con padding), atado a la salida LM. Gated DeltaNet usa 16 cabezas para V y 16 para QK con dimensión de cabeza 128; Gated Attention usa 8 cabezas para Q y 2 para KV con dimensión 256 y RoPE de 64 dimensiones. Incluye entrenamiento con multi-token prediction (MTP).

El modelo base fue preentrenado y postentrenado por Qwen, con fusión temprana de tokens multimodales y RL escalado en entornos multiagente. Sobre este base, Kohei0318 aplicó un ajuste LoRA (v2) cuyos detalles de entrenamiento —número de tokens, composición del dataset, hiperparámetros LoRA, si hubo RLHF o DPO— no están documentados en la información disponible. La model card incluida es la del modelo base Qwen3.5-0.8B, no la del ajuste específico.

## Capacidades

- Generación de texto y razonamiento en modo no-thinking (la model card del base reporta resultados en Non-Thinking Mode).
- Comprensión de imágenes y respuesta texto-a-partir-de-imagen (pipeline image-text-to-text).
- Generación de código y matemáticas (heredadas del base Qwen3.5).
- Soporte multilingüe amplio según la model card del base (201 idiomas y dialectos), aunque no confirmado para este ajuste.
- Compatibilidad con tool calling y function calling (heredada del base, no verificada en el ajuste).
- Capacidades de agente y razonamiento multi-paso (el base fue entrenado con RL en entornos multiagente).
- Modo thinking mencionado en la model card del base (etiquetas think), aunque los benchmarks publicados son en modo no-thinking.
- Compatible con vLLM, SGLang, KTransformers y transformers.

## Casos de uso

- Prototipado de asistentes multimodales: el modelo puede procesar imágenes y texto en una sola pasada gracias a su encoder de visión y contexto de 262.144 tokens, adecuado para validar ideas antes de escalar a modelos mayores.
- Clasificación y extracción de información de documentos escaneados: con entrada imagen-texto, se puede usar para extraer campos de facturas o formularios en entornos de desarrollo con recursos limitados.
- Ajuste fino específico de dominio: al ser un LoRA sobre un base pequeño (0.8B), sirve como punto de partida para fine-tuning en tareas concretas (soporte técnico, atención al cliente) con GPUs de consumo.
- Generación de descripciones de imágenes y alt-text: útil para pipelines de accesibilidad o catalogación de imágenes con latencia baja.
- Educación y experimentación académica: su tamaño reducido permite ejecutarlo en una sola GPU para investigar arquitecturas híbridas (Gated DeltaNet) y comparar con transformers estándar.
- Despliegue en edge o entornos con VRAM limitada: al caber en GPUs de consumo, puede integrarse en aplicaciones locales de asistencia visual o chat multimodal sin depender de la nube.
- Evaluación de la arquitectura Qwen3.5 a pequeña escala: investigadores pueden usar este checkpoint para estudiar el comportamiento de la atención lineal y el MTP en tareas controladas.

## Benchmarks y rendimiento

Los benchmarks publicados en la model card corresponden al modelo base Qwen3.5-0.8B, no al ajuste LoRA. Se presentan a continuación como referencia del base:

| Benchmark | Qwen3-4B-2507 | Qwen3-1.7B | Qwen3.5-2B | Qwen3.5-0.8B |
|---|---|---|---|---|
| MMLU-Pro | 69.6 | 40.2 | 55.3 | 29.7 |
| MMLU-Redux | 84.2 | 64.4 | 69.2 | 48.5 |
| C-Eval | 80.2 | 61.0 | 65.2 | 46.4 |

No se han publicado resultados de benchmarks específicos del ajuste LoRA (llm2026-qwen35-lora-v2) en la información disponible. Los datos anteriores son del modelo base y no reflejan necesariamente el rendimiento tras el fine-tuning.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 1.8 GB para los pesos (873M parámetros × 2 bytes) más overhead de activaciones y KV cache; en cuantización de 8 bits, alrededor de 0.9 GB; en 4 bits, alrededor de 0.5 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 en contexto corto; RTX 3060, RTX 4060, RTX 4090 para desarrollo; A100/H100 para contextos largos (262K tokens requieren KV cache considerable).
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4060 Ti (16 GB) y superiores; incluso en GPUs de 8 GB con cuantización.
- Opciones de despliegue: transformers, vLLM, SGLang, KTransformers (según la model card del base); llama.cpp/Ollama no confirmados para esta arquitectura híbrida.
- Latencia y throughput: no disponibles. La arquitectura Gated DeltaNet está diseñada para alto throughput y baja latencia, pero no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| Kohei0318/llm2026-qwen35-lora-v2 | 873M | 262.144 | Apache 2.0 | Sí (imagen-texto) | Hugging Face (7 descargas) |
| Qwen/Qwen3.5-0.8B-Base | 0.8B | 262.144 | Apache 2.0 | Sí | Hugging Face (oficial) |
| Qwen/Qwen3.5-2B | 2B | 262.144 | Apache 2.0 | Sí | Hugging Face (oficial) |
| Qwen/Qwen3-1.7B | 1.7B | no disponible | Apache 2.0 | No (solo texto) | Hugging Face (oficial) |

El ajuste LoRA no aporta diferencias arquitectónicas frente al base; su interés reside en el fine-tuning específico, cuyos detalles no están documentados. Frente a Qwen3-1.7B, el modelo base Qwen3.5-0.8B ofrece multimodalidad y contexto mucho mayor a costa de menor rendimiento en MMLU-Pro (29.7 vs 40.2).

## Limitaciones y advertencias

- El ajuste LoRA no documenta su dataset, hiperparámetros ni evaluación; no hay garantía de que mejore al base en ninguna tarea concreta.
- Riesgo de alucinación inherente a modelos de 0.8B; el rendimiento en MMLU-Pro del base (29.7) es bajo comparado con modelos de mayor tamaño.
- La model card incluida es la del base Qwen3.5-0.8B, no la del ajuste; no se confirman idiomas, capacidades de tool calling ni modo thinking para este checkpoint.
- Contexto nativo de 262.144 tokens, pero el KV cache para contextos largos puede exceder la VRAM de GPUs de consumo.
- Licencia Apache 2.0 permite uso comercial, pero el autor del ajuste no ofrece garantías ni soporte.
- Modelo con muy pocas descargas (7) y sin validación comunitaria; no recomendado para producción sin evaluación propia.
- No se han publicado cuantizaciones GGUF/AWQ; el despliegue en llama.cpp u Ollama no está confirmado para esta arquitectura híbrida.
- Posibles sesgos heredados del dataset de preentrenamiento y del ajuste LoRA, no auditados.

## Enlaces

- Hugging Face: https://huggingface.co/Kohei0318/llm2026-qwen35-lora-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
