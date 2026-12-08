# Luihuer2067/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado por el equipo Qwen (Alibaba) bajo licencia Apache 2.0. Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con solo 3.000 millones activos por token, al que se suman 20.000 millones de parámetros en un módulo de embeddings de n-gramas y 2.000 millones adicionales en un módulo de predicción multi-token (MTP). El repositorio de Hugging Face, alojado por el usuario Luihuer2067, contiene los pesos en formato Transformers y safetensors, con un tamaño total de 113,7 GB.

La arquitectura Qwen4 combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) en un diseño híbrido que reduce drásticamente la huella de caché KV y permite una ventana de contexto nativa de 1.048.576 tokens. El modelo está orientado a tareas agénticas de largo horizonte, generación de código para entregables visuales y creativos (desarrollo frontend, modelado 3D, desarrollo de videojuegos) y flujos de trabajo profesionales que requieren múltiples pasos de razonamiento.

Es relevante ahora porque representa la apertura de la serie Qwen4 tras el lanzamiento de Qwen4-Max, trasladando técnicas de modelos frontera a un tamaño desplegable en infraestructura propia. La inclusión de un módulo MTP actualizado mejora la velocidad de generación sin alterar los pesos principales del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión |
| Parametros totales | 56.823.261.843 (35B LM + 20B embeddings n-grama + 2B MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo emplea un layout de 40 capas organizado en 10 bloques de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. La dimensión oculta es de 2048, con un vocabulario de 248.320 tokens (con padding). Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention emplea 16 cabezas de consulta y 2 de clave-valor, con dimensión de cabeza 256 y RoPE de 64 dimensiones; su indexador es MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. El MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de 512. Incorpora además un residual con compuerta de 4 ramas y rango de cuello de botella 256.

La innovación principal es el módulo de embeddings de n-gramas: 10 millones de bigramas y trigramas integrados en la capa 2, que mejoran la calidad del modelo sin coste adicional de cómputo ni memoria de acelerador. El módulo MTP consta de una capa entrenada con múltiples pasos y se ha actualizado para acelerar la generación. El modelo se ha sometido a preentrenamiento y postentrenamiento, e incluye un codificador de visión que lo habilita para tareas image-text-to-text. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición del dataset, ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos con ventana de contexto de hasta 1.048.576 tokens.
- Comprensión y generación multimodal image-text-to-text mediante codificador de visión.
- Generación de código, con especial énfasis en entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte para tareas sostenidas de entrega prolongada.
- Modo de razonamiento con niveles de esfuerzo (effort levels) claramente separados y thinking más conciso.
- Predicción multi-token (MTP) para acelerar la decodificación.
- Compatibilidad con motores de servicio como vLLM, SGLang y TokenSpeed.
- Soporte de herramientas oficiales integradas a través de la API de Qwen Cloud (modelo `qwen4-35b-a3b`).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Desarrollo frontend asistido: el modelo puede generar componentes y maquetación a partir de descripciones o capturas de pantalla, aprovechando su codificador de visión y su contexto de un millón de tokens para mantener coherencia en proyectos grandes.
- Modelado 3D y desarrollo de videojuegos: sirve como asistente dentro de herramientas profesionales, generando scripts y configuraciones para motores y software de creación, un escenario para el que el modelo se ha entrenado explícitamente.
- Agentes autónomos de larga duración: con 1M de tokens de contexto y capacidades agénticas mejoradas, puede mantener el estado de tareas que requieren decenas de interacciones sin perder el hilo.
- Análisis de documentos extensos con imágenes: al combinar visión y contexto largo, permite procesar informes, planos o manuales técnicos de cientos de páginas en una sola pasada.
- Automatización de flujos de trabajo profesionales: el benchmark Work360 del propio equipo apunta a tareas industriales y profesionales; el modelo puede encadenar pasos con tool calling para completar procesos de negocio.
- Atención al cliente multi-turno: la ventana de contexto permite conservar historiales largos y adjuntar capturas o documentos, con un coste de caché KV reducido gracias a la atención lineal.
- Generación de código en pipelines de CI/CD: su compatibilidad con vLLM y SGLang facilita el despliegue como servicio de generación o revisión de código en producción.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero los valores numéricos no están disponibles en formato textual en la información proporcionada. Los benchmarks mencionados son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (citados de Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark interno) y ChartoGraphy (evaluado con min_pixels de 4096×32×32).

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio pesa 113,7 GB en safetensors, por lo que la inferencia en precisión completa requiere al menos ~114 GB de VRAM o memoria unificada.
- Al ser un MoE con solo 3B parámetros activos, el cómputo por token es bajo, pero el conjunto completo de pesos debe residir en memoria.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) en configuraciones multi-GPU; una sola GPU de 80 GB no cubre los 113,7 GB en fp16, por lo que se requiere cuantización o reparto entre varias tarjetas.
- En GPU de consumo (RTX 4090 de 24 GB) solo cabría con cuantización agresiva, no documentada en la información disponible.
- Motores de despliegue recomendados: SGLang, vLLM y TokenSpeed; también es compatible con Hugging Face Transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B (35B LM + 20B n-grama + 2B MTP) | 3B | 1.048.576 | Apache 2.0 | Hugging Face y Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Qwen Cloud |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos de rendimiento comparado no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El repositorio pertenece a un usuario tercero (Luihuer2067) con 0 descargas y 0 likes; no se confirma que sea una publicación oficial del equipo Qwen, por lo que conviene verificar la procedencia de los pesos antes de usarlos en producción.
- No se documentan los idiomas soportados, lo que impide garantizar un rendimiento adecuado en castellano u otras lenguas.
- No se detallan los datos de entrenamiento, la composición del dataset ni si hubo RLHF/DPO, lo que limita la evaluación de sesgos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado tasas de error en la información disponible.
- La ventana de 1M de tokens es nativa, pero el rendimiento efectivo en contextos extremos no está cuantificado en la información disponible.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificarse contra la procedencia real de los pesos al tratarse de un repositorio de terceros.
- El tamaño de 113,7 GB exige infraestructura considerable; no hay datos publicados sobre cuantizaciones oficiales que reduzcan este requisito.
- La model card menciona etiquetas think para el modo de razonamiento, pero no se especifica su comportamiento exacto en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Luihuer2067/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qw
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
