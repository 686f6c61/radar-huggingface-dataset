# hop4ik/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) con arquitectura MoE dispersa de la familia Qwen4, publicado en el repositorio `hop4ik/Qwen4-35B-A3B` bajo licencia Apache 2.0. Combina 35 000 millones de parámetros en el modelo de lenguaje con solo 3000 millones activados por token, a los que se suman 20 000 millones de parámetros de embeddings n-gram y 2000 millones de un módulo de predicción multi-token (MTP). El pipeline declarado es `image-text-to-text`, por lo que incluye un codificador de visión.

Su relevancia radica en la arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), que reduce la huella de caché KV y permite una ventana de contexto nativa de 1 048 576 tokens. Está orientado a cargas agénticas de largo horizonte, eficiencia de tokens y despliegue local o autoalojado, con compatibilidad declarada con Transformers, vLLM, SGLang y TokenSpeed.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y ocupa 113,7 GB, lo que refleja pesos en precisión alta (el recuento de parámetros del Hub es de 56 823 261 843, superior a los 35B del LM por la inclusión de embeddings n-gram y MTP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), MoE, más codificador de visión |
| Parametros totales | 35B en el LM (56 823 261 843 según metadatos del Hub, incluyendo 20B de embeddings n-gram y 2B de MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1 048 576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo se organiza en 40 capas con dimensión oculta 2048 y un layout de 10 bloques de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. La Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave-valor, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimensión 128), con un presupuesto de 512 bloques o 2048 tokens. El MoE tiene 256 expertos con dimensión intermedia 512. Además incorpora un residual con compuerta de 4 ramas y rango de cuello de botella 256, y embeddings n-gram de 10 000 000 de bigramas/trigramas en la capa 2. El vocabulario es de 248 320 tokens (con padding), tanto en entrada como en salida.

El entrenamiento consta de preentrenamiento y postentrenamiento. El módulo MTP tiene 1 capa y se entrenó con múltiples pasos; la actualización del 7 de diciembre de 2026 modificó únicamente el MTP para mejorar la velocidad de generación, sin cambiar los pesos principales. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. Las innovaciones destacadas son la combinación de atención lineal y dispersa para reducir la caché KV, los embeddings n-gram para mejorar calidad sin coste adicional de cómputo o memoria, y la eficiencia de tokens con modos de razonamiento más concisos y mejor separados por nivel de esfuerzo.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline `image-text-to-text` implica entrada de imagen y texto con salida de texto.
- Capacidades agénticas de largo horizonte: la model card destaca mejoras en tareas sostenidas de entrega prolongada y flujos de trabajo de conocimiento profesional.
- Programación y entregables visuales: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas y software profesional.
- Eficiencia de tokens: menos rondas de interacción y razonamiento más conciso en todos los niveles de esfuerzo, con niveles mejor diferenciados.
- Contexto largo nativo de 1 048 576 tokens, con menor huella de caché gracias a la atención lineal.
- Compatibilidad con motores de servicio: Transformers, vLLM, SGLang y TokenSpeed.
- Modo de pensamiento con niveles de esfuerzo configurables (mencionado en la model card como "thinking" con niveles de effort).
- Soporte de tool calling y function calling: no se detalla explícitamente en la información disponible; la model card menciona herramientas oficiales integradas solo para el servicio Qwen Cloud.
- Idiomas soportados: no disponible.

## Casos de uso

- Atención al cliente automatizada: con 1 048 576 tokens de contexto nativo y atención lineal que reduce la caché KV, el modelo puede mantener conversaciones multi-turno muy largas con historial completo y documentación adjunta sin truncar.
- Agentes autónomos de largo horizonte: la model card lo posiciona para tareas de entrega sostenida; encaja en pipelines que ejecutan múltiples pasos con herramientas y requieren mantener estado durante horas.
- Generación de código en producción: con 3B parámetros activos y compatibilidad con vLLM y SGLang, puede servir en pipelines de CI/CD para revisión de código, generación de tests y parches con coste por token bajo.
- Desarrollo frontend y de videojuegos: el modelo declara capacidades específicas para entregables visuales y creativos, incluyendo frontend, 3D y game development con herramientas profesionales.
- Análisis de documentos e imágenes: al ser `image-text-to-text`, puede procesar capturas, diagramas o documentos escaneados junto con texto largo; la model card cita el benchmark ChartoGraphy con `min_pixels` de 4096×32×32.
- Despliegue local autoalojado: la arquitectura está diseñada para inferencia eficiente y la comunidad ya la usa en despliegue local; con 3B activos es viable en hardware de gama alta de consumo si se dispone de cuantización.
- Evaluación de flujos de trabajo profesionales: la model card menciona Work360 como benchmark propio para flujos industriales y profesionales, lo que sugiere uso en automatización de tareas de conocimiento.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados (`score.png`) pero no tabula los valores numéricos en el texto. Los benchmarks citados son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (fuente: Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark propio) y ChartoGraphy (con `min_pixels` de 4096×32×32). No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, 35B parámetros en BF16 requieren del orden de 70 GB solo de pesos, más caché KV; el repo ocupa 113,7 GB en precisión alta.
- GPU recomendadas: no disponible explícitamente. Por tamaño, caben en A100 80GB, H100 80GB o H200 en BF16; con cuantización a 8 bits o 4 bits podría reducirse a GPUs de 24-48 GB.
- GPU de consumo: no confirmado. Con 3B parámetros activos y cuantización agresiva es plausible en RTX 4090 (24 GB) o RTX 5090, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed (recomendados para producción y alto throughput). No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible. La model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (+20B n-gram, +2B MTP) | 3B | 1 048 576 | Apache 2.0 | Híbrido lineal + disperso, multimodal |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Flagship ultra-disperso de la serie Qwen4, orientado a agentes de largo horizonte |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Predecesor de la arquitectura Qwen4 citado en la model card |

No se dispone de datos de parámetros, contexto ni rendimiento de Qwen4-Max ni de Qwen3.8-Flash-Next en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta; como modelo generativo de 3B activos es esperable en tareas de conocimiento factual, pero no hay evaluación publicada en la información disponible.
- Limitaciones de contexto o idioma: el contexto es de 1 048 576 tokens, pero los idiomas soportados no están declarados, lo que impide confirmar cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no hay restricciones adicionales documentadas.
- Repositorio con 0 descargas y 0 likes: el artefacto no tiene tracción ni validación de la comunidad en el momento de la consulta, lo que supone un riesgo para producción.
- El ID del repositorio (`hop4ik/Qwen4-35B-A3B`) corresponde a un usuario distinto del autor oficial de la serie Qwen; conviene verificar la procedencia y la integridad de los pesos antes de desplegar.
- La model card recomienda usar el servicio gestionado Qwen Cloud para producción; el autoalojamiento requiere infraestructura y versiones recientes de los motores de inferencia.
- La actualización del MTP del 7 de diciembre de 2026 solo afecta a la velocidad de generación; no se han publicado métricas de mejora.
- El tamaño del repo (113,7 GB) y el recuento de parámetros del Hub (56,8B) exceden los 35B del LM, por lo que los requisitos de memoria deben calcularse sobre el total de pesos almacenados, no solo sobre los parámetros activos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hop4ik/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb (URL truncada en la información disponible)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
