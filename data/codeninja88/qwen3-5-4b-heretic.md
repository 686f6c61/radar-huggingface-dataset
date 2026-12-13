# codeninja88/Qwen3.5-4B-heretic

## Resumen

Qwen3.5-4B-heretic es una versión "decensored" (abliterated) del modelo multimodal Qwen3.5-4B desarrollado por el equipo Qwen de Alibaba. El autor de la ficha en Hugging Face, codeninja88, ha aplicado la herramienta Heretic v2.1.0 para eliminar total o parcialmente los mecanismos de rechazo del modelo original mediante una técnica denominada Arbitrary-Rank Ablation (ARA), que interviene directamente sobre las activaciones internas de las capas 15 a 28.

El modelo base Qwen3.5-4B es un modelo causal de lenguaje con codificador de visión, construido sobre una arquitectura híbrida que combina Gated Delta Networks (atención lineal) con atención con compuertas (Gated Attention), organizada en un patrón de 8 bloques de 3 capas DeltaNet más 1 capa de atención completa. Cuenta con 4.539.265.536 parámetros reales según los pesos en safetensors, dimensión oculta de 2560, 32 capas y una longitud de contexto nativa de 262.144 tokens, extensible hasta 1.010.000.

La relevancia de esta variante reside en su carácter reproducible y en la drástica reducción de rechazos documentada por el autor: de 99/100 rechazos en el modelo original a 14/100 en esta versión, con una divergencia KL de 0.0207 respecto al original, lo que indica una alteración moderada de la distribución de salida. Está pensada para escenarios de investigación donde se necesita un modelo sin capas de rechazo, manteniendo la licencia Apache 2.0 del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con vision encoder: Gated DeltaNet (atención lineal) + Gated Attention, patrón 8 × (3 × DeltaNet → FFN) → 1 × (Gated Attention → FFN) |
| Parametros totales | 4.539.265.536 (4B nominales) |
| Parametros activos | no disponible (no se indica configuración MoE en este tamaño) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en transformers) |
| Idiomas soportados | 201 idiomas y dialectos según el modelo base; lista específica no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Dimension oculta | 2560 |
| Numero de capas | 32 |
| Token embedding | 248.320 (padded, atado a la salida LM) |
| Cabezas de atencion lineal (DeltaNet) | 32 para V, 16 para QK, dimensión de cabeza 128 |
| Cabezas de atencion con compuertas | 16 para Q, 4 para KV, dimensión de cabeza 256, RoPE dim 64 |
| Dimension intermedia FFN | 9216 |
| MTP | entrenado con multi-steps |
| Tamano del repo | 9.1 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura híbrida poco convencional: en lugar de apilar únicamente capas de atención completa, alterna bloques de Gated Delta Networks (una forma de atención lineal con estado recurrente) con capas de Gated Attention clásica. El patrón concreto es 8 bloques compuestos por 3 capas DeltaNet seguidas de 1 capa de atención con compuertas, lo que reduce el coste computacional y de memoria en contextos largos manteniendo capacidad expresiva. La dimensión de cabeza difiere entre ambos tipos de capa (128 en DeltaNet, 256 en Gated Attention), y el modelo incorpora un codificador de visión con entrenamiento de fusión temprana sobre tokens multimodales, alcanzando paridad con Qwen3 y superando a Qwen3-VL en razonamiento, código, agentes y comprensión visual según el autor.

El entrenamiento del base incluye pre-entrenamiento y post-entrenamiento, con escalado de aprendizaje por refuerzo en entornos multiagente y un marco asíncrono de RL. El modelo incorpora Multi-Token Prediction (MTP) entrenado con múltiples pasos. Sobre esta base, la variante heretic aplica Arbitrary-Rank Ablation con los siguientes parámetros: start_layer_index 15, end_layer_index 28, preserve_good_behavior_weight 0.9168, steer_bad_behavior_weight 0.0004, overcorrect_relative_weight 0.8179 y neighbor_count 13. Esta intervención modifica las direcciones de activación en las capas 15 a 28 para suprimir el comportamiento de rechazo preservando en gran medida el resto de capacidades, con una divergencia KL de 0.0207 frente al original. El proceso es reproducible según el directorio `reproduce` del repositorio.

## Capacidades

- Generación de texto y razonamiento multi-paso, incluyendo modo de pensamiento con etiquetas think heredado del base.
- Comprensión y generación de código, con soporte para matemáticas y STEM.
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text) gracias al vision encoder integrado.
- Soporte de tool calling y function calling, orientado a integración en agentes.
- Razonamiento agéntico multi-paso y orquestación de herramientas.
- Cobertura multilingüe amplia: 201 idiomas y dialectos según el modelo base.
- Supresión de rechazos: responde a peticiones que el modelo original declinaría (14/100 rechazos frente a 99/100).
- Compatibilidad con vLLM, SGLang, KTransformers y Hugging Face Transformers.
- Predicción multi-token (MTP) para decodificación especulativa y mayor throughput.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar el comportamiento de un modelo sin capas de rechazo y comparar su distribución de salidas con el original (KL 0.0207), útil para analizar qué información codifican las capas 15-28.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o narrativa que aborde temas sensibles que el modelo base rechazaría, aprovechando la reducción de rechazos al 14 %.
- Evaluación de robustez de filtros: usar el modelo como generador adversarial para probar clasificadores de contenido y sistemas de moderación en pipelines de producción.
- Asistencia en investigación académica sobre temas controvertidos: análisis de textos históricos, políticos o sociales donde el modelo original aplicaría rechazos, con contexto de 262.144 tokens para documentos extensos.
- Procesamiento multimodal de documentos: al ser image-text-to-text, puede extraer y razonar sobre información de imágenes y PDFs escaneados en flujos de digitalización.
- Agentes autónomos con tool calling: integración en pipelines donde se requiere que el modelo ejecute instrucciones sin fricción por rechazos, con soporte de vLLM/SGLang para despliegue de alta concurrencia.
- Generación de código en entornos controlados: tareas de programación y refactorización donde el modelo base podría declinar peticiones legítimas por similitud con patrones maliciosos.
- Análisis de contenido multilingüe: cobertura de 201 idiomas para tareas de traducción, resumen o clasificación en mercados internacionales.

## Benchmarks y rendimiento

El autor solo publica métricas comparativas del proceso de ablación, no benchmarks estándar (MMLU, HumanEval, GSM8K) para esta variante.

| Metrica | Este modelo | Qwen3.5-4B original |
|---|---|---|
| Rechazos (sobre 100) | 14/100 | 99/100 |
| Divergencia KL | 0.0207 | 0 (por definición) |

El modelo base Qwen3.5-4B reporta en su model card resultados en MMLU-Pro y otras pruebas, pero los datos completos de la tabla no están disponibles en la información proporcionada. No se han publicado resultados de benchmarks estándar para la variante heretic en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9 GB solo para pesos, más overhead de KV cache y activaciones; en la práctica 12-16 GB para contextos moderados.
- Cuantización a 8 bits: ~4,5-5 GB de pesos; a 4 bits: ~2,5-3 GB, aunque el repositorio no incluye GGUF y habría que generarlos.
- GPU recomendadas: A100 40/80 GB o H100 para contextos largos (262K tokens) y despliegue concurrente; RTX 4090 (24 GB) o RTX 3090 para FP16 en contextos cortos y batch pequeño.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en BF16 con contexto moderado, y en GPUs de 8-12 GB si se cuantiza a 4-8 bits.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, KTransformers (según la model card del base). llama.cpp/Ollama requerirían conversión a GGUF, no incluida.
- Latencia y throughput: no disponibles. La arquitectura híbrida con DeltaNet y MTP está diseñada para alto throughput y baja latencia, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-4B-heretic | 4,54B | 262.144 (ext. 1.010.000) | Apache 2.0 | Variante abliterated, 14/100 rechazos, multimodal |
| Qwen3.5-4B (original) | 4B | 262.144 (ext. 1.010.000) | Apache 2.0 | Modelo base con alineación completa, 99/100 rechazos |
| Qwen3.5-9B | 9B (nominal) | no disponible | Apache 2.0 | Versión superior de la misma familia, más capacidad |
| GPT-OSS-20B | 20B | no disponible | no disponible | Referencia de la model card del base en benchmarks |

La comparación directa con otras variantes abliterated de la misma familia no está disponible en la información proporcionada. Frente al original, la diferencia clave es la reducción de rechazos con una divergencia KL baja (0.0207), lo que sugiere que la ablación preserva buena parte del comportamiento general.

## Limitaciones y advertencias

- La eliminación de rechazos implica que el modelo puede generar contenido dañino, ilegal o éticamente problemático; no debe desplegarse en aplicaciones de cara al público sin filtros externos.
- La ablación modifica las capas 15-28 y puede degradar sutilmente capacidades de razonamiento o seguridad; no se han publicado benchmarks estándar que cuantifiquen esa degradación.
- Riesgo de alucinación inherente a los modelos de 4B, potencialmente agravado por la alteración de activaciones.
- La lista concreta de idiomas soportados no está disponible; la cobertura de 201 idiomas procede del modelo base y podría no mantenerse íntegra tras la ablación.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue de un modelo sin alineación conlleva responsabilidad legal y reputacional para el operador.
- El repositorio no incluye cuantizaciones GGUF ni versiones optimizadas; el despliegue en hardware de consumo requiere conversión manual.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validación comunitaria ni reportes independientes de calidad.
- El contexto extensible a 1.010.000 tokens no está garantizado en calidad; el rendimiento en contextos muy largos no está documentado para esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/codeninja88/Qwen3.5-4B-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Heretic: https://heretic-project.org
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
