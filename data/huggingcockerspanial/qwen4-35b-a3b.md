# Huggingcockerspanial/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) de tipo Mixture-of-Experts (MoE) desarrollado dentro de la familia Qwen4 y publicado en el Hub bajo el perfil `Huggingcockerspanial`. Combina un codificador de visión con un backbone de 35.000 millones de parámetros totales de los cuales solo 3.000 millones se activan por token, lo que lo sitúa en la categoría de modelos de razonamiento eficientes para despliegue local y autoalojado. El repositorio ocupa 113,7 GB e incluye pesos en formato safetensors compatibles con Transformers, vLLM, SGLang y TokenSpeed.

La arquitectura Qwen4 introduce un híbrido de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention) con un presupuesto de 512 bloques o 2048 tokens, lo que reduce drásticamente la huella de caché KV y permite una ventana de contexto nativa de 1.048.576 tokens. Además incorpora embeddings de n-gramas (10 millones de bigramas y trigramas en la capa 2) y un módulo de predicción multi-token (MTP) de una capa entrenado con múltiples pasos para acelerar la decodificación.

El modelo está orientado a tareas agénticas de largo horizonte, generación de código, desarrollo frontend y flujos de trabajo profesionales sostenidos. Su licencia Apache 2.0 y su稀疏idad (3B activos) lo hacen relevante para quien busca capacidades de frontera con coste de inferencia contenido, aunque el repositorio procede de un perfil de la comunidad y no del canal oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión |
| Parametros totales | 35B (más 20B de embeddings n-grama y 2B de MTP; 56.823.261.843 en metadatos del Hub) |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | no disponible (solo se indica compatibilidad con safetensors; no se listan cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); compatible con vLLM, SGLang y TokenSpeed |

## Arquitectura y entrenamiento

El layout oculto se organiza en 10 bloques repetidos de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`, con 40 capas en total y dimensión oculta de 2048. Gated DeltaNet emplea 32 cabezas lineales para V y 16 para QK con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave/valor con dimensión 256, RoPE de dimensión 64 y un indexador MQA (4 cabezas de consulta, 1 cabeza de clave compartida, dimensión 128) con presupuesto de 512 bloques o 2048 tokens. El MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de 512 por experto. Se añade un residual con puerta de 4 ramas y rango de cuello de botella 256.

El vocabulario de tokens es de 248.320 (con padding), el mismo tamaño que la salida del LM. Los embeddings n-grama aportan 10 millones de entradas (bigramas y trigramas) en la capa 2, lo que mejora la calidad sin coste adicional de cómputo ni memoria de acelerador. El módulo MTP tiene 1 capa y se entrenó con múltiples pasos; según la model card, se actualizó el 7 de diciembre de 2026 para mejorar la velocidad de generación sin cambiar los pesos principales. El entrenamiento cubre pre-entrenamiento y post-entrenamiento, pero la model card no detalla el número de tokens, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de largo horizonte con ventana de 1M de tokens.
- Comprensión de imagen y texto (pipeline `image-text-to-text`), con codificador de visión integrado.
- Generación de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Razonamiento matemático y tareas de conocimiento profesional (la model card cita benchmarks de flujos industriales como Work360).
- Capacidades agénticas multi-paso y uso sostenido de herramientas en tareas largas.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso en todos los niveles de esfuerzo.
- Modo de pensamiento con niveles de esfuerzo diferenciados (según la model card, "thinking" más conciso y niveles mejor separados).
- Compatibilidad con tool calling y function calling a través de los frameworks de servicio (vLLM, SGLang, TokenSpeed) y de la API oficial Qwen Cloud.
- Multilingüismo: no se especifican idiomas soportados en la información disponible.

## Casos de uso

- Atención al cliente automatizada: con 1.048.576 tokens de contexto nativo, el modelo puede mantener conversaciones multi-turno con historial extenso y documentación de producto adjunta sin truncar, reduciendo la necesidad de resúmenes intermedios.
- Agentes de automatización de flujos de trabajo: su entrenamiento orientado a tareas de largo horizonte y su modo de razonamiento multi-paso permiten encadenar llamadas a herramientas durante sesiones prolongadas, por ejemplo en gestión de incidencias o aprobaciones.
- Generación de código en producción: el soporte de tool calling y la compatibilidad con vLLM/SGLang permiten integrarlo en pipelines de CI/CD para revisión de código, generación de tests o corrección automática de errores.
- Desarrollo frontend y creativo asistido: la combinación de visión y generación de código facilita tareas como convertir capturas de diseño en componentes HTML/CSS o generar prototipos de interfaces.
- Análisis de documentos extensos con imagen: al aceptar entrada image-text-to-text y contexto de 1M, puede procesar informes, facturas o manuales con figuras y tablas en una sola pasada.
- Asistente de conocimiento profesional: los benchmarks de flujos industriales (Work360) y el enfoque en productividad sugieren su uso en tareas de soporte a conocimiento especializado con recuperación aumentada.
- Despliegue local autoalojado: con solo 3B parámetros activos, es viable en infraestructura propia para equipos que necesitan privacidad de datos y no quieren depender de la API en la nube.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (`score.png`) y cita fuentes externas, pero no transcribe las cifras en texto. Los benchmarks mencionados son:

| Benchmark | Fuente citada | Resultado |
|---|---|---|
| Terminal Bench 4.1 | Artificial Analysis | no disponible en texto |
| FrontierCode-AA 2.0 | Artificial Analysis | no disponible en texto |
| AA-Briefcase v1.1 | Artificial Analysis | no disponible en texto |
| AutomationBench-AA | Artificial Analysis | no disponible en texto |
| APEX-Agents v1.1 | Leaderboard de Mercor | no disponible en texto |
| Work360 | Benchmark interno | no disponible en texto |
| ChartoGraphy | Interno (min_pixels 4096×32×32) | no disponible en texto |

No se han publicado resultados numéricos de benchmarks en texto en la información disponible; las cifras solo aparecen en la imagen enlazada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo MoE de 35B totales con 3B activos requiere cargar todos los pesos (el repo pesa 113,7 GB en safetensors, probablemente en BF16/FP16 con embeddings n-grama incluidos), por lo que la VRAM mínima para pesos completos ronda los 70-115 GB según precisión; no se confirma en la model card.
- GPU recomendadas: no disponibles explícitamente. Por tamaño de pesos, encajan GPU de centro de datos como A100 80GB, H100 80GB o H200; el despliegue en consumer GPU exigiría cuantización agresiva no documentada.
- Cabe en consumer GPU: no disponible; con 113,7 GB de repo en precisión original, no cabe en una RTX 4090 (24 GB) sin cuantización, y no se listan cuantizaciones publicadas.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed (recomendados para producción y alto throughput); también se menciona la API gestionada Qwen Cloud bajo el nombre `qwen4-35b-a3b`.
- Latencia y throughput estimados: no disponibles. La model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B / 3B (+20B n-grama, +2B MTP) | 1.048.576 | Apache 2.0 | Hub (perfil comunitario) | Híbrido lineal + sparse attention, multimodal |
| Qwen4-Max | no disponible | no disponible | no disponible | Blog oficial Qwen | Flagship ultra-sparse para aplicaciones agénticas de largo horizonte |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Comunidad | Modelo previo de la familia citado en la model card |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas de otros fabricantes; la información proporcionada solo menciona modelos de la propia familia Qwen.

## Limitaciones y advertencias

- El repositorio pertenece a un perfil de la comunidad (`Huggingcockerspanial`) y no al canal oficial de Qwen; conviene verificar la procedencia y la integridad de los pesos antes de usarlos en producción.
- Riesgo de alucinación: no se documenta en la model card, pero es inherente a los modelos de lenguaje; el modo de razonamiento y el uso de herramientas pueden mitigarlo parcialmente.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe más allá de lo que indique la evaluación empírica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- El tamaño del repo (113,7 GB) implica requisitos de almacenamiento y ancho de banda considerables para descarga y despliegue.
- La cuantización no está documentada; el despliegue en hardware limitado requerirá trabajo adicional de conversión (por ejemplo, a GGUF) no cubierto por la información disponible.
- Los benchmarks solo están en formato imagen; no se pueden citar cifras verificables en texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Huggingcockerspanial/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (API oficial): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb (enlace truncado en la model card)
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
