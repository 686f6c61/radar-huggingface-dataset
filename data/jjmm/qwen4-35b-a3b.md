# jjmm/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión, publicado en el repositorio `jjmm/Qwen4-35B-A3B` como réplica (mirror) del modelo original `Qwen/Qwen4-35B-A3B` bajo licencia Apache-2.0. Se trata de un modelo de tipo Mixture of Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, al que se suman 20.000 millones de parámetros de embeddings n-gram y 2.000 millones correspondientes al módulo de predicción multi-token (MTP). El repositorio ocupa 113,7 GB y los metadatos del Hub informan de 56.823.261.843 parámetros totales en los pesos.

La relevancia del modelo radica en su arquitectura híbrida de atención: combina capas de Gated DeltaNet (atención lineal) con capas de Qwen Sparse Attention, lo que reduce drásticamente la huella de caché KV y permite una ventana de contexto nativa de 1.048.576 tokens. Está orientado a cargas de trabajo agénticas de largo horizonte, generación de código para entregables visuales y creativos, y despliegue autoalojado con motores de inferencia como vLLM, SGLang o TokenSpeed.

El pipeline declarado es `image-text-to-text`, por lo que el modelo acepta entradas multimodales de imagen y texto. La model card destaca mejoras en eficiencia de tokens (menos rondas de interacción y razonamiento más conciso) y una separación más clara entre niveles de esfuerzo de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, con MoE y embeddings n-gram |
| Parametros totales | 35B en el LM + 20B de embeddings n-gram + 2B de MTP (56.823.261.843 parámetros en los pesos del Hub) |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato Hugging Face Transformers) |

## Arquitectura y entrenamiento

El modelo sigue un diseño de 40 capas con un patrón repetido 10 veces: tres bloques de (Gated DeltaNet → MoE) seguidos de un bloque de (Qwen Sparse Attention → MoE). La dimensión oculta es 2048 y el vocabulario de embeddings de tokens es de 248.320 (con padding). La Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64, un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimensión 128) y un presupuesto de 512 bloques o 2048 tokens.

La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto de 512. Además, el modelo incorpora un Gated Residual con 4 ramas y rango de cuello de botella 256, y un módulo MTP de 1 capa entrenado con múltiples pasos. Los embeddings n-gram (bigramas y trigramas en la capa 2) suman 10.000.000 de entradas y mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador, según la model card.

El entrenamiento se realizó en dos fases (pre-entrenamiento y post-entrenamiento), aunque la información disponible no detalla el número de tokens, la composición del dataset ni si se aplicaron técnicas concretas de RLHF o DPO. La actualización del 7 de diciembre de 2026 modificó únicamente el módulo MTP para acelerar la generación, manteniendo sin cambios los pesos principales.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables, según la model card.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`), con codificador de visión.
- Generación de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas y flujos de trabajo de conocimiento.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso por ronda.
- Contexto extenso de 1.048.576 tokens para tareas que requieren manejo de documentos o historiales muy largos.
- Compatibilidad con motores de servicio como Hugging Face Transformers, vLLM, SGLang y TokenSpeed.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales extensos gracias a su ventana de 1.048.576 tokens y a la caché KV reducida de la atención lineal, lo que abarata el mantenimiento de sesiones largas.
- Generación de código en producción: su especialización en frontend, 3D y videojuegos lo hace adecuado para pipelines de asistencia al desarrollo y generación de entregables visuales, integrándose mediante vLLM o SGLang.
- Agentes autónomos de largo horizonte: tareas que requieren múltiples pasos y ejecución sostenida en el tiempo, como la automatización de flujos de trabajo de conocimiento, aprovechando la mejora en eficiencia de tokens y la reducción de rondas de interacción.
- Análisis de documentos extensos con imágenes: al combinar el codificador de visión con un contexto de un millón de tokens, puede procesar informes, contratos o manuales técnicos con figuras y tablas.
- Despliegue autoalojado en infraestructura propia: con solo 3B de parámetros activos, el coste de inferencia por token es bajo, lo que permite servir el modelo en clústeres modestos con motores dedicados.
- Asistente de productividad empresarial: la model card menciona el benchmark interno Work360 para flujos industriales y profesionales, lo que respalda su uso en tareas de asistencia al trabajo de conocimiento.
- Procesamiento de vídeo o secuencias visuales largas: no disponible en la información proporcionada más allá del pipeline image-text-to-text.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero los valores numéricos no están disponibles en el texto proporcionado. Los benchmarks mencionados en las notas al pie son:

| Benchmark | Fuente | Resultado |
|---|---|---|
| Terminal Bench 4.1 | Artificial Analysis | no disponible |
| FrontierCode-AA 2.0 | Artificial Analysis | no disponible |
| AA-Briefcase v1.1 | Artificial Analysis | no disponible |
| AutomationBench-AA | Artificial Analysis | no disponible |
| APEX-Agents v1.1 | Mercor leaderboard | no disponible |
| Work360 | Benchmark interno | no disponible |
| ChartoGraphy | Evaluación propia (min_pixels 4096×32×32) | no disponible |

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, el repositorio en safetensors ocupa 113,7 GB, lo que corresponde a los pesos completos en precisión de entrenamiento; con cuantización a 8 bits o 4 bits el requisito se reduciría aproximadamente a la mitad o a un cuarto, pero no se confirman formatos de cuantización soportados.
- GPU recomendadas: no disponible. La model card recomienda motores de servicio dedicados (SGLang, vLLM, TokenSpeed) para cargas de producción o alto throughput.
- Cabe en GPU de consumo: no disponible. Con 35B de parámetros totales y 3B activos, el modelo es candidato a despliegue en GPU de gama alta de consumo si se cuantiza, pero no hay datos confirmados.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, TokenSpeed. También existe servicio gestionado en Qwen Cloud bajo el nombre `qwen4-35b-a3b`.
- Latencia y throughput estimados: no disponible. La model card indica que la eficiencia y el throughput varían significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B / 3B (+20B n-gram +2B MTP) | 1.048.576 | Apache-2.0 | Hugging Face y Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible (flagship de la serie Qwen4) |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría. La model card menciona Qwen4-Max como el modelo insignia de la serie y Qwen3.8-Flash-Next como referencia previa de la comunidad, pero no aporta parámetros, contexto ni resultados comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible; se trata de un modelo de lenguaje generativo y debe asumirse el riesgo habitual en producción.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no está disponible; el contexto nativo es de 1.048.576 tokens, pero no se detallan degradaciones más allá de esa longitud.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el repositorio es una réplica de terceros (`jjmm`) del modelo original de Qwen, por lo que conviene verificar la procedencia de los pesos antes de usarlos en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que no permite validar su adopción ni la integridad de los artefactos.
- La model card indica que la eficiencia y el throughput varían significativamente entre frameworks; es necesario usar versiones recientes de vLLM, SGLang o TokenSpeed para un rendimiento óptimo.
- El módulo MTP se actualizó el 7 de diciembre de 2026; los pesos principales no cambiaron, pero conviene fijar la revisión del repositorio en producción.
- No se dispone de información sobre cuantizaciones oficiales ni sobre el comportamiento del modelo en GPU de consumo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jjmm/Qwen4-35B-A3B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio gestionado Qwen Cloud: https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
