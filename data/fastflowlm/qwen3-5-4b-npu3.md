# FastFlowLM/Qwen3.5-4B-NPU3

## Resumen

Qwen3.5-4B-NPU3 es una variante del modelo Qwen3.5-4B publicado por FastFlowLM, una adaptación orientada a la ejecución en NPU (unidades de procesamiento neuronal) del modelo base Qwen/Qwen3.5-4B desarrollado por Alibaba (Qwen). Se trata de un modelo causal multimodal de tipo image-text-to-text con 4.000 millones de parámetros, 32 capas y una dimensión oculta de 2560, que combina un codificador de visión con un backbone de lenguaje híbrido.

El modelo destaca por su arquitectura híbrida que alterna capas de Gated DeltaNet (atención lineal) con capas de Gated Attention clásica, lo que reduce el coste computacional en secuencias largas. Ofrece una longitud de contexto nativa de 262.144 tokens, extensible hasta 1.010.000 tokens, y soporte declarado de 201 idiomas y dialectos.

Es relevante ahora porque representa la línea Qwen3.5 en el segmento de 4B, un tamaño manejable para despliegue en hardware consumer o aceleradores dedicados, con capacidades de razonamiento, código, agentes y comprensión visual heredadas del entrenamiento multimodal de fusión temprana. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrida Gated DeltaNet + Gated Attention |
| Parametros totales | 4B |
| Parametros activos | no disponible (no se indica que sea MoE en la ficha del modelo base) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 201 idiomas y dialectos (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face Transformers); repo de 3,6 GB |

## Arquitectura y entrenamiento

El modelo es un transformer causal con codificador de visión y un layout híbrido de 8 bloques que repiten la secuencia 3 × (Gated DeltaNet → FFN) seguido de 1 × (Gated Attention → FFN). Las capas Gated DeltaNet usan atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128. Las capas Gated Attention usan 16 cabezas para Q y 4 para KV, dimensión de cabeza 256 y RoPE de dimensión 64. El FFN tiene dimensión intermedia 9216, y el embedding de tokens es de 248.320 (con padding), atado a la salida LM. Incluye MTP (multi-token prediction) entrenado con múltiples pasos.

El entrenamiento combina pre-entrenamiento y post-entrenamiento con fusión temprana de tokens multimodales, lo que según la model card permite paridad con Qwen3 y superar a Qwen3-VL en razonamiento, código, agentes y comprensión visual. Se menciona escalado de RL en entornos de millones de agentes con distribuciones de tareas progresivamente complejas. No se detallan el número exacto de tokens de entrenamiento ni la composición del dataset en la información disponible.

## Capacidades

- Generación de texto y razonamiento multimodal (texto e imagen).
- Comprensión visual: pipeline image-text-to-text con codificador de visión.
- Razonamiento, código y matemáticas (según benchmarks de la model card).
- Soporte de agentes y razonamiento multi-paso (entrenamiento con RL en entornos de agentes).
- Capacidades multilingües amplias: 201 idiomas y dialectos.
- Multi-token prediction (MTP) entrenado con múltiples pasos.
- Compatibilidad con tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Modo thinking: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Asistente multimodal de atención al cliente: el modelo puede procesar imágenes enviadas por el usuario (capturas, fotos de productos) junto con texto en conversaciones multi-turno, aprovechando la ventana de 262.144 tokens para mantener historial extenso sin truncar.
- Análisis de documentos con imágenes: extracción y razonamiento sobre diagramas, tablas o capturas integradas en informes, usando la fusión temprana visión-lenguaje para responder preguntas sobre el contenido visual.
- Generación de código en pipelines de desarrollo: el modelo puede integrarse en asistentes de IDE o revisión de código gracias a su rendimiento en benchmarks de código y su tamaño de 4B, que permite ejecución local o en aceleradores dedicados.
- Despliegue en edge/NPU: la variante NPU3 está pensada para ejecutarse en unidades de procesamiento neuronal, adecuada para dispositivos con restricciones de consumo energético y sin GPU dedicada.
- Razonamiento sobre contextos largos: análisis de repositorios, contratos o expedientes de cientos de miles de tokens gracias a la ventana extensible hasta 1.010.000 tokens.
- Agentes autónomos multi-paso: orquestación de tareas con múltiples llamadas a herramientas y entornos, apoyada en el entrenamiento con RL en entornos de agentes.
- Traducción y atención multilingüe: cobertura de 201 idiomas y dialectos para servicios de traducción o moderación de contenido internacional.

## Benchmarks y rendimiento

Resultados publicados en la model card del modelo base Qwen3.5-4B (comparativa de conocimiento y STEM):

| Benchmark | Qwen3.5-4B | Qwen3.5-9B | Qwen3-30BA3B-Thinking-2507 | Qwen3-Next-80B-A3B-Thinking | GPT-OSS-20B | GPT-OSS-120B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 79,1 | 82,5 | 80,9 | 82,7 | 74,8 | 80,8 |
| MMLU-Redux | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

Nota: la tabla de la model card está truncada en la información proporcionada; solo se dispone de la fila MMLU-Pro completa y el inicio de MMLU-Redux. No se han publicado en la información disponible resultados de benchmarks específicos de la variante NPU3 de FastFlowLM.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 3,6 GB en safetensors, lo que sugiere que en FP16/BF16 el modelo ocupa aproximadamente 8 GB; en cuantización de 8 bits rondaría 4-5 GB y en 4 bits unos 2,5-3 GB (estimaciones orientativas, no confirmadas en la información).
- GPU recomendadas: no disponible en la información proporcionada. La variante está orientada a NPU, por lo que el hardware objetivo son aceleradores NPU compatibles con FastFlowLM.
- Cabe en GPU consumer: por tamaño (4B), es plausible en GPUs consumer de 8-12 GB, aunque no se confirma en la información disponible.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y KTransformers (según la model card del modelo base). Para la variante NPU3 se asume integración con el runtime de FastFlowLM, no detallado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-4B-NPU3 (este) | 4B | 262.144 (ext. 1.010.000) | Apache 2.0 | Hugging Face (FastFlowLM) |
| Qwen3.5-4B (base) | 4B | 262.144 (ext. 1.010.000) | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3.5-9B | 9B | no disponible | Apache 2.0 (según repo base) | Hugging Face (Qwen) |
| GPT-OSS-20B | 20B | no disponible | no disponible | no disponible |

El modelo base Qwen3.5-4B obtiene 79,1 en MMLU-Pro, por debajo de Qwen3.5-9B (82,5) y Qwen3-Next-80B-A3B-Thinking (82,7), pero por encima de GPT-OSS-20B (74,8). La variante NPU3 comparte pesos y capacidades con el base; su diferencia es el empaquetado para NPU.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; se recomienda evaluar sesgos en despliegues sensibles.
- Riesgo de alucinación: inherente a modelos de 4B; la model card no reporta tasas específicas.
- Limitaciones de contexto o idioma: aunque declara 201 idiomas, el rendimiento puede variar por idioma; el contexto extensible a 1.010.000 tokens puede degradar la calidad en los extremos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar el LICENSE del modelo base enlazado.
- Caveats para producción: la variante NPU3 tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria; el repo se creó y actualizó el mismo día (16-12-2026), por lo que su madurez y soporte no están contrastados. No se detallan cuantizaciones ni requisitos de runtime NPU específicos.

## Enlaces

- Hugging Face (variante NPU3): https://huggingface.co/FastFlowLM/Qwen3.5-4B-NPU3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
