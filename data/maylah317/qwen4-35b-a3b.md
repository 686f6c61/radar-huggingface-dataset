# maylah317/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado en el repositorio de Hugging Face `maylah317/Qwen4-35B-A3B`, que replica la arquitectura de la serie abierta Qwen4. Se trata de un modelo Mixture-of-Experts (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos por token, más 20.000 millones de parámetros en embeddings de n-gramas y 2.000 millones adicionales correspondientes a un módulo de Multi-Token Prediction (MTP). Su rasgo diferencial es una ventana de contexto nativa de 1.048.576 tokens (1M) combinada con una arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention).

El modelo está orientado a cargas de trabajo agénticas de largo horizonte, generación de código y tareas multimodales de imagen-a-texto (`pipeline_tag: image-text-to-text`). La arquitectura reduce el coste de caché KV y acelera la inferencia en secuencias largas, lo que lo hace relevante para desarrolladores que necesitan desplegar agentes autónomos o procesar documentos extensos en infraestructura propia.

El repositorio se publica bajo licencia Apache 2.0 y en formato Transformers/safetensors (113,7 GB en el Hub). La model card indica compatibilidad con vLLM, SGLang, TokenSpeed y Hugging Face Transformers, e incluye una actualización del módulo MTP del 7 de diciembre de 2026 que mejora la velocidad de generación sin modificar los pesos principales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con Gated Residual y embeddings de n-gramas |
| Parametros totales | 35B (más 20B de n-gram embedding y 2B de MTP; 56.823.261.843 parámetros en metadatos del Hub) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 expertos totales) |
| Longitud de contexto | 1.048.576 tokens nativos (1M) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos de atención: Gated DeltaNet, con 32 cabezas de atención lineal para V y 16 para QK (dimensión de cabeza 128), y Qwen Sparse Attention, con 16 cabezas de query y 2 de KV (dimensión de cabeza 256, RoPE de 64 dimensiones). El indexador de la atención dispersa usa MQA con 4 cabezas de query y 1 cabeza de clave compartida (dimensión 128), con un presupuesto de 512 bloques o 2048 tokens. El layout de las 40 capas es `10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE))`, con dimensión oculta 2048 y vocabulario de 248.320 tokens (padded).

El componente MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto 512. Se añade un Gated Residual de 4 ramas con rango de cuello de botella 256, y un embedding de n-gramas de 10.000.000 de bigramas/trigramas en la capa 2, que mejora la calidad sin coste extra de cómputo ni memoria de acelerador. El módulo MTP tiene 1 capa entrenada con múltiples pasos y se actualizó el 7 de diciembre de 2026 para acelerar la generación.

La model card indica que el modelo pasa por pre-entrenamiento y post-entrenamiento, pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. Tampoco se especifican los datos del codificador de visión. La model card menciona mejoras en eficiencia de tokens, con razonamiento más conciso en todos los niveles de esfuerzo y menor número de rondas de interacción.

## Capacidades

- Generación de texto y razonamiento en contextos de hasta 1M de tokens.
- Procesamiento multimodal imagen-a-texto mediante codificador de visión.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas multi-paso y flujos de trabajo de conocimiento.
- Razonamiento con niveles de esfuerzo configurables (thinking mode), con separación clara entre niveles.
- Compatibilidad con motores de servicio de producción: vLLM, SGLang, TokenSpeed y Transformers.
- Soporte de tool calling y function calling: no disponible de forma explícita en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Decodificación especulativa mediante módulo MTP de 1 capa.

## Casos de uso

- Agentes autónomos de largo horizonte: el modelo puede mantener tareas de múltiples pasos durante miles de tokens gracias a su contexto nativo de 1M y a la eficiencia de caché de la atención lineal, lo que reduce el coste por tarea en flujos de trabajo prolongados.
- Análisis de documentos extensos: procesar contratos, informes o bases de código completas en una sola ventana de 1M tokens sin fragmentación ni recuperación externa, aprovechando la atención dispersa para mantener latencia controlada.
- Desarrollo de código en producción: integración en pipelines de CI/CD para revisión de código, generación de tests y refactorización, con soporte declarado para frontend, 3D y videojuegos.
- Atención al cliente automatizada: conversaciones multi-turno con historial largo y contexto de producto extenso, beneficiándose de la reducción de rondas de interacción y del razonamiento conciso.
- Procesamiento multimodal de imágenes: extracción de información de capturas, diagramas o documentación visual mediante el codificador de visión, con `pipeline_tag: image-text-to-text`.
- Automatización de flujos de trabajo profesionales: la model card cita benchmarks propios como Work360 y AutomationBench-AA, orientados a tareas industriales y de conocimiento, lo que sugiere uso en asistentes de productividad.
- Despliegue self-hosted en infraestructura propia: al ser Apache 2.0 y compatible con vLLM/SGLang, permite servir el modelo en clústeres privados con control total de datos.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (`score.png`) y referencias a Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA (citados de Artificial Analysis), APEX-Agents v1.1 (Mercor) y Work360 (benchmark propio). Sin embargo, los valores numéricos no están disponibles en el texto proporcionado.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 35B parámetros totales y 3B activos, en FP16 los pesos ocuparían aproximadamente 70 GB; en cuantización de 8 bits, unos 35 GB; en 4 bits, unos 17,5 GB (estimaciones basadas en el tamaño de parámetros, no confirmadas por el autor).
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño de pesos, se requerirían GPU de clase A100/H100 de 80 GB para FP16, o GPUs consumer de 24 GB (RTX 4090) con cuantización agresiva.
- Cabe en consumer GPU: no confirmado; probablemente solo con cuantización de 4 bits o inferior en GPUs de 24 GB.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed (recomendados por el autor para producción). No se menciona llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

No se dispone de datos numéricos suficientes para una comparativa rigurosa. La model card menciona Qwen4-Max (modelo insignia de la serie, ultra-sparse) y Qwen3.8-Flash-Next (predecesor de la arquitectura Qwen4), pero no aporta especificaciones comparables de parámetros, contexto o rendimiento.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, requiere verificación en producción.
- Limitaciones de contexto o idioma: los idiomas soportados no están declarados; el contexto nativo es de 1M tokens, pero el rendimiento efectivo en el extremo de la ventana no está documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- El repositorio pertenece al usuario `maylah317`, no a la organización oficial de Qwen; la procedencia y verificación de los pesos no están confirmadas por la información disponible.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- La cuantización no está documentada; los usuarios deberán generar sus propias versiones cuantizadas.
- El módulo MTP se actualizó el 7 de diciembre de 2026; conviene verificar la versión de los pesos antes de desplegar.
- El despliegue en producción requiere motores específicos (vLLM, SGLang, TokenSpeed); el rendimiento varía entre frameworks.

## Enlaces

- Hugging Face: https://huggingface.co/maylah317/Qwen4-35B-A3B
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Qwen Cloud - Qwen4-35B-A3B: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- SGLang Cookbook (enlace parcial en la model card): https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Mercor APEX Agents Leaderboard: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
