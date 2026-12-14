# Dr-MoOnks/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado por el equipo Qwen (Alibaba) dentro de la familia abierta Qwen4. Se trata de un modelo Mixture-of-Experts (MoE) de 35B parámetros totales con solo 3B activados por token, lo que lo posiciona como una opción de inferencia eficiente para despliegue local y autoalojado. A esos 35B se suman 20B de embeddings n-gram y 2B de un módulo de predicción multi-token (MTP), resultando en 56.823.261.843 parámetros en los pesos completos según los metadatos del Hub.

La arquitectura combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) en un layout híbrido de 40 capas, lo que le permite ofrecer una ventana de contexto nativa de 1.048.576 tokens con una huella de caché drásticamente reducida. Está orientado a cargas de trabajo agénticas de largo horizonte, generación de código para entregables visuales (frontend, modelado 3D, desarrollo de videojuegos) y tareas profesionales sostenidas en el tiempo.

El modelo se distribuye con licencia Apache 2.0, en formato Transformers con pesos safetensors, y es compatible con motores de servicio como vLLM, SGLang y TokenSpeed. Su relevancia actual radica en que traslada las técnicas de la arquitectura Qwen4 (atención híbrida, embeddings n-gram, MTP) a un tamaño desplegable en infraestructura propia, con un contexto de un millón de tokens poco habitual en modelos de esta categoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido (Gated DeltaNet + Qwen Sparse Attention) con MoE, codificador de visión, embeddings n-gram y MTP |
| Parametros totales | 35B (LM) + 20B n-gram embedding + 2B MTP = 56.823.261.843 en pesos completos |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | no disponible (la model card no detalla esquemas de cuantización) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo sigue un layout híbrido de 40 capas organizado en 10 bloques de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. La Gated DeltaNet aporta atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV con dimensión 256, RoPE de 64 dimensiones y un indexador MQA (4 cabezas de query, 1 de key compartida, dimensión 128) con un presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048 y el vocabulario de salida es 248.320 (con padding).

La capa MoE cuenta con 256 expertos, de los cuales se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto 512. Incorpora además un residual con compuerta de 4 ramas y rango de cuello de botella 256, y un módulo MTP de 1 capa entrenado con múltiples pasos (actualizado en diciembre de 2026 para mejorar la velocidad de generación sin alterar los pesos principales). Los embeddings n-gram (10 millones de bigramas y trigramas en la capa 2) mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador. El entrenamiento cubre fases de preentrenamiento y postentrenamiento; la model card no detalla el volumen de tokens ni la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, con niveles de esfuerzo de pensamiento claramente separados y más concisos.
- Codificación para entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con software y herramientas profesionales.
- Comprensión de imagen y texto (pipeline `image-text-to-text`) gracias al codificador de visión.
- Capacidades agénticas sostenidas: tareas de múltiples pasos y flujos de trabajo profesionales prolongados.
- Eficiencia de tokens mejorada: menos rondas de interacción y pensamiento más breve por ronda.
- Contexto extremo de 1.048.576 tokens para documentos y sesiones muy largas.
- Compatibilidad con tool calling y function calling a través de los motores de servicio recomendados (vLLM, SGLang, TokenSpeed) y del servicio gestionado Qwen Cloud, que expone herramientas integradas oficiales.
- Capacidades multilingües: no disponible (no se especifican idiomas).

## Casos de uso

- Desarrollo frontend asistido: el modelo puede generar y refactorizar componentes de interfaz a partir de descripciones o capturas de pantalla, apoyándose en el codificador de visión y en el contexto de un millón de tokens para mantener coherencia en bases de código grandes.
- Agentes de automatización de flujos profesionales: con 3B parámetros activos y arquitectura de atención híbrida, resulta adecuado para pipelines agénticos de muchas iteraciones donde el coste por paso y la latencia importan.
- Análisis de repositorios completos: la ventana nativa de 1.048.576 tokens permite cargar un repositorio entero o una base de documentación extensa sin trocear, reduciendo pérdidas de contexto en tareas de revisión y refactorización.
- Modelado 3D y prototipado de videojuegos: la model card destaca su rendimiento en flujos con herramientas profesionales, por lo que encaja en asistentes que generan scripts, assets descriptivos o lógica de juego.
- Procesamiento de documentos largos con imagen: al ser `image-text-to-text`, puede extraer información de PDFs escaneados, informes con gráficos o capturas junto con su texto asociado.
- Despliegue autoalojado en infraestructura propia: su naturaleza MoE con 3B activos y su licencia Apache 2.0 lo hacen viable para organizaciones que necesitan soberanía de datos y no pueden usar APIs externas.
- Asistente de conocimiento profesional de sesión larga: útil en atención al cliente técnico o soporte interno donde la conversación se extiende durante horas y requiere recordar decisiones previas.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en formato texto en la información proporcionada.

No se han publicado resultados de benchmarks en formato tabular en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, los pesos completos en safetensors ocupan 113,7 GB en el repositorio; una cuantización a 8 bits requeriría del orden de 57 GB y a 4 bits del orden de 28-30 GB, aunque estas cifras son estimaciones y no están confirmadas por el autor.
- GPU recomendadas: no especificadas en la model card. Para servir el modelo en precisión completa se necesitaría un nodo multi-GPU (por ejemplo, varias A100 80 GB o H100 80 GB). Para cuantizaciones agresivas podría caber en una sola GPU de 48-80 GB.
- ¿Cabe en GPU de consumo? No en precisión completa. Con cuantización a 4 bits podría intentarse en GPUs de 24-32 GB, pero no hay confirmación oficial.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed (recomendados para producción y alto rendimiento). No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

No se dispone de datos de benchmarks numéricos ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A modo cualitativo, el modelo se sitúa en la categoría de MoE de ~35B con ~3B activos y contexto de un millón de tokens, un espacio poco poblado dentro del ecosistema abierto.

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (+20B n-gram +2B MTP) | 3B | 1.048.576 | Apache 2.0 | Hugging Face, vLLM, SGLang, TokenSpeed |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al no especificarse la composición del dataset de entrenamiento, no es posible evaluar sesgos de dominio o idioma.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se aportan tasas de alucinación ni evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: aunque el contexto es de 1.048.576 tokens, el rendimiento efectivo en ventanas extremas no se cuantifica; los idiomas soportados no están declarados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del servicio Qwen Cloud si se usa la API gestionada.
- Caveats para producción: la model card advierte que la eficiencia de inferencia varía mucho entre frameworks y recomienda versiones recientes; el módulo MTP se actualizó en diciembre de 2026 y, aunque los pesos principales no cambian, conviene validar la velocidad de generación en el stack elegido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es una publicación reciente y poco validada por la comunidad.
- El tamaño del repo (113,7 GB) implica requisitos de almacenamiento y transferencia considerables.

## Enlaces

- Hugging Face: https://huggingface.co/Dr-MoOnks/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis (fuente de benchmarks citados): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
