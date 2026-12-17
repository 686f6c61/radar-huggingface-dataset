# Malikbahalorsquoi/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de vision, publicado por el usuario Malikbahalorsquoi en Hugging Face bajo licencia Apache 2.0. El modelo card lo presenta como parte de la serie abierta Qwen4, construida sobre la arquitectura Qwen4 que combina atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention) con mezcla de expertos (MoE). El modelo declara 35.000 millones de parametros totales con 3.000 millones activos por token, mas 20.000 millones de parametros en un modulo de embeddings de n-gramas y 2.000 millones en un modulo MTP (Multi-Token Prediction).

La propuesta central es la eficiencia en secuencias largas: la ventana de contexto nativa alcanza 1.048.576 tokens con una huella de cache reducida gracias a la atencion lineal. El modelo esta orientado a tareas agenticas de horizonte largo, generacion de codigo y flujos de trabajo profesionales que requieren multiples pasos de razonamiento. El repositorio ocupa 113,7 GB y los pesos totales reportados por los metadatos del Hub son 56.823.261.843 parametros.

Es relevante ahora porque representa un patron de diseno (MoE ultra-disperso con atencion hibrida) que permite servir modelos de gran capacidad efectiva con un coste de inferencia cercano al de un modelo de 3B activos, algo critico para despliegues autoalojados y para aplicaciones agenticas donde el consumo de cache y la latencia en contextos largos son el cuello de botella.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE, con codificador de vision |
| Parametros totales | 35B (mas 20B de embeddings de n-gramas y 2B de MTP; 56.823.261.843 segun metadatos del Hub) |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | no disponible (solo se confirman pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo sigue un diseno hibrido de 40 capas con un layout de 10 bloques de la forma `3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)`. La Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, dimension de RoPE 64 y una estructura de indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimension 128), con un presupuesto de 512 bloques o 2048 tokens.

La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados mas 1 compartido, con dimension intermedia de experto 512. La dimension oculta es 2048, el vocabulario y la salida LM tienen 248.320 entradas (con padding) y el modulo de embeddings de n-gramas aloja 10.000.000 de bigramas/trigramas en la capa 2. Existe tambien un Gated Residual con 4 ramas y rango de cuello de botella 256. El modulo MTP tiene 1 capa y se entreno con multiples pasos; segun la model card, se actualizo el 7 de diciembre de 2026 para mejorar la velocidad de generacion sin cambiar los pesos del modelo principal.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que el modelo paso por pre-entrenamiento y post-entrenamiento, pero no detalla los metodos.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con niveles de esfuerzo de pensamiento diferenciados segun la model card ("thinking is markedly more concise across all effort levels").
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con codificador de vision integrado.
- Generacion de codigo, incluido codigo para entregables visuales y creativos como desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de horizonte largo: la model card enfatiza tareas que requieren entrega sostenida a lo largo de muchos pasos.
- Soporte de tool calling y function calling implicito en el uso agentico descrito (la model card menciona "official built-in tools" en el servicio Qwen Cloud, no en los pesos).
- Capacidades multilingues: no disponible (los metadatos de idioma no estan publicados).
- Modo de pensamiento con niveles de esfuerzo separados.
- Compatibilidad con Transformers, vLLM, SGLang y TokenSpeed.

## Casos de uso

- Atencion al cliente automatizada: la ventana nativa de 1.048.576 tokens permite mantener historiales de conversacion muy largos y documentacion de producto en contexto sin truncar, con un coste de cache reducido gracias a la atencion lineal.
- Agentes autonomos de horizonte largo: el modelo esta disenado para tareas que requieren decenas o cientos de pasos (investigacion, automatizacion de flujos de trabajo) y la eficiencia en tokens reduce el numero de rondas de interaccion necesarias.
- Generacion de codigo en produccion: con 3B parametros activos y soporte en vLLM y SGLang, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y refactorizacion con latencia contenida.
- Analisis de documentos extensos con vision: al combinar codificador de vision y contexto de 1M tokens, es adecuado para procesar informes, contratos o expedientes con imagenes y tablas en una sola pasada.
- Desarrollo frontend y creativo asistido: la model card destaca rendimiento en frontend, 3D y videojuegos, por lo que encaja en asistentes de IDE o herramientas de generacion de UI.
- Despliegue autoalojado en infraestructura propia: la arquitectura MoE con 3B activos permite servir el modelo en GPUs de gama alta sin necesidad de un cluster enorme, algo relevante para organizaciones con requisitos de soberania de datos.
- Razonamiento sobre bases de codigo grandes: el contexto de 1M tokens permite incluir repositorios completos o multiples archivos en una misma consulta.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (`score.png`) pero no presenta los valores numericos en texto. Los benchmarks mencionados en las notas al pie son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA (fuente: Artificial Analysis), APEX-Agents v1.1 (fuente: leaderboard de Mercor), Work360 (benchmark interno) y ChartoGraphy.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa basada en el tamano del repo (113,7 GB en safetensors, con 56.823.261.843 parametros totales), la inferencia en precision completa requeriria del orden de 110-120 GB de VRAM; en cuantizacion de 8 bits rondaria los 55-60 GB y en 4 bits unos 30-35 GB. Estos calculos son estimaciones y no provienen de la model card.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, un despliegue en precision completa requeriria multiples A100/H100 de 80 GB; con cuantizacion podria caber en una unica GPU de 80 GB o en configuraciones multi-GPU consumer.
- Cabe en consumer GPU: no disponible de forma confirmada; con cuantizacion agresiva (4 bits) podria ser viable en GPUs de 48 GB o superiores, pero no hay datos oficiales.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed (mencionados explicitamente en la model card). No se menciona llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible. La model card afirma que la eficiencia y el throughput varian significativamente entre frameworks y recomienda usar las versiones mas recientes.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para construir una comparativa rigurosa con alternativas concretas. La model card menciona Qwen4-Max como el modelo insignia de la serie y Qwen3.8-Flash-Next como referencia historica de la comunidad, pero no aporta especificaciones numericas de esos modelos que permitan una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | Qwen Cloud / blog |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta sesgos.
- Riesgo de alucinacion: no se reporta evaluacion especifica; como modelo generativo de gran escala, existe riesgo inherente en tareas factuales.
- Limitaciones de contexto o idioma: el contexto nativo es de 1.048.576 tokens, pero no se documenta el rendimiento efectivo en el limite de la ventana. Los idiomas soportados no estan publicados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- El modelo es un artefacto publicado por un usuario de Hugging Face (Malikbahalorsquoi) con 0 descargas y 1 like en el momento de la consulta; la autoria real y la procedencia de los pesos no estan verificadas por la informacion proporcionada.
- Los metadatos del Hub reportan 56.823.261.843 parametros, mientras que la model card declara 35B totales mas 20B de n-gram embeddings y 2B de MTP; la discrepancia debe tenerse en cuenta al planificar recursos.
- El modulo MTP se actualizo el 7 de diciembre de 2026; conviene verificar la version de los pesos antes de desplegar en produccion.
- El rendimiento puede variar significativamente entre frameworks de inferencia segun la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/Malikbahalorsquoi/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Qwen4-35B-A3B Overview en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la informacion disponible)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
