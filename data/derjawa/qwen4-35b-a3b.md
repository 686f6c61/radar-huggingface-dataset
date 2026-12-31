# Derjawa/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen de entrada, texto de salida) de tipo Mixture of Experts (MoE), publicado en Hugging Face por el usuario Derjawa bajo licencia Apache 2.0. Según la model card, forma parte de la serie abierta Qwen4, construida sobre la arquitectura Qwen4 que la propia documentación describe como un híbrido de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), con una ventana de contexto nativa de 1.048.576 tokens.

El modelo declara 35.000 millones de parámetros en el tronco lingüístico con 3.000 millones activados por token, a los que se suman 20.000 millones de parámetros de embeddings n-gram y 2.000 millones del módulo de predicción multi-token (MTP). Los metadatos del Hub cifran el total en 56.823.261.843 parámetros. El peso principal del repositorio es de 113,7 GB en formato safetensors, con el pipeline `image-text-to-text`, lo que implica que incluye codificador visual.

Su relevancia reside en la combinación de activación dispersa (8 expertos enrutados más 1 compartido de un total de 256), embeddings de n-gramas para mejorar la calidad sin coste computacional adicional, y un contexto de un millón de tokens con una huella de caché reducida gracias a la atención lineal. El repositorio no registra descargas ni «likes» en el momento de la consulta y no declara idiomas soportados en sus metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador visual y módulo MTP |
| Parametros totales | 56.823.261.843 (metadatos del Hub); model card: 35B en el LM + 20B de embeddings n-grama + 2B de MTP |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang y TokenSpeed) |

## Arquitectura y entrenamiento

La model card detalla un diseño de 40 capas con dimensión oculta de 2048 y un esquema de bloques 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)). Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave-valor con dimensión 256, RoPE de 64 dimensiones, un indexador MQA de 4 cabezas de consulta y 1 cabeza de clave compartida (dimensión 128) y un presupuesto de 512 bloques o 2048 tokens. El MoE cuenta con 256 expertos, 8 enrutados activos más 1 compartido, y dimensión intermedia de experto de 512. Se añade una residual con compuerta de 4 ramas y rango de cuello de botella 256.

El vocabulario (entrada y salida, con padding) es de 248.320 tokens. Los embeddings n-grama son de tipo bigrama/trigrama en la capa 2, con 10.000.000 de entradas. El módulo MTP consta de 1 capa entrenada con múltiples pasos; una actualización del 7 de diciembre de 2026 mejora su velocidad sin tocar los pesos principales. La fase de entrenamiento indicada es pre-entrenamiento más post-entrenamiento; no se especifica el volumen de tokens, la composición del dataset ni si se usaron RLHF o DPO.

## Capacidades

- Generación de texto multimodal: acepta image-text-to-text, con codificador visual incluido y pipeline declarado `image-text-to-text`.
- Razonamiento de largo horizonte y tareas agénticas sostenidas, presentado en la model card como el foco principal del desarrollo de Qwen4.
- Código y desarrollo con herramientas profesionales: la card menciona desarrollo frontend, modelado 3D y desarrollo de videojuegos.
- Eficiencia de razonamiento: la documentación describe niveles de esfuerzo («effort levels») más concisos y mejor separados entre sí, con menor coste por tarea.
- Contexto extremo: ventana nativa de 1.048.576 tokens con caché reducida gracias a la atención lineal.
- Compatibilidad con servidores de alto rendimiento: Transformers, vLLM, SGLang y TokenSpeed.
- No disponible: la información proporcionada no confirma de forma explícita el soporte de tool calling, function calling, modo thinking ni audio.

## Casos de uso

- Análisis de repositorios y bases de código completas: el contexto de 1.048.576 tokens permite cargar decenas de miles de líneas de código en una sola pasada para auditoría, refactorización o generación de pruebas sin trocear el material en fragmentos que pierden referencias cruzadas.
- Agentes de larga duración sobre flujos de trabajo profesionales: la card describe el entrenamiento en flujos de conocimiento («work360», «APEX-Agents»), de modo que el modelo puede encadenar muchos pasos de herramienta con un historial extenso sin agotar el contexto.
- Asistente de desarrollo frontend: la generación de código para entregables visuales y creativos es un objetivo declarado; con un codificador visual puede recibir capturas o maquetas y devolver código de interfaz iterado.
- Automatización de análisis documental multimodal: verificación de informes con tablas e imágenes, extracción de datos de documentos escaneados y contraste de cifras entre páginas, aprovechando el presupuesto de atención dispersa sobre segmentos relevantes.
- Asistente de modelado 3D y desarrollo de videojuegos: uso de la capacidad declarada de manejar software profesional y herramientas, con contexto largo para conservar la especificación y el estado del proyecto.
- Atención a usuarios con base de conocimiento interna: al coexistir con 248.320 tokens de vocabulario y contexto de un millón de tokens, permite concatenar manuales e historial de conversación sin recuperación agresiva, con la salvedad de que los idiomas soportados no están documentados.
- Servicio de inferencia gestionado como alternativa: la model card indica que el modelo se sirve en Qwen Cloud como `qwen4-35b-a3b`, con herramientas integradas oficiales, opción razonable cuando no se quiere mantener infraestructura.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks y cita las siguientes evaluaciones y fuentes: Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (puntuaciones de Artificial Analysis), APEX-Agents v1.1 (tabla de Mercor), Work360 (benchmark interno) y ChartoGraphy (evaluado con `min_pixels` fijado a 4096×32×32). No obstante, la información proporcionada no incluye los valores numéricos de esas puntuaciones.

Equivalencia textual de los metadatos: MMLU, HumanEval, GSM8K y demás cifras estándar no aparecen en la información disponible.

## Requisitos de hardware

- Tamaño de referencia: 113,7 GB del repositorio, coherente con pesos safetensors de ~56,8B parámetros en BF16/FP16 completos; en práctica solo se computan 3B parámetros activos por token, por lo que el cuello de botella es la memoria para los pesos, no la computación por token.
- VRAM estimada: no disponible en la información proporcionada; no se documentan cuantizaciones ni cuantizaciones GGUF oficiales. Para FP16/BF16 el orden de magnitud exigido por los pesos es de varias decenas de GB en una o varias GPU, cantidad no confirmada por la card.
- GPU recomendadas: no disponibles en la información proporcionada; la card solo señala que el despliegue productivo debe hacerse con motores dedicados como SGLang, vLLM o TokenSpeed.
- GPU de consumo: no disponible; la información proporcionada no afirma que el modelo quepa en GPU de consumo ni con qué cuantización.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed (mencionados explícitamente). Se recomienda usar las versiones más recientes de cada framework.
- Latencia y throughput: no disponibles en cifras; la única referencia cualitativa es la actualización del módulo MTP del 7 de diciembre de 2026, orientada a mejorar la velocidad de generación sin cambiar los pesos principales.
- Gestión: Qwen Cloud ofrece el modelo como servicio con el nombre `qwen4-35b-a3b`.

## Comparativa con modelos similares

No se han publicado resultados numéricos de benchmarks comparativos en la información disponible, por lo que no es posible una comparación cuantitativa. Cualitativamente, la model card sitúa a este modelo en la familia Qwen4 junto a Qwen3.8-Flash-Next (precedente de arquitectura) y Qwen4-Max (modelo insignia «ultra-sparse», descrito como referencia para aplicaciones agénticas de largo horizonte); no detalla parámetros, contexto ni licencia de esos modelos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B totales / 3B activos (segün Hub) | 1.048.576 | No disponible (solo imagen y fuentes citadas) | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-Max | No disponible | No disponible | No disponible | No disponible | No disponible |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; la ausencia de detalle sobre composición del dataset impide valorar cobertura demográfica o lingüística.
- Riesgo de alucinación: no se publican tasas ni evaluaciones de fidelidad; el repositorio no incluye resultados de benchmarks en texto, solo una imagen de referencia, por lo que la fiabilidad debe validarse internamente antes de producción.
- Idiomas: el campo de idiomas del Hub está vacío y la model card no enumera lenguas soportadas; el español no está confirmado.
- Licencia: Apache 2.0 permite uso comercial con obligaciones de atribución y conservación del aviso; conviene revisar las condiciones del servicio en la nube oficial si se opta por Qwen Cloud.
- Tamaño: 113,7 GB de pesos dificultan el despliegue en una única GPU de consumo y no hay cuantizaciones publicadas en el repositorio.
- Repositorio con 0 descargas y 0 «likes» en el momento de la consulta; identidad del publicador (Derjawa) frente a la documentación de Qwen, por lo que debe verificarse la procedencia de los pesos y la integridad de los archivos.
- El módulo MTP fue actualizado el 2026-12-07; según la card no afecta a la calidad, pero cambia el comportamiento de generación respecto a versiones anteriores.
- Las especificaciones de benchmark dependen de configuraciones concretas (por ejemplo, ChartoGraphy con `min_pixels` de 4096×32×32), por lo que las comparaciones externas requieren igualar ajustes.

## Enlaces

- Hugging Face: https://huggingface.co/Derjawa/Qwen4-35B-A3B
- Qwen Cloud — modelo `qwen4-35b-a3b`: https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud (inicio): https://www.qwencloud.com
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Artificial Analysis (fuente citada para Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA): https://artificialanalysis.ai/
- Tabla de Mercor, APEX-Agents v1.1: https://www.mercor.com/apex/apex-agents-leaderboard/
- SGLang: https://www.sglang.io/
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
