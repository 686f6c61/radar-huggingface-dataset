# gatilin/Qwen3.8-27B-URRA-MLX-int4-mixed

## Resumen

Qwen3.8-27B-URRA-MLX-int4-mixed es una exportación cuantizada del modelo Qwen3.8-27B realizada por el usuario gatilin, publicada en Hugging Face bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de una conversión a formato MLX con cuantización mixta de precisión (int4 e int8 combinados con capas en BF16) generada mediante la herramienta URRA. El objetivo es permitir la inferencia nativa en Apple Silicon con un consumo de memoria reducido: 19,25 GiB frente a los 51,75 GiB del modelo en BF16, lo que supone una reducción del 62,8%.

El modelo base pertenece a la familia Qwen3.5, con arquitectura híbrida que combina atención lineal y atención completa, e incluye un módulo de visión (ViT de 27 capas) y un módulo de predicción multi-token (mtp). Con 27.781.427.952 parámetros totales (aproximadamente 27,8 mil millones), está pensado para ejecutarse en Macs con 32 GB o más de memoria unificada mediante Metal y las operaciones fusionadas `mx.quantized_matmul` de MLX.

La relevancia de esta ficha radica en que documenta un caso de cuantización mixta calibrada con AWQ sobre una arquitectura híbrida compleja, preservando en BF16 exacto las capas sensibles (normas, embeddings, gates de decaimiento, convoluciones y el módulo visual) mientras comprime las proyecciones principales a 4 bits y los anclajes de recuperación de atención completa a 8 bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención lineal + atención completa) con módulo de visión ViT de 27 capas y módulo mtp; formato MLX |
| Parámetros totales | 27.781.427.952 (≈27,8 mil millones) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Mixta: int4 (uint32, group size 128) en 336 proyecciones principales `mlp` y `linear_attn`; int8 (uint32, g128) en 64 proyecciones de anclaje de recuperación de atención completa; BF16 exacto en gates de decaimiento, `conv1d`, `A_log`, `dt_bias`, normas, ViT visual, `embed_tokens`, `lm_head` y `mtp` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (uint32 empaquetado), 6 shards con SHA-256 por shard en `urra_mlx_manifest.json` |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida que alterna capas de atención lineal con capas de atención completa, una tendencia habitual en modelos recientes para reducir el coste computacional en contextos largos. La exportación conserva esa estructura y añade un módulo de visión (ViT de 27 capas) y un módulo `mtp` (multi-token prediction), ambos mantenidos en BF16 exacto. La cuantización se aplica de forma selectiva: las 336 proyecciones principales de `mlp` y `linear_attn` se comprimen a 4 bits con calibración AWQ, mientras que las 64 proyecciones de anclaje de recuperación de atención completa se mantienen a 8 bits para preservar la calidad de la recuperación de información. Las capas más sensibles a la cuantización (normas, gates de decaimiento `in_proj_a/b`, `conv1d`, `A_log`, `dt_bias`, embeddings y cabeza de salida) permanecen en BF16.

No se dispone de información sobre el proceso de entrenamiento del modelo base en la documentación proporcionada: no se especifican el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La herramienta URRA se limita a realizar la conversión y cuantización del checkpoint original, por lo que cualquier innovación de entrenamiento pertenece al modelo Qwen3.8-27B subyacente y no se detalla aquí.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen3.8-27B.
- Procesamiento de imágenes gracias al módulo ViT de 27 capas preservado en BF16, lo que sugiere capacidades multimodales (visión-lenguaje).
- Predicción multi-token (módulo `mtp`), que puede acelerar la decodificación especulativa.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Macs con Apple Silicon: el modelo está diseñado para ejecutarse en equipos con 32 GB o más de memoria unificada usando MLX y Metal, lo que permite disponer de un modelo de 27,8 mil millones de parámetros en un portátil o sobremesa sin GPU dedicada.
- Prototipado rápido de aplicaciones multimodales: al conservar el ViT en BF16, puede emplearse para tareas de descripción de imágenes o respuesta visual a preguntas en entornos de desarrollo sobre macOS.
- Evaluación de técnicas de cuantización mixta: sirve como referencia para estudiar el impacto de mantener ciertas capas en BF16 frente a comprimir todo el modelo, útil para investigadores que trabajen en compresión de modelos.
- Despliegue de asistentes conversacionales en local: la ventana de contexto no está documentada, pero la arquitectura híbrida con atención lineal sugiere un buen comportamiento en conversaciones multi-turno; se usaría con la API de MLX desde Python o Swift.
- Generación de código en estación de trabajo: aunque no se confirman capacidades específicas de código, el tamaño del modelo base permite abordar tareas de programación; se integraría en editores o scripts locales mediante MLX.
- Experimentación con decodificación especulativa: el módulo `mtp` en BF16 permite probar técnicas de predicción multi-token para acelerar la generación en hardware Apple.
- Docencia y demostraciones sin conexión: al ser un checkpoint autónomo de 20,7 GB, puede distribuirse en entornos sin acceso a la nube para prácticas de IA generativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 19,25 GiB para los pesos en formato MLX int4 mixto; se recomienda un mínimo de 32 GB de memoria unificada en Apple Silicon para dejar margen al contexto y a las activaciones.
- GPU recomendadas: chips Apple M-series (M1 Pro/Max/Ultra, M2 Pro/Max/Ultra, M3 Pro/Max, M4 Pro/Max) con 32 GB o más de memoria unificada. No está pensado para GPUs NVIDIA ni AMD.
- ¿Cabe en GPU de consumo? Sí, en Macs con memoria unificada de 32 GB o superior; no aplica a GPUs dedicadas convencionales.
- Opciones de despliegue: MLX (librería `mlx`), con operaciones `mx.quantized_matmul` fusionadas en Metal. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-URRA-MLX-int4-mixed | 27,8 B | No disponible | int4/int8 mixta (MLX) | Apache 2.0 | Hugging Face (69 descargas) |
| Qwen3.8-27B-URRA-int4-mixed (original) | 27,8 B | No disponible | int4 mixta (formato original) | Apache 2.0 | Hugging Face (referenciado) |
| Modelo base Qwen3.8-27B en BF16 | 27,8 B | No disponible | BF16 | Apache 2.0 | No disponible en la información |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización int4 mixta puede degradar la calidad en tareas sensibles a la precisión numérica, especialmente en razonamiento matemático o código, aunque la calibración AWQ y la preservación de capas críticas en BF16 mitigan el efecto.
- El modelo está empaquetado exclusivamente para MLX y Apple Silicon; no es utilizable directamente en GPUs NVIDIA, AMD ni en CPU convencional sin reconversión.
- No se documentan los idiomas soportados, por lo que no se puede garantizar un rendimiento adecuado en castellano u otros idiomas distintos del inglés.
- No se especifica la longitud de contexto, lo que impide planificar despliegues con documentos largos.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamaño; no se han publicado evaluaciones de fidelidad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el modelo ni sobre la calidad de la cuantización.
- El repositorio tiene muy pocas descargas (69) y ningún "like", lo que sugiere escasa validación por parte de la comunidad; conviene verificar los SHA-256 de los shards antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatilin/Qwen3.8-27B-URRA-MLX-int4-mixed
- Repositorio de la herramienta URRA: https://github.com/isLinXu/urra
- Modelo original referenciado: https://huggingface.co/gatilin/Qwen3.8-27B-URRA-int4-mixed
