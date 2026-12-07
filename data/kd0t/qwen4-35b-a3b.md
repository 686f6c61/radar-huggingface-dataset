# Kd0t/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado por el usuario Kd0t en Hugging Face, presumiblemente como redistribución de un modelo de la familia Qwen4 de Alibaba. La model card lo presenta como parte de la serie abierta Qwen4, construida sobre la misma arquitectura y técnicas de entrenamiento que el modelo insignia Qwen4-Max. Combina un transformer con mezcla de expertos (MoE) muy dispersa, atención lineal híbrida y un codificador de visión, lo que lo orienta a cargas de trabajo agénticas de largo horizonte y contextos masivos.

El modelo declara 35B de parámetros en el backbone con solo 3B activados por token, más 20B de embeddings n-gram y 2B del módulo de predicción multi-token (MTP). El repositorio, sin embargo, contiene 56.823.261.843 parámetros totales en safetensors (unos 113,7 GB), coherente con la suma de backbone, embeddings n-gram y MTP. Su ventana de contexto nativa alcanza 1.048.576 tokens, apoyada en un diseño híbrido de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention) que reduce drásticamente la huella de caché KV.

La relevancia del modelo radica en su propuesta de eficiencia: alta dispersión de expertos, embeddings n-gram para mejorar calidad sin coste computacional adicional y un modo de razonamiento con niveles de esfuerzo configurables. Está publicado bajo licencia Apache 2.0, lo que facilita su uso comercial, aunque el repositorio no registra descargas ni interacciones y no incluye información verificable sobre idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con vision encoder; híbrido de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention); MoE con 256 expertos |
| Parametros totales | 35B en el backbone + 20B de embeddings n-gram + 2B de MTP; 56.823.261.843 en safetensors |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible (la model card no detalla cuantizaciones oficiales; el formato safetensors admite conversión a GGUF/AWQ/GPTQ por herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang y TokenSpeed) |

## Arquitectura y entrenamiento

El modelo sigue un layout de 40 capas organizado en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE). La atención lineal Gated DeltaNet emplea 32 cabezas para V y 16 para QK con dimensión de cabeza 128; la atención dispersa Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave-valor con dimensión 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048 y el vocabulario de 248.320 tokens (con padding).

La capa MoE contiene 256 expertos con 8 enrutados más 1 compartido activados por token y dimensión intermedia de 512. Se añade un módulo de residual con puerta de 4 ramas y rango de cuello de botella 256, además de embeddings n-gram de 10 millones de bigramas y trigramas en la capa 2, que mejoran la calidad sin coste adicional de cómputo ni memoria. El módulo MTP consta de 1 capa entrenada con múltiples pasos y se ha actualizado para acelerar la generación sin alterar los pesos principales. La model card indica que el modelo pasó por preentrenamiento y postentrenamiento, pero no detalla el número de tokens, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo de pensamiento configurables y etiquetas think para separar el razonamiento de la respuesta final.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante codificador de visión integrado.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas multipaso y uso de herramientas en flujos de trabajo prolongados.
- Soporte de tool calling y function calling, con herramientas integradas en el servicio oficial Qwen Cloud.
- Ventana de contexto de 1M tokens que permite razonamiento sobre documentos y repositorios extensos.
- Predicción multi-token (MTP) para acelerar la decodificación.
- Capacidades multilingües: no disponible (la model card no especifica idiomas).

## Casos de uso

- Agentes de automatización de flujos de trabajo profesionales: el modelo puede mantener tareas multipaso durante muchas interacciones gracias a su contexto de 1M tokens y a su entrenamiento orientado a horizonte largo, reduciendo el número de rondas necesarias.
- Análisis de repositorios de código completos: con una ventana de 1M tokens puede ingerir múltiples ficheros y generar parches o revisiones de código con contexto global del proyecto.
- Desarrollo frontend y creativo asistido: la model card destaca su rendimiento en frontend, 3D y game development, por lo que encaja en asistentes que generan componentes UI o scripts de motores gráficos.
- Procesamiento de documentos extensos con imágenes: al ser image-text-to-text, puede extraer información de informes escaneados, gráficos y tablas combinados con texto largo en una sola pasada.
- Atención al cliente con historial prolongado: el contexto de 1M tokens permite conservar conversaciones e historiales de tickets completos sin resumen intermedio.
- Investigación y análisis documental: resumen y extracción de conclusiones sobre corpus de cientos de miles de tokens, con modo de razonamiento para tareas analíticas.
- Despliegue self-hosted en infraestructura propia: su naturaleza MoE con 3B activos y su compatibilidad con vLLM, SGLang y TokenSpeed lo hacen viable para servir en clústeres moderados con buena eficiencia por token.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en formato texto en la información proporcionada. No se han podido extraer cifras verificables.

No se han publicado resultados de benchmarks en formato textual en la informacion disponible.

## Requisitos de hardware

- Pesos completos en safetensors: ~113,7 GB, lo que requiere al menos 120 GB de VRAM para cargar en precisión original (BF16/FP16) sin cuantizar.
- Con cuantización a 8 bits se estima un consumo en torno a 60-70 GB; a 4 bits, en torno a 30-35 GB, aunque estas cifras son estimaciones y no están confirmadas por la model card.
- GPU recomendadas para producción: H100 80 GB (una o varias), A100 80 GB, o clústeres multi-GPU con tensor parallelism.
- En GPU de consumo: una RTX 4090 de 24 GB no puede alojar los pesos completos; solo sería viable con cuantizaciones agresivas (4 bits o inferiores) y posiblemente offloading, con rendimiento degradado.
- Opciones de despliegue: vLLM, SGLang y TokenSpeed son los motores recomendados por el autor para producción; Transformers para integración directa; llama.cpp/Ollama no están mencionados oficialmente y su viabilidad dependería de conversiones comunitarias.
- Latencia y throughput: no disponibles; la model card solo indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B + 20B n-gram + 2B MTP | 3B | 1.048.576 | Apache 2.0 | Hugging Face (repo Kd0t) |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Citado en la model card como insignia de la serie |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Mencionado como predecesor de la arquitectura Qwen4 |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto o rendimiento con alternativas de otros fabricantes. Los modelos comparables citados en la propia model card (Qwen4-Max y Qwen3.8-Flash-Next) no incluyen especificaciones numéricas.

## Limitaciones y advertencias

- El repositorio pertenece al usuario Kd0t, no a una organización oficial de Alibaba; conviene verificar la procedencia y autenticidad de los pesos antes de usarlos en producción.
- El repositorio registra 0 descargas y 0 interacciones, por lo que no hay validación comunitaria del modelo.
- No se especifican idiomas soportados, lo que impide garantizar calidad en castellano u otros idiomas distintos del inglés.
- No se detalla la composición del dataset de entrenamiento ni si se aplicaron técnicas de alineación (RLHF/DPO), lo que dificulta evaluar sesgos y riesgos de alucinación.
- Los benchmarks solo están disponibles como imagen sin cifras textuales verificables; no se pueden confirmar los resultados declarados.
- La ventana de 1M tokens puede implicar degradación de calidad en posiciones muy lejanas y un coste de memoria considerable pese a la atención lineal.
- Aunque la licencia es Apache 2.0, el uso comercial debe confirmarse contra la licencia del modelo original de Qwen si este repositorio es una redistribución.
- El tamaño de 113,7 GB y los 56.823 millones de parámetros totales limitan el despliegue a infraestructura con GPU de alta capacidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kd0t/Qwen4-35B-A3B
- Servicio oficial Qwen Cloud: https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qw
- Artificial Analysis (fuente de benchmarks citados): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
