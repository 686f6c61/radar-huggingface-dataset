# Icebrand81/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado por Icebrand81 en Hugging Face bajo licencia Apache 2.0. Se trata de una adaptación del modelo abierto de la serie Qwen4, construida sobre la arquitectura Qwen4 que combina atención lineal y atención dispersa para ofrecer una ventana de contexto nativa de 1.048.576 tokens. El modelo emplea una arquitectura Mixture of Experts (MoE) con 256 expertos, de los cuales se activan 8 enrutados más 1 compartido por token, lo que resulta en 35B parámetros totales y solo 3B activos por paso de inferencia, además de 20B parámetros en embeddings n-gram y 2B en el módulo de predicción multi-token (MTP).

El modelo está diseñado para cargas de trabajo agénticas de largo horizonte, con especial énfasis en eficiencia de tokens y reducción del coste de finalización de tareas. Incorpora un codificador de visión, lo que lo habilita para tareas image-text-to-text, y soporta despliegue en marcos como Transformers, vLLM, SGLang y TokenSpeed.

La relevancia de este modelo radica en su combinación de contexto extremadamente largo (1M tokens) con una huella de inferencia reducida gracias a la activación dispersa y al diseño híbrido de atención, lo que lo posiciona como una opción atractiva para despliegues autoalojados y aplicaciones agénticas que requieren manejar documentos extensos, flujos de trabajo profesionales y generación de código con retroalimentación visual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), MoE, más codificador de visión |
| Parámetros totales | 35B (más 20B en embeddings n-gram y 2B en MTP; total de pesos en el Hub: 56.823.261.843) |
| Parámetros activos | 3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4, que combina capas de atención lineal mediante Gated DeltaNet (32 cabezas para V y 16 para QK, dimensión de cabeza 128) con capas de atención dispersa Qwen Sparse Attention (16 cabezas para Q y 2 para KV, dimensión de cabeza 256, dimensión de RoPE 64, indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, presupuesto de 512 bloques o 2048 tokens). La disposición de capas es 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)), con 40 capas en total, dimensión oculta de 2048 y embedding de tokens de 248.320 (con padding). El MoE cuenta con 256 expertos, 8 enrutados más 1 compartido activados por token, y dimensión intermedia de experto de 512. Incorpora además un residual con compuerta de 4 ramas y rango de cuello de botella 256, y un módulo MTP de 1 capa entrenado con múltiples pasos para acelerar la generación.

El entrenamiento comprende fases de preentrenamiento y postentrenamiento, e incluye embeddings n-gram (bigramas y trigramas en la capa 2, con 10.000.000 de entradas) que mejoran la calidad sin coste adicional de cómputo o memoria. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La actualización de diciembre de 2026 mejoró el módulo MTP para incrementar la velocidad de generación sin alterar los pesos principales del modelo.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, con un modo de pensamiento (thinking) que se adapta a distintos niveles de esfuerzo.
- Procesamiento de imágenes y texto (pipeline image-text-to-text) gracias a su codificador de visión.
- Generación de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas multi-paso y ejecución de tareas sostenidas de larga duración.
- Eficiencia de tokens mejorada: menos rondas de interacción y pensamiento más conciso en todos los niveles de esfuerzo.
- Soporte de contexto extremadamente largo (1M tokens) con huella de caché reducida.
- Compatibilidad con motores de servicio de alto rendimiento (vLLM, SGLang, TokenSpeed).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no especificado explícitamente en la información disponible.

## Casos de uso

- Análisis de documentos extensos: el modelo puede procesar contratos, informes o expedientes de cientos de miles de tokens en una sola pasada gracias a su ventana nativa de 1M tokens, sin necesidad de fragmentación ni recuperación externa.
- Desarrollo de código en producción: su capacidad para frontend, 3D y videojuegos con herramientas profesionales lo hace adecuado para pipelines de generación y revisión de código, aunque la integración con CI/CD requeriría verificar el soporte de tool calling.
- Asistentes agénticos de largo horizonte: tareas que requieren múltiples pasos y entrega sostenida, como automatización de flujos de trabajo profesionales, se benefician de la eficiencia de tokens y del contexto extendido.
- Atención al cliente automatizada: conversaciones multi-turno con historial largo se gestionan sin truncamiento gracias al contexto de 1M tokens y a la reducción de la huella de caché.
- Análisis de imágenes técnicas: con su codificador de visión, puede interpretar capturas de pantalla, diagramas o gráficos y combinarlos con razonamiento textual para tareas de documentación técnica.
- Despliegue autoalojado en infraestructura propia: al activar solo 3B parámetros, es viable en entornos con recursos limitados frente a modelos densos de tamaño comparable, y es compatible con vLLM, SGLang y TokenSpeed para servicio de alto rendimiento.
- Investigación y evaluación de arquitecturas híbridas: sirve como base para estudiar el comportamiento de atención lineal más dispersa y embeddings n-gram en tareas de contexto largo.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en formato texto en la información proporcionada.

No se han publicado resultados de benchmarks en formato tabular en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 35B parámetros totales y pesos en safetensors (113,7 GB en el repositorio), la inferencia en precisión completa requeriría del orden de 70 GB o más solo para pesos, además de caché y activaciones; la activación de solo 3B parámetros reduce el coste computacional por token, pero no la memoria necesaria para cargar los pesos.
- GPU recomendadas: no especificadas en la información disponible. Por el tamaño del repositorio, se requerirían GPU con 80 GB o más (A100, H100) para precisión completa; configuraciones multi-GPU serían necesarias en la mayoría de casos.
- ¿Cabe en GPU de consumo? No disponible. Con cuantización agresiva podría ser posible en GPUs de 24 GB o más, pero no se confirma en la información proporcionada.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card.
- Latencia y throughput estimados: no disponibles. La model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B / 3B | 1.048.576 | Apache 2.0 | Hugging Face (este repositorio) |
| Qwen4-Max | no disponible | no disponible | no disponible | Blog oficial de Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Referenciado en la model card |

No se dispone de datos de rendimiento comparativo en formato numérico en la información proporcionada. Las alternativas de la misma categoría (MoE con activación dispersa y contexto largo) no están detalladas con especificaciones completas en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, existe riesgo inherente en tareas de razonamiento y generación de código.
- Limitaciones de contexto o idioma: aunque el contexto es de 1M tokens, el rendimiento efectivo en ventanas extremas puede degradarse; los idiomas soportados no están especificados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los términos de los componentes de visión y de los datos de entrenamiento, no detallados.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, lo que sugiere que es una publicación reciente o de baja validación comunitaria; se recomienda evaluar exhaustivamente antes de desplegar. La model card menciona que la eficiencia varía entre frameworks y que se deben usar versiones recientes. El módulo MTP se actualizó sin cambiar los pesos principales, pero conviene verificar la compatibilidad con la versión de Transformers utilizada.
- El nombre del autor (Icebrand81) no coincide con el de Qwen, lo que sugiere que podría tratarse de una adaptación o republicación de la comunidad; conviene verificar la procedencia de los pesos antes de usarlos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Icebrand81/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio API): https://www.qwencloud.com
- Overview en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
