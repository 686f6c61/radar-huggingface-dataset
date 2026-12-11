# lilsosa4/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado bajo el identificador lilsosa4/Qwen4-35B-A3B en Hugging Face. Según la model card, forma parte de la serie abierta Qwen4 y emplea una arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention), lo que le permite alcanzar una ventana de contexto nativa de 1.048.576 tokens con una huella de caché reducida. El modelo se distribuye con licencia Apache 2.0 y pesos en formato safetensors compatibles con transformers, vLLM, SGLang y TokenSpeed.

La arquitectura es de tipo Mixture of Experts (MoE) con 256 expertos, de los cuales se activan 8 enrutados más 1 compartido por token. La model card declara 35B de parámetros en el modelo de lenguaje con 3B activados, más 20B de embeddings n-gram y 2B del módulo MTP (Multi-Token Prediction). No obstante, el recuento real de parámetros en los safetensors asciende a 56.823.261.843 (unos 56,8B), lo que incluye los embeddings n-gram y el módulo MTP. El repositorio ocupa 113,7 GB.

El modelo está orientado a cargas de trabajo agénticas de largo horizonte, generación de código para entregables visuales (frontend, modelado 3D, desarrollo de videojuegos) y eficiencia de tokens en tareas multi-turno. Su pipeline declarado es image-text-to-text, por lo que admite entradas multimodales de imagen y texto. En el momento de la consulta el repositorio registra 0 descargas y 0 likes, y la model card no especifica los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, con MoE y embeddings n-gram |
| Parametros totales | 56.823.261.843 según safetensors; la model card declara 35B en el LM + 20B de embeddings n-gram + 2B de MTP |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo sigue un diseño de 40 capas con dimensión oculta de 2048 y un layout oculto de 10 bloques compuestos por 3 repeticiones de (Gated DeltaNet → MoE) seguidas de 1 repetición de (Qwen Sparse Attention → MoE). Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, dimensión de RoPE 64 y un indexador con estructura MQA de 4 cabezas de consulta y 1 cabeza de clave compartida, con dimensión de cabeza 128 y un presupuesto de 512 bloques o 2048 tokens. La capa MoE cuenta con 256 expertos, 8 enrutados más 1 compartido activados, y dimensión intermedia de experto 512. Incorpora además un residual con compuertas de 4 ramas y rango de cuello de botella 256.

El vocabulario de tokens es de 248.320 entradas (con padding) tanto en la entrada como en la salida, y se añaden 10.000.000 de embeddings n-gram (bigramas y trigramas) en la capa 2, que la model card describe como una mejora de calidad sin coste adicional de cómputo ni memoria de acelerador. El módulo MTP consta de 1 capa entrenada con múltiples pasos y, según la actualización del 7 de diciembre de 2026, se revisó para mejorar la velocidad de generación sin alterar los pesos principales del modelo. La model card indica que el modelo pasó por preentrenamiento y postentrenamiento, pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en tareas de conocimiento profesional y flujos de trabajo industriales, según la benchmark propia Work360 citada en la model card.
- Procesamiento multimodal image-text-to-text gracias al codificador de visión integrado.
- Capacidades agénticas de largo horizonte: la model card menciona mejoras sustanciales en tareas que requieren entrega sostenida a lo largo del tiempo.
- Generación de código para entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso en todos los niveles de esfuerzo, con niveles de esfuerzo claramente separados.
- Modo de razonamiento con niveles de esfuerzo configurables (la model card menciona "effort levels", sin detallar los valores).
- Decodificación acelerada mediante el módulo MTP (Multi-Token Prediction).
- Compatibilidad con motores de servicio de producción: transformers, vLLM, SGLang y TokenSpeed.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque la model card menciona herramientas integradas oficiales en el servicio Qwen Cloud.

## Casos de uso

- Asistentes agénticos de largo horizonte: el modelo puede mantener tareas de múltiples pasos durante sesiones prolongadas gracias a su contexto nativo de 1.048.576 tokens y a su arquitectura de caché reducida, adecuada para flujos de trabajo que requieren entrega sostenida.
- Desarrollo frontend asistido: generación de componentes y maquetación a partir de descripciones o capturas de imagen, aprovechando el codificador de visión y las capacidades de código para entregables visuales.
- Modelado 3D y desarrollo de videojuegos: la model card cita explícitamente estos escenarios como áreas donde Qwen4 mejora el rendimiento con software y herramientas profesionales.
- Automatización de flujos de trabajo profesionales: la benchmark Work360 evalúa capacidades en flujos industriales y profesionales, lo que sugiere uso en tareas de conocimiento estructurado con contexto documental extenso.
- Procesamiento de documentos largos con imagen y texto: informes, contratos o expedientes que combinan páginas escaneadas y texto, aprovechando la ventana de un millón de tokens y la entrada multimodal.
- Despliegue self-hosted de alto rendimiento: con 3B de parámetros activos y compatibilidad con vLLM, SGLang y TokenSpeed, es apto para servir en producción con coste de cómputo por token reducido frente a modelos densos de tamaño comparable.
- Evaluación de agentes en entornos de terminal y automatización: la model card cita benchmarks como Terminal Bench 4.1 y AutomationBench-AA, lo que indica uso previsto en tareas de automatización de terminal y flujos operativos.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero no presenta los valores numéricos en texto. Los benchmarks citados son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (fuente: Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark propio) y ChartoGraphy (con min_pixels configurado a 4096×32×32). No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, el repositorio completo en safetensors ocupa 113,7 GB, por lo que la inferencia en precisión completa requiere varios aceleradores; la cuantización reduciría el requisito, pero no se detallan tipos de cuantización soportados.
- GPU recomendadas: no especificadas en la información disponible. Por el tamaño del repositorio, el despliegue en precisión completa requiere GPUs de centro de datos con memoria agregada superior a 100 GB (por ejemplo, múltiples A100 o H100).
- ¿Cabe en GPU de consumo? No confirmado. Con 3B de parámetros activos el cómputo por token es bajo, pero el peso total de los safetensors (113,7 GB) excede la memoria de cualquier GPU de consumo individual en precisión completa; haría falta cuantización, cuyos formatos no se detallan.
- Opciones de despliegue: transformers, vLLM, SGLang y TokenSpeed, según la model card.
- Latencia y throughput estimados: no disponibles. La model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes, además de motores dedicados como SGLang, vLLM y TokenSpeed para producción.

## Comparativa con modelos similares

No se dispone de datos verificados de modelos comparables en la información proporcionada (parámetros, contexto, rendimiento y licencia de alternativas). La model card menciona Qwen4-Max como modelo insignia de la misma serie y Qwen3.8-Flash-Next como predecesor de la arquitectura, pero no aporta especificaciones comparables. Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; como modelo generativo de lenguaje, es susceptible de producir contenido incorrecto, especialmente en tareas de conocimiento profesional sin verificación.
- Idiomas soportados: no especificados en la model card, lo que impide confirmar cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos de los componentes de terceros y del servicio Qwen Cloud si se usa la API oficial.
- Discrepancia en el recuento de parámetros: la model card declara 35B en el LM más 20B de embeddings n-gram y 2B de MTP, mientras que los safetensors suman 56,8B; conviene tenerlo en cuenta al planificar memoria.
- Tipos de cuantización no documentados: no se confirma compatibilidad con GGUF, GPTQ, AWQ u otros formatos, lo que limita el despliegue en hardware de consumo.
- Repositorio sin tracción verificable: 0 descargas y 0 likes en el momento de la consulta; el autor es lilsosa4 y no se confirma que sea un canal oficial de Qwen, pese a que la model card reproduce material de la serie Qwen4.
- Resultados de benchmarks no numéricos: la model card solo enlaza una imagen, sin cifras verificables en texto.
- Fecha de creación futura (2026-12-11) y actualización del MTP el 2026-12-07: coherencia temporal que conviene verificar antes de usar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/lilsosa4/Qwen4-35B-A3B
- Qwen Cloud (servicio oficial citado): https://www.qwencloud.com
- Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb (enlace truncado en la model card)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
