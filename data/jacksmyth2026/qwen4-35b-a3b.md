# JackSmyth2026/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado bajo el identificador JackSmyth2026/Qwen4-35B-A3B en Hugging Face, presumiblemente una redistribución comunitaria de los pesos abiertos de la familia Qwen4 de Alibaba. Combina un transformer híbrido con mezcla de expertos (MoE) muy dispersa: 35B parámetros en el modelo principal con solo 3B activados por token, a los que se suman 20B de embeddings n-gram y 2B de un módulo de predicción multi-token (MTP). La cifra real de safetensors (56.823.261.843 parámetros) es coherente con esa suma.

La arquitectura apuesta por eficiencia en secuencias largas: alterna capas de Gated DeltaNet (atención lineal) con capas de Qwen Sparse Attention, lo que reduce drásticamente la huella de caché KV y permite una ventana de contexto nativa de 1.048.576 tokens. Incluye además un codificador de visión, por lo que cubre tareas image-text-to-text, y está orientado explícitamente a flujos agénticos de horizonte largo y a trabajo de conocimiento profesional (código, frontend, modelado 3D, videojuegos).

Es relevante ahora porque representa la generación más reciente de modelos abiertos con contexto de un millón de tokens y activación ultra-dispersa, lo que abarata la inferencia frente a densos de tamaño comparable. La licencia Apache 2.0 facilita su uso comercial, si bien el repositorio concreto presenta cero descargas y cero likes, y no incluye información de idiomas en sus metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, con MoE y codificador de visión |
| Parametros totales | 56.823.261.843 (35B LM + 20B embeddings n-gram + 2B MTP, según model card) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible (no se detallan en la información proporcionada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

El modelo sigue un layout de 40 capas organizado en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE). La dimensión oculta es 2048; Gated DeltaNet usa 32 cabezas lineales para V y 16 para QK con dimensión de cabeza 128, mientras que Qwen Sparse Attention emplea 16 cabezas de consulta y 2 de clave-valor con dimensión 256, RoPE de 64 dimensiones y un indexador MQA (4 cabezas de query, 1 de key compartida, dimensión 128) con presupuesto de 512 bloques o 2048 tokens. El MoE cuenta con 256 expertos de dimensión intermedia 512, activando 8 enrutados más 1 compartido. Se añade un residual con puerta de 4 ramas y rango de cuello de botella 256.

La innovación clave es la combinación de atención lineal y atención dispersa, que reduce el coste de caché y acelera la inferencia en contexto largo, complementada con embeddings n-gram (10 millones de bigramas/trigramas en la capa 2) que mejoran la calidad sin coste adicional de cómputo o memoria. El módulo MTP de una capa, entrenado con múltiples pasos, habilita decodificación especulativa para aumentar el throughput. La model card indica que se entrenó en dos fases (pre-entrenamiento y post-entrenamiento) y menciona niveles de esfuerzo de razonamiento diferenciados, pero no detalla el volumen de tokens, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo (thinking) claramente separados y más concisos que en generaciones previas.
- Comprensión de imágenes mediante codificador de visión (pipeline image-text-to-text).
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de horizonte largo: ejecución sostenida de tareas multipaso y uso de herramientas.
- Integración con herramientas oficiales a través de la API de Qwen Cloud y soporte de function calling en despliegues propios.
- Eficiencia de tokens mejorada: menos rondas de interacción por tarea.
- Capacidades multilingües: no disponibles en los metadatos del repositorio.
- Decodificación especulativa vía MTP para acelerar la generación.

## Casos de uso

- Análisis de repositorios completos: con 1M de tokens de contexto puede ingerir bases de código enteras y responder preguntas transversales sin trocear, algo inviable en modelos de 32k-128k.
- Agentes de automatización de oficina: ejecución de flujos multipaso (leer correo, consultar CRM, redactar respuesta) apoyándose en tool calling y en su resistencia a tareas largas.
- Desarrollo frontend asistido: generación de componentes y maquetación a partir de capturas o mockups gracias al codificador de visión y a su especialización declarada en entregables visuales.
- Atención al cliente con historial extenso: conversaciones multi-turno con contexto de cientos de miles de tokens que evitan perder información temprana del cliente.
- Procesamiento de documentación técnica y contractual: resumen y extracción de cláusulas sobre manuales o expedientes de cientos de páginas en una sola pasada.
- Evaluación automatizada de calidad de código en CI/CD: revisión de diffs y detección de regresiones integrada en pipelines mediante vLLM o SGLang.
- Asistentes de investigación sobre literatura científica: carga de múltiples papers y síntesis comparativa con citas cruzadas dentro de la misma ventana.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en formato texto en la información proporcionada. No se han podido extraer cifras verificables, por lo que no se presentan datos cuantitativos.

## Requisitos de hardware

- VRAM estimada: los pesos en safetensors ocupan 113,7 GB en el repositorio; en bf16 se requiere aproximadamente 114 GB solo para pesos, más caché KV (reducida por la atención lineal y dispersa) y activaciones.
- Cuantización: no se detallan formatos oficiales; a 8 bits el modelo rondaría 57 GB y a 4 bits unos 28-30 GB, aunque estas cifras son estimaciones y no están confirmadas por el autor.
- GPU recomendadas: para bf16, múltiples A100 80GB o H100 80GB (2-4 unidades); para cuantización agresiva, una RTX 4090 de 24 GB podría ser insuficiente por los 20B de embeddings n-gram, que no se reducen con la cuantización del MoE.
- Consumer GPU: poco probable en configuración completa; viable solo con cuantización extrema y posible offload a RAM/CPU.
- Despliegue: Transformers, vLLM, SGLang y TokenSpeed según la model card; llama.cpp y Ollama no se mencionan.
- Latencia y throughput: no disponibles; la model card afirma mejoras por MTP y atención híbrida, sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B LM (+20B n-gram, +2B MTP) | 3B | 1.048.576 | Apache 2.0 | Híbrido lineal+disperso, visión |
| Qwen3-30B-A3B (generación previa) | 30B | 3B | 32k-128k (típico) | Apache 2.0 | Sin contexto de 1M ni visión híbrida |
| Qwen4-Max | Ultra-disperso (no disponible) | no disponible | no disponible | no disponible | Flagship cerrado de la serie |

No se dispone de datos de benchmarks comparativos verificables en la información proporcionada para establecer diferencias de rendimiento.

## Limitaciones y advertencias

- Repositorio comunitario con cero descargas y cero likes: no hay validación externa de que los pesos coincidan con los oficiales de Qwen.
- No se especifican idiomas soportados en los metadatos, lo que impide garantizar calidad multilingüe.
- Riesgo de alucinación inherente a los modelos generativos, agravado en contextos de 1M de tokens donde la recuperación de información distante puede degradarse.
- Sesgos no documentados: la model card no incluye sección de sesgos ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar que la redistribución comunitaria respete los términos originales del autor.
- El tamaño efectivo (113,7 GB) y los 20B de embeddings n-gram complican el despliegue en hardware de consumo y en entornos con VRAM limitada.
- El módulo MTP se actualizó el 2026/12/07; versiones anteriores pueden presentar velocidades de generación distintas.
- No hay información sobre cuantizaciones oficiales ni sobre el proceso de post-entrenamiento (RLHF/DPO), lo que limita la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/JackSmyth2026/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
