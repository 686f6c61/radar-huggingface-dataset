# Gurinburu/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) con arquitectura de mezcla de expertos (MoE) y codificador de visión, publicado en el repositorio de Hugging Face `Gurinburu/Qwen4-35B-A3B` bajo licencia Apache 2.0. Según la model card, el modelo pertenece a la serie abierta Qwen4 y combina 35.000 millones de parámetros en el modelo de lenguaje con solo 3.000 millones activados por token, a los que se suman 20.000 millones de parámetros de embeddings n-gram y 2.000 millones de un módulo de predicción multi-token (MTP). Los metadatos del Hub registran 56.823.261.843 parámetros totales en los pesos y un tamaño de repositorio de 113,7 GB.

La propuesta técnica de Qwen4 se centra en la eficiencia en secuencias largas: la arquitectura alterna atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention), lo que reduce la huella de caché KV y permite una ventana de contexto nativa de 1.048.576 tokens. Además, incorpora embeddings de n-gram (bigramas y trigramas en la capa 2) para mejorar la calidad sin coste adicional de cómputo o memoria, y un módulo MTP de una capa entrenado en varios pasos para acelerar la decodificación.

El modelo está orientado a cargas de trabajo agénticas de largo horizonte, generación de código y entregables visuales (frontend, modelado 3D, desarrollo de videojuegos), y es compatible con Transformers, vLLM, SGLang y TokenSpeed. Su relevancia actual radica en que traslada a la serie abierta las técnicas de la arquitectura Qwen4 empleadas en el modelo insignia Qwen4-Max, con un coste de inferencia muy inferior gracias a su dispersión extrema (3B activos).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión |
| Parámetros totales | 35B en el LM + 20B de embeddings n-gram + 2B de MTP (56.823.261.843 en los pesos del Hub) |
| Parámetros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo de lenguaje tiene 40 capas organizadas en un patrón de 10 bloques, cada uno compuesto por 3 subbloques de (Gated DeltaNet → MoE) seguidos de 1 subbloque de (Qwen Sparse Attention → MoE). La dimensión oculta es 2048 y el vocabulario (embedding y salida LM) es de 248.320 entradas con padding. Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas de query y 2 de KV, dimensión de cabeza 256, dimensión de RoPE de 64 y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida (dimensión 128), con un presupuesto de 512 bloques o 2048 tokens.

La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto de 512. El modelo incluye además un Gated Residual de 4 ramas con rango de cuello de botella 256, y un módulo MTP de 1 capa entrenado con múltiples pasos. Los embeddings n-gram son 10.000.000 de bigramas y trigramas aplicados en la capa 2. El entrenamiento comprende fases de pre-entrenamiento y post-entrenamiento; la model card no detalla el número de tokens, la composición del dataset ni si se emplearon RLHF o DPO. La actualización del 7 de diciembre de 2026 modificó únicamente el módulo MTP para mejorar la velocidad de generación, sin cambiar los pesos principales.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" con distintos niveles de esfuerzo, según la model card claramente separados y más concisos que en versiones anteriores.
- Comprensión de imagen y texto (pipeline `image-text-to-text`), incluyendo gráficos y diagramas (el benchmark ChartoGraphy se evalúa con `min_pixels` de 4096×32×32).
- Generación de código, con énfasis declarado en frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas multi-paso y uso de herramientas (se evalúa en Terminal Bench 4.1, APEX-Agents v1.1 y AutomationBench-AA).
- Eficiencia de tokens: menos rondas de interacción y razonamiento más breve por ronda.
- Contexto extenso nativo de 1M tokens con caché KV reducida gracias a la atención lineal.
- Compatibilidad con motores de servicio de producción (vLLM, SGLang, TokenSpeed, Transformers) y con endpoints compatibles.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Agentes autónomos de largo horizonte: el modelo puede mantener tareas de múltiples pasos durante horas o días gracias a la ventana de 1M tokens y a su entrenamiento específico para flujos de trabajo profesionales (evaluado en APEX-Agents y Work360).
- Automatización de terminal y operaciones: con Terminal Bench 4.1 como referencia, es adecuado para agentes que ejecutan comandos, depuran entornos y resuelven incidencias en pipelines de CI/CD.
- Desarrollo frontend y de videojuegos: la model card destaca su rendimiento en entregables visuales y creativos con software profesional, lo que lo hace apto para generar y refactorizar código de interfaz y lógica de juego.
- Análisis de documentos e imágenes extensos: la combinación de contexto de 1M tokens y codificador de visión permite procesar informes, gráficos y diagramas en una sola pasada sin troceado.
- Asistentes de conocimiento profesional: los benchmarks Work360 y AA-Briefcase apuntan a tareas de conocimiento sectorial (legal, financiero, industrial) donde se requiere coherencia a lo largo de sesiones largas.
- Servicio de alto rendimiento en producción: con solo 3B parámetros activos y soporte en vLLM, SGLang y TokenSpeed, es viable para despliegues con muchos usuarios concurrentes y coste por token reducido.
- Razonamiento con imagen y texto en aplicaciones de accesibilidad o documentación técnica: descripción de capturas, extracción de datos de gráficos y generación de explicaciones a partir de diagramas.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en la información proporcionada, ya que solo se enlaza la imagen `score.png`. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, los pesos en safetensors ocupan 113,7 GB en precisión completa; con cuantización a 8 bits o 4 bits el requisito se reduciría aproximadamente a la mitad o a un cuarto, pero no se han publicado cifras oficiales.
- GPU recomendadas: no disponible. Por el tamaño de los pesos, el despliegue en precisión nativa requiere GPUs de centro de datos (A100/H100 con 80 GB o configuraciones multi-GPU); no se confirma en la información.
- ¿Cabe en GPU de consumo? No disponible; con 56,8B parámetros totales no es esperable que quepa en GPUs de consumo sin cuantización agresiva.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed (recomendados para producción y alto throughput). La model card no menciona llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible. La model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B LM + 20B n-gram + 2B MTP | 3B | 1.048.576 | Apache 2.0 | Hugging Face (`Gurinburu/Qwen4-35B-A3B`) |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Blog de Qwen (modelo insignia de la serie) |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Comunidad (referenciado en la model card) |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto, rendimiento o licencia de Qwen4-Max y Qwen3.8-Flash-Next frente a Qwen4-35B-A3B; la model card solo los menciona como parte de la familia Qwen4.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta en la model card; como en cualquier LLM, debe validarse la salida en tareas críticas.
- Idiomas soportados: no disponible; no se puede confirmar el grado de cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- El repositorio pertenece al usuario `Gurinburu` y no a la organización oficial de Qwen; la model card describe el modelo como parte de la serie Qwen4, pero la procedencia oficial de los pesos no está verificada en la información proporcionada.
- Los resultados de benchmarks solo están disponibles como imagen, sin valores numéricos verificables.
- El módulo MTP se actualizó el 7 de diciembre de 2026; conviene usar versiones recientes de los frameworks de inferencia para aprovechar la mejora de velocidad.
- El despliegue en precisión nativa requiere 113,7 GB de pesos, lo que exige infraestructura de centro de datos o cuantización.
- La model card recomienda el servicio gestionado Qwen Cloud para producción; no se detallan las diferencias funcionales entre la versión local y la servida por API.

## Enlaces

- Hugging Face: https://huggingface.co/Gurinburu/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb
- Artificial Analysis (fuente de benchmarks citados): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
