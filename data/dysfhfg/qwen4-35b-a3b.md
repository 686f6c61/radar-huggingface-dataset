# dysfhfg/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de vision publicado bajo licencia Apache 2.0 y distribuido en el repositorio de Hugging Face `dysfhfg/Qwen4-35B-A3B`. Segun la model card, forma parte de la serie abierta Qwen4 de Alibaba (familia Qwen), construida sobre la misma arquitectura y tecnicas de entrenamiento que el modelo insignia Qwen4-Max. El modelo combina un diseno hibrido de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention), con una capa de mezcla de expertos (MoE) de 256 expertos, lo que le permite activar solo una fraccion de sus parametros por token.

La cifra real de parametros almacenados en los pesos safetensors es de 56.823.261.843 (aproximadamente 56,8 mil millones), superior a los 35B que indica la model card, ya que esta ultima suma los 35B del modelo base, los 20B de embeddings n-gram y los 2B del modulo MTP. El modelo activa 3B parametros por token (8 expertos enrutados + 1 compartido), lo que lo situa en la categoria de modelos MoE de alta eficiencia. Su ventana de contexto nativa es de 1.048.576 tokens.

La relevancia actual del modelo radica en su enfoque hacia cargas de trabajo agénticas de largo horizonte, generacion de codigo para entregables visuales (frontend, modelado 3D, desarrollo de videojuegos) y eficiencia de tokens, con un pipeline declarado de image-text-to-text. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 4 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de vision; hibrido de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention); MoE con 256 expertos |
| Parametros totales | 56.823.261.843 (pesos safetensors); 35B base + 20B embeddings n-gram + 2B MTP segun model card |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida compuesta por 40 capas organizadas en un patron de 10 bloques de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. La dimension oculta es 2048, el embedding de tokens es de 248320 (con padding) y el embedding n-gram alcanza 10.000.000 de bigramas/trigramas en la capa 2, lo que aporta calidad sin coste adicional de computo ni memoria de acelerador segun la model card. Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, dimension de RoPE de 64 y un indice MQA con 4 cabezas de query y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens.

La capa MoE contiene 256 expertos con 8 enrutados mas 1 compartido activados por token, y una dimension intermedia de experto de 512. Incorpora ademas un Gated Residual con 4 ramas y rango de cuello de botella 256, y una capa MTP (Multi-Token Prediction) entrenada con multiples pasos, util para decodificacion especulativa. El modelo se distribuye tras las etapas de preentrenamiento y postentrenamiento; la model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal declarada es la reduccion drastica de la huella de cache y la mejora de eficiencia en secuencias largas gracias a la combinacion de atencion lineal y dispersa.

## Capacidades

- Generacion de texto y razonamiento de proposito general.
- Generacion de codigo, con enfasis declarado en frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con codificador de vision integrado.
- Capacidades agénticas de largo horizonte para tareas sostenidas y multi-paso.
- Eficiencia de tokens mejorada: menos rondas de interaccion y razonamiento mas conciso en todos los niveles de esfuerzo, con niveles claramente diferenciados.
- Razonamiento multi-paso y soporte declarado para herramientas integradas en el servicio oficial (Qwen Cloud).
- Compatibilidad con motores de inferencia de produccion: Transformers, vLLM, SGLang y TokenSpeed.
- Soporte de etiquetas think segun la model card (modo de razonamiento).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Desarrollo frontend asistido: el modelo puede generar y refactorizar componentes de interfaz a partir de descripciones o capturas de pantalla, aprovechando su codificador de vision y su contexto de 1M de tokens para mantener coherencia en proyectos grandes.
- Modelado 3D y desarrollo de videojuegos: la model card destaca su rendimiento en entregables creativos con software profesional, por lo que encaja en pipelines que generan scripts de escenas, shaders o logica de juego.
- Agentes de largo horizonte: su contexto nativo de 1.048.576 tokens y su arquitectura de cache reducida permiten mantener estado de tareas prolongadas con multiples pasos e interacciones sin truncar el historial.
- Automatizacion de flujos de trabajo profesionales: con soporte para herramientas integradas y razonamiento multi-paso, puede orquestar tareas de conocimiento como extraccion de datos, redaccion de informes y verificacion cruzada.
- Analisis de documentos e imagenes combinados: al ser image-text-to-text, puede procesar capturas, diagramas o formularios junto con texto para extraer informacion estructurada.
- Despliegue self-hosted de bajo coste: al activar solo 3B parametros por token, es adecuado para servir en infraestructura propia con vLLM o SGLang, reduciendo el coste por token frente a modelos densos de tamano comparable.
- Asistencia en terminal y automatizacion de codigo: la model card cita benchmarks como Terminal Bench, lo que sugiere uso en entornos de linea de comandos y tareas de automatizacion tecnica.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks (`score.png`) pero no presenta los valores numericos en texto. Las fuentes citadas son Artificial Analysis (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA), el leaderboard de Mercor (APEX-Agents v1.1), el benchmark interno Work360 y ChartoGraphy. No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, los pesos en safetensors ocupan aproximadamente 113,7 GB en el repositorio, lo que en precision completa (BF16) requeriria del orden de 110-120 GB de memoria; la cuantizacion a 8 bits o 4 bits reduciria sustancialmente este requisito, pero no se han publicado valores oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de pesos, un despliegue en BF16 requeriria multiples GPU de clase A100/H100; no se confirma compatibilidad con GPU de consumo.
- Cabe en GPU de consumo: no disponible. Con cuantizacion agresiva podria ser viable, pero no hay datos oficiales que lo confirmen.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, segun la model card. Tambien se menciona compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible. La model card afirma mejoras de eficiencia en secuencias largas y menor huella de cache, pero no aporta cifras.

## Comparativa con modelos similares

No se dispone de datos verificables de modelos comparables en la informacion proporcionada. La model card menciona Qwen4-Max como modelo insignia de la misma familia y Qwen3.8-Flash-Next como predecesor arquitectonico, pero no incluye especificaciones detalladas de estos para una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha (2026-12-04), lo que impide verificar su procedencia y calidad mediante uso de la comunidad.
- La model card no especifica los idiomas soportados, lo que limita la evaluacion de su comportamiento multilingue.
- No se detallan los datos de entrenamiento (tokens, composicion, RLHF/DPO), lo que dificulta evaluar sesgos y riesgos de alucinacion.
- No se han publicado resultados numericos de benchmarks en texto; solo una imagen sin valores extraibles.
- No hay informacion oficial sobre cuantizaciones disponibles ni requisitos de hardware, lo que complica la planificacion de despliegues.
- Aunque la licencia es Apache 2.0, conviene verificar que los pesos y el codigo asociados cumplen efectivamente esa licencia antes de uso comercial.
- El modelo esta orientado a cargas agénticas y de codigo; su rendimiento en tareas generales de texto no esta documentado con cifras.
- La presencia de un codificador de vision y de embeddings n-gram implica que el pipeline de inferencia debe soportar image-text-to-text y la configuracion especifica de la arquitectura.

## Enlaces

- Hugging Face: https://huggingface.co/dysfhfg/Qwen4-35B-A3B
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Overview de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
