# dreamcun/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) de tipo Mixture of Experts (MoE) desarrollado por Qwen. Combina un modelo de lenguaje de 35.000 millones de parámetros totales con 3.000 millones activos por token, a los que se suman 20.000 millones de parámetros de n-gram embeddings y 2.000 millones en un módulo de Multi-Token Prediction (MTP). El repositorio `dreamcun/Qwen4-35B-A3B` es una réplica comunitaria de los pesos oficiales en formato Transformers.

Su relevancia radica en la arquitectura híbrida de atención: alterna capas de Gated DeltaNet (atención lineal) con capas de Qwen Sparse Attention, lo que reduce drásticamente la huella de caché KV y permite una ventana de contexto nativa de 1.048.576 tokens. Está orientado a aplicaciones agénticas de largo horizonte, eficiencia de tokens y tareas de conocimiento profesional, además de visión por imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), más codificador de visión |
| Parametros totales | 35B en el LM + 20B de n-gram embedding + 2B de MTP (56.823.261.843 en metadatos del Hub) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); compatible con vLLM, SGLang y TokenSpeed |

## Arquitectura y entrenamiento

El modelo tiene 40 capas con disposición `10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE))`, dimensión oculta de 2048 y vocabulario de 248.320 tokens (con padding). La Gated DeltaNet usa 32 cabezas lineales para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas de consulta y 2 de clave/valor, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de consulta y 1 de clave compartida (dimensión 128), con un presupuesto de 512 bloques o 2048 tokens.

El bloque MoE cuenta con 256 expertos, activando 8 enrutados más 1 compartido, con dimensión intermedia de 512. Incluye un residuo con puerta de 4 ramas y rango de cuello de botella 256, y un módulo MTP de 1 capa entrenado con múltiples pasos (actualizado el 2026/12/07 para mejorar la velocidad de generación sin cambiar los pesos principales). Los n-gram embeddings (bigramas y trigramas en la capa 2, hasta 10 millones de entradas) mejoran la calidad sin coste adicional de cómputo ni memoria. El entrenamiento comprende fases de pre-entrenamiento y post-entrenamiento; no se detallan el número de tokens, la composición del dataset ni si se usó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en tareas de conocimiento profesional.
- Comprensión de imagen y texto (pipeline `image-text-to-text`) mediante codificador de visión.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas y entregables de varias rondas.
- Programación orientada a entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Eficiencia de tokens: menos rondas de interacción y razonamiento más conciso por nivel de esfuerzo.
- Contexto extremadamente largo (1M tokens) apto para documentos masivos y sesiones persistentes.
- Compatibilidad con tool calling y function calling a través de la API oficial Qwen Cloud (herramientas integradas); no se detalla la interfaz exacta en los pesos abiertos.
- Modo de razonamiento con niveles de esfuerzo separados (la model card menciona niveles de *thinking*, sin especificar etiquetas concretas).
- Idiomas: no disponible.

## Casos de uso

- Atención al cliente automatizada: gestionar conversaciones multi-turno con historial extenso gracias a la ventana de 1.048.576 tokens, sin truncar el contexto de cliente.
- Análisis de repositorios y documentación técnica: ingerir bases de código o manuales completos de cientos de miles de tokens y responder consultas con trazabilidad.
- Desarrollo frontend asistido: generar componentes y maquetación a partir de capturas de pantalla, aprovechando el codificador de visión y la capacidad de programación visual.
- Agentes de automatización de flujos de trabajo: ejecutar tareas multi-paso con tool calling en pipelines de negocio (facturación, informes, extracción de datos) gracias a las capacidades agénticas mejoradas.
- Procesamiento de documentos escaneados: extraer y resumir información de PDFs e imágenes en un único prompt largo, sin dividir el documento.
- Modelado 3D y prototipado de juegos: asistir en la generación de scripts y assets en herramientas profesionales, un caso destacado por la model card.
- Despliegue local en servidores propios: al activar solo 3B parámetros por token, es viable en infraestructura moderada con vLLM, SGLang o TokenSpeed.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero los valores numéricos no están en la información proporcionada. Los benchmarks mencionados son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA (fuente: Artificial Analysis), APEX-Agents v1.1 (fuente: Mercor) y Work360 (benchmark propio), además de ChartoGraphy. No se han publicado los valores numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 113,7 GB en safetensors (probablemente bf16/fp16 con pesos completos). Con cuantización a 8 bits o 4 bits el requisito se reduciría sustancialmente, pero no se especifican cuantizaciones soportadas.
- GPU recomendadas: no disponibles en la información proporcionada. Dado el tamaño (35B totales + 20B n-gram + 2B MTP), se requiere hardware de clase servidor (A100/H100) para pesos sin cuantizar; el número exacto de GPUs no está indicado.
- Cabe en GPU de consumo: no disponible; con 113,7 GB de pesos no cabe en una GPU de consumo sin cuantización.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed (recomendados por el autor para producción y alto throughput). También existe servicio gestionado en Qwen Cloud.
- Latencia y throughput estimados: no disponibles. La model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada. Como referencia estructural, el propio autor menciona Qwen4-Max (modelo insignia de la serie, ultra-disperso) y Qwen3.8-Flash-Next (generación anterior de la arquitectura Qwen4), pero no se ofrecen parámetros, contexto ni rendimiento de esos modelos para comparar.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Pesos abiertos (HF) y API Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como todo LLM, puede generar contenido incorrecto, especialmente en tareas de conocimiento profesional sin verificación.
- Idiomas soportados: no especificados; no se puede garantizar cobertura multilingüe más allá de lo que indique la documentación oficial.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del servicio Qwen Cloud si se usa la API.
- El repositorio es una réplica comunitaria (`dreamcun`) con 27 descargas y 0 likes; no es el repositorio oficial y puede no estar actualizado o verificado.
- La model card menciona que la compatibilidad con frameworks depende de las versiones más recientes; versiones antiguas pueden no soportar la arquitectura híbrida.
- El tamaño del repositorio (113,7 GB) implica requisitos de almacenamiento y transferencia considerables.
- El módulo MTP se actualizó el 2026/12/07; los pesos principales no cambiaron, pero conviene verificar la versión usada para reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dreamcun/Qwen4-35B-A3B
- Qwen Cloud (API oficial): https://www.qwencloud.com
- Overview del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb (enlace truncado en la información proporcionada)
- Artificial Analysis (fuente de benchmarks): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
