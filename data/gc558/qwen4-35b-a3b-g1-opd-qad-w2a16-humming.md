# gc558/Qwen4-35B-A3B-G1-OPD-QAD-W2A16-Humming

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de vision, desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token, mas 20.000 millones de parametros en embeddings n-gram y 2.000 millones en un modulo MTP (multi-token prediction). La arquitectura hibrida combina atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention) para ofrecer una ventana de contexto nativa de 1.048.576 tokens con una huella de cache reducida.

El modelo esta disenado para aplicaciones agenticas de largo horizonte, con enfasis en eficiencia de tokens, tareas de conocimiento profesional y generacion de codigo para entregables visuales y creativos (frontend, modelado 3D, desarrollo de videojuegos). Esta variante concreta, publicada por el usuario gc558, es una cuantizacion W2A16 con el esquema Humming, orientada a despliegue local con un tamano de repositorio de 59,3 GB.

La relevancia de este lanzamiento radica en que la serie abierta Qwen4 traslada tecnicas de la arquitectura del modelo insignia Qwen4-Max a un modelo de 35B con licencia Apache 2.0, permitiendo despliegue self-hosted con contexto de un millon de tokens y soporte multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido con vision encoder: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE |
| Parametros totales | 35B (3B activados) + 20B n-gram embedding + 2B MTP; 26.624.273.043 parametros en pesos del Hub |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | W2A16 (pesos 2 bits, activaciones 16 bits) con esquema Humming |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

La arquitectura se organiza en 40 capas con un layout de 10 repeticiones de (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)). Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV con dimension 256, RoPE de 64 dimensiones y un indexador MQA (4 cabezas de consulta, 1 cabeza de clave compartida) con presupuesto de 512 bloques o 2048 tokens. El MoE tiene 256 expertos con dimension intermedia 512, activando 8 enrutados y 1 compartido. La dimension oculta es 2048, con embedding de tokens de 248.320 (con padding) y embedding n-gram de 10.000.000 (bigramas/trigramas en la capa 2). Incluye un residual con compuerta de 4 ramas y rango de cuello de botella 256, y una capa MTP entrenada con multiples pasos.

El modelo ha pasado por pre-entrenamiento y post-entrenamiento. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO. Las innovaciones tecnicas destacadas son la combinacion de atencion lineal y dispersa para reducir la cache en secuencias largas, los embeddings n-gram para mejorar calidad sin coste adicional de computo o memoria, y la prediccion multi-token (MTP) para decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento en tareas de conocimiento profesional.
- Comprension de imagenes (pipeline image-text-to-text con vision encoder).
- Generacion de codigo, con enfasis en frontend, modelado 3D y desarrollo de videojuegos.
- Capacidades agenticas de largo horizonte con razonamiento multi-paso.
- Eficiencia de tokens mejorada: menos rondas de interaccion y pensamiento mas conciso por nivel de esfuerzo.
- Ventana de contexto de 1.048.576 tokens para tareas de secuencias muy largas.
- Compatibilidad con motores de inferencia de produccion (vLLM, SGLang, TokenSpeed) y con la API oficial Qwen Cloud bajo el nombre `qwen4-35b-a3b`.
- Niveles de esfuerzo de razonamiento diferenciados (segun la model card, "effort levels").

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno extensas y mantener contexto de hasta un millon de tokens, lo que permite conservar historiales completos o documentacion de producto sin truncar.
- Asistentes agenticos de conocimiento profesional: con capacidad de razonamiento multi-paso y eficiencia de tokens, resulta adecuado para flujos de trabajo que requieren varias rondas de interaccion con coste controlado.
- Generacion de codigo frontend y creativo: el modelo esta optimizado para entregables visuales y herramientas profesionales, por lo que puede integrarse en pipelines que generen interfaces, escenas 3D o logica de videojuegos.
- Analisis de documentos e imagenes extensos: el pipeline image-text-to-text y el contexto de 1M tokens permiten procesar informes, capturas o diagramas junto con texto largo en una sola pasada.
- Despliegue self-hosted en entornos con GPU limitada: la cuantizacion W2A16 reduce el peso a 59,3 GB, y los 3B parametros activos por token reducen el coste de inferencia frente a modelos densos de tamano comparable.
- Automatizacion de tareas de largo horizonte: con MTP y atencion dispersa, el modelo puede servir en agentes que ejecutan tareas sostenidas con menor latencia y menor huella de cache.
- Servicio via API gestionada: para equipos que no quieren mantener infraestructura, Qwen Cloud ofrece el modelo bajo el nombre `qwen4-35b-a3b` con herramientas integradas.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numericos no estan disponibles en el texto proporcionado. No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 59,3 GB en cuantizacion W2A16; se requiere al menos esa cantidad de memoria mas overhead de cache y activaciones, por lo que se recomienda un entorno con 64-80 GB de VRAM.
- GPU recomendadas: A100 80GB, H100 80GB o GPUs con 64 GB o mas para despliegue completo en una sola tarjeta.
- Cabe en consumer GPU: no de forma completa en GPUs de 24 GB; seria necesario repartir el modelo entre varias GPUs o usar cuantizaciones adicionales no documentadas.
- Opciones de despliegue: transformers, vLLM, SGLang y TokenSpeed (recomendados para produccion y alto throughput).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La arquitectura MoE con 3B activos y la atencion lineal/dispersa reducen el coste frente a modelos densos, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (esta variante) | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face (gc558), Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | Qwen (insignia, cerrado) |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Qwen (referencia en model card) |

No se dispone de datos numericos de rendimiento ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a los datos estructurales disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; los modelos de lenguaje suelen heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: no se documenta en la model card; debe evaluarse en el caso de uso concreto.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; revisar obligaciones de distribucion de avisos.
- Cuantizacion W2A16: la reduccion a 2 bits en pesos puede degradar la calidad frente a los pesos originales en precision completa; no se aportan metricas de degradacion.
- Variante de terceros: esta ficha corresponde a una cuantizacion publicada por el usuario gc558, no al lanzamiento oficial de Qwen; la fidelidad respecto al modelo original no esta verificada.
- Contexto de 1M tokens: aunque es nativo, el rendimiento real en secuencias extremas depende del motor de inferencia y de la configuracion de atencion dispersa.
- Modelo multimodal: el comportamiento en imagenes puede variar segun la resolucion y el preprocesado (la model card menciona min_pixels para ChartoGraphy).

## Enlaces

- Hugging Face: https://huggingface.co/gc558/Qwen4-35B-A3B-G1-OPD-QAD-W2A16-Humming
- Qwen Cloud (modelo `qwen4-35b-a3b`): https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang cookbook Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- vLLM: https://vllm.ai/
- Artificial Analysis (fuente de benchmarks citados): https://artificialanalysis.ai/
- Mercor APEX-Agents leaderboard: https://www.mercor.com/apex/apex-agents-leaderboard/
