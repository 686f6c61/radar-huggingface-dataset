# ArchiveStudio/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado por ArchiveStudio bajo licencia Apache 2.0. Se enmarca en la familia Qwen4 y emplea una arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention), además de un Mixture of Experts con 256 expertos y embeddings de n-gramas a nivel de bigramas y trigramas. El modelo está diseñado para inferencia eficiente en secuencias largas, con una ventana de contexto nativa de 1.048.576 tokens y un coste de caché reducido.

La nomenclatura "35B-A3B" indica 35.000 millones de parámetros totales con 3.000 millones activos por token, aunque el repositorio de safetensors declara 56.823.261.843 parámetros reales, cifra que incluye los 20.000 millones de parámetros de los embeddings de n-gramas y los 2.000 millones del módulo MTP (Multi-Token Prediction). El modelo está orientado a tareas agénticas de largo horizonte, generación de código, desarrollo frontend y flujos de trabajo profesionales que requieren múltiples pasos de razonamiento.

Su relevancia actual radica en la combinación de una ventana de contexto de un millón de tokens con una arquitectura de atención híbrida que reduce drásticamente la huella de caché, además de un modo de razonamiento con niveles de esfuerzo configurables y capacidades multimodales de entrada imagen-texto. El modelo se distribuye en formato Transformers y es compatible con motores de servicio como vLLM, SGLang y TokenSpeed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE |
| Parametros totales | 56.823.261.843 (según safetensors); 35B en el LM + 20B de embeddings n-gram + 2B de MTP |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); compatible con vLLM, SGLang, TokenSpeed |

## Arquitectura y entrenamiento

El modelo emplea un layout de 40 capas organizado como 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguido de 1 × (Qwen Sparse Attention → MoE). La Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador con estructura MQA de 4 cabezas de query y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048 y el embedding de tokens tiene 248.320 entradas (con padding).

El componente MoE cuenta con 256 expertos, de los cuales se activan 8 enrutados más 1 compartido por token, con dimensión intermedia de experto 512. Incorpora además un Gated Residual con 4 ramas y rango de cuello de botella 256, embeddings de n-gramas de 10 millones de entradas (bigramas y trigramas en la capa 2) y un módulo MTP de 1 capa entrenado con múltiples pasos. El modelo pasa por etapas de preentrenamiento y postentrenamiento, aunque la model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas concretas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso con niveles de esfuerzo de pensamiento configurables y mejor separados entre sí.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante codificador de visión.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas y entrega de resultados a lo largo de múltiples rondas de interacción.
- Soporte de tool calling y function calling (la model card menciona herramientas integradas en el servicio Qwen Cloud).
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso en cada nivel de esfuerzo.
- Contexto ultra-largo de 1.048.576 tokens para documentos, repositorios o conversaciones extensas.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Agentes autónomos de largo horizonte: el modelo puede mantener una tarea durante muchas rondas de interacción gracias a su ventana de un millón de tokens y a su entrenamiento orientado a flujos de trabajo profesionales sostenidos.
- Desarrollo frontend asistido: genera componentes, maquetación y lógica de interfaz, y puede integrarse en pipelines con tool calling para previsualizar y validar resultados.
- Análisis de repositorios completos: con 1.048.576 tokens de contexto puede ingerir un repositorio mediano y responder preguntas sobre arquitectura, dependencias o deuda técnica sin fragmentar el código.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con historial largo y contexto de producto extenso, con menor coste por tarea gracias a la eficiencia de tokens.
- Procesamiento de documentación técnica con imágenes: al aceptar entrada imagen-texto, puede extraer información de diagramas, capturas de pantalla y figuras junto con el texto que las acompaña.
- Modelado 3D y desarrollo de videojuegos: la model card destaca mejoras en la generación de entregables creativos con software y herramientas profesionales.
- Automatización de flujos de trabajo de oficina: tareas de knowledge work que requieren varias herramientas encadenadas y razonamiento intermedio, con niveles de esfuerzo ajustables según el coste aceptable.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks (`score.png`) que no es legible en la información proporcionada, por lo que no se pueden transcribir cifras concretas. Los benchmarks mencionados por nombre son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (citados de Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark interno) y ChartoGraphy (con min_pixels de 4096×32×32). No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, el repositorio ocupa 113,7 GB en safetensors, lo que sitúa la inferencia en precisión completa fuera del alcance de GPUs de consumo.
- Con cuantización a 8 bits el peso aproximado rondaría los 57 GB, y a 4 bits unos 28-30 GB, aunque estas cifras son estimaciones y no están confirmadas por el autor.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, se requerirían aceleradores con 80 GB o más (A100, H100) para precisión completa.
- Cabe en GPU de consumo únicamente con cuantizaciones agresivas (4 bits o inferiores), siempre que se disponga de al menos 24-32 GB de VRAM; no confirmado por el autor.
- Opciones de despliegue: Transformers, vLLM, SGLang, TokenSpeed y API gestionada en Qwen Cloud (modelo `qwen4-35b-a3b`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | Blog de Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluación de riesgos; se desconoce el comportamiento en dominios sensibles.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado tasas de error en la información disponible.
- Idiomas soportados no declarados: no se puede garantizar calidad fuera del inglés sin evaluación previa.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del servicio Qwen Cloud si se usa la API gestionada en producción.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-04): no hay evidencia de uso en producción ni validación independiente.
- El autor del repositorio es ArchiveStudio, mientras que la model card hace referencia a Qwen y a Qwen Cloud; conviene confirmar la procedencia oficial de los pesos antes de desplegarlos.
- El tamaño real del repo (113,7 GB) es muy superior al que sugeriría un modelo de 35B, debido a los embeddings de n-gramas y al módulo MTP; esto encarece el almacenamiento y la carga en memoria.
- Los tipos de cuantización disponibles no están documentados, lo que dificulta planificar despliegues en hardware limitado.
- La ventana de un millón de tokens requiere mecanismos de atención eficiente; sin benchmarks verificables no se puede confirmar la calidad de recuperación en contextos extremos.

## Enlaces

- Hugging Face: https://huggingface.co/ArchiveStudio/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- vLLM: https://vllm.ai/
- Recipe de vLLM para Qwen4-35B-A3B: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
