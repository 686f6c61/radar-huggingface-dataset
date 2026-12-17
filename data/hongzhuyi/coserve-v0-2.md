# hongzhuyi/coserve-v0.2

## Resumen

coserve-v0.2 es un repositorio de pesos publicado por el usuario hongzhuyi en Hugging Face que contiene una variante del modelo Qwen4-35B-A3B, un modelo de lenguaje causal con codificador de visión etiquetado como `qwen4_moe` y con pipeline `image-text-to-text`. El modelo emplea una arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention) combinada con mezcla de expertos (MoE), con 35 000 millones de parámetros totales y 3 000 millones activos, más 20 000 millones adicionales en embeddings n-gram y 2 000 millones en un módulo de predicción multi-token (MTP).

Su relevancia radica en la ventana de contexto nativa de 1 048 576 tokens y en su orientación a cargas agénticas de largo horizonte, con mejoras declaradas en eficiencia de tokens y en tareas de programación visual y creativa. La licencia es Apache 2.0, lo que facilita el uso comercial, y los pesos se distribuyen en formato safetensors compatible con Transformers, vLLM, SGLang y TokenSpeed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión |
| Parametros totales | 56 823 261 843 (35B LM + 20B embeddings n-gram + 2B MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1 048 576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre un diseño causal con codificador de visión. El bloque de lenguaje tiene dimensión oculta de 2048, 40 capas y un layout de 10 repeticiones de la secuencia 3 × (Gated DeltaNet → MoE) seguida de 1 × (Qwen Sparse Attention → MoE). La Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, dimensión de RoPE de 64, un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimensión 128) y un presupuesto de 512 bloques o 2048 tokens.

La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de 512. El modelo incorpora un residual con compuerta de 4 ramas y rango de cuello de botella 256, además de 10 000 000 de embeddings n-gram (bigramas y trigramas) en la capa 2, con vocabulario de entrada y salida de 248 320 tokens (con padding). El módulo MTP tiene 1 capa y se entrenó con múltiples pasos; una actualización de diciembre de 2026 mejoró la velocidad de generación sin modificar los pesos principales. El proceso declara fases de preentrenamiento y postentrenamiento, pero no se detallan el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en contexto largo, con ventana nativa de 1 048 576 tokens.
- Comprensión de imagen y texto (pipeline `image-text-to-text`) mediante codificador de visión.
- Capacidades agénticas de largo horizonte orientadas a flujos de trabajo profesionales sostenidos.
- Programación, incluidos entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso en todos los niveles de esfuerzo.
- Compatibilidad con motores de servicio como vLLM, SGLang y TokenSpeed.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de conocimiento profesional de largo horizonte: el modelo puede mantener tareas prolongadas con entregables sostenidos gracias a su ventana de 1 048 576 tokens y a su entrenamiento orientado a flujos de trabajo industriales.
- Desarrollo frontend asistido: genera y revisa código de interfaces con contexto amplio del repositorio y de los requisitos visuales, apoyándose en el codificador de visión para interpretar capturas o diseños.
- Modelado 3D y desarrollo de videojuegos: integrado en herramientas profesionales, puede producir y ajustar entregables creativos con contexto de proyecto extenso.
- Análisis de documentos extensos con imágenes: al combinar visión y contexto de un millón de tokens, permite procesar informes, planos o capturas junto con texto asociado en una sola pasada.
- Agentes de automatización de tareas: su orientación a razonamiento multi-paso y su eficiencia de tokens reducen el coste por tarea en pipelines agénticos.
- Despliegue autoalojado de alto rendimiento: con solo 3B parámetros activos y atención lineal, es adecuado para servir en infraestructura propia con vLLM, SGLang o TokenSpeed, reduciendo la huella de caché KV.
- Evaluación de modelos en I+D: investigadores pueden reproducir comparativas sobre benchmarks agénticos y de visión usando los pesos abiertos bajo Apache 2.0.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en formato texto en la información proporcionada.

No se han publicado resultados de benchmarks en formato tabular en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 56,8B parámetros totales en safetensors y un repositorio de 113,7 GB, la inferencia en precisión completa requiere varios aceleradores. Al activar solo 3B parámetros por token, el coste computacional por paso es reducido, pero la memoria de pesos sigue siendo elevada.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría esperar GPU de centro de datos como A100, H100 o H200 en configuraciones multi-GPU.
- Cabe en GPU de consumo: no disponible; el tamaño del repositorio (113,7 GB) supera la VRAM de las GPU de consumo habituales en precisión completa, por lo que requeriría cuantización no documentada.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card.
- Latencia y throughput estimados: no disponible; la model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| coserve-v0.2 (Qwen4-35B-A3B) | 35B (3B activos) + 20B n-gram + 2B MTP | 1 048 576 | Apache 2.0 | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | API Qwen Cloud |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar parámetros, contexto y rendimiento con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como modelo generativo de lenguaje, existe riesgo inherente no documentado en la model card.
- Limitaciones de contexto o idioma: los idiomas soportados no están declarados; el contexto nativo es de 1 048 576 tokens, pero no se documenta el rendimiento en longitudes cercanas al límite.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar los términos del autor del repositorio y de los componentes derivados.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad; la model card corresponde a la familia Qwen4-35B-A3B y no documenta cambios específicos de esta variante coserve-v0.2. No se detallan cuantizaciones disponibles ni requisitos de hardware verificados.
- El módulo MTP fue actualizado en diciembre de 2026 para mejorar la velocidad de generación; la model card afirma que la calidad de salida no se ve afectada, pero no aporta mediciones.

## Enlaces

- Hugging Face: https://huggingface.co/hongzhuyi/coserve-v0.2
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
