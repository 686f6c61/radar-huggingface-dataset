# Holycit7/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado por el usuario Holycit7 en Hugging Face bajo licencia Apache 2.0. Segun la model card, se trata de un modelo post-entrenado de la familia Qwen4 que combina un transformer hibrido con atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention), junto con una arquitectura Mixture of Experts (MoE) de 256 expertos. El nombre indica 35B parametros totales con 3B activos, aunque el recuento real de safetensors asciende a 56.823.261.843 parametros, coherente con los 20B adicionales de embeddings n-gram y los 2B de MTP que menciona la model card.

El modelo destaca por su ventana de contexto nativa de 1.048.576 tokens, disenada para cargas de trabajo agénticas de largo horizonte y para reducir el coste de inferencia mediante un cache de atencion mucho menor. Incorpora ademas un encoder de vision, lo que lo situa en la categoria image-text-to-text, y esta pensado para despliegue en motores de serving como vLLM, SGLang o TokenSpeed.

Es relevante ahora porque representa la apertura de la arquitectura Qwen4 a la comunidad tras el lanzamiento de Qwen4-Max, con mejoras declaradas en eficiencia de tokens, razonamiento agéntico y desarrollo de software asistido (frontend, modelado 3D, videojuegos). No obstante, el repositorio no incluye resultados de benchmarks en formato numerico accesible ni informacion sobre idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido causal con vision encoder: 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)), MoE con 256 expertos |
| Parametros totales | 56.823.261.843 (segun safetensors); la model card declara 35B + 20B n-gram embedding + 2B MTP |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal hibrido que alterna bloques de atencion lineal Gated DeltaNet con bloques de Qwen Sparse Attention. El layout declarado es 10 repeticiones de tres capas Gated DeltaNet seguidas de una capa de atencion dispersa, todas con capas MoE intercaladas. Gated DeltaNet usa 32 cabezas lineales para V y 16 para QK con dimension 128; la atencion dispersa emplea 16 cabezas para Q y 2 para KV con dimension 256, RoPE de 64 dimensiones y un indexador MQA (4 cabezas de query, 1 cabeza de key compartida) con presupuesto de 512 bloques o 2048 tokens. La MoE tiene 256 expertos con dimension intermedia 512, activando 8 enrutados mas 1 compartido. Se anaden embeddings n-gram (10 millones de bigramas/trigramas en la capa 2) y una capa MTP entrenada con multiples pasos, ademas de un gated residual de 4 ramas con rango de cuello de botella 256.

El modelo se ha sometido a pre-entrenamiento y post-entrenamiento, segun la model card. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO. La model card menciona mejoras en eficiencia de tokens y niveles de esfuerzo de razonamiento mejor separados, lo que sugiere un post-entrenamiento orientado a agentes, pero sin detallar la metodologia. La dimension oculta es 2048, con embedding de tokens de 248.320 (padded) y 40 capas.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text) gracias al vision encoder.
- Razonamiento agéntico de largo horizonte: disenado para tareas sostenidas con multiples pasos e interacciones.
- Codigo y desarrollo de software asistido, incluyendo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Tool calling / function calling: la model card menciona herramientas integradas en el servicio Qwen Cloud y compatibilidad con endpoints.
- Ventana de contexto de 1.048.576 tokens, adecuada para documentos extensos y sesiones agénticas prolongadas.
- Modo de razonamiento con niveles de esfuerzo (thinking effort), segun la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatibilidad con Transformers, vLLM, SGLang y TokenSpeed.

## Casos de uso

- Agentes autonomos de largo horizonte: el contexto de 1M tokens y la arquitectura de cache reducido permiten mantener sesiones agénticas extensas con multiples herramientas sin reventar la memoria de atencion.
- Generacion de codigo en produccion: su soporte declarado de tool calling y su enfoque en frontend, 3D y videojuegos lo hacen adecuado para pipelines de CI/CD que requieran generar, revisar y parchear codigo con contexto de repositorio completo.
- Analisis de documentos extensos: informes, expedientes o bases de codigo de cientos de miles de tokens caben en una sola ventana, evitando estrategias de chunking y RAG complejas.
- Atencion al cliente automatizada: conversaciones multi-turno con historial largo y acceso a herramientas internas mediante function calling.
- Asistencia en flujos de trabajo profesionales (Work360): la model card cita un benchmark propio orientado a flujos industriales y profesionales, lo que sugiere uso en automatizacion de tareas de conocimiento.
- Procesamiento de imagenes y texto combinados: capturas de interfaz, diagramas o documentacion visual pueden procesarse junto al texto para tareas de soporte tecnico o QA visual.
- Despliegue self-hosted: al ser Apache 2.0 y compatible con vLLM y SGLang, encaja en infraestructuras propias con requisitos de soberania de datos.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numericos no estan disponibles en el texto proporcionado. No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, los 56.823.261.843 parametros en safetensors implican que en BF16 se necesitarian aproximadamente 113 GB de VRAM solo para pesos; en cuantizacion de 8 bits, unos 57 GB; en 4 bits, unos 28 GB. Estas cifras son estimaciones a partir del recuento de parametros y no estan confirmadas por el autor.
- GPU recomendadas: para BF16, GPUs de 80 GB o multiples GPUs (H100, A100 80GB, H200). Para cuantizaciones de 4 bits, una RTX 4090 de 24 GB podria ser insuficiente por el overhead de cache y contexto; se recomienda al menos 32-48 GB en consumer/prosumer (RTX 5090, A6000).
- Cabe en consumer GPU: previsiblemente solo en cuantizaciones agresivas y con contexto reducido; no confirmado.
- Opciones de despliegue: vLLM, SGLang, TokenSpeed, Hugging Face Transformers; llama.cpp y Ollama no estan mencionados en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B (safetensors) | 3B | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B (referencia de la familia anterior) | 30B | 3B | 32.768 (ampliable) | Apache 2.0 | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Blog de Qwen |

La comparacion con Qwen3-30B-A3B se ofrece como referencia de categoria MoE de ~30B con 3B activos, pero los datos de rendimiento del modelo evaluado no estan disponibles para una comparacion cuantitativa. Qwen4-Max se menciona en la model card como el modelo insignia de la serie, sin especificaciones publicas en la informacion disponible.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-07), lo que sugiere que podria tratarse de una publicacion reciente o no verificada por la comunidad.
- La model card no especifica idiomas soportados, datos de entrenamiento ni metodologia de post-entrenamiento, lo que dificulta evaluar sesgos y cobertura linguistica.
- Riesgo de alucinacion no cuantificado; no hay benchmarks numericos accesibles en el texto proporcionado.
- Aunque la licencia es Apache 2.0, conviene verificar la procedencia de los pesos y la cadena de custodia antes de uso comercial en produccion.
- El contexto de 1M tokens puede degradar la calidad en el extremo de la ventana; no hay datos publicados sobre rendimiento en long-context.
- El tamano real de pesos (56,8B) supera el nominal del nombre (35B), lo que afecta a los requisitos de hardware y debe tenerse en cuenta al planificar el despliegue.
- No se mencionan limitaciones especificas de vision ni de tool calling en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Holycit7/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
