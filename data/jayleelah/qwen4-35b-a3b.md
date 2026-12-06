# jayleelah/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado bajo licencia Apache 2.0 y distribuido en el repositorio de Hugging Face `jayleelah/Qwen4-35B-A3B`. Según la model card, se trata de un modelo de la familia Qwen4 con arquitectura de mezcla de expertos (MoE) de tipo disperso: 35B de parámetros en el modelo de lenguaje con 3B activados por token, a los que se suman 20B de embeddings n-gram y 2B de módulos MTP (multi-token prediction). El repositorio ocupa 113,7 GB y los pesos en safetensors suman 56.823.261.843 parámetros totales.

La innovación principal declarada es una arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention), lo que reduce el coste de caché y permite una ventana de contexto nativa de 1.048.576 tokens. El modelo está orientado a tareas agénticas de largo horizonte, generación de código, desarrollo frontend y flujos de trabajo profesionales que requieren múltiples pasos de razonamiento.

Es relevante ahora porque la model card lo sitúa como parte de la apertura de la serie Qwen4, con capacidades multimodales (image-text-to-text) y compatibilidad declarada con Transformers, vLLM, SGLang y TokenSpeed. No obstante, el repositorio no presenta descargas ni likes y la información pública disponible es limitada, por lo que muchos datos de entrenamiento y evaluación no pueden verificarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión |
| Parametros totales | 56.823.261.843 (según safetensors); 35B en el LM + 20B n-gram embedding + 2B MTP según model card |
| Parametros activos | 3B activados (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo emplea un layout de 40 capas organizado como 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguidos de 1 × (Qwen Sparse Attention → MoE). La dimensión oculta es 2048, con embedding de tokens de 248.320 (padded) y un embedding n-gram de 10.000.000 de bigramas/trigramas en la capa 2. Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV con dimensión 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens.

La capa MoE contiene 256 expertos con 8 enrutados más 1 compartido activados por token y dimensión intermedia de experto 512. Incorpora además un residual con compuerta de 4 ramas y rango de cuello de botella 256, y una capa MTP entrenada con múltiples pasos. La model card indica que el modelo pasó por pre-entrenamiento y post-entrenamiento, pero no detalla el número de tokens, la composición del dataset ni si se aplicaron RLHF o DPO. Tampoco se especifican los datos del codificador de visión ni del entrenamiento multimodal.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos, con niveles de esfuerzo de pensamiento diferenciados según la model card.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al codificador de visión.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas y flujos de trabajo profesionales.
- Compatibilidad declarada con tool calling y function calling a través de los frameworks de servicio (vLLM, SGLang, TokenSpeed) y de la API oficial Qwen Cloud.
- Ventana de contexto de 1.048.576 tokens para conversaciones y documentos extensos.
- Capacidades multilingües: no detalladas en la información disponible.

## Casos de uso

- Atención al cliente automatizada: la ventana de 1.048.576 tokens permite mantener conversaciones multi-turno con historial extenso y documentación de producto adjunta sin truncar contexto.
- Generación de código en producción: el soporte declarado de tool calling y la integración con vLLM y SGLang permiten incorporarlo a pipelines de CI/CD para revisión, generación y corrección automática de parches.
- Desarrollo frontend asistido: la model card destaca capacidades específicas para entregables visuales y creativos, por lo que encaja en asistentes que generan componentes de interfaz a partir de capturas o especificaciones.
- Agentes autónomos de tareas largas: el diseño para "long-horizon agentic applications" y el contexto de un millón de tokens lo hacen adecuado para agentes que operan sobre repositorios completos o bases documentales extensas.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede extraer y razonar sobre información de facturas, informes escaneados o diagramas combinados con texto.
- Asistencia en modelado 3D y videojuegos: la model card menciona soporte para software y herramientas profesionales en estos dominios, útil en asistentes integrados en editores.
- Procesamiento de corpus legales o científicos: la ventana de contexto larga y la atención híbrida reducen el coste de caché al analizar expedientes o artículos completos.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en formato textual en la información proporcionada. No se han podido extraer cifras verificables.

| Benchmark | Resultado |
|---|---|
| Terminal Bench 4.1 | no disponible (solo referencia a imagen) |
| FrontierCode-AA 2.0 | no disponible (solo referencia a imagen) |
| AA-Briefcase v1.1 | no disponible (solo referencia a imagen) |
| AutomationBench-AA | no disponible (solo referencia a imagen) |
| APEX-Agents v1.1 | no disponible (solo referencia a imagen) |
| Work360 | no disponible (solo referencia a imagen) |
| ChartoGraphy | no disponible (solo referencia a imagen) |

## Requisitos de hardware

- VRAM estimada para inferencia: con 56,8B parámetros totales en safetensors, en FP16 se requieren aproximadamente 113 GB de VRAM; en cuantización de 8 bits, unos 57 GB; en 4 bits, unos 28-30 GB. Estas cifras son estimaciones basadas en el tamaño del repositorio, no datos oficiales.
- GPU recomendadas: para FP16, múltiples A100 80 GB o H100 80 GB; para 8 bits, una A100 80 GB o H100; para 4 bits, una RTX 4090 de 24 GB resulta ajustada y probablemente requiera offloading.
- Cabe en GPU de consumo: solo en cuantizaciones agresivas (4 bits) y con posible offloading a CPU; no se garantiza en 24 GB sin cuantización.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed según la model card; también se menciona la API gestionada Qwen Cloud.
- Latencia y throughput: no disponibles. La arquitectura híbrida con atención lineal y dispersa promete menor huella de caché y mayor velocidad en secuencias largas, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card menciona Qwen4-Max y Qwen3.8-Flash-Next como parte de la familia, pero no incluye especificaciones que permitan una comparación cuantitativa fiable.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | Blog Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no registra descargas ni likes, y la información pública es escasa; la procedencia real de los pesos y su relación con la familia Qwen oficial no puede verificarse solo con estos datos.
- No se detallan los datos de entrenamiento, la composición del dataset ni los métodos de alineación (RLHF/DPO), lo que dificulta evaluar sesgos y robustez.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se aportan métricas de fidelidad ni de calibración.
- Idiomas soportados no especificados; el rendimiento multilingüe es desconocido.
- Aunque la licencia es Apache 2.0, conviene revisar los términos de la API Qwen Cloud si se usa el servicio gestionado, que puede tener condiciones adicionales.
- El tamaño de 113,7 GB en safetensors y los 56,8B parámetros totales implican requisitos de hardware elevados para despliegue en producción.
- Los benchmarks solo están disponibles como imagen, sin cifras textuales verificables, lo que limita la comparación objetiva.
- No se especifican los tipos de cuantización soportados oficialmente ni el soporte de herramientas de cuantización como GGUF o GPTQ.

## Enlaces

- Hugging Face: https://huggingface.co/jayleelah/Qwen4-35B-A3B
- Qwen Cloud (modelo): https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook SGLang Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
