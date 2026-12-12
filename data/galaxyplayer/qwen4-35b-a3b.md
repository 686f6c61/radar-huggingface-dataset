# galaxyplayer/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado por el desarrollador galaxyplayer en Hugging Face bajo licencia Apache 2.0. Se presenta como parte de la serie abierta Qwen4, construida sobre la arquitectura Qwen4 que combina atención lineal y atención dispersa para ofrecer inferencia eficiente en secuencias largas. El modelo emplea una arquitectura Mixture of Experts (MoE) con 35.000 millones de parámetros totales en el modelo de lenguaje, de los cuales solo 3.000 millones se activan por token, a los que se suman 20.000 millones de parámetros de embeddings n-gram y 2.000 millones del módulo de predicción multi-token (MTP).

El modelo está disenado para cargas de trabajo agénticas de largo horizonte, con una ventana de contexto nativa de 1.048.576 tokens y capacidades de visión integradas mediante un codificador visual. Su propuesta de valor principal es la eficiencia: la combinación de Gated DeltaNet (atención lineal) con Qwen Sparse Attention reduce drásticamente la huella de caché KV y acelera la inferencia en contextos extensos, manteniendo una calidad competitiva gracias a los embeddings n-gram.

Es relevante ahora porque representa la primera iteración abierta de la arquitectura Qwen4 tras el lanzamiento de Qwen4-Max, y porque ofrece capacidades agénticas y multimodales en un tamano que puede desplegarse en infraestructura propia con motores de serving estándar como vLLM, SGLang o TokenSpeed. El repositorio ocupa 113,7 GB en safetensors y el recuento real de parámetros en los pesos es de 56.823.261.843, coherente con la suma de los 35B del LM, los 20B de n-gram y los 2B del MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador visual y embeddings n-gram |
| Parametros totales | 56.823.261.843 (35B LM + 20B n-gram embedding + 2B MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura Qwen4 combina dos mecanismos de atención en un layout de 40 capas organizado como 10 bloques de 3 subcapas Gated DeltaNet + MoE seguidos de 1 subcapa Qwen Sparse Attention + MoE. Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave-valor con dimensión 256, RoPE de dimensión 64 y un indexador MQA de 4 cabezas de consulta y 1 compartida, con un presupuesto de 512 bloques (2048 tokens). La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de 512. Incluye además un residual con compuerta de 4 ramas y rango de cuello de botella 256.

El modelo incorpora 10 millones de embeddings n-gram (bigramas y trigramas) en la capa 2, que mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador. El módulo MTP de una capa se entrenó con múltiples pasos y se actualizó el 7 de diciembre de 2026 para mejorar la velocidad de generación sin alterar los pesos principales. El modelo pasó por preentrenamiento y postentrenamiento; la model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. La dimensión oculta es 2048, el vocabulario de 248.320 tokens (con padding) y la salida LM del mismo tamano.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, con modo de pensamiento (etiquetas think) y niveles de esfuerzo diferenciados.
- Comprensión de imágenes mediante codificador visual (pipeline image-text-to-text).
- Codificación de software, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Soporte de tool calling y function calling, con herramientas oficiales integradas en el servicio Qwen Cloud.
- Capacidades agénticas multi-paso para tareas sostenidas de productividad y flujos de trabajo profesionales.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso por ronda.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Contexto nativo de 1M tokens para documentos y conversaciones extensas.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1.048.576 tokens, manteniendo el hilo de la conversación y el historial de tickets sin truncamiento.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de código, generación de pruebas y refactorización, con un coste de inferencia reducido al activar solo 3B de parámetros por token.
- Agentes autónomos de productividad: adecuado para tareas de largo horizonte como investigación documental, automatización de flujos de trabajo y agentes que requieren múltiples pasos de razonamiento con herramientas externas.
- Análisis de documentos extensos con imágenes: al combinar contexto de 1M tokens y codificador visual, puede procesar informes, contratos o manuales técnicos con figuras y tablas en una sola pasada.
- Desarrollo frontend y creativo: generación de interfaces, modelado 3D y lógica de videojuegos con herramientas profesionales, aprovechando el entrenamiento específico en entregables visuales.
- Despliegue autoalojado en infraestructura propia: compatible con vLLM, SGLang y TokenSpeed, lo que permite servir el modelo en clústeres locales con la huella de caché KV reducida que ofrece la atención híbrida.
- Procesamiento de bases de código completas: la ventana de 1M tokens permite cargar repositorios enteros para tareas de comprensión, documentación y migración.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy) pero no proporciona los valores numéricos en texto. No se han publicado resultados de benchmarks en formato tabular en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 56.823 millones de parámetros en safetensors y un repositorio de 113,7 GB, la inferencia en FP16 requeriría aproximadamente 114 GB de VRAM, mientras que una cuantización a 4 bits reduciría el requisito a unos 30-35 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles en la información proporcionada; por tamano, se necesitarían GPU de centro de datos como A100 80GB, H100 o múltiples GPU para FP16.
- GPU de consumo: no confirmado; una cuantización agresiva podría caber en GPUs de consumo de gama alta con 24-48 GB, pero no hay datos oficiales.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, TokenSpeed y API de Qwen Cloud.
- Latencia y throughput: no disponibles; la model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B / 3B | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | Blog oficial de Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. Las alternativas de la misma categoría (MoE disperso con contexto largo) no están detalladas en la model card más allá de las menciones a Qwen4-Max y Qwen3.8-Flash-Next.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; como todo modelo entrenado con datos web, es probable que herede sesgos, pero no se documentan.
- Riesgo de alucinación: no cuantificado por el autor; el modo de razonamiento y el contexto largo no eliminan el riesgo de generar información incorrecta.
- Limitaciones de idioma: la lista de idiomas soportados no está disponible, lo que impide garantizar calidad multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del servicio Qwen Cloud si se usa la API oficial.
- El recuento de parámetros en safetensors (56,8B) incluye embeddings n-gram y MTP, por lo que el tamano efectivo del LM es de 35B; los requisitos de memoria deben calcularse sobre el total.
- La model card no documenta el proceso de postentrenamiento ni los datos usados, lo que dificulta evaluar sesgos y robustez.
- El modelo se publicó el 12 de diciembre de 2026 con 0 descargas y 0 likes, por lo que no hay validación comunitaria ni reportes de fallos en producción.
- El repositorio no incluye información sobre cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo sin trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/galaxyplayer/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud (servicio): https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la model card)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
