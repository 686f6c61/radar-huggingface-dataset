# doidevfu/qwenhec9b

## Resumen

`doidevfu/qwenhec9b` es una versión "decensored" (abliterated) del modelo multimodal Qwen3.5-9B, publicada por el usuario doidevfu el 19 de diciembre de 2026. Se ha generado aplicando la herramienta Heretic v2.1.0 sobre los pesos originales de `Qwen/Qwen3.5-9B`, con el objetivo de eliminar los mecanismos de rechazo (refusals) del modelo base manteniendo el comportamiento general. El resultado, según la model card, reduce las negativas de 100/100 a 0/100 con una divergencia KL de 0,0344 respecto al original.

El modelo base Qwen3.5-9B es un modelo causal de lenguaje con codificador de visión desarrollado por Alibaba Qwen, con 9.409.813.744 parámetros totales, arquitectura híbrida (Gated DeltaNet + Gated Attention + FFN) y una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000 tokens. Soporta 201 idiomas y dialectos y está pensado para tareas de razonamiento, código, agentes y comprensión visual.

La relevancia de esta ficha radica en que combina dos cosas poco habituales: un modelo multimodal de 9B con contexto ultralargo y una modificación de alineación que elimina restricciones de contenido. Esto lo hace interesante para investigación sobre seguridad y alineación, pero también plantea riesgos importantes para despliegues en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido Gated DeltaNet + Gated Attention + FFN |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | no disponible (no es MoE según la model card; la mención a "sparse Mixture-of-Experts" es genérica de la familia Qwen3.5) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantización | no disponible (pesos en safetensors; no se listan GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | 201 idiomas y dialectos (según model card del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

Otros datos técnicos del modelo base: hidden dimension 4096, 32 capas, layout `8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN))`, embedding de tokens 248.320 (padded), FFN intermedio 12.288, Gated DeltaNet con 32 cabezas lineales para V y 16 para QK (dim 128), Gated Attention con 16 cabezas Q y 4 KV (dim 256, RoPE dim 64), MTP entrenado con multi-steps.

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura híbrida que combina capas de Gated DeltaNet (atención lineal con estado recurrente) y capas de Gated Attention clásica, intercaladas en un patrón de 8 bloques de 4 capas cada uno. Esta combinación busca alto throughput con baja latencia en contextos largos, algo crítico cuando se manejan ventanas de hasta 1M de tokens. Incluye además un codificador de visión con fusión temprana de tokens multimodales, lo que permite tareas image-text-to-text.

El entrenamiento del modelo base incluye pre-entrenamiento multimodal, post-entrenamiento con RL a gran escala (la model card menciona "million-agent environments") y soporte de MTP (multi-token prediction). La versión de doidevfu no ha sido reentrenada: se ha modificado mediante Arbitrary-Rank Ablation (ARA) con Heretic v2.1.0, actuando sobre las capas 16 a 22 con `preserve_good_behavior_weight=0.3358`, `steer_bad_behavior_weight=0.0004`, `overcorrect_relative_weight=0.9889` y `neighbor_count=14`. Esta técnica proyecta fuera de los pesos las direcciones asociadas a comportamientos de rechazo, consiguiendo eliminar las negativas con una divergencia KL de 0,0344 respecto al modelo original.

## Capacidades

- Generación de texto multimodal (image-text-to-text): acepta imágenes y texto como entrada.
- Razonamiento y conocimiento general (MMLU-Pro reportado en el modelo base).
- Generación de código y tareas de agentes (según la model card de Qwen3.5).
- Comprensión visual y respuesta a preguntas sobre imágenes.
- Soporte multilingüe amplio (201 idiomas y dialectos según el modelo base).
- Contexto ultralargo: 262.144 tokens nativos, extensible a 1.010.000.
- Modo de razonamiento con etiquetas think (heredado del modelo base Qwen3.5).
- Tool calling / function calling: no se detalla explícitamente en la información disponible, aunque el modelo base Qwen3.5 lo soporta según su documentación general.
- Capacidad "decensored": el modelo no rechaza peticiones que el original rechazaría (0/100 refusals frente a 100/100 del original).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo se comporta un LLM sin mecanismos de rechazo, comparando respuestas con el Qwen3.5-9B original para analizar sesgos y riesgos.
- Análisis de documentos largos con imágenes: gracias a los 262.144 tokens de contexto y al codificador de visión, puede procesar informes extensos con figuras, tablas o capturas y responder preguntas sobre ellos.
- Generación de código en pipelines internos: el modelo base Qwen3.5 destaca en benchmarks de código y agentes; la versión decensored puede usarse en entornos controlados donde no se requieran filtros de contenido.
- Asistentes conversacionales multi-turno: la ventana de contexto larga permite mantener conversaciones extensas con historial completo sin truncar.
- Procesamiento de documentación técnica multilingüe: con 201 idiomas soportados, es adecuado para extraer información de manuales y papers en distintos idiomas.
- Evaluación comparativa de técnicas de abliteration: útil como referencia para medir el impacto de ARA en calidad y comportamiento frente a otras variantes (por ejemplo, otras ablations con distintos parámetros).
- Prototipado de agentes visuales: combinando tool calling (si se confirma en el modelo base) y entrada de imagen, se pueden construir agentes que interpretan capturas de pantalla o diagramas.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks del modelo base Qwen3.5-9B comparado con GPT-OSS-120B, GPT-OSS-20B, Qwen3-Next-80B-A3B-Thinking y Qwen3-30BA3B-Thinking-2507. Solo se ha podido extraer parcialmente la fila de MMLU-Pro:

| Modelo | MMLU-Pro |
|---|---|
| GPT-OSS-120B | 80,8 |
| GPT-OSS-20B | 74,8 |
| Qwen3-Next-80B-A3B-Thinking | 82,7 |
| Qwen3-30BA3B-Thinking-2507 | 80,9 |
| Qwen3.5-9B | no disponible en el fragmento extraído |
| Qwen3.5-4B | no disponible en el fragmento extraído |

El resto de filas de la tabla de benchmarks del modelo base no están disponibles en la información proporcionada. Para la versión decensored de doidevfu no se han publicado resultados de benchmarks adicionales; solo se reportan las métricas de abliteration (refusals 0/100 y KL divergence 0,0344).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 18-19 GB solo para pesos (9,4B parámetros × 2 bytes), más overhead de KV cache; el tamaño del repo es de 18,8 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 10-11 GB; en 4 bits: alrededor de 6-7 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas para BF16: A100 40GB/80GB, H100, L40S, RTX 4090 (24 GB, justo para pesos + contexto corto).
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantización de 8 o 4 bits; en BF16 solo con contexto reducido.
- Opciones de despliegue: la model card del base menciona compatibilidad con Hugging Face Transformers, vLLM, SGLang y KTransformers. No se mencionan GGUF, llama.cpp ni Ollama para esta versión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| doidevfu/qwenhec9b | 9,4B | 262.144 (ext. 1M) | texto + imagen | apache-2.0 | Versión decensored de Qwen3.5-9B (0/100 refusals) |
| Qwen/Qwen3.5-9B | 9B | 262.144 (ext. 1M) | texto + imagen | apache-2.0 | Modelo base original, con filtros de seguridad |
| Qwen3.5-4B | 4B | no disponible | texto + imagen | apache-2.0 | Versión más pequeña de la misma familia |
| Qwen3-30BA3B-Thinking-2507 | 30B (3B activos, MoE) | no disponible | texto | apache-2.0 | Alternativa MoE de mayor tamaño, MMLU-Pro 80,9 |
| GPT-OSS-20B | 20B | no disponible | texto | no disponible | Alternativa de OpenAI, MMLU-Pro 74,8 |

## Limitaciones y advertencias

- El modelo ha sido modificado con abliteration: no aplica filtros de seguridad, por lo que puede generar contenido dañino, ilegal o sesgado. No es apto para producción orientada al público sin capas de moderación externas.
- La divergencia KL de 0,0344 indica que la modificación altera el comportamiento del modelo base; no se han publicado evaluaciones exhaustivas de si degrada tareas de razonamiento, código o visión.
- Riesgo de alucinación: como cualquier LLM de 9B, puede inventar información, especialmente en contextos largos o tareas visuales complejas.
- Idiomas: aunque el modelo base soporta 201 idiomas, no hay evaluación específica del impacto de la abliteration en idiomas distintos del inglés.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad legal sobre el contenido generado sin filtros.
- No se han publicado cuantizaciones GGUF ni versiones optimizadas; el despliegue en hardware de consumo requiere generar cuantizaciones propias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- No se detalla si el tool calling y el modo de razonamiento con etiquetas think se conservan intactos tras la abliteration.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doidevfu/qwenhec9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Heretic (herramienta de abliteration): https://heretic-project.org
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
