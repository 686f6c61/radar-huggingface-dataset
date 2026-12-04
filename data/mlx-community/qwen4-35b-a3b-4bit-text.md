# mlx-community/Qwen4-35B-A3B-4bit-text

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen (Alibaba). La versión aquí descrita es una conversión comunitaria publicada por mlx-community, que adapta los pesos originales al formato MLX para su ejecución eficiente en hardware Apple Silicon. Se trata de una conversión solo de texto: el codificador de visión y la cabeza MTP del modelo original no están incluidos.

El modelo emplea una arquitectura MoE con 55.518.000.128 parámetros totales en safetensors, aunque el nombre comercial indica 35B de parámetros con 3B activos por token, lo que reduce el coste computacional en inferencia manteniendo una capacidad de representación elevada. Los pesos bf16 originales se cuantizaron a 4 bits afines con tamaño de grupo 64 (aproximadamente 4,5 bits por peso), mientras que el router se mantiene en bf16 para preservar la calidad de enrutamiento.

Su relevancia actual radica en que permite ejecutar un modelo MoE de gran tamaño en un único equipo con Apple Silicon (el autor reporta un pico de memoria de unos 32 GB en una prueba de generación corta sobre un M3 Ultra), algo inviable con los pesos en bf16. La licencia Apache 2.0 facilita su uso comercial y su integración en flujos de trabajo de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; tipo `qwen4_moe` |
| Parametros totales | 55.518.000.128 |
| Parametros activos | 3B (según el nombre del modelo; no verificado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afín con group size 64 (~4,5 bits por peso); router en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La información disponible confirma que el modelo original es de tipo `qwen4_moe`, es decir, una arquitectura Mixture of Experts sobre transformer, con 55.518.000.128 parámetros totales y 3B activos por token según la nomenclatura del nombre. El modelo base es Qwen/Qwen4-35B-A3B, e incluye en su versión original un codificador de visión y una cabeza MTP (multi-token prediction), ambos ausentes en esta conversión solo de texto.

La conversión a MLX se realizó con mlx-lm (PR #2140). Los pesos bf16 se cuantizaron a 4 bits afines con tamaño de grupo 64, dejando el router en bf16. El tokenizador es el estándar de Hugging Face con la plantilla de chat Jinja del repositorio original (`tokenizer-compat`), por lo que no requiere `trust_remote_code`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento con modo thinking configurable: el esfuerzo de razonamiento es alto por defecto y puede ajustarse a bajo o desactivarse mediante la plantilla de chat.
- Capacidad MoE con 3B parámetros activos por token, lo que permite un throughput relativamente alto para su tamaño total.
- No incluye capacidades de visión en esta conversión (el codificador de visión fue eliminado).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo thinking es compatible con flujos de razonamiento.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: gracias a la cuantización 4-bit y al formato MLX, el modelo puede ejecutarse en equipos con memoria unificada de 32 GB o superior (M3 Ultra reportado), lo que lo hace adecuado para desarrolladores que quieren probar un MoE grande sin GPU dedicada.
- Prototipado de aplicaciones conversacionales: con la plantilla de chat Jinja estándar y sin `trust_remote_code`, se integra directamente en pipelines de mlx-lm para asistentes multi-turno.
- Razonamiento controlado por coste: el parámetro `reasoning_effort` permite alternar entre razonamiento alto y bajo, útil para ajustar latencia y calidad según la tarea.
- Investigación sobre cuantización MoE: al mantener el router en bf16 y cuantizar el resto a 4 bits, sirve como caso de estudio para evaluar el impacto de la cuantización en modelos MoE.
- Generación de texto por lotes en estaciones de trabajo Mac: el bajo número de parámetros activos (3B) reduce el coste por token frente a un modelo denso de tamaño comparable.
- Evaluación comparativa de formatos: permite contrastar el rendimiento de MLX frente a otros runtimes (llama.cpp, vLLM) sobre los mismos pesos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento reportado por el autor es un pico de memoria de aproximadamente 32 GB en una prueba de generación corta sobre un M3 Ultra.

## Requisitos de hardware

- VRAM/memoria estimada: alrededor de 32 GB de pico en inferencia (reportado por el autor en M3 Ultra con cuantización 4-bit).
- GPU recomendadas: hardware Apple Silicon con memoria unificada; el autor probó en M3 Ultra. No hay datos para A100, H100 o RTX 4090 en la información disponible.
- Cabe en GPU de consumo: no hay confirmación para GPUs de consumo con 24 GB (RTX 4090); el pico de 32 GB sugiere que podría no caber en 24 GB sin cuantización adicional o offload.
- Opciones de despliegue: mlx-lm (rama del PR #2140), MLX 0.32.5. Otros runtimes (llama.cpp, vLLM, Ollama, TGI) no están confirmados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de benchmarks ni de modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Conversión solo de texto: no incluye visión ni la cabeza MTP del modelo original, por lo que no debe usarse para tareas multimodales.
- Requiere una rama específica de mlx-lm (PR #2140) y MLX 0.32.5; la compatibilidad con versiones estables puede no estar garantizada.
- El pico de memoria de ~32 GB limita su ejecución a equipos con memoria unificada amplia; no hay confirmación de que quepa en GPUs de consumo de 24 GB.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fidelidad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0, lo que permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- Al ser una conversión comunitaria con 0 descargas y 0 likes en el momento de la consulta, carece de validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pull request de mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
