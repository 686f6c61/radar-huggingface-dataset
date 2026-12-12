# Bizon1/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado por el equipo Qwen (Alibaba) y distribuido en Hugging Face bajo el identificador Bizon1/Qwen4-35B-A3B. Se enmarca en la serie abierta Qwen4, que hereda la arquitectura presentada con Qwen3.8-Flash-Next y las técnicas de entrenamiento del modelo insignia Qwen4-Max. Está diseñado para cargas de trabajo agénticas de largo horizonte y para despliegue autoalojado eficiente, combinando una ventana de contexto nativa de 1.048.576 tokens con un diseño híbrido de atención lineal y atención dispersa que reduce drásticamente la huella de caché.

La arquitectura es un transformer con mezcla de expertos (MoE): 35.000 millones de parámetros en el modelo de lenguaje, de los cuales solo 3.000 millones se activan por token, más 20.000 millones en embeddings n-gram y 2.000 millones en el módulo de predicción multi-token (MTP). El recuento real de parámetros en los pesos safetensors asciende a 56.823.261.843, coherente con la suma de estos componentes. El modelo procesa texto e imágenes (pipeline image-text-to-text) y se distribuye con licencia Apache 2.0.

Su relevancia actual radica en la combinación de contexto de un millón de tokens, eficiencia de inferencia por activación dispersa y capacidades multimodales y agénticas, todo ello en un paquete que cabe en infraestructura de una sola máquina con GPUs de gama alta. La actualización del 7 de diciembre de 2026 mejoró el módulo MTP para acelerar la generación sin alterar los pesos principales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de visión; híbrido de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention); MoE con 256 expertos |
| Parámetros totales | 56.823.261.843 (35B LM + 20B embeddings n-gram + 2B MTP) |
| Parámetros activos | 3B por token (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantización | no disponible (la model card no detalla formatos; compatible con transformers, vLLM, SGLang y TokenSpeed) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Transformers) |

## Arquitectura y entrenamiento

El modelo emplea un layout de 40 capas organizado en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguido de 1 × (Qwen Sparse Attention → MoE). La Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas de consulta y 2 de clave-valor con dimensión 256, RoPE de dimensión 64 y un indexador MQA de 4 cabezas de consulta y 1 compartida, con un presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048, el embedding de tokens 248.320 (con padding) y el embedding n-gram alcanza 10.000.000 de bigramas y trigramas insertados en la capa 2. El bloque MoE contiene 256 expertos con dimensión intermedia 512, de los que se activan 8 enrutados más 1 compartido. Incorpora además un residual con puerta de 4 ramas y rango de cuello de botella 256.

El entrenamiento comprende fases de preentrenamiento y postentrenamiento. La model card no detalla el número de tokens, la composición del dataset ni si se aplicaron RLHF o DPO. La innovación destacable es la combinación de atención lineal y dispersa con embeddings n-gram, que mejora la calidad sin coste adicional de cómputo ni memoria, y el módulo MTP de una capa entrenado con múltiples pasos para acelerar la generación. La actualización del MTP no modifica los pesos principales.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, con contexto nativo de un millón de tokens.
- Comprensión de imágenes mediante codificador de visión (pipeline image-text-to-text).
- Capacidades agénticas multi-paso orientadas a tareas sostenidas de productividad.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Modo de razonamiento con niveles de esfuerzo diferenciados y thinking más conciso (etiquetas think gestionadas internamente).
- Eficiencia de tokens mejorada: menos rondas de interacción y menor coste por tarea.
- Compatibilidad con tool calling y function calling a través de los frameworks de servicio (vLLM, SGLang, TokenSpeed).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia agéntica de conocimiento: el modelo puede mantener flujos de trabajo prolongados con múltiples pasos y herramienta, aprovechando el contexto de 1.048.576 tokens para conservar historial completo sin truncar.
- Desarrollo frontend y creativo: genera código de interfaces y activos visuales combinando entrada de imagen y texto, adecuado para pipelines de diseño asistido.
- Análisis de documentos extensos y multimodal: procesa informes, capturas y diagramas en una sola ventana de contexto, útil para auditoría y extracción de información.
- Automatización de tareas profesionales con herramientas: integrado vía SGLang o vLLM puede orquestar llamadas a APIs y software de terceros en flujos de trabajo industriales.
- Modelado 3D y desarrollo de juegos: la model card destaca mejoras en generación de entregables visuales y creativos con software profesional.
- Despliegue autoalojado eficiente: con solo 3B parámetros activos por token y caché reducida por atención lineal, es viable en servidores de gama alta con una o pocas GPUs, reduciendo coste frente a modelos densos de tamaño comparable.
- Servicio gestionado vía Qwen Cloud bajo el nombre `qwen4-35b-a3b` para quienes prefieren no mantener infraestructura.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en formato textual en la información proporcionada.

No se han publicado resultados de benchmarks en formato tabular en la información disponible.

## Requisitos de hardware

- Pesos completos en safetensors: 113,7 GB de repositorio, lo que requiere almacenamiento y memoria acorde para carga en precisión original.
- Parámetros activos de 3B por token: la inferencia es comparativamente ligera en cómputo, aunque la memoria total debe alojar los 56,8B de parámetros o una cuantización de estos.
- VRAM estimada: no disponible de forma explícita; dependerá del formato de cuantización elegido (no detallado en la model card).
- GPUs recomendadas: no especificadas; por tamaño, se orienta a GPUs de gama alta tipo A100/H100 para servicio en producción.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, TokenSpeed; servicio gestionado vía Qwen Cloud.
- Latencia y throughput: no disponibles; la model card indica que varían significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B (con n-gram y MTP) | 3B | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Blog oficial Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Referenciado en la model card |

No se dispone de datos numéricos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; como modelo entrenado con datos web, es probable que herede sesgos de esos datos.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones específicas de fidelidad.
- Idiomas soportados no especificados: no se puede garantizar calidad multilingüe fuera de los idiomas principales del entrenamiento.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), conviene verificar las condiciones de los servicios gestionados asociados (Qwen Cloud).
- El contexto de un millón de tokens es nativo, pero el rendimiento efectivo en el extremo de la ventana no está cuantificado en la información disponible.
- Los benchmarks solo están disponibles como imagen; no hay cifras verificables en texto para planificación de producción.
- El módulo MTP actualizado mejora la velocidad de generación, pero la model card advierte que el rendimiento de inferencia varía mucho entre frameworks; es necesario usar versiones recientes.

## Enlaces

- Hugging Face: https://huggingface.co/Bizon1/Qwen4-35B-A3B
- Qwen Cloud (modelo): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud (servicio): https://www.qwencloud.com
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook SGLang Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
