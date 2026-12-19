# khalilcoucou/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) de tipo Mixture of Experts (MoE) desarrollado dentro de la serie Qwen4 de Alibaba. Combina 35.000 millones de parámetros totales con solo 3.000 millones activos por token, a los que se suman 20.000 millones de parámetros de embeddings n-gram y 2.000 millones correspondientes a un módulo de Multi-Token Prediction (MTP). El repositorio de Hugging Face está publicado por el usuario `khalilcoucou` bajo licencia Apache 2.0 y ocupa 113,7 GB en formato safetensors.

Su principal innovación es una arquitectura híbrida que alterna capas de Gated DeltaNet (atención lineal) con capas de Qwen Sparse Attention (atención dispersa con un presupuesto de 2048 tokens), lo que reduce drásticamente la huella de caché KV y permite una ventana de contexto nativa de 1.048.576 tokens. Está orientado a cargas de trabajo agénticas de largo horizonte: automatización de flujos de trabajo, generación de código para entregables visuales (frontend, modelado 3D, desarrollo de videojuegos) y tareas que requieren múltiples rondas de interacción con razonamiento conciso.

La relevancia actual del modelo radica en su relación entre capacidad y coste de inferencia: al activar solo 3B de parámetros por token, puede servirse en infraestructura mucho más modesta que un modelo denso de 35B, manteniendo un contexto de un millón de tokens y capacidades multimodales de entrada imagen-texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con encoder de visión |
| Parametros totales | 35B (más 20B de embeddings n-gram y 2B de MTP; 56.823.261.843 en metadatos del Hub) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | No disponible (el repositorio publica pesos safetensors sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

El modelo sigue un diseño causal con encoder de visión y un layout de 40 capas organizado en 10 bloques de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. La Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave-valor, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimensión 128), con un presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048, el vocabulario y la salida LM tienen 248.320 entradas (con padding) y se añaden 10.000.000 de embeddings n-gram (bigramas y trigramas) en la capa 2. El bloque MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de 512 por experto. Incorpora además un Gated Residual de 4 ramas con rango de cuello de botella 256, y un módulo MTP de 1 capa entrenado con múltiples pasos.

El entrenamiento cubre fases de pre-entrenamiento y post-entrenamiento, aunque la model card no detalla el número de tokens, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO. La actualización del 7 de diciembre de 2026 modificó únicamente el módulo MTP para mejorar la velocidad de generación, sin alterar los pesos principales. Las innovaciones destacadas por el autor son la combinación de atención lineal y dispersa para reducir la caché KV, los embeddings n-gram para mejorar calidad sin coste adicional de cómputo o memoria, y una mayor eficiencia de tokens con razonamiento más conciso por nivel de esfuerzo.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta entradas de imagen y texto (`image-text-to-text`) y produce respuestas textuales.
- Razonamiento de largo horizonte y agentes: diseñado para tareas sostenidas de múltiples pasos con menor número de rondas de interacción.
- Generación de código, incluido código para entregables visuales y creativos: frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Contexto ultra-largo de 1.048.576 tokens, adecuado para documentos extensos, bases de código completas y sesiones agénticas prolongadas.
- Decodificación especulativa mediante el módulo MTP de 1 capa, que acelera la generación.
- Compatibilidad con motores de servicio de producción: Transformers, vLLM, SGLang y TokenSpeed.
- Niveles de esfuerzo de razonamiento diferenciados (la model card menciona "effort levels" con separación más clara entre ellos).
- Soporte de tool calling y function calling: no se detalla explícitamente en la información disponible, aunque la orientación agéntica y la mención de "herramientas integradas oficiales" en Qwen Cloud sugieren soporte; no confirmado para los pesos abiertos.
- Capacidades multilingües: no disponible.

## Casos de uso

- Automatización de flujos de trabajo agénticos de largo horizonte: el modelo puede mantener sesiones de múltiples pasos con un contexto de 1M de tokens, lo que permite conservar el estado completo de tareas prolongadas sin truncar el historial.
- Generación de código frontend y de videojuegos: su entrenamiento orientado a entregables visuales y su soporte de herramientas lo hacen adecuado para pipelines que generan y validan código de interfaz o lógica de juego.
- Análisis de documentos extensos con imágenes: al aceptar entrada image-text-to-text y disponer de contexto de un millón de tokens, puede procesar informes, manuales o expedientes completos con figuras y tablas en una sola pasada.
- Asistentes de conocimiento profesional: la model card destaca su entrenamiento sobre flujos de trabajo de conocimiento (industria y profesiones), lo que lo hace apto para asistentes internos que responden sobre documentación corporativa.
- Servicio de inferencia de bajo coste: con solo 3B de parámetros activos, puede desplegarse en vLLM, SGLang o TokenSpeed para cargas de alta concurrencia donde un modelo denso de 35B sería prohibitivo.
- Investigación en arquitecturas híbridas de atención: su combinación de Gated DeltaNet, atención dispersa y embeddings n-gram lo convierte en un objeto de estudio para experimentos de eficiencia en secuencias largas.
- Evaluación de agentes con herramientas: los benchmarks citados (Terminal Bench, APEX-Agents, AutomationBench) indican que está pensado para entornos de agente con ejecución de comandos y automatización, por lo que encaja en suites de evaluación de agentes.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (`score.png`) y referencias a evaluaciones externas, pero no se proporcionan cifras numéricas en el texto disponible. Los benchmarks mencionados son:

| Benchmark | Fuente | Resultado |
|---|---|---|
| Terminal Bench 4.1 | Artificial Analysis | No disponible (solo imagen) |
| FrontierCode-AA 2.0 | Artificial Analysis | No disponible (solo imagen) |
| AA-Briefcase v1.1 | Artificial Analysis | No disponible (solo imagen) |
| AutomationBench-AA | Artificial Analysis | No disponible (solo imagen) |
| APEX-Agents v1.1 | Mercor leaderboard | No disponible (solo imagen) |
| Work360 | Benchmark interno del autor | No disponible (solo imagen) |
| ChartoGraphy | Evaluación propia (min_pixels 4096×32×32) | No disponible (solo imagen) |

No se han publicado resultados numéricos de benchmarks en la información textual disponible; las cifras solo aparecen en la imagen enlazada, que no es legible en este contexto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia estructural, los pesos completos en safetensors ocupan 113,7 GB (lo que incluye los 20B de embeddings n-gram y el MTP), por lo que la carga en precisión completa exige al menos ~114 GB de memoria; con cuantización a 8 bits o 4 bits el requisito se reduciría aproximadamente a la mitad o a un cuarto, pero no hay datos oficiales de cuantizaciones publicadas.
- GPU recomendadas: no disponibles explícitamente. Por tamaño de pesos, se necesitarían GPUs de 80 GB o superiores (A100 80GB, H100, H200) para precisión completa; el modelo no cabe en una GPU de consumo (RTX 4090 de 24 GB) sin cuantización agresiva y descarga de embeddings.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card. No se menciona soporte para llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. La model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes, pero no aporta cifras.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para comparar con modelos concretos de la misma categoría (MoE multimodal de ~35B con contexto de 1M). La model card menciona otros modelos de la familia (Qwen3.8-Flash-Next, Qwen4-Max) pero sin especificaciones comparables. Por tanto:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face (repo `khalilcoucou/Qwen4-35B-A3B`) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta una evaluación específica; como modelo generativo de lenguaje, existe riesgo inherente, especialmente en tareas de conocimiento profesional.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe ni calidad por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el repositorio está publicado por un usuario tercero (`khalilcoucou`), no por el canal oficial de Qwen, por lo que conviene verificar la procedencia de los pesos antes de usarlos en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- El tamaño del repo (113,7 GB) excede con mucho los 35B de parámetros del modelo, debido a los 20B de embeddings n-gram y al MTP; esto incrementa los requisitos de almacenamiento y memoria en la carga.
- El módulo MTP se actualizó el 7 de diciembre de 2026; si se usan versiones antiguas de frameworks de inferencia puede haber incompatibilidades.
- La model card recomienda encarecidamente usar las últimas versiones de los frameworks de servicio; versiones desactualizadas pueden degradar el rendimiento o fallar.
- No se detalla si el soporte de tool calling está disponible en los pesos abiertos o solo en la API gestionada de Qwen Cloud.
- El contexto de 1M de tokens es nativo, pero el coste real de memoria y latencia en secuencias tan largas depende del framework y del hardware, y no se aportan cifras.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/khalilcoucou/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado, modelo `qwen4-35b-a3b`): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb (URL truncada en la información disponible)
- Artificial Analysis (fuente de benchmarks): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
