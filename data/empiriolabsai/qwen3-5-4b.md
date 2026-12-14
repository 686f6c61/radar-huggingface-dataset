# empiriolabsai/Qwen3.5-4B

## Resumen

Qwen3.5-4B es un modelo fundacional multimodal de tipo causal language model con codificador de visión, desarrollado por el equipo Qwen (Alibaba). Este repositorio concreto, `empiriolabsai/Qwen3.5-4B`, es un espejo sin modificaciones del modelo original `Qwen/Qwen3.5-4B`, publicado con los mismos nombres, tamanos y hashes SHA-256, y conserva la licencia Apache 2.0 del original.

El modelo integra una arquitectura híbrida que combina Gated Delta Networks (atención lineal) con atención con compuertas (Gated Attention) en un esquema de 32 capas, junto con un codificador de visión para el procesamiento conjunto de texto e imagen. Con 4.659.865.088 parámetros y una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000, está disenado para cargas de razonamiento, código, agentes y comprensión visual.

Su relevancia actual radica en que representa la generación Qwen3.5, que según la model card alcanza paridad con Qwen3 en razonamiento, código, agentes y benchmarks visuales, superando a los modelos Qwen3-VL, y amplía la cobertura lingüística a 201 idiomas y dialectos. La eficiencia de su arquitectura híbrida busca reducir latencia y coste en inferencia de alta concurrencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrida Gated DeltaNet + Gated Attention |
| Parametros totales | 4.659.865.088 (~4B) |
| Parametros activos | no disponible (la model card no detalla el enrutado MoE para esta variante) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 201 idiomas y dialectos (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida con 32 capas organizadas en un layout de 8 bloques, cada uno compuesto por 3 subcapas de Gated DeltaNet seguidas de 1 subcapa de Gated Attention, todas con su correspondiente Feed Forward Network. La dimensión oculta es de 2560, con una dimensión intermedia de FFN de 9216. Las capas de Gated DeltaNet usan 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128; las capas de Gated Attention usan 16 cabezas para Q y 4 para KV, con dimensión de cabeza 256 y dimensión de RoPE de 64. El token embedding tiene 248.320 entradas (con padding) y la salida LM está atada a dicho embedding.

El modelo incorpora un esquema de Multi-Token Prediction (MTP) entrenado con múltiples pasos, lo que permite decodificación especulativa nativa y mayor throughput. El entrenamiento combina pre-entrenamiento y post-entrenamiento, con fusión temprana sobre tokens multimodales (texto e imagen), y según la model card se apoya en un escalado de reinforcement learning sobre entornos multiagente con distribuciones de tareas progresivamente complejas. La infraestructura de entrenamiento reporta una eficiencia multimodal cercana al 100% respecto al entrenamiento solo de texto.

## Capacidades

- Generación de texto y razonamiento multilingüe en 201 idiomas y dialectos.
- Comprensión de imagen y texto (pipeline image-text-to-text), con paridad o mejora frente a Qwen3-VL en benchmarks visuales según la model card.
- Razonamiento, código y tareas de agentes, con rendimiento reportado a la par de Qwen3.
- Soporte de contexto largo: 262.144 tokens nativos, extensible hasta 1.010.000.
- Multi-Token Prediction (MTP) para decodificación especulativa y mayor eficiencia de inferencia.
- Compatibilidad con tool calling y function calling: no confirmado explícitamente en la información disponible, aunque la model card menciona capacidades de agentes.
- Modo thinking: no confirmado explícitamente para esta variante en la información disponible.

## Casos de uso

- Análisis de documentos largos con contexto extendido: gracias a su ventana nativa de 262.144 tokens, puede procesar contratos, informes o expedientes completos sin fragmentación, manteniendo coherencia entre secciones.
- Asistentes multimodales de atención al cliente: al aceptar entradas de imagen y texto, puede interpretar capturas de pantalla, fotos de productos o tickets y responder en conversaciones multi-turno.
- Automatización de agentes con razonamiento multi-paso: su entrenamiento con RL en entornos multiagente y su soporte de contexto largo lo hacen adecuado para orquestar flujos de tareas con múltiples herramientas.
- Generación y revisión de código en pipelines: integrable en flujos de CI/CD para revisión automática de parches, generación de tests o explicación de diffs, con despliegue vía vLLM o SGLang.
- Procesamiento de documentación técnica multilingüe: con cobertura de 201 idiomas, puede traducir y resumir documentación manteniendo terminología técnica.
- Extracción de información de imágenes y formularios: al combinar visión y texto, puede digitalizar y estructurar datos de facturas, formularios o capturas.
- Búsqueda semántica y RAG sobre corpus extensos: su contexto de hasta 1M tokens permite ingerir grandes volúmenes de contexto en una sola pasada, reduciendo la necesidad de chunking agresivo.

## Benchmarks y rendimiento

Datos de benchmarks de lenguaje reportados en la model card (Qwen3.5-4B frente a modelos comparables):

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80.8 | 74.8 | 82.7 | 80.9 | 82.5 | 79.1 |
| MMLU-Redux | no disponible en el extracto | no disponible | no disponible | no disponible | no disponible | no disponible |

El resto de filas de la tabla de benchmarks de la model card no están incluidas en la información proporcionada; no se inventan valores adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de ~4,66B parámetros en precisión completa (BF16) se requieren aproximadamente 9,3 GB solo de pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: no especificadas en la información disponible; por tamano, cabe en GPUs de consumo como RTX 4090 (24 GB) en BF16 y en GPUs profesionales (A100, H100) para despliegues de alta concurrencia.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 y GPUs con 16-24 GB en BF16; en cuantizaciones de 8 o 4 bits cabría en GPUs de 8-12 GB (estimación, no dato oficial).
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y KTransformers, según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B | ~4,66B | 262.144 (ext. 1.010.000) | 79.1 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B | ~9B (no confirmado) | no disponible | 82.5 | no disponible | Hugging Face |
| Qwen3-30BA3B-Thinking-2507 | 30B (MoE, activos no confirmados) | no disponible | 80.9 | no disponible | Hugging Face |
| GPT-OSS-20B | 20B (no confirmado) | no disponible | 74.8 | no disponible | no disponible |

## Limitaciones y advertencias

- Este repositorio es un espejo no oficial: no debe citarse como fuente primaria; el mantenimiento y las actualizaciones dependen del repositorio original `Qwen/Qwen3.5-4B`.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas en la información disponible.
- Sesgos conocidos: no documentados en la información disponible; la cobertura de 201 idiomas no garantiza calidad homogénea en todos ellos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar el enlace de licencia original del repositorio Qwen.
- El rendimiento en benchmarks solo cubre MMLU-Pro en el extracto disponible; no hay datos de HumanEval, GSM8K ni tareas visuales en la información suministrada.
- El número de parámetros activos y el detalle del enrutado MoE no están confirmados para esta variante de 4B.
- La fecha de creación del repositorio (2026-12-11) y el bajo número de descargas (56) sugieren un espejo reciente con poca validación comunitaria.

## Enlaces

- Repositorio del espejo: https://huggingface.co/empiriolabsai/Qwen3.5-4B
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia original: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
