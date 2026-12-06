# Mastreoe/Qwen4-35B-A3B-FP8

## Resumen

Qwen4-35B-A3B-FP8 es una versión cuantizada en FP8 del modelo multimodal Qwen4-35B-A3B, desarrollada por el usuario Mastreoe a partir de los pesos oficiales de Qwen. Se trata de un modelo de lenguaje causal con codificador de visión, construido sobre la arquitectura Qwen4, que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y una capa Mixture of Experts de 256 expertos con 8 enrutados más 1 compartido activados por token. El modelo base declara 35.000 millones de parámetros con 3.000 millones activos, más 20.000 millones de embeddings n-gram y 2.000 millones de MTP; el checkpoint cuantizado en safetensors suma 56.823.261.843 parámetros almacenados.

La relevancia de esta ficha radica en que la cuantización FP8 reduce el peso del repositorio a 60,2 GB y permite desplegar un modelo con ventana de contexto nativa de 1.048.576 tokens en infraestructura de una sola máquina con aceleradores modernos, manteniendo compatibilidad con Transformers, vLLM, SGLang y TokenSpeed. El modelo está orientado a cargas agénticas de largo horizonte, generación de código, desarrollo frontend, modelado 3D y flujos de trabajo profesionales con entrada de imagen y texto.

La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text. No obstante, el repositorio no incluye información sobre idiomas soportados ni una model card propia más allá del README heredado del modelo base, por lo que varios datos de despliegue y evaluación deben tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet (atención lineal) y Qwen Sparse Attention, MoE con 256 expertos, embeddings n-gram y MTP |
| Parametros totales | 35B en el modelo base (3B activos) + 20B de embeddings n-gram + 2B de MTP; 56.823.261.843 parámetros almacenados en el checkpoint FP8 |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | FP8 (esta versión); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), compatible con Transformers, vLLM, SGLang y TokenSpeed |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4, descrita en la model card como un híbrido de atención lineal y atención dispersa. El layout de 40 capas se organiza en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguidos de 1 × (Qwen Sparse Attention → MoE). Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048, el embedding de tokens es 248320 (con padding) y el embedding n-gram alcanza 10.000.000 de bigramas y trigramas en la capa 2.

La capa MoE contiene 256 expertos con dimensión intermedia 512, activando 8 enrutados más 1 compartido. Incorpora además un residual con compuerta de 4 ramas y rango de cuello de botella 256, y una capa MTP entrenada con múltiples pasos. El modelo base se entrena en dos fases, preentrenamiento y postentrenamiento, e incluye un codificador de visión. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO; tampoco se especifican los datos de la cuantización FP8 realizada por Mastreoe.

## Capacidades

- Generación de texto y razonamiento multimodal con entrada de imagen y texto.
- Generación de código, con especial énfasis declarado en desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas de múltiples pasos y entrega de resultados a lo largo del tiempo.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso en todos los niveles de esfuerzo, con niveles de esfuerzo claramente separados.
- Ventana de contexto de 1.048.576 tokens, adecuada para documentos extensos, repositorios completos y sesiones agénticas prolongadas.
- Soporte de tool calling y function calling a través de los frameworks de servicio compatibles (vLLM, SGLang, TokenSpeed) y de la API oficial de Qwen Cloud.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento con etiquetas think: la model card menciona niveles de esfuerzo de pensamiento, aunque no detalla el formato exacto de las etiquetas.

## Casos de uso

- Desarrollo frontend asistido: el modelo puede generar y revisar componentes de interfaz a partir de capturas o especificaciones visuales, gracias a su codificador de visión y a su contexto de un millón de tokens para mantener el estado de un proyecto completo.
- Modelado 3D y desarrollo de videojuegos: la model card destaca competencia en software profesional y herramientas creativas, por lo que encaja en pipelines que combinan código, assets y documentación técnica extensa.
- Agentes autónomos de largo horizonte: con 1.048.576 tokens de contexto y MTP para decodificación especulativa, puede sostener sesiones agénticas de múltiples pasos con historial completo sin truncamiento agresivo.
- Análisis de repositorios completos: la ventana nativa permite cargar un repositorio entero y realizar tareas de revisión, refactorización o auditoría de seguridad con el contexto íntegro.
- Procesamiento de documentos largos con imagen: informes, planos, capturas y PDF escaneados pueden procesarse junto con texto de referencia en una sola llamada, aprovechando el pipeline image-text-to-text.
- Automatización de flujos de trabajo profesionales: la model card menciona Work360 como benchmark interno de flujos industriales y profesionales, lo que sugiere uso en asistentes de productividad con herramientas integradas.
- Servicio de inferencia de alto rendimiento: la versión FP8 está pensada para desplegarse con vLLM, SGLang o TokenSpeed en producción, reduciendo el coste por token frente al modelo en precisión completa.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks (`score.png`) sin tabla de valores numéricos en el texto. Las referencias citadas son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy, pero no se proporcionan las cifras en la información disponible.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- El repositorio FP8 ocupa 60,2 GB, por lo que la inferencia requiere al menos ~61 GB de VRAM para cargar los pesos completos sin offloading.
- GPU recomendadas para carga completa: H100 80 GB, H200 141 GB, A100 80 GB o múltiples RTX 4090/5090 de 24-32 GB con tensor parallelism.
- En una única GPU de consumo (RTX 4090 de 24 GB) no cabe el checkpoint FP8 completo; sería necesario offloading a CPU o una cuantización adicional (por ejemplo, GGUF de 4 bits) no incluida en este repositorio.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card. No se menciona soporte explícito de llama.cpp u Ollama para esta versión FP8.
- Latencia y throughput: no disponibles. La model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.
- La arquitectura híbrida de atención lineal y dispersa reduce la huella de caché KV, lo que facilita el servicio con contextos de un millón de tokens en comparación con atención completa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (este) | 35B totales, 3B activos, 56,8B almacenados | 1.048.576 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | 35B totales, 3B activos | 1.048.576 | Apache 2.0 | Hugging Face (Qwen) |
| Qwen4-Max | no disponible | no disponible | no disponible | Qwen Cloud / blog oficial |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. La comparativa con modelos de otros fabricantes no está disponible.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-06), por lo que no hay evidencia de validación comunitaria de la cuantización FP8.
- No se documenta el proceso de cuantización ni se ofrecen métricas de degradación respecto al modelo base; la calidad FP8 puede diferir de la versión original.
- La model card no especifica idiomas soportados, sesgos conocidos ni tasas de alucinación.
- El contexto de 1.048.576 tokens es nativo según el modelo base, pero el rendimiento real en contextos extremos con FP8 no está verificado.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del modelo base Qwen4-35B-A3B por si imponen condiciones adicionales sobre uso comercial o atribución.
- El uso de la API oficial de Qwen Cloud implica costes y dependencia de un proveedor externo; la model card la promociona explícitamente.
- La arquitectura híbrida y el uso de embeddings n-gram de 10 millones de entradas pueden complicar la compatibilidad con frameworks distintos de los recomendados.
- No hay información sobre el tratamiento de datos personales en las imágenes de entrada ni sobre filtros de seguridad aplicados en el postentrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mastreoe/Qwen4-35B-A3B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud, modelo qwen4-35b-a3b: https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- SGLang: https://www.sglang.io/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
