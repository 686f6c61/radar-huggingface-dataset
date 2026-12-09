# FedericoFB/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantización en formato NVFP4 (FP4 de 4 bits con escalado por bloques) del modelo Qwen4-35B-A3B, desarrollado por el usuario FedericoFB y publicado en Hugging Face bajo licencia Apache 2.0. El modelo base pertenece a la familia Qwen4 de Alibaba, una arquitectura híbrida de atención lineal y atención dispersa diseñada para inferencia eficiente en secuencias largas, con una ventana de contexto nativa de 1.048.576 tokens. Esta versión cuantizada emplea la herramienta llm-compressor para reducir el peso de los pesos y facilitar el despliegue en hardware con soporte de FP4.

El modelo combina un transformer causal con codificador de visión, mezcla de expertos (MoE) con 256 expertos y 8 activados más uno compartido, y un mecanismo de embeddings n-gram de 10 millones de entradas que mejora la calidad sin coste computacional adicional. La arquitectura incluye 40 capas organizadas en bloques de Gated DeltaNet (atención lineal) y Qwen Sparse Attention, además de una capa MTP (multi-token prediction) para decodificación especulativa.

Esta ficha es relevante porque documenta una de las primeras cuantizaciones NVFP4 disponibles de un modelo Qwen4 de tamaño medio, orientada a despliegues de producción con vLLM, SGLang y TokenSpeed. El formato de 4 bits reduce el tamaño del repositorio a 64,8 GB y el número de parámetros almacenados a 56.823.261.843, aunque el modelo declara 35B de parámetros activos más 20B de embeddings n-gram y 2B de MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de visión, híbrido de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), MoE |
| Parametros totales | 35B (lenguaje) + 20B (embeddings n-gram) + 2B (MTP); 56.823.261.843 en safetensors |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | NVFP4 (FP4 de 4 bits con escalado por bloques), generado con llm-compressor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, NVFP4) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida de 40 capas con un patrón repetido de 10 bloques, cada uno compuesto por tres capas de Gated DeltaNet seguidas de una capa de Qwen Sparse Attention, todas con MoE. La dimensión oculta es 2048, el vocabulario de tokens es 248.320 (con padding) y el embedding n-gram contiene 10 millones de bigramas y trigramas inyectados en la capa 2. Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV con dimensión 256, presupuesto de 512 bloques o 2048 tokens, e indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida. La MoE tiene 256 expertos con dimensión intermedia 512, y el residual con compuerta tiene 4 ramas con rango de cuello de botella 256. La capa MTP se entrena con múltiples pasos para decodificación especulativa.

El modelo pasó por preentrenamiento y postentrenamiento, aunque la model card no detalla el número de tokens ni la composición del dataset. La model card menciona mejoras en eficiencia de tokens, separación de niveles de esfuerzo de razonamiento y capacidades agénticas de largo horizonte, pero no especifica si se usó RLHF, DPO u otras técnicas de alineamiento. La cuantización NVFP4 fue realizada por FedericoFB con llm-compressor y conserva la estructura compressed-tensors para su uso en motores de inferencia compatibles.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante codificador de visión.
- Generación de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Razonamiento agéntico de largo horizonte y tareas de múltiples pasos.
- Decodificación especulativa mediante la capa MTP entrenada con múltiples pasos.
- Embeddings n-gram para mejorar la calidad sin coste adicional de cómputo o memoria.
- Soporte de tool calling y function calling a través de la API oficial de Qwen Cloud y frameworks compatibles.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1.048.576 tokens, manteniendo el hilo de la conversación y recuperando información de interacciones previas sin truncar.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para generar, revisar y corregir código, con la ventaja de la cuantización NVFP4 para reducir costes de inferencia en GPUs con soporte FP4.
- Agentes autónomos de largo horizonte: la arquitectura está optimizada para tareas agénticas sostenidas, como automatización de flujos de trabajo profesionales o investigación multi-paso, con menor número de rondas de interacción y razonamiento más conciso.
- Análisis de documentos extensos con visión: al combinar codificador de visión y contexto de un millón de tokens, puede procesar informes, gráficos y tablas en una sola pasada, útil en auditoría, legal o finanzas.
- Desarrollo frontend y creativo: la model card destaca capacidades en frontend, 3D y videojuegos, por lo que puede usarse para generar componentes UI, scripts de escenas o prototipos interactivos.
- Despliegue self-hosted en local: la cuantización NVFP4 y el tamaño de 64,8 GB permiten servir el modelo en infraestructura propia con vLLM, SGLang o TokenSpeed, reduciendo la huella de memoria frente a los pesos originales.
- Procesamiento por lotes de texto e imagen: para pipelines de clasificación, resumen o extracción de información multimodal con alto throughput, aprovechando la eficiencia de la atención lineal en secuencias largas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card incluye una imagen con resultados (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores no están disponibles en formato texto y no se reproducen aquí para no inventar cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de una cuantización NVFP4 de 4 bits, el peso ronda los 64,8 GB en disco; se recomienda al menos 80 GB de VRAM para cargar el modelo completo con overhead de activaciones y caché KV.
- GPU recomendadas: NVIDIA H100 (80 GB), H200, B200 y GPUs con soporte nativo de FP4 (arquitectura Blackwell). Las A100 no tienen soporte FP4 nativo, por lo que requerirían conversión o no serían óptimas.
- Cabe en consumer GPU: no de forma completa; sería necesario dividir el modelo entre varias GPUs o usar cuantizaciones adicionales más agresivas no documentadas en esta ficha.
- Opciones de despliegue: vLLM, SGLang y TokenSpeed, según la model card; también es compatible con Hugging Face Transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (este) | 35B + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | safetensors NVFP4 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | safetensors | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Qwen Cloud / blog |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer diferencias de rendimiento entre estas variantes.

## Limitaciones y advertencias

- La cuantización NVFP4 puede degradar ligeramente la calidad frente a los pesos originales en BF16; no se han publicado evaluaciones de la pérdida de precisión en esta ficha.
- El soporte de FP4 está limitado a hardware NVIDIA Blackwell o posterior; en GPUs sin soporte nativo el rendimiento puede ser inferior o requerir fallback.
- El modelo tiene 56.823.261.843 parámetros almacenados, pero solo 3B activos; el consumo de memoria sigue siendo elevado por los embeddings n-gram y el codificador de visión.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; la model card no detalla cobertura lingüística.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen4-35B-A3B y de Qwen Cloud si se usa la API oficial.
- La model card no especifica datos de entrenamiento, alineamiento ni evaluación de seguridad, lo que limita la evaluación de riesgos para producción.
- El repositorio tiene 77 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/FedericoFB/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook SGLang Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- vLLM: https://vllm.ai/
- Recipe vLLM Qwen4-35B-A3B: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- Artificial Analysis: https://artificialanalysis.ai/
- Mercor APEX-Agents leaderboard: https://www.mercor.com/apex/apex-agents-leaderboard/
