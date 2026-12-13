# abhing/lce-v20

## Resumen

lce-v20 es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-9B-Base, publicado por el usuario abhing en Hugging Face. Se distribuye con la etiqueta de pipeline image-text-to-text, lo que indica que conserva la capacidad multimodal vision-lenguaje del modelo original de Qwen. El repositorio contiene pesos en formato safetensors compatibles con transformers y con el ecosistema de despliegue habitual (vLLM, SGLang, KTransformers).

El modelo hereda la arquitectura híbrida de Qwen3.5, que combina capas de atención lineal Gated DeltaNet con capas de atención con compuertas (gated attention), junto con una FFN de tipo Mixture-of-Experts dispersa. Cuenta con 9.409.813.744 parámetros totales según los datos reales de safetensors, una dimensión oculta de 4096 y 32 capas. El contexto nativo es de 262.144 tokens, extensible hasta 1.010.000 tokens.

La relevancia de esta ficha radica en que el modelo base Qwen3.5 apunta a paridad con Qwen3 en razonamiento, código, agentes y comprensión visual, con soporte declarado de 201 idiomas y dialectos. Sin embargo, al tratarse de un fine-tune de un autor individual sin descargas ni likes, no hay información publicada sobre el dataset de ajuste, los objetivos del fine-tune ni resultados de evaluación propios de esta variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con encoder de visión; híbrida Gated DeltaNet + Gated Attention con FFN MoE |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ecosistema admite cuantizaciones estándar) |
| Idiomas soportados | 201 idiomas y dialectos (según la model card del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal híbrido con encoder de visión. El layout oculto es 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), es decir, por cada bloque de cuatro subcapas hay tres de atención lineal Gated DeltaNet y una de atención con compuertas. La Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Gated Attention usa 16 cabezas para Q y 4 para KV, con dimensión de cabeza 256 y dimensión de RoPE de 64. La FFN tiene dimensión intermedia 12288 y el embedding de tokens es de 248320 (con padding). El modelo incluye entrenamiento con multi-token prediction (MTP) en varios pasos.

El modelo base Qwen3.5 se entrenó con fusión temprana sobre tokens multimodales, con paridad intergeneracional frente a Qwen3 y superación de los modelos Qwen3-VL en razonamiento, código, agentes y comprensión visual. El entrenamiento incluye pre-entrenamiento y post-entrenamiento, con RL escalado en entornos de millones de agentes y una infraestructura de entrenamiento multimodal con eficiencia cercana al 100 % respecto al entrenamiento solo de texto. No se dispone de información sobre el dataset, el número de tokens ni las técnicas de alineación (RLHF/DPO) empleadas específicamente en este fine-tune lce-v20.

## Capacidades

- Generación de texto y razonamiento multi-paso, con paridad declarada frente a Qwen3 en benchmarks de conocimiento y STEM.
- Comprensión visual y respuesta sobre imágenes (pipeline image-text-to-text), heredada del encoder de visión del modelo base.
- Generación de código y tareas de agentes, con soporte declarado en la model card del base para benchmarks de coding y agentes.
- Capacidades matemáticas y de razonamiento STEM (MMLU-Pro, MMLU-Redux reportados para el base).
- Soporte multilingüe amplio: 201 idiomas y dialectos según el modelo base.
- Etiquetas think: el modelo base entrena con modo de razonamiento explícito (thinking) y multi-token prediction.
- Compatibilidad con tool calling y function calling: no confirmado explícitamente para esta variante; el ecosistema Qwen3.5 lo soporta de forma habitual, pero no hay dato específico en la información disponible.
- Despliegue compatible con transformers, vLLM, SGLang y KTransformers.

## Casos de uso

- Asistencia multimodal en atención al cliente: el modelo puede procesar capturas de pantalla o fotos de producto junto con texto y mantener conversaciones multi-turno gracias a su ventana de 262.144 tokens, adecuada para historiales largos de soporte.
- Análisis de documentos técnicos con imágenes: extracción de información de manuales, diagramas y tablas escaneadas combinando el encoder de visión con razonamiento sobre el texto, útil en entornos de ingeniería y mantenimiento.
- Generación de código asistida en pipelines de CI/CD: el modelo base declara rendimiento en benchmarks de coding y agentes; puede integrarse vía vLLM o SGLang para autocompletado, revisión de parches y generación de tests.
- Agentes autónomos de navegación y automatización: con contexto largo y capacidades de razonamiento multi-paso, encaja en orquestadores de agentes que necesitan retener estado de tareas prolongadas.
- Procesamiento de documentación multilingüe: con 201 idiomas declarados en el base, sirve para traducción, resumen y extracción de entidades en corpus plurilingües.
- Tutoría y explicación técnica con soporte visual: el modo de razonamiento (etiquetas think) permite desglosar problemas de matemáticas o física a partir de enunciados con figuras.
- Prototipado de investigación en visión-lenguaje: al ser un fine-tune con licencia Apache 2.0, es apto para experimentación académica y ajustes posteriores sin restricciones comerciales.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base Qwen3.5-9B, no a esta variante lce-v20. Se presentan a continuación los valores publicados en la model card del base para contexto comparativo.

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80.8 | 74.8 | 82.7 | 80.9 | 82.5 | 79.1 |
| MMLU-Redux | 91.0 | 87.8 | 92.5 | 91.4 | no disponible en el extracto | no disponible en el extracto |

No se han publicado resultados de benchmarks específicos para el fine-tune lce-v20 en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): aproximadamente 18,8 GB solo para pesos (9,41 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda 24 GB o más.
- Cuantización a 8 bits: en torno a 9,4 GB de pesos; cuantización a 4 bits: en torno a 4,7 GB de pesos, más overhead.
- GPU recomendadas para bf16: A100 40/80 GB, H100, L40S; para cuantización 4/8 bits puede caber en RTX 4090 (24 GB) y RTX 3090 (24 GB).
- En consumer GPU: sí, en RTX 4090/3090 con cuantización 8 o 4 bits; en GPUs de 16 GB probablemente solo con cuantización 4 bits y contexto reducido.
- Opciones de despliegue: transformers, vLLM, SGLang y KTransformers, según la model card del base.
- Latencia y throughput: no disponibles; no se han publicado mediciones para esta variante.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lce-v20 (este) | 9,41 B | 262.144 nativos | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3.5-9B (base) | 9 B | 262.144 nativos | Apache 2.0 | Hugging Face, modelo oficial de Qwen |
| Qwen3.5-4B | 4 B | no disponible en el extracto | Apache 2.0 | Hugging Face |
| Qwen3-30BA3B-Thinking-2507 | 30 B (MoE) | no disponible en el extracto | no disponible en el extracto | Hugging Face |

El fine-tune lce-v20 no aporta mejoras documentadas frente a su base; la comparativa de rendimiento solo puede hacerse con los benchmarks del base Qwen3.5-9B, que supera a GPT-OSS-20B en MMLU-Pro (82,5 frente a 74,8) y queda ligeramente por debajo de Qwen3-Next-80B-A3B-Thinking (82,7).

## Limitaciones y advertencias

- No hay información sobre el dataset de fine-tune, los objetivos ni la evaluación de esta variante; el rendimiento real puede diferir del base.
- El repositorio no tiene descargas ni likes, lo que sugiere ausencia de validación por parte de la comunidad.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad para este fine-tune.
- Sesgos: no documentados para esta variante; los sesgos del base Qwen3.5 no se detallan en la información disponible.
- Limitaciones de contexto: aunque el contexto nativo es de 262.144 tokens, el rendimiento efectivo en ventanas muy largas no está verificado para este fine-tune.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base y de los datos de ajuste, no documentados.
- El pipeline declarado es image-text-to-text; si el fine-tune ha alterado el encoder de visión, la calidad multimodal podría degradarse respecto al base.
- No se confirma soporte explícito de tool calling ni de agentes en esta variante concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhing/lce-v20
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
