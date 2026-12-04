# kadastrovy/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado por el equipo Qwen bajo licencia Apache 2.0. Se trata de un modelo Mixture of Experts (MoE) de gran esparsidad: declara 35.000 millones de parámetros en el modelo de lenguaje, de los cuales solo 3.000 millones se activan por token, a los que se suman 20.000 millones de parámetros en una tabla de embeddings de n-gramas y 2.000 millones adicionales en una cabeza MTP (multi-token prediction). El recuento real del repositorio en safetensors asciende a 56.823.261.843 parámetros.

La arquitectura combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) en un layout híbrido de 40 capas, lo que reduce drásticamente la huella de caché KV y permite una ventana de contexto nativa de 1.048.576 tokens. El modelo está orientado a tareas agénticas de largo horizonte, generación de código, desarrollo frontend, modelado 3D y flujos de trabajo profesionales sostenidos.

El modelo se distribuye en formato Transformers (safetensors) y es compatible con motores de servicio como vLLM, SGLang y TokenSpeed. Su relevancia actual radica en la combinación de esparsidad extrema en activaciones, contexto de un millón de tokens y soporte multimodal en un único artefacto abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, con MoE, embeddings de n-gramas y MTP |
| Parametros totales | 56.823.261.843 (según safetensors); 35B en LM + 20B en embeddings de n-gramas + 2B en MTP según model card |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens nativo |
| Tipos de cuantizacion | no disponible (la model card no detalla cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); compatible con vLLM, SGLang y TokenSpeed |

## Arquitectura y entrenamiento

El modelo emplea un diseño híbrido de 40 capas organizadas en 10 bloques, cada uno compuesto por tres subcapas de Gated DeltaNet seguidas de una subcapa de Qwen Sparse Attention. La Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2.048 tokens. La dimensión oculta es 2048 y el vocabulario está padded a 248.320 tokens.

La capa MoE contiene 256 expertos con 8 enrutados más 1 compartido activados por token, y dimensión intermedia de experto de 512. Se añade un gated residual de 4 ramas con rango de cuello de botella 256, una tabla de embeddings de n-gramas (bigramas y trigramas) de 10 millones de entradas en la capa 2, y una capa MTP entrenada con múltiples pasos. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, aunque indica que el modelo pasó por preentrenamiento y postentrenamiento. No se especifica si se usó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 1.048.576 tokens.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante codificador visual.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas y entrega de resultados en múltiples pasos.
- Soporte de tool calling y function calling (integrado en el servicio oficial Qwen Cloud y en los frameworks de servicio compatibles).
- Modo de razonamiento con niveles de esfuerzo (thinking effort) ajustables, según la model card.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso por ronda.
- Capacidades multilingües: no detalladas en la información disponible.

## Casos de uso

- Atención al cliente automatizada: la ventana de 1.048.576 tokens permite mantener historiales de conversación muy largos y documentación de producto en contexto sin truncamiento, reduciendo la pérdida de información en diálogos multi-turno.
- Generación de código en producción: el soporte de tool calling y su integración con vLLM y SGLang permiten incorporarlo a pipelines de CI/CD para revisión de código, generación de tests y parcheo automático.
- Desarrollo frontend y creativo: la model card destaca mejoras en código para entregables visuales, lo que lo hace adecuado para generar componentes UI, prototipos y lógica de aplicaciones web.
- Agentes autónomos de largo horizonte: tareas que requieren mantener estado durante horas o días, como investigación documental, monitorización de incidencias o flujos de trabajo administrativos multi-paso.
- Análisis de documentos extensos con imágenes: al combinar contexto de un millón de tokens y codificador visual, puede procesar informes, planos o capturas junto con su texto asociado.
- Modelado 3D y desarrollo de videojuegos asistido: generación de scripts y lógica de herramientas profesionales, según las capacidades declaradas en la model card.
- Despliegue autoalojado eficiente: con solo 3B de parámetros activos por token, es viable en infraestructura propia con SGLang o vLLM para cargas de trabajo de alto throughput.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en formato texto en la información proporcionada. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 113,7 GB en safetensors, por lo que en precisión completa requiere al menos ~114 GB de memoria, repartibles entre varias GPU.
- Cuantizaciones: no se detallan en la model card; a falta de datos oficiales, el despliegue en consumer GPU requeriría cuantizaciones de la comunidad no confirmadas.
- GPU recomendadas: para servicio en precisión completa, múltiples A100/H100; el tamaño del repositorio hace inviable una única GPU de 80 GB sin cuantización.
- Despliegue: vLLM, SGLang y TokenSpeed son los motores recomendados por el autor; también es compatible con Transformers.
- Latencia y throughput: no disponibles; la model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B totales (35B LM + 20B n-gram + 2B MTP) / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | Blog de Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes sobre modelos comparables de la misma categoría en la información proporcionada para establecer una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un modelo entrenado con datos web a gran escala, es previsible que herede sesgos de esos datos.
- Riesgo de alucinación: no cuantificado en la información disponible; el modo de razonamiento no elimina el riesgo en tareas factuales.
- Idiomas soportados: no especificados, lo que impide garantizar calidad multilingüe fuera del inglés y chino sin evaluación previa.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del servicio Qwen Cloud si se usa la API oficial.
- El recuento real de parámetros (56,8B) difiere del nombre comercial (35B), lo que puede afectar a la planificación de memoria y almacenamiento.
- La model card no detalla cuantizaciones oficiales, por lo que el despliegue en hardware limitado depende de conversiones de la comunidad no validadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es una publicación reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/kadastrovy/Qwen4-35B-A3B
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Cookbook SGLang: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- SGLang: https://www.sglang.io/
- vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
