# astrayfd/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba), publicado en el repositorio de Hugging Face bajo el identificador astrayfd/Qwen4-35B-A3B. Forma parte de la serie abierta Qwen4, construida sobre la misma arquitectura y técnicas de entrenamiento que el modelo insignia Qwen4-Max, y está orientado a inferencia eficiente en despliegues autoalojados. El modelo combina una arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention) con un esquema Mixture of Experts de 256 expertos.

El modelo declara 35.000 millones de parámetros con 3.000 millones activos, a los que se suman 20.000 millones de parámetros de embeddings n-gram y 2.000 millones del módulo de predicción multi-token (MTP). El recuento real de parámetros en los ficheros safetensors asciende a 56.823.261.843, coherente con la suma de las tres componentes. Su ventana de contexto nativa es de 1.048.576 tokens, lo que lo sitúa en la categoría de modelos de contexto ultralargo.

La relevancia actual del modelo radica en su enfoque hacia tareas agénticas de horizonte largo y flujos de trabajo profesionales, con especial énfasis en desarrollo frontend, modelado 3D y desarrollo de videojuegos. La licencia Apache 2.0 y la compatibilidad con Transformers, vLLM, SGLang y TokenSpeed lo hacen apto tanto para investigación como para producción. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una publicación muy reciente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión |
| Parámetros totales | 56.823.261.843 (35B LM + 20B embeddings n-gram + 2B MTP) |
| Parámetros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers) |

## Arquitectura y entrenamiento

El modelo emplea un layout oculto de 40 capas organizado en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE). La dimensión oculta es de 2048. Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, dimensión de RoPE de 64 y una estructura de indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimensión 128), con un presupuesto de 512 bloques o 2048 tokens. La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto 512. Incorpora además un residual con compuerta de 4 ramas y rango de cuello de botella 256.

La innovación principal es la combinación de atención lineal y atención dispersa, que reduce drásticamente la huella de caché KV y acelera la inferencia en secuencias largas, permitiendo el contexto nativo de un millón de tokens. Los embeddings n-gram (10 millones de bigramas y trigramas en la capa 2) mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador. El módulo MTP de 1 capa, entrenado con múltiples pasos, acelera la generación; según la model card, fue actualizado el 2026/12/07 sin modificar los pesos principales, por lo que la calidad de salida no se ve afectada. El modelo ha pasado por preentrenamiento y postentrenamiento; no se detalla en la información disponible la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de horizonte largo, con modo de pensamiento (etiquetas think) y niveles de esfuerzo diferenciados.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante codificador de visión.
- Capacidades agénticas multi-paso para tareas sostenidas de larga duración.
- Generación de código, con especial refuerzo en frontend, modelado 3D y desarrollo de videojuegos.
- Soporte de tool calling y function calling, con herramientas integradas en la API oficial de Qwen Cloud.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso por ronda.
- Capacidades multilingües: no se especifican los idiomas concretos en la información disponible.

## Casos de uso

- Desarrollo frontend asistido: el modelo puede generar y refactorizar componentes de interfaz con contexto de repositorio completo gracias a su ventana de un millón de tokens, lo que permite mantener coherencia entre ficheros y estilos.
- Agentes autónomos de tareas largas: su entrenamiento orientado a horizonte largo y su soporte de tool calling lo hacen adecuado para pipelines que encadenan decenas de pasos con estado persistente.
- Análisis de documentación extensa con imágenes: al combinar visión y contexto ultralargo, puede procesar manuales, diagramas y capturas en una sola pasada para extraer especificaciones o responder consultas.
- Modelado 3D y desarrollo de videojuegos: la model card destaca su rendimiento en software profesional de estas áreas, por lo que encaja en asistentes que generan scripts, shaders o descripciones de escenas.
- Automatización de flujos de trabajo profesionales (Work360): evaluación de documentos, resúmenes y generación de entregables en entornos industriales y de conocimiento.
- Despliegue autoalojado de bajo coste: con solo 3B parámetros activos y atención lineal, es viable servirlo en infraestructura propia con vLLM, SGLang o TokenSpeed para cargas interactivas.
- Procesamiento de conversaciones multi-turno con historial muy largo: la ventana nativa de 1M tokens evita técnicas de truncado o recuperación en atención al cliente compleja.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en formato textual en la información proporcionada. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 113,7 GB en safetensors, por lo que la inferencia en precisión completa requiere aproximadamente esa cifra de VRAM o memoria unificada.
- Al activar solo 3B parámetros, el cómputo por token es reducido, pero la memoria de pesos sigue dominada por los 20B de embeddings n-gram y los 56,8B totales.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para precisión completa; configuraciones multi-GPU para servir en BF16.
- En GPU de consumo (RTX 4090 24 GB) no cabe en precisión completa; sería necesaria cuantización, cuyos formatos no se detallan en la información disponible.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, recomendados por el autor para producción y alto throughput.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B (35B LM) | 3B | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Qwen Cloud / API |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado métricas de fiabilidad en la model card accesible.
- Idiomas soportados no especificados, lo que impide garantizar calidad multilingüe fuera de los idiomas no declarados.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de uso de la API oficial de Qwen Cloud si se opta por el servicio gestionado.
- El uso de embeddings n-gram de 10 millones de entradas implica un consumo de memoria considerable que puede limitar el despliegue en hardware modesto.
- El modelo depende de versiones recientes de los frameworks de inferencia; versiones antiguas pueden no soportar la arquitectura Qwen4.
- El repositorio no presenta descargas ni validación comunitaria, por lo que se recomienda evaluar su comportamiento en el caso de uso concreto antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/astrayfd/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la model card)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
