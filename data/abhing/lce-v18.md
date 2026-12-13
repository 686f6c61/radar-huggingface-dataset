# abhing/lce-v18

## Resumen

`abhing/lce-v18` es un ajuste fino (fine-tune) publicado en Hugging Face por el usuario `abhing` sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por Alibaba Qwen. Se trata de un modelo causal multimodal de tipo image-text-to-text, es decir, acepta entradas conjuntas de imagen y texto y genera texto. Con 4.539.265.536 parámetros reales en safetensors (aproximadamente 4,5 mil millones), se posiciona en la gama compacta de la familia Qwen3.5.

El modelo hereda la arquitectura híbrida de Qwen3.5, que combina capas de atención lineal Gated DeltaNet con capas de atención con compuerta (Gated Attention), junto con una red de avance (FFN) de dimensión intermedia 9216. Dispone de una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000, lo que lo hace adecuado para tareas de contexto largo y conversaciones multi-turno extensas.

La relevancia de esta ficha radica en que se trata de un modelo derivado de una base muy reciente (Qwen3.5) y con licencia Apache 2.0, lo que facilita su uso comercial. Sin embargo, el repositorio no incluye información sobre el proceso de ajuste fino, los datos utilizados ni los idiomas soportados, y no cuenta con descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con vision encoder; capas Gated DeltaNet (atención lineal) y Gated Attention, más FFN |
| Parametros totales | 4.539.265.536 (4,5 B) |
| Parametros activos | no disponible (no se indica que sea MoE en la información proporcionada) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card del base menciona 201 idiomas y dialectos, pero no se confirma para este fine-tune) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer causal con vision encoder, tal como se describe en la model card del modelo base Qwen3.5-4B. El layout de capas es 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), con 32 capas en total. La dimensión oculta es 2560, el token embedding tiene 248.320 entradas (con padding) y la salida LM está atada al embedding. La Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Gated Attention usa 16 cabezas para Q y 4 para KV, con dimensión de cabeza 256 y dimensión de RoPE de 64. El FFN tiene dimensión intermedia 9216. El modelo fue entrenado con multi-token prediction (MTP) en varios pasos.

En cuanto al entrenamiento, la información disponible solo describe el del modelo base: pre-entrenamiento y post-entrenamiento con fusión temprana de tokens multimodales, aprendizaje por refuerzo escalado en entornos multi-agente y cobertura de 201 idiomas. No se especifica qué datos, método (RLHF, DPO, SFT) ni hiperparámetros se usaron para este fine-tune concreto `lce-v18`. Tampoco se detalla si se congelaron capas o se entrenó el modelo completo.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del base Qwen3.5-4B en conocimiento y STEM.
- Comprensión de imágenes: pipeline image-text-to-text, con vision encoder integrado.
- Razonamiento multimodal: la model card del base indica paridad con Qwen3 en razonamiento, código, agentes y comprensión visual.
- Soporte de tool calling / function calling: no confirmado explícitamente para este fine-tune; el base Qwen3.5 lo soporta según su model card.
- Soporte de agentes y razonamiento multi-paso: el base fue entrenado con RL en entornos multi-agente; se espera que el fine-tune conserve parte de esta capacidad, aunque no está verificado.
- Capacidades multilingües: el base cubre 201 idiomas; para este fine-tune no se dispone de confirmación.
- Modo de pensamiento (thinking): la model card del base menciona etiquetas think en la familia Qwen3.5; no se confirma para este fine-tune.

## Casos de uso

- Asistencia visual conversacional: el modelo puede recibir una imagen y mantener un diálogo multi-turno sobre ella, gracias a su pipeline image-text-to-text y a una ventana de contexto de 262.144 tokens que permite incluir historial extenso y varias imágenes en la misma conversación.
- Análisis de documentos extensos con imágenes: informes, contratos o manuales con figuras y tablas pueden procesarse en una sola pasada, ya que el contexto nativo supera los 250.000 tokens y es extensible hasta 1.010.000, lo que reduce la necesidad de fragmentación.
- Generación de código asistida por capturas de pantalla: a partir de una imagen de una interfaz o de un diagrama, el modelo puede generar código o explicaciones; es adecuado por su herencia del base Qwen3.5 en tareas de código y agentes.
- Automatización de atención al cliente multimodal: permite gestionar conversaciones donde el usuario adjunta imágenes (por ejemplo, capturas de error o fotos de producto) y el modelo responde con contexto largo, manteniendo el hilo durante muchas interacciones.
- Extracción de información de imágenes y texto combinados: útil para digitalizar formularios, tickets o documentación escaneada, combinando la comprensión visual con la generación de texto estructurado.
- Prototipado e investigación en modelos multimodales pequeños: con 4,5 B de parámetros y licencia Apache 2.0, es un candidato para experimentación académica y despliegues con recursos limitados, siempre que se validen sus capacidades reales mediante evaluación propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks específicos para `abhing/lce-v18` en la información disponible. La model card del modelo base Qwen3.5-4B incluye resultados comparativos, pero no se pueden atribuir directamente a este fine-tune. A modo de referencia, el base Qwen3.5-4B reporta en su model card los siguientes valores frente a GPT-OSS-120B, GPT-OSS-20B, Qwen3-Next-80B-A3B-Thinking, Qwen3-30BA3B-Thinking-2507 y Qwen3.5-9B:

| Benchmark | Qwen3.5-4B (base) | Qwen3.5-9B | GPT-OSS-20B | GPT-OSS-120B |
|---|---|---|---|---|
| MMLU-Pro | 79,1 | 82,5 | 74,8 | 80,8 |
| MMLU-Redux | no disponible en el extracto | no disponible en el extracto | 87,8 | 91,0 |

Estos datos corresponden al modelo base y no deben interpretarse como rendimiento de `lce-v18`.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,5 B de parámetros en precisión FP16, se requieren aproximadamente 9 GB de VRAM solo para los pesos, más overhead de activaciones y caché KV. En cuantización de 8 bits, alrededor de 5 GB; en 4 bits, alrededor de 3 GB (estimaciones orientativas, no confirmadas para este modelo).
- GPU recomendadas: para FP16, una GPU con 16 GB o más (RTX 4090, A100 40 GB, H100). Para cuantización 4 bits, puede caber en GPUs consumer de 8 GB (RTX 3070, RTX 4060 Ti) con margen ajustado.
- Cabe en GPU consumer: sí, especialmente en cuantizaciones de 8 y 4 bits; en FP16 requiere al menos 12-16 GB.
- Opciones de despliegue: la model card del base indica compatibilidad con Hugging Face Transformers, vLLM, SGLang y KTransformers. No se confirma compatibilidad con llama.cpp u Ollama para este fine-tune concreto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| abhing/lce-v18 | 4,5 B | 262.144 (ext. 1.010.000) | Apache 2.0 | Sí (image-text-to-text) | Hugging Face |
| Qwen/Qwen3.5-4B-Base | 4 B | 262.144 (ext. 1.010.000) | Apache 2.0 | Sí | Hugging Face |
| Qwen/Qwen3.5-9B | 9 B | no disponible en el extracto | Apache 2.0 (según base) | Sí | Hugging Face |
| GPT-OSS-20B | 20 B | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a los datos disponibles; no se dispone de información sobre rendimiento del fine-tune frente a alternativas.

## Limitaciones y advertencias

- No se dispone de información sobre el proceso de ajuste fino: datos, método, hiperparámetros ni evaluación. Esto impide garantizar que el modelo conserve las capacidades del base o que no haya sufrido degradación.
- Sesgos conocidos: no documentados para este fine-tune; el base Qwen3.5 puede heredar sesgos de sus datos de entrenamiento, no especificados.
- Riesgo de alucinación: inherente a los modelos generativos; no cuantificado para este modelo.
- Limitaciones de contexto o idioma: aunque el base soporta 201 idiomas y contexto de 262.144 tokens, no se confirma que el fine-tune mantenga estas capacidades.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base y de los datos de ajuste, no disponibles.
- Caveats para producción: el repositorio tiene 0 descargas y 0 valoraciones, sin documentación de evaluación; no se recomienda su uso en producción sin una validación exhaustiva previa. Tampoco se confirma compatibilidad con herramientas de despliegue habituales más allá de las indicadas para el base.

## Enlaces

- Hugging Face: https://huggingface.co/abhing/lce-v18
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
