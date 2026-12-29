# Atlas3D/Qwen3.5-9B-atlas-nvfp4-ingine

## Resumen

Qwen3.5-9B-atlas-nvfp4-ingine es una redistribución del modelo Qwen3.5-9B de Alibaba Qwen, publicada por el usuario Atlas3D en cuantización NVFP4. El modelo base es un modelo multimodal de lenguaje causal con codificador visual, de 9B parámetros declarados (los metadatos del Hub reportan 6.992.342.768 parámetros en los pesos), entrenado en dos etapas (pre-entrenamiento y post-entrenamiento) y con soporte de 201 idiomas y dialectos.

La arquitectura es híbrida: combina Gated Delta Networks (atención lineal) con Gated Attention y capas feed-forward en un diseño por bloques de 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)). El contexto nativo es de 262.144 tokens, extensible hasta 1.010.000. Destaca por una fusión temprana de tokens multimodales que permite competir con la generación anterior de Qwen3-VL en razonamiento, código, agentes y comprensión visual.

Es relevante ahora porque combina contexto de un millón de tokens, multimodalidad nativa y un tamaño de 9B apto para despliegue en hardware de consumo con cuantización, todo bajo licencia Apache 2.0. Esta copia concreta, con etiqueta NVFP4, busca reducir el peso en memoria del checkpoint (el repositorio ocupa 10,6 GB en safetensors).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo causal de lenguaje con codificador visual; híbrido Gated DeltaNet (atención lineal) + Gated Attention, con capas FFN densas |
| Parámetros totales | 9B declarados por el autor (metadatos del Hub: 6.992.342.768) |
| Parámetros activos | No disponible (el autor no declara MoE en la ficha; sí menciona Mixture-of-Experts disperso en la descripción general de la familia Qwen3.5) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 tokens |
| Tipos de cuantización | NVFP4 (según el nombre del repositorio); no se detallan otras variantes |
| Idiomas soportados | 201 idiomas y dialectos (según la ficha del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers, vLLM, SGLang, KTransformers) |

## Arquitectura y entrenamiento

El modelo usa un layout de 32 capas con dimensión oculta de 4096 e intermedia de 12288, embedding de 248320 tokens (con padding) y salida LM de 248320. La disposición es de 8 bloques con tres subcapas de Gated DeltaNet seguidas de una subcapa de Gated Attention. Las Gated DeltaNet tienen 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; las Gated Attention tienen 16 cabezas para Q y 4 para KV con dimensión de cabeza 256 y RoPE de 64 dimensiones. El modelo incluye MTP (multi-token prediction) entrenado con múltiples pasos.

El entrenamiento consta de pre-entrenamiento y post-entrenamiento con fusión temprana de tokens multimodales, según declara el autor. La familia Qwen3.5 incorpora RL escalado en entornos multimillonarios de agentes con distribuciones de tareas progresivamente complejas, además de infraestructura de entrenamiento asíncrona. El número exacto de tokens de entrenamiento, la composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto, razonamiento, código, matemáticas y conocimiento general.
- Comprensión de imágenes y entrada multimodal (pipeline image-text-to-text), con fusión temprana de tokens visuales.
- Soporte de conversación multi-turno con etiquetas de chat.
- Ventana de contexto de 262.144 tokens, extensible a más de un millón.
- Capacidades multilingües en 201 idiomas y dialectos.
- Uso orientado a agentes y razonamiento multi-paso, según los benchmarks de la familia.
- MTP (multi-token prediction) para decodificación especulativa.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: con 262.144 tokens de contexto nativo, el modelo puede ingerir contratos, informes o expedientes completos en una única pasada sin fragmentar, lo que reduce la pérdida de referencias cruzadas entre secciones.
- Atención al cliente multi-turno: el contexto largo permite mantener el historial completo de una conversación y documentación de producto en el mismo prompt, evitando resúmenes intermedios que degradan la coherencia.
- Procesamiento de documentos con imágenes: la entrada multimodal (image-text-to-text) sirve para extraer y razonar sobre facturas, capturas de pantalla, diagramas o tablas escaneadas combinadas con texto.
- Generación y revisión de código: el modelo cubre razonamiento y programación en los benchmarks de la familia; puede usarse para revisar cambios en repositorios grandes cargando varios ficheros en el contexto.
- Agentes con múltiples pasos: la familia está entrenada con RL en entornos de agentes, lo que lo hace adecuado para flujos que encadenan consultas a herramientas y decisiones intermedias.
- Despliegue multilingüe: con 201 idiomas y dialectos, es adecuado para productos con audiencia internacional que necesitan un único modelo en lugar de varios por idioma.
- Despliegue en hardware limitado: la cuantización NVFP4 reduce el peso del checkpoint (repositorio de 10,6 GB) y facilita la inferencia en GPU de consumo o en servidores con VRAM ajustada.

## Benchmarks y rendimiento

Datos publicados por el autor del modelo base (Qwen3.5-9B) frente a modelos de referencia. No se dispone de benchmarks específicos de esta copia cuantizada en NVFP4.

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80,8 | 74,8 | 82,7 | 80,9 | 82,5 | 79,1 |
| MMLU-Redux | 91,0 | 87,8 | 92,5 | 91,4 | no disponible | no disponible |

La tabla original de la ficha del autor está truncada en la información proporcionada; no se han publicado en ella más filas completas de benchmarks (código, matemáticas, agentes o visión). No se inventan cifras adicionales.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: alrededor de 18 GB para 9B parámetros, más overhead de contexto y KV cache.
- VRAM estimada en NVFP4: aproximadamente 5-6 GB de pesos, más KV cache; el repositorio completo ocupa 10,6 GB.
- GPU recomendadas para BF16: A100 40/80 GB, H100, L40S; para NVFP4 se requiere soporte de FP4 (GPU de arquitectura Blackwell, como B200 o RTX 50).
- GPU de consumo: en cuantización de 4 bits cabe en RTX 4090 (24 GB) y en tarjetas de 12-16 GB con contexto reducido; en NVFP4 dependerá del soporte de la arquitectura.
- Opciones de despliegue: transformers, vLLM, SGLang y KTransformers, según la ficha del modelo base.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (MMLU-Pro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B (base) | 9B | 262.144 (ext. 1.010.000) | 82,5 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B | 4B | No disponible | 79,1 | Apache 2.0 | Hugging Face |
| GPT-OSS-20B | 20B | No disponible | 74,8 | No disponible | No disponible |
| Qwen3-30BA3B-Thinking-2507 | 30B (MoE) | No disponible | 80,9 | No disponible | Hugging Face |

La comparativa se limita a los modelos presentes en la tabla de benchmarks del autor; no hay datos de contexto ni de licencia para todos ellos en la información proporcionada.

## Limitaciones y advertencias

- Esta publicación (Atlas3D/Qwen3.5-9B-atlas-nvfp4-ingine) tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni evidencia de que la cuantización NVFP4 preserve la calidad del modelo base.
- El autor de la redistribución no es el desarrollador original (Alibaba Qwen); conviene verificar la integridad de los pesos antes de usarlos en producción.
- La cuantización a 4 bits puede degradar el rendimiento en tareas de razonamiento y matemáticas; no hay benchmarks de esta variante.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en contextos muy largos donde la atención lineal puede perder precisión en tokens lejanos.
- No se detallan sesgos conocidos ni evaluación de seguridad en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el enlace de licencia del modelo base incluido en la ficha.
- El pipeline declarado es image-text-to-text; el uso solo de texto puede requerir configuración adicional.
- El número de parámetros declarado (9B) no coincide con los metadatos del Hub (6.992.342.768); conviene comprobar la configuración real del checkpoint.

## Enlaces

- Hugging Face (esta copia): https://huggingface.co/Atlas3D/Qwen3.5-9B-atlas-nvfp4-ingine
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Licencia: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
