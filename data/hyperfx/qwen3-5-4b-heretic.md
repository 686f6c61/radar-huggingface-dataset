# HyperFX/Qwen3.5-4B-Heretic

## Resumen

HyperFX/Qwen3.5-4B-Heretic es un ajuste derivado de Qwen/Qwen3.5-4B, un modelo multimodal de tipo image-text-to-text publicado por Alibaba (Qwen) y modificado por el usuario HyperFX mediante la herramienta Heretic v2.1.0 para eliminar total o parcialmente los mecanismos de rechazo (decensoring o abliteration). El modelo conserva la arquitectura y los pesos del original, pero aplica una ablación de rango arbitrario (ARA) sobre las capas 2 a 22 que reduce drásticamente las negativas del modelo a peticiones sensibles.

La relevancia de esta variante radica en que demuestra que es posible eliminar los rechazos de un modelo moderno con una perturbación mínima de su comportamiento general: la divergencia KL respecto al original es de solo 0,0452, mientras que las negativas pasan de 99/100 en el modelo base a 3/100 en esta versión. El repositorio incluye los parámetros exactos de la ablación y un directorio `reproduce` para replicar el proceso.

El modelo base Qwen3.5-4B emplea una arquitectura híbrida con Gated DeltaNet (atención lineal) y atención con compuertas, además de un codificador de visión, con 4.539.265.536 parámetros totales, contexto nativo de 262.144 tokens extensible hasta 1.010.000, y licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet (atención lineal) y Gated Attention, más codificador de visión |
| Parámetros totales | 4.539.265.536 (4B según model card) |
| Parámetros activos | No disponible (no es MoE en esta variante de 4B) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantización | No disponible en la información proporcionada (pesos en safetensors; compatible con cuantización estándar de transformers/vLLM) |
| Idiomas soportados | 201 idiomas y dialectos según la model card del base; no se detallan por variante |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Dimensión oculta | 2560 |
| Capas | 32, con layout 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Cabezas de atención | Gated DeltaNet: 32 para V y 16 para QK (dim. 128); Gated Attention: 16 Q y 4 KV (dim. 256) |
| Dimensión FFN | 9216 |
| Vocabulario | 248.320 (padded, embeddings atados a la salida) |
| MTP | Entrenado con multi-steps |
| Tamaño del repo | 9,8 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un modelo de lenguaje causal con codificador de visión entrenado en dos fases (pre-entrenamiento y post-entrenamiento). Su arquitectura combina bloques de Gated DeltaNet (atención lineal eficiente) con bloques de Gated Attention clásica en una proporción 3:1 dentro de cada grupo de 8 capas, lo que reduce el coste computacional en contextos largos manteniendo la capacidad expresiva de la atención completa. El entrenamiento del base incluyó fusión temprana de tokens multimodales, RL a escala de millones de agentes y un marco de entrenamiento asíncrono; la model card del base reporta paridad con Qwen3 y mejoras sobre Qwen3-VL en razonamiento, código, agentes y comprensión visual.

La variante Heretic no reentrena el modelo: aplica una ablación de rango arbitrario (Arbitrary-Rank Ablation) sobre las capas 2 a 22 con los parámetros `preserve_good_behavior_weight=0.6407`, `steer_bad_behavior_weight=0.0002`, `overcorrect_relative_weight=0.9649` y `neighbor_count=12`. El objetivo es proyectar fuera de las activaciones la dirección asociada al comportamiento de rechazo, preservando el resto de capacidades. El resultado reportado es una reducción de negativas de 99/100 a 3/100 con una divergencia KL de 0,0452 frente al original, lo que indica una alteración moderada de la distribución de salida.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text) gracias al codificador de visión del base.
- Razonamiento, código, matemáticas y tareas de agentes heredadas de Qwen3.5-4B.
- Soporte de tool calling / function calling (capacidad del base Qwen3.5).
- Razonamiento multi-paso y uso en entornos de agentes.
- Capacidades multilingües amplias: el base declara 201 idiomas y dialectos.
- Modo de pensamiento (thinking) heredado del base, con etiquetas think en las respuestas.
- Comportamiento decensored: prácticamente sin negativas ante peticiones sensibles (3/100 según el autor).
- Compatible con endpoints y con los principales motores de inferencia del ecosistema transformers.

## Casos de uso

- Investigación sobre alineación y seguridad: este modelo sirve como caso de estudio reproducible para medir cómo una ablación de bajo rango afecta a la tasa de rechazos y a la calidad general (KL de 0,0452), útil en trabajos de red-teaming y evaluación de robustez de salvaguardas.
- Generación de contenido creativo sin filtros: escritura de ficción, guiones o narrativa con temáticas sensibles donde el modelo base rechazaría la petición; el contexto de 262.144 tokens permite mantener coherencia en textos largos.
- Análisis de documentos e imágenes en pipelines internos: al ser image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto con texto largo, con la ventaja de no bloquear consultas legítimas sobre contenido sensible (por ejemplo, documentación médica o legal).
- Asistentes de código en entornos controlados: soporta tool calling y razonamiento multi-paso, por lo que puede integrarse en flujos de CI/CD o agentes de desarrollo donde se prefiera un modelo pequeño (4B) desplegable en una sola GPU.
- Evaluación comparativa de modelos decensored: útil para investigadores que comparan técnicas de abliteration (Heretic, otras) midiendo refusals, KL y degradación en benchmarks estándar.
- Despliegue en local para prototipado rápido: con 4B parámetros y licencia Apache 2.0, cabe en GPUs de consumo y permite experimentar con un modelo multimodal sin depender de APIs externas.
- Chat multi-turno con contexto muy largo: la ventana extensible hasta 1.010.000 tokens permite conversaciones o análisis de repositorios completos, siempre que el hardware lo soporte.

## Benchmarks y rendimiento

El autor de la variante Heretic reporta únicamente métricas de decensoring frente al modelo base:

| Métrica | Qwen3.5-4B-Heretic | Qwen/Qwen3.5-4B |
|---|---|---|
| Refusals | 3/100 | 99/100 |
| KL divergence | 0,0452 | 0 (por definición) |

El modelo base Qwen3.5-4B aparece en la tabla de benchmarks de la model card de Qwen3.5, pero los datos numéricos completos de esa tabla no están disponibles en la información proporcionada (solo se muestra la cabecera con MMLU-Pro de otros modelos: GPT-OSS-120B 80,8; GPT-OSS-20B 74,8; Qwen3-Next-80B-A3B-Thinking 82,7). No se han publicado resultados de benchmarks propios de la variante Heretic en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 9-10 GB para los pesos (4,54B parámetros) más overhead de contexto; en cuantización de 8 bits, en torno a 5-6 GB; en 4 bits, alrededor de 3-4 GB.
- GPU recomendadas: A100, H100, L40S o similares para producción con contexto largo; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090/4080 para cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en bf16 con contexto razonable, y en GPUs de 8-12 GB con cuantización 4/8 bits (no verificado en la información disponible, estimación por tamaño).
- Opciones de despliegue: transformers, vLLM, SGLang, KTransformers (según la model card del base); llama.cpp/Ollama no están confirmados para esta arquitectura híbrida en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Refusals | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperFX/Qwen3.5-4B-Heretic | 4,54B | 262.144 (ext. 1,01M) | 3/100 | Apache 2.0 | Hugging Face (51 descargas) |
| Qwen/Qwen3.5-4B | 4,54B | 262.144 (ext. 1,01M) | 99/100 | Apache 2.0 | Hugging Face (oficial) |
| Qwen3.5-9B | 9B (aprox.) | No disponible | No disponible | Apache 2.0 (probable) | Hugging Face (oficial) |

La comparativa más directa es con el modelo base: misma arquitectura, mismos parámetros y misma licencia, con la única diferencia de la ablación que elimina los rechazos a costa de una divergencia KL de 0,0452. Frente a Qwen3.5-9B, esta variante ofrece la mitad de tamaño y un comportamiento decensored que el modelo oficial no tiene. No se dispone de datos de benchmarks de la variante para comparar calidad de razonamiento o código con alternativas.

## Limitaciones y advertencias

- Alucinación: al eliminar los mecanismos de rechazo, el modelo puede generar contenido sensible, incorrecto o inventado sin señales de advertencia; la ausencia de negativas no implica mayor fiabilidad factual.
- Sesgos: la ablación puede amplificar sesgos presentes en el base al suprimir la capa de moderación; no se han publicado evaluaciones de sesgo de esta variante.
- Riesgo de seguridad: el modelo está diseñado explícitamente para no rechazar peticiones; no es adecuado para aplicaciones orientadas al público sin una capa de moderación externa.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo modificado; conviene revisar la licencia del base enlazada.
- Contexto e idioma: aunque el base declara 201 idiomas, no hay evaluación específica de la variante Heretic en idiomas distintos del inglés; el contexto extensible a 1,01M tokens requiere hardware muy superior.
- Reproducibilidad: el autor afirma que el modelo es reproducible y proporciona parámetros ARA, pero no se han verificado de forma independiente los resultados de refusals y KL.
- Madurez: el repositorio tiene 51 descargas y 0 likes, lo que indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/HyperFX/Qwen3.5-4B-Heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Heretic: https://heretic-project.org
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Directorio de reproducción: `reproduce/README.md` dentro del repositorio del modelo
