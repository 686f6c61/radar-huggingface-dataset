# AhnafAhmed/Qwen4-35B-A3B-FP8

## Resumen

Qwen4-35B-A3B-FP8 es una cuantización en FP8 del modelo multimodal Qwen4-35B-A3B, desarrollado por el equipo Qwen (Alibaba) y publicada en Hugging Face por el usuario AhnafAhmed. Se trata de un modelo de lenguaje causal con codificador de visión, construido sobre la arquitectura Qwen4, que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y una capa de mezcla de expertos (MoE). El modelo original declara 35.000 millones de parámetros con 3.000 millones activos, más 20.000 millones en embeddings n-gram y 2.000 millones en un módulo de predicción multi-token (MTP); el repositorio cuantizado reporta 56.823.261.843 parámetros totales en safetensors.

La relevancia de esta ficha radica en que la arquitectura Qwen4 está diseñada para inferencia eficiente en secuencias largas, con una ventana de contexto nativa de 1.048.576 tokens y una huella de caché reducida gracias a la atención lineal. La versión FP8 busca facilitar el despliegue en infraestructura propia manteniendo la compatibilidad con Transformers, vLLM, SGLang y TokenSpeed.

El modelo está pensado para cargas de trabajo agénticas de largo horizonte, generación de código, tareas multimodales imagen-texto y flujos de trabajo profesionales que requieren contexto extenso. La licencia es Apache 2.0. No se dispone de información sobre idiomas soportados en los metadatos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de visión; híbrido de Gated DeltaNet (atención lineal) y Qwen Sparse Attention, con MoE y embeddings n-gram |
| Parametros totales | 56.823.261.843 (según safetensors del repo cuantizado); el modelo base declara 35B + 20B n-gram + 2B MTP |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 expertos) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | FP8 (esta versión); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); compatible con vLLM, SGLang, TokenSpeed |

## Arquitectura y entrenamiento

El modelo se basa en un transformer causal con codificador de visión. La columna vertebral del lenguaje usa un diseño híbrido: 40 capas organizadas en un patrón de 10 bloques, cada uno con 3 subcapas de Gated DeltaNet seguidas de 1 subcapa de Qwen Sparse Attention. Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens.

La capa MoE contiene 256 expertos con 8 enrutados y 1 compartido activados, con dimensión intermedia de experto 512. La dimensión oculta es 2048, el embedding de tokens es 248320 (con padding) y se añaden 10.000.000 de embeddings n-gram (bigramas/trigramas) en la capa 2, lo que mejora la calidad sin coste adicional de cómputo. Incluye un módulo MTP de 1 capa entrenado con múltiples pasos, actualizado el 2026/12/07 para mejorar la velocidad de generación sin alterar los pesos principales. El modelo ha pasado por preentrenamiento y postentrenamiento; no se detallan en la información disponible el número de tokens, la composición del dataset ni si se usaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, con modo de pensamiento (thinking) y niveles de esfuerzo diferenciados.
- Procesamiento multimodal imagen-texto: pipeline `image-text-to-text` con codificador de visión integrado.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas multi-paso y ejecución sostenida de tareas de largo plazo.
- Soporte de tool calling y function calling (integrado en el servicio oficial Qwen Cloud; el modelo base lo contempla).
- Contexto nativo de 1.048.576 tokens, adecuado para documentos extensos y conversaciones multi-turno largas.
- Eficiencia de tokens mejorada: menos rondas de interacción y pensamiento más conciso por ronda.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1.048.576 tokens, manteniendo el hilo de incidencias complejas sin resumir.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y corrección automática, con un coste de inferencia reducido al activar solo 3B parámetros.
- Agentes autónomos de largo horizonte: tareas que requieren múltiples pasos y retroalimentación continua, como investigación web, automatización de flujos ofimáticos o gestión de incidencias, se benefician del diseño para aplicaciones agénticas.
- Análisis de documentos extensos con imágenes: informes, contratos o expedientes que combinan texto e imágenes pueden procesarse en una sola pasada gracias al codificador de visión y al contexto de un millón de tokens.
- Desarrollo frontend y prototipado visual: el modelo puede generar interfaces y componentes a partir de bocetos o capturas, usando la entrada imagen-texto para iterar sobre diseños.
- Asistente de conocimiento profesional: workflows de conocimiento en industrias como legal, financiera o sanitaria, donde se requiere sostener tareas largas y consultar grandes volúmenes de documentación.
- Despliegue local autoalojado: la versión FP8 y la arquitectura eficiente permiten servir el modelo en infraestructura propia con vLLM, SGLang o TokenSpeed, reduciendo el coste frente a APIs externas.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks (Qwen4-35B-A3B Benchmark Results) con referencias a Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy. Sin embargo, los valores numéricos no están disponibles en el texto proporcionado, por lo que no se pueden reproducir en una tabla.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio cuantizado ocupa 60,2 GB en disco; en FP8 se requiere aproximadamente esa cantidad de VRAM para cargar los pesos, más overhead de caché KV y activaciones. El contexto de 1M tokens exige planificación cuidadosa de memoria, aunque la atención lineal reduce la huella de caché frente a transformers densos.
- GPU recomendadas: H100 80GB, H200, A100 80GB para despliegue completo en una sola GPU; configuraciones multi-GPU para contextos máximos o mayor throughput.
- GPU de consumo: no cabe en GPUs de consumo típicas (RTX 4090 24GB, RTX 5090) en FP8 sin cuantización adicional o descarga parcial; sería necesario recurrir a cuantizaciones más agresivas no incluidas en este repo.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed son compatibles según la model card. llama.cpp u Ollama no se mencionan para esta versión FP8.
- Latencia y throughput: no disponibles en la información proporcionada; la model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Se puede señalar que el modelo base Qwen4-35B-A3B es la referencia directa, y que esta versión FP8 se diferencia por el formato de cuantización y el tamaño del repo (60,2 GB). Alternativas de la misma categoría (MoE multimodal con contexto largo) no están documentadas en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 | 56,8B totales (3B activos) | 1.048.576 | Apache 2.0 | Hugging Face (este repo) |
| Qwen4-35B-A3B (base) | 35B + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; como modelo entrenado con datos web a gran escala, es probable que herede sesgos presentes en esos datos.
- Riesgo de alucinación: no se cuantifica en la model card; debe evaluarse en el dominio de aplicación antes de producción.
- Limitaciones de contexto o idioma: aunque el contexto nativo es de 1.048.576 tokens, el rendimiento efectivo en contextos máximos puede degradarse; los idiomas soportados no están disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base y de los datos de entrenamiento.
- Caveat de producción: esta es una cuantización FP8 publicada por un tercero (AhnafAhmed), no por el equipo oficial de Qwen; la calidad puede diferir ligeramente del modelo base. El repo tiene 0 descargas y 1 like, lo que indica que no ha sido validado por la comunidad.
- La model card menciona que el módulo MTP se actualizó para mejorar la velocidad de generación; conviene verificar la versión de los artefactos antes de desplegar.
- El servicio oficial Qwen Cloud ofrece herramientas integradas y características de producción que esta versión autoalojada no incluye por defecto.

## Enlaces

- Hugging Face: https://huggingface.co/AhnafAhmed/Qwen4-35B-A3B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- Overview Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
