# HoldenCheung/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado por HoldenCheung en Hugging Face bajo licencia Apache 2.0. Sigue la arquitectura Qwen4, que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) en un esquema híbrido, e incorpora un Mixture of Experts (MoE) de 256 expertos. El modelo declara 35.000 millones de parámetros con 3.000 millones activos, más 20.000 millones de embeddings n-gram y 2.000 millones de parámetros MTP (multi-token prediction). Los pesos en safetensors suman 56.823.261.843 parámetros reales.

El modelo está diseñado para inferencia eficiente en contextos muy largos: su ventana nativa es de 1.048.576 tokens, con una huella de caché reducida gracias a la atención lineal. Incorpora un codificador de visión, lo que le permite procesar imágenes además de texto. La model card lo orienta a tareas agénticas de larga duración, desarrollo de frontend, modelado 3D y flujos de trabajo profesionales.

Es relevante porque representa la generación Qwen4 en formato abierto, con soporte declarado para Transformers, vLLM, SGLang y TokenSpeed, y una licencia permisiva que facilita su uso comercial. No obstante, el repositorio no incluye resultados de benchmarks en formato numérico (solo una imagen) ni información sobre idiomas soportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido (Gated DeltaNet + Qwen Sparse Attention) con MoE y codificador de visión |
| Parámetros totales | 35B declarados (3B activos) + 20B embeddings n-gram + 2B MTP; 56.823.261.843 en safetensors |
| Parámetros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con codificador de visión. El layout oculto se organiza en 10 bloques, cada uno con 3 subcapas de Gated DeltaNet seguidas de 1 subcapa de Qwen Sparse Attention, todas intercaladas con capas MoE. La dimensión oculta es 2048, con 40 capas y un vocabulario de 248.320 tokens (padded). Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida; el presupuesto de atención dispersa es de 512 bloques o 2048 tokens.

El MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto 512. Incluye un gated residual con 4 ramas y rango de cuello de botella 256, además de embeddings n-gram (bigramas y trigramas en la capa 2) que mejoran la calidad sin coste adicional de cómputo. Dispone de una capa MTP entrenada con múltiples pasos, lo que habilita decodificación especulativa. La model card indica que el modelo pasó por preentrenamiento y postentrenamiento, pero no detalla el número de tokens, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en contextos de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante codificador de visión.
- Codificación en escenarios de frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales, según la model card.
- Capacidades agénticas de larga duración (long-horizon agentic), con soporte declarado para tareas sostenidas de múltiples pasos.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso por nivel de esfuerzo.
- Compatibilidad con tool calling y function calling a través de los frameworks de servicio recomendados (vLLM, SGLang, TokenSpeed).
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento con niveles de esfuerzo diferenciados, según la model card.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales muy largos gracias a su ventana de 1.048.576 tokens, manteniendo coherencia en sesiones extensas sin truncar contexto.
- Generación de código en producción: su soporte para tool calling y su integración con vLLM y SGLang permiten incorporarlo a pipelines de CI/CD para revisión de código, generación de tests y corrección automática.
- Desarrollo de frontend y prototipado visual: al aceptar entrada de imagen y texto, puede interpretar maquetas o capturas y generar código HTML/CSS/JS correspondiente.
- Agentes autónomos de larga duración: el contexto nativo de un millón de tokens y la eficiencia de caché de la atención lineal lo hacen adecuado para tareas que requieren mantener estado durante muchas iteraciones.
- Análisis de documentos extensos con imágenes: informes, planos o manuales técnicos que combinan texto e imágenes pueden procesarse en una sola pasada sin fragmentación.
- Asistencia en modelado 3D y videojuegos: la model card menciona mejoras en creatividad visual y uso de software profesional, aplicable a generación de scripts y assets en herramientas de modelado.
- Despliegue autoalojado en local: con 3B parámetros activos, la inferencia es viable en hardware de gama alta de consumo si se aplican cuantizaciones adecuadas, aunque el repositorio completo ocupa 113,7 GB.

## Benchmarks y rendimiento

La model card incluye únicamente una imagen de resultados (Qwen4-35B-A3B Benchmark Results) sin cifras numéricas en el texto. Los benchmarks citados son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy, pero no se proporcionan los valores.

No se han publicado resultados de benchmarks en formato numérico en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, con 35B parámetros declarados y pesos en bf16 el modelo completo requeriría del orden de 70 GB; en cuantización de 4 bits podría situarse en torno a 18-20 GB, aunque estas cifras no están confirmadas por el autor.
- GPU recomendadas: para servicio en producción con contexto largo, GPU de centro de datos como A100 80 GB, H100 80 GB o H200; para despliegue local, RTX 4090 (24 GB) o RTX 5090 podrían ser suficientes con cuantización agresiva, sin confirmación oficial.
- Cabe en GPU de consumo: probablemente sí con cuantización de 4 bits en GPUs de 24 GB o más, pero no hay datos oficiales.
- Opciones de despliegue: Transformers, vLLM, SGLang, TokenSpeed; también se menciona compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (+20B n-gram +2B MTP) | 3B | 1.048.576 | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos conocidos del modelo.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan medidas específicas de mitigación.
- Idiomas soportados no especificados; el rendimiento fuera del inglés o chino podría ser inferior.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de uso comercial de los componentes derivados y de los datasets de entrenamiento, no detallados.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-05), lo que sugiere que podría tratarse de una publicación reciente o no validada por la comunidad.
- El tamaño del repositorio (113,7 GB) implica requisitos de almacenamiento considerables y descargas lentas.
- No hay información sobre el proceso de postentrenamiento (RLHF/DPO) ni sobre la composición del dataset, lo que dificulta evaluar sesgos y robustez.
- La model card no incluye cifras numéricas de benchmarks, solo una imagen, lo que limita la comparación objetiva.

## Enlaces

- Hugging Face: https://huggingface.co/HoldenCheung/Qwen4-35B-A3B
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Overview del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
