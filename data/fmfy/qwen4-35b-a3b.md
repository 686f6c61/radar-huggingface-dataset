# fmfy/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado por el usuario fmfy en Hugging Face bajo licencia Apache 2.0, con arquitectura `qwen4_moe` y pipeline `image-text-to-text`. Combina un decodificador de mezcla de expertos (MoE) de 35 000 millones de parámetros totales con 3000 millones activos, más 20 000 millones de parámetros en embeddings de n-gramas y 2000 millones en un módulo de predicción multi-token (MTP). El repositorio ocupa 113,7 GB y los metadatos del Hub reportan 56 823 261 843 parámetros totales en los pesos.

Su relevancia técnica radica en la arquitectura híbrida de atención: capas alternas de Gated DeltaNet (atención lineal) y Qwen Sparse Attention, lo que permite una ventana de contexto nativa de 1 048 576 tokens con una huella de caché drásticamente reducida. Además, incorpora embeddings de n-gramas (bigramas/trigramas en la capa 2) para mejorar la calidad sin coste de cómputo adicional.

La model card lo enmarca en la serie Qwen4 orientada a tareas agénticas de largo horizonte, con especial énfasis en eficiencia de tokens, desarrollo frontend, modelado 3D y flujos de trabajo profesionales. No obstante, el repositorio no incluye datos de benchmarks en formato tabular legible ni información sobre idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, con encoder de visión |
| Parametros totales | 35B (lenguaje) + 20B n-gram embedding + 2B MTP; 56 823 261 843 en pesos del Hub |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1 048 576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo tiene 40 capas con dimensión oculta 2048 y un layout de 10 bloques de `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA (4 cabezas de consulta, 1 cabeza de clave compartida, dimensión 128) con presupuesto de 512 bloques o 2048 tokens. La capa MoE tiene 256 expertos, con dimensión intermedia de experto 512. Incluye un Gated Residual de 4 ramas con rango de cuello de botella 256. El vocabulario y la salida LM tienen 248 320 entradas (padded).

El entrenamiento pasa por pre-entrenamiento y post-entrenamiento, y dispone de un módulo MTP de 1 capa entrenado con múltiples pasos para acelerar la generación (actualizado el 2026/12/07 sin cambios en los pesos principales). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en contexto largo (hasta 1 048 576 tokens).
- Comprensión de imagen y texto (pipeline `image-text-to-text`, encoder de visión).
- Generación de código, con refuerzo específico en desarrollo frontend, modelado 3D y desarrollo de videojuegos.
- Capacidades agénticas de largo horizonte: la model card destaca mejoras en tareas que requieren entrega sostenida de trabajo.
- Eficiencia de tokens: menos rondas de interacción y razonamiento más conciso por nivel de esfuerzo.
- Compatibilidad con endpoints y frameworks de inferencia (Transformers, vLLM, SGLang, TokenSpeed).
- Soporte de tool calling / function calling: no se detalla explícitamente en la información disponible, aunque la model card menciona herramientas integradas en el servicio Qwen Cloud.
- Capacidades multilingües: no disponible.
- Modo de razonamiento: la model card menciona niveles de esfuerzo de thinking, sin especificar etiquetas concretas.

## Casos de uso

- Atención al cliente automatizada: la ventana nativa de 1 048 576 tokens permite mantener historiales de conversación muy extensos y documentación de producto en el mismo contexto sin truncado agresivo.
- Generación de código frontend en producción: el modelo está entrenado específicamente para entregables visuales y creativos; puede integrarse en pipelines que generen componentes de interfaz a partir de especificaciones o capturas.
- Agentes de largo horizonte para flujos de trabajo profesionales: tareas multi-paso con muchas herramientas encadenadas se benefician de la reducción de rondas de interacción y del menor coste por tarea.
- Análisis de documentos extensos con imágenes: al combinar encoder de visión y contexto de 1M tokens, es adecuado para revisar informes, contratos o manuales técnicos con figuras y tablas.
- Modelado 3D y desarrollo de videojuegos asistido: la model card cita explícitamente estos dominios como áreas reforzadas, útil para generar scripts y assets en herramientas profesionales.
- Despliegue local autoalojado: con solo 3B parámetros activos, es viable en infraestructura propia con motores como vLLM o SGLang, reduciendo coste frente a modelos densos de tamaño comparable.
- Evaluación de imágenes en pipelines de automatización: el pipeline `image-text-to-text` permite clasificar, describir o extraer información de imágenes dentro de flujos automatizados.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero los valores numéricos no están disponibles en formato de texto en la información proporcionada. Los benchmarks citados son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA (fuente: Artificial Analysis), APEX-Agents v1.1 (fuente: leaderboard de Mercor), Work360 (benchmark interno) y ChartoGraphy (con min_pixels 4096×32×32).

No se han publicado resultados de benchmarks en formato tabular en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 56,8B parámetros en pesos safetensors y repo de 113,7 GB, la inferencia en precisión completa requeriría aproximadamente 114 GB de VRAM; en cuantización de 8 bits rondaría 57 GB y en 4 bits unos 28-30 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, un despliegue en precisión completa encajaría en configuraciones multi-GPU (H100 80GB ×2 o A100 80GB ×2); en cuantización 4 bits podría caber en una RTX 4090 de 24 GB, aunque no está confirmado.
- Cabe en consumer GPU: no confirmado; probablemente solo con cuantización agresiva.
- Opciones de despliegue: Transformers, vLLM, SGLang, TokenSpeed (recomendados por el autor para producción).
- Latencia y throughput: no disponible. La model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B / 3B (+20B n-gram +2B MTP) | 1 048 576 | Apache 2.0 | Hugging Face (fmfy/Qwen4-35B-A3B) |
| Qwen4-Max | no disponible | no disponible | no disponible | Blog Qwen (flagship de la serie) |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | citado en la model card |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto, rendimiento y disponibilidad frente a alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no se documenta en la información proporcionada; como todo LLM, requiere validación en producción.
- Limitaciones de contexto o idioma: la ventana de 1M tokens es nativa, pero no se especifican idiomas soportados ni posibles degradaciones en contextos muy largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos del servicio Qwen Cloud si se usa la API oficial.
- El repositorio pertenece al usuario `fmfy`, no a la organización oficial de Qwen; la procedencia y verificación de los pesos no están confirmadas por el autor original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- La model card no documenta el proceso de cuantización ni los formatos GGUF/llama.cpp, por lo que el despliegue en consumer GPU puede requerir conversión manual.
- El módulo MTP se actualizó el 2026/12/07; versiones antiguas del módulo pueden dar velocidades de generación distintas.

## Enlaces

- Hugging Face: https://huggingface.co/fmfy/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio API): https://www.qwencloud.com
- Qwen Cloud, modelo qwen4-35b-a3b: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- SGLang Cookbook Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la model card)
- Artificial Analysis: https://artificialanalysis.ai/
- Mercor APEX-Agents Leaderboard: https://www.mercor.com/apex/apex-agents-leaderboard/
