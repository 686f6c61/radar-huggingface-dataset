# 1ogyash/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado por 1ogyash en Hugging Face bajo licencia Apache 2.0, con fecha de creación del 14 de diciembre de 2026. Se trata de un modelo de arquitectura híbrida que combina atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention) con un diseño Mixture of Experts (MoE) de 256 expertos, de los cuales se activan 8 enrutados más 1 compartido. El modelo declara 35.000 millones de parámetros totales con 3.000 millones activos, a los que se suman 20.000 millones de parámetros de embedding n-gram y 2.000 millones del módulo MTP (Multi-Token Prediction). El recuento real de pesos en el Hub asciende a 56.823.261.843 parámetros.

El modelo resuelve el problema de la inferencia eficiente en contextos largos y tareas agénticas de horizonte extendido. Gracias a su ventana de contexto nativa de 1.048.576 tokens y a un diseño de caché reducido por la atención lineal, está pensado para despliegues locales y autoalojados, así como para servir mediante APIs. Su pipeline declarado es image-text-to-text, lo que indica capacidades de visión además de generación de texto.

La relevancia actual del modelo radica en su combinación de eficiencia (solo 3B parámetros activos por token) con una ventana de contexto de un millón de tokens y soporte multimodal, características que lo sitúan en la categoría de modelos abiertos de gran contexto orientados a agentes y productividad. La model card menciona compatibilidad con Transformers, vLLM, SGLang y TokenSpeed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con encoder de visión |
| Parametros totales | 35B (más 20B de embedding n-gram y 2B de MTP); recuento de pesos en el Hub: 56.823.261.843 |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

El modelo emplea un layout híbrido de 40 capas organizado como 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguido de 1 × (Qwen Sparse Attention → MoE). La Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, dimensión de RoPE de 64, y un indexador con estructura MQA de 4 cabezas de consulta y 1 cabeza de clave compartida con dimensión 128; el presupuesto de atención dispersa es de 512 bloques o 2048 tokens. La dimensión oculta es 2048, el embedding de tokens es de 248.320 (con padding) y el embedding n-gram alcanza 10.000.000 de bigramas/trigramas en la capa 2. El bloque MoE cuenta con 256 expertos, 8 enrutados más 1 compartido, con dimensión intermedia de experto de 512. Incorpora además un residual con compuerta de 4 ramas y rango de cuello de botella 256, y un módulo MTP de 1 capa entrenado con múltiples pasos.

El modelo se sometió a preentrenamiento y postentrenamiento. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es la combinación de atención lineal y dispersa para reducir drásticamente la huella de caché en secuencias largas, junto con los embeddings n-gram que mejoran la calidad sin coste adicional de cómputo ni memoria. El módulo MTP se actualizó el 7 de diciembre de 2026 para mejorar la velocidad de generación sin alterar los pesos principales.

## Capacidades

- Generación de texto y razonamiento en contextos de hasta 1.048.576 tokens.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text), con encoder de visión.
- Capacidades de codificación, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales, según la model card.
- Soporte de tool calling y function calling, con herramientas oficiales integradas en el servicio Qwen Cloud.
- Capacidades agénticas de horizonte largo y razonamiento multi-paso, con benchmarks específicos de agentes (Terminal Bench, APEX-Agents, AutomationBench).
- Modo de pensamiento (thinking) con niveles de esfuerzo diferenciados y pensamiento más conciso por ronda.
- Eficiencia de tokens mejorada: menos rondas de interacción y menor coste por tarea.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agentes autónomos de larga duración: el modelo puede mantener el estado de una tarea a lo largo de miles de interacciones gracias a su ventana de 1M tokens y a su entrenamiento orientado a horizonte largo, lo que lo hace adecuado para automatizaciones que requieren planificación sostenida.
- Análisis de repositorios de código completos: con un millón de tokens de contexto puede ingerir bases de código extensas y responder preguntas de arquitectura o refactorización sin fragmentar el contexto.
- Desarrollo frontend y creativo asistido: la model card destaca su rendimiento en entregables visuales y creativos, por lo que encaja en pipelines de generación de interfaces y prototipos.
- Procesamiento de documentos largos con imágenes: al ser image-text-to-text, puede extraer información de informes escaneados, gráficos y tablas dentro de flujos documentales extensos.
- Automatización de flujos de trabajo profesionales: los benchmarks Work360 y AutomationBench sugieren su uso en tareas de conocimiento industrial y profesional repetitivas.
- Despliegue local en hardware contenido: con solo 3B parámetros activos por token, es viable en entornos autoalojados donde un modelo denso de 35B no cabría, manteniendo calidad de modelo grande.
- Atención al cliente multi-turno: la ventana de contexto larga permite conservar historiales extensos y documentos de referencia sin truncamiento.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Qwen4-35B-A3B Benchmark Results) pero no proporciona los valores numéricos en texto. Los benchmarks mencionados son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA (citados de Artificial Analysis), APEX-Agents v1.1 (citado del leaderboard de Mercor), Work360 (benchmark propio) y ChartoGraphy. No se han publicado los valores numéricos en la información disponible, por lo que no se presenta tabla comparativa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo con 56.823 millones de parámetros en pesos completos requiere aproximadamente 114 GB en FP16/BF16; en cuantizaciones de 8 bits rondaría 57 GB y en 4 bits unos 28-30 GB, aunque estas cifras no están confirmadas por el autor.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, un despliegue en precisión completa requeriría GPUs de 80 GB (A100, H100) o múltiples GPUs; las cuantizaciones de 4 bits podrían caber en GPUs de consumo como RTX 4090 (24 GB) o RTX 5090, si bien esto no está verificado.
- Cabe en GPU de consumo: probablemente en cuantización de 4 bits, sin confirmación oficial.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card. También se menciona el servicio gestionado Qwen Cloud.
- Latencia y throughput estimados: no disponibles. La model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

No se dispone de datos verificables de modelos comparables en la información proporcionada. La model card menciona Qwen4-Max como modelo insignia de la misma familia, pero no ofrece especificaciones comparables. No disponible.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos ni evaluación de riesgos; se desconoce el comportamiento en dominios sensibles.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado métricas de fidelidad factual.
- Idiomas soportados no especificados; no se puede garantizar calidad multilingüe fuera del inglés.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), el modelo se distribuye con fecha futura (diciembre de 2026) y procede de un autor no oficial (1ogyash), no del equipo de Qwen; conviene verificar la procedencia y autenticidad de los pesos antes de usarlo en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- El tamaño del repositorio (113,7 GB) implica requisitos de almacenamiento y transferencia considerables.
- No se han publicado detalles sobre el dataset de entrenamiento ni sobre alineación (RLHF/DPO), lo que dificulta evaluar sesgos y robustez.
- La ventana de contexto de 1M tokens no garantiza rendimiento uniforme en toda su longitud; no se han publicado evaluaciones de degradación por posición.

## Enlaces

- Hugging Face: https://huggingface.co/1ogyash/Qwen4-35B-A3B
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Overview del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard de APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
