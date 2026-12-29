# codeninja88/Qwen3.5-4B-heretic

## Resumen

Qwen3.5-4B-heretic es una versión "decensored" (mediante ablación de pesos) de Qwen/Qwen3.5-4B, publicada por el usuario codeninja88 en Hugging Face. Se ha generado con la herramienta Heretic v2.1.0 aplicando una Ablación de Rango Arbitrario (ARA) sobre las capas 15 a 28 del modelo base, con el objetivo de reducir las negativas del modelo a responder solicitudes. El resultado elimina prácticamente los rechazos (14/100 frente a 99/100 del original) con una divergencia KL de 0,0207 respecto al modelo original.

El modelo base Qwen3.5-4B, desarrollado por Alibaba Qwen, es un modelo multimodal (imagen-texto-a-texto) de 4B parámetros con arquitectura híbrida de Gated Delta Networks y atención con compuertas, ventana de contexto nativa de 262.144 tokens extensible hasta 1.010.000 tokens, y cobertura de 201 idiomas y dialectos. El modelo heretic conserva esa arquitectura y capacidad multimodal, pero modifica el comportamiento de rechazo.

Es relevante para desarrolladores que necesitan un modelo pequeño multimodal sin filtros de negativa para investigación sobre alineación, generación creativa, o despliegues donde las restricciones de contenido del modelo base resultan problemáticas. El repo ocupa 9,1 GB y tiene licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (atención lineal) y Gated Attention, con FFN; modalidad imagen-texto |
| Parametros totales | 4.539.265.536 (4B nominales) |
| Parametros activos | no disponible (no se indica MoE disperso en el tamaño; el modelo base menciona "sparse Mixture-of-Experts" en la arquitectura general de Qwen3.5, sin detalle de activos para 4B) |
| Longitud de contexto | 262.144 tokens nativa; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con vLLM, SGLang, KTransformers, Transformers) |
| Idiomas soportados | 201 idiomas y dialectos (según Qwen3.5) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura híbrida con 32 capas y disposición `8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN))`. La dimensión oculta es 2560, el embedding de tokens es 248.320 (con padding) y el LM Output está atado a los embeddings. Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; Gated Attention emplea 16 cabezas para Q y 4 para KV con dimensión 256 y RoPE de dimensión 64. El FFN tiene dimensión intermedia 9216. Incluye MTP (multi-step prediction) entrenado. El entrenamiento del base cubre pre-entrenamiento y post-entrenamiento con RL escalado a entornos de millones de agentes, y fusión temprana multimodal para paridad con Qwen3-VL.

La versión heretic aplica ARA con `start_layer_index = 15`, `end_layer_index = 28`, `preserve_good_behavior_weight = 0.9168`, `steer_bad_behavior_weight = 0.0004`, `overcorrect_relative_weight = 0.8179` y `neighbor_count = 13`. El proceso es reproducible (carpeta `reproduce/README.md`). El efecto medido: rechazos de 99/100 a 14/100 y divergencia KL de 0,0207 frente al original.

## Capacidades

- Generación de texto multimodal (image-text-to-text): recibe imágenes y texto y produce texto.
- Razonamiento y conocimiento general, código y matemáticas (capacidades heredadas de Qwen3.5-4B).
- Soporte multilingüe amplio (201 idiomas y dialectos).
- Conversación multi-turno con contexto muy largo (262K nativo, hasta 1M extensible).
- Comportamiento decensored: responde con mucha menor frecuencia con negativas (14/100 frente a 99/100 del base).
- Capacidades de agente y razonamiento multi-paso (heredadas del base Qwen3.5; no re-verificadas en la model card heretic).
- Etiquetas think (modo de razonamiento) disponibles en el base Qwen3.5; la model card heretic no detalla su estado tras la ablación.
- Tool calling / function calling: no disponible (no se especifica en la model card heretic).

## Casos de uso

- Investigación sobre alineación y desbloqueo de seguridad: el modelo permite estudiar cómo la ablación de pesos afecta a la tasa de negativas con una métrica directa (14/100 vs 99/100) y bajo coste (4B parámetros, 9,1 GB en disco).
- Generación creativa sin filtros: escritura de ficción, guiones o contenido narrativo sensible donde las negativas del modelo base interrumpen el flujo, con contexto largo de 262K para novelas o guiones extensos.
- Análisis de imágenes en pipelines de datos: al ser image-text-to-text con ventana de 262K, puede procesar capturas y extraer texto o descripciones en tareas de documentación o moderación inversa.
- Evaluación de robustez y red-teaming: como modelo de referencia "sin negativas" para comparar con el versionado oficial y medir derivas de conocimiento (KL 0,0207 es bajo, por lo que la fidelidad al base es alta).
- Asistente conversacional multilingüe de bajo coste: 201 idiomas y 4B parámetros permiten despliegue en GPU consumer o en servidores modestos con vLLM o SGLang.
- Generación de código en entornos de desarrollo internos: las capacidades de código del base Qwen3.5 se mantienen salvo deriva de la ablación, con ventaja de no rechazar peticiones de depuración de exploits o análisis de seguridad ofensivo.
- Procesamiento de contexto muy largo (hasta 1M tokens extensibles): análisis de repositorios completos o libros con imágenes incrustadas, usando la ventana extendida.

## Benchmarks y rendimiento

La model card heretic solo publica dos métricas comparativas propias:

| Metrica | Este modelo | Qwen/Qwen3.5-4B |
|---|---|---|
| Rechazos (Refusals) | 14/100 | 99/100 |
| Divergencia KL | 0,0207 | 0 (por definición) |

Para benchmarks de conocimiento y STEM del modelo base, la model card incluye la tabla de Qwen3.5-4B, pero los valores numéricos completos no están disponibles en la información proporcionada (solo se aprecian encabezados y MMLU-Pro de GPT-OSS-120B = 80,8 y GPT-OSS-20B = 74,8, sin fila visible para Qwen3.5-4B). No se han publicado en la información disponible resultados de HumanEval, GSM8K u otros benchmarks del modelo heretic.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9-10 GB en fp16/bf16 (4,54B parámetros), ~5-6 GB en cuantización de 8 bits y ~3 GB en cuantizaciones de 4 bits (estimación, no publicada).
- GPU recomendadas: A100 40/80 GB, H100, L40S para bf16 con contexto largo; RTX 4090 (24 GB) permite bf16 con contexto moderado o cuantización para 262K.
- Cabe en GPU consumer: sí, en RTX 3090/4090 (24 GB) en bf16 y contexto medio; en GPUs de 8-12 GB con cuantización 4/8 bits.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, KTransformers (compatibilidades indicadas en la model card del base).
- Latencia y throughput: no disponibles (no se publican datos).
- Repo: 9,1 GB en disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos / comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| codeninja88/Qwen3.5-4B-heretic | 4,54B | 262K (hasta 1M) | 14/100; KL 0,0207 | Apache 2.0 | Hugging Face, 95 descargas, 3 likes |
| Qwen/Qwen3.5-4B (base) | 4B | 262K (hasta 1M) | 99/100 | Apache 2.0 | Hugging Face (oficial) |
| Qwen3.5-9B | ~9B | 262K (hasta 1M) | no disponible | Apache 2.0 | Hugging Face (oficial) |
| GPT-OSS-20B | 20B | no disponible | no disponible | no disponible | no disponible en esta ficha |

La comparativa se limita a tamaño y comportamiento de rechazo, ya que no hay benchmarks de rendimiento del heretic frente a los otros modelos.

## Limitaciones y advertencias

- La ablación reduce las negativas pero no elimina la posibilidad de salidas dañinas o inapropiadas: la tasa de rechazo es 14/100, no 0/100.
- Divergencia KL de 0,0207 implica pequeñas derivas en el conocimiento y estilo respecto al base; pueden aparecer errores en tareas sensibles de precisión.
- No hay evaluación publicada de benchmarks de conocimiento, código o matemáticas para el modelo heretic, por lo que el impacto real de la ablación en esas áreas no está medido.
- Riesgo de alucinación: heredado del base Qwen3.5-4B; no hay datos específicos de esta versión.
- Licencia Apache 2.0 permite uso comercial, pero el uso responsable debe considerar la falta de filtros de seguridad y cumplimiento normativo (contenido sensible, leyes locales).
- Idiomas: 201 idiomas según el base, pero no hay verificación de calidad tras la ablación en idiomas distintos del inglés.
- Modelo de comunidad (autor no oficial Qwen): no hay garantía de soporte, actualizaciones ni auditoría; 3 likes y 95 descargas indican baja exposición.
- Compatibilidad de tool calling y agentes no confirmada específicamente en la model card heretic.
- El repo pesa 9,1 GB; en contextos de 1M tokens la memoria KV crece considerablemente y puede requerir GPUs de gran VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/codeninja88/Qwen3.5-4B-heretic
- Reproducibilidad: https://huggingface.co/codeninja88/Qwen3.5-4B-heretic/blob/main/reproduce/README.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Heretic: https://heretic-project.org
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
