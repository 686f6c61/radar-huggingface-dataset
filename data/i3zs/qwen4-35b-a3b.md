# i3zs/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de vision desarrollado por el equipo Qwen (Alibaba) y publicado en Hugging Face bajo el identificador `i3zs/Qwen4-35B-A3B`. Se trata de un modelo de arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y mezcla de expertos (MoE), con 35.000 millones de parámetros totales de los cuales solo se activan 3.000 millones por token, a los que se suman 20.000 millones de parámetros de embedding de n-gramas y 2.000 millones del módulo de predicción multi-token (MTP). El recuento real de pesos en safetensors asciende a 56.823.261.843 parámetros.

El modelo resuelve el problema de inferencia eficiente en contextos muy largos y cargas agénticas de larga duración: gracias a su ventana nativa de 1.048.576 tokens y a una huella de caché drásticamente reducida, está pensado para tareas de productividad sostenida, generación de código, desarrollo frontend, modelado 3D y flujos de trabajo con herramientas profesionales. Es relevante ahora porque forma parte de la serie abierta Qwen4, que traslada a la comunidad las técnicas del modelo insignia Qwen4-Max, y porque su licencia Apache 2.0 permite uso comercial sin restricciones de atribución adicionales.

La arquitectura se apoya en 40 capas con un diseño de 10 bloques repetidos de la forma 3 × (Gated DeltaNet → MoE) seguido de 1 × (Qwen Sparse Attention → MoE), e incorpora una innovación poco habitual: embeddings de n-gramas (bigramas y trigramas) en la capa 2, con 10 millones de entradas, que mejoran la calidad sin coste adicional de cómputo ni de memoria de acelerador. El modelo es multimodal (image-text-to-text) y está preparado para despliegue en Transformers, vLLM, SGLang y TokenSpeed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention (atención dispersa) + MoE, con codificador de visión y MTP |
| Parametros totales | 35B en el LM (3B activos) + 20B de embedding de n-gramas + 2B de MTP; recuento real en safetensors: 56.823.261.843 |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 expertos) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato Transformers); compatible con vLLM, SGLang y TokenSpeed |

## Arquitectura y entrenamiento

El modelo sigue un diseño de transformer causal con codificador de visión, entrenado en dos etapas: pre-entrenamiento y post-entrenamiento. La columna vertebral consta de 40 capas con dimensión oculta de 2048 y un layout repetido de 10 bloques, cada uno compuesto por tres subcapas de Gated DeltaNet seguidas de una de Qwen Sparse Attention, todas intercaladas con capas MoE. Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, dimensión de RoPE de 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens.

La capa MoE contiene 256 expertos, de los cuales se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto de 512. El modelo incorpora además un mecanismo de residual con puerta (Gated Residual) de 4 ramas y rango de cuello de botella 256, y un módulo MTP de 1 capa entrenado con múltiples pasos que acelera la generación. La innovación más destacable es la combinación de atención lineal y dispersa con embeddings de n-gramas (10 millones de bigramas y trigramas en la capa 2), que mejora la calidad sin incrementar el cómputo ni la memoria. La actualización del 7 de diciembre de 2026 mejoró únicamente el módulo MTP para aumentar la velocidad de generación, sin tocar los pesos principales. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de propósito general en contextos de hasta 1.048.576 tokens.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante codificador de visión integrado.
- Generación de código, incluido desarrollo frontend, con soporte para herramientas y software profesional.
- Capacidades agénticas de largo horizonte: ejecución de tareas sostenidas con múltiples pasos e interacción con herramientas.
- Modelado 3D y desarrollo de videojuegos con herramientas profesionales, según la model card.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso en todos los niveles de esfuerzo.
- Compatibilidad con tool calling y function calling a través de los frameworks de despliegue soportados (vLLM, SGLang, TokenSpeed).
- Modo de pensamiento con etiquetas think y niveles de esfuerzo diferenciados.
- Predicción multi-token (MTP) para acelerar la decodificación.
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso

- Desarrollo frontend asistido: el modelo puede generar y revisar código de interfaces, HTML, CSS y frameworks JS, apoyándose en su ventana de 1M de tokens para mantener el contexto de todo el repositorio y de los diseños de referencia visuales.
- Agentes autónomos de larga duración: con 1M de tokens nativos y capacidades agénticas mejoradas, puede ejecutar flujos de trabajo multi-paso que requieren mantener estado durante horas, como automatización de tareas administrativas o gestión de incidencias.
- Análisis de documentos extensos con imágenes: al ser image-text-to-text, permite procesar informes, planos o capturas junto con texto en una sola pasada, útil en auditoría documental y extracción de datos.
- Asistente de programación en pipelines CI/CD: su soporte de tool calling y su compatibilidad con SGLang y vLLM permiten integrarlo en herramientas de revisión automática de código, generación de tests y corrección de errores.
- Modelado 3D y prototipado de videojuegos: la model card destaca su rendimiento en flujos con software profesional, por lo que encaja en generación de scripts para herramientas DCC y prototipado de mecánicas.
- Atención al cliente automatizada: la ventana de contexto larga y la eficiencia de tokens permiten gestionar conversaciones multi-turno con historial extenso y documentación de producto adjunta sin truncar.
- Investigación y análisis de repositorios completos: puede indexar y razonar sobre bases de código de gran tamaño en una sola ventana, facilitando tareas de refactorización y documentación.
- Despliegue autoalojado en producción: al tener solo 3B de parámetros activos y licencia Apache 2.0, es adecuado para servir en infraestructura propia con vLLM o SGLang manteniendo costes de cómputo contenidos.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en el texto proporcionado. No se han publicado resultados numéricos de benchmarks en la información disponible.

| Benchmark | Resultado |
|---|---|
| Terminal Bench 4.1 | No disponible (solo referencia a imagen) |
| FrontierCode-AA 2.0 | No disponible (solo referencia a imagen) |
| AA-Briefcase v1.1 | No disponible (solo referencia a imagen) |
| AutomationBench-AA | No disponible (solo referencia a imagen) |
| APEX-Agents v1.1 | No disponible (solo referencia a imagen) |
| Work360 | No disponible (solo referencia a imagen) |
| ChartoGraphy | No disponible (solo referencia a imagen) |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 113,7 GB en safetensors, por lo que en precisión completa (BF16) se necesitan aproximadamente 114 GB de VRAM solo para los pesos, más la caché KV y activaciones.
- En cuantización de 8 bits se estiman unos 57 GB; en 4 bits, unos 29 GB. Estos cálculos son estimaciones a partir del tamaño del repo, no datos oficiales.
- GPU recomendadas para BF16: H100 80 GB en configuración multi-GPU (2×H100), A100 80 GB (2×), o L40S/H200 según disponibilidad.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en BF16; en cuantización de 4 bits podría aproximarse a los 29 GB, por lo que seguiría sin caber en una sola 4090 y requeriría al menos dos, o una RTX 6000 Ada / A6000 de 48 GB en 8 bits.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed son los frameworks recomendados por el autor; llama.cpp y Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada; la model card indica que varían significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B + 20B n-gram + 2B MTP | 3B | 1.048.576 | Apache 2.0 | Hugging Face, vLLM, SGLang, TokenSpeed |
| Qwen4-Max | No disponible | No disponible | No disponible | No disponible | Blog oficial Qwen |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- No se han publicado en la información disponible datos sobre sesgos conocidos del modelo.
- Riesgo de alucinación inherente a los modelos de lenguaje; la model card no documenta evaluaciones específicas de fidelidad factual.
- Idiomas soportados no especificados: no se puede garantizar un rendimiento homogéneo fuera del inglés y el chino sin validación previa.
- El contexto nativo de 1M de tokens puede degradar la calidad en los extremos de la ventana; conviene validar tareas de recuperación en posiciones lejanas.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con obligación de incluir el aviso de licencia y la atribución correspondiente; no impone restricciones de uso adicionales.
- El repositorio pertenece al usuario `i3zs` y no al espacio oficial de Qwen; conviene verificar la procedencia e integridad de los pesos antes de usarlos en producción.
- El modelo requiere infraestructura multi-GPU para inferencia en BF16 (≈114 GB), lo que limita su despliegue en entornos con GPUs de consumo.
- La eficiencia y el throughput dependen fuertemente del framework de servicio; se recomienda SGLang, vLLM o TokenSpeed en lugar de Transformers puro para cargas de producción.
- El módulo MTP se actualizó el 7 de diciembre de 2026; versiones antiguas del módulo pueden ofrecer menor velocidad de generación.

## Enlaces

- Hugging Face: https://huggingface.co/i3zs/Qwen4-35B-A3B
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Overview del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis (fuente de benchmarks): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
