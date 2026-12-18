# davidflanagancomm/NemoChonk-Nano-95B-A7B-Preview-FP8

## Resumen

NemoChonk-Nano-95B-A7B-Preview-FP8 es una conversión de precisión de un modelo MoE (Mixture of Experts) publicado por Mistral bajo el identificador mistralai/NemoChonk-Nano-95B-A7B-Preview, realizada por el usuario davidflanagancomm. Se trata de un checkpoint cuantizado en FP8 (concretamente MXFP8: valores E4M3 con la escala E8M0 original por cada 32 pesos) de los expertos enrutados que Mistral publicó originalmente en MXFP4. El resto de tensores del modelo no se ha modificado.

El modelo base es un MoE de 95.000 millones de parámetros totales con aproximadamente 7.000 millones de parámetros activos por token, lo que lo sitúa en la categoría de modelos de alta capacidad con coste de inferencia reducido. La conversión a FP8 de los expertos enrutados aumenta el tamaño del repositorio hasta 110 GB, pero mantiene los valores publicados sin recuperar precisión previa a la cuantización original.

Su relevancia radica en que permite desplegar un modelo de 95B en infraestructura con aceleración FP8 nativa (H100, H200, B200) manteniendo el formato de pesos expandido de los expertos. Es un checkpoint derivado, no oficial, por lo que su uso en producción requiere validar la compatibilidad del loader con el layout expandido de expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer, según el modelo base |
| Parametros totales | 95B (según el nombre del checkpoint) |
| Parametros activos | ~7B por token (A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (MXFP8: E4M3 con escala E8M0 por cada 32 pesos) en expertos enrutados; resto de tensores sin cambios respecto al base |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors (FP8) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MoE del checkpoint base de Mistral, con 95B de parámetros totales y aproximadamente 7B activos por token. La model card de esta conversión no detalla la arquitectura interna (número de capas, dimensión, número de expertos, mecanismo de enrutamiento) ni los datos de entrenamiento del modelo original; esa información corresponde al checkpoint base mistralai/NemoChonk-Nano-95B-A7B-Preview y no está incluida en la información disponible.

La innovación técnica de esta ficha concreta es la conversión de los expertos enrutados de MXFP4 a MXFP8, manteniendo la escala E8M0 original por cada 32 pesos. Esto preserva los valores publicados por Mistral sin recuperar la precisión previa a la cuantización original, y produce un layout de expertos expandido que requiere un loader compatible. El resto de tensores (atención, embeddings, capas densas, etc.) permanece sin cambios respecto al checkpoint base.

## Capacidades

- Generación de texto y razonamiento en el marco de las capacidades del modelo base MoE de Mistral (no detalladas en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Capacidad de ejecución en aceleradores con FP8 nativo gracias al formato MXFP8 de los expertos.

## Casos de uso

- Despliegue en clústeres con GPU H100/H200/B200: el formato FP8 permite aprovechar los tensor cores FP8 y reducir el ancho de banda de memoria frente a un checkpoint en BF16, manteniendo los 95B de parámetros totales y ~7B activos por token.
- Investigación sobre cuantización de MoE: este checkpoint sirve para estudiar el impacto de convertir expertos enrutados de MXFP4 a MXFP8 con escala E8M0 compartida por cada 32 pesos, comparando perplejidad y calidad frente al base.
- Evaluación de loaders y frameworks: al requerir un loader que soporte el layout expandido de expertos, es útil para validar la compatibilidad de vLLM, TGI u otros motores con checkpoints FP8 de MoE.
- Servicio de inferencia con coste por token reducido: al activar solo ~7B de parámetros por token, el modelo puede servir cargas concurrentes en infraestructura de gama alta con un throughput superior al de un modelo denso de 95B.
- Fine-tuning o adaptación con LoRA sobre el modelo base: el checkpoint FP8 puede servir como referencia de precisión para comparar adaptaciones entrenadas sobre el base en BF16/MXFP4.
- Benchmarking interno de calidad tras cuantización: útil para equipos que necesitan verificar que la conversión FP8 no degrada tareas críticas (código, matemáticas, razonamiento) antes de adoptar el checkpoint en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 110 GB en FP8, por lo que se necesita al menos ~110 GB de VRAM para cargar los pesos completos en una sola GPU o repartidos en varias.
- GPU recomendadas: H100 80GB (2 GPU en tensor parallel), H200 141GB (1 GPU), B200 180GB (1 GPU). En A100 80GB serían necesarias al menos 2 GPU, aunque la A100 no tiene aceleración FP8 nativa y requeriría de-cuantización o kernels emulados.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs consumer de 48 GB; sería necesario un clúster multi-GPU o cuantización adicional a 4 bits (no disponible en este repo).
- Opciones de despliegue: vLLM, TGI u otros motores que soporten FP8 y el layout expandido de expertos del checkpoint. llama.cpp/Ollama no soportan este formato FP8 de forma directa.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-FP8 (este) | 95B | ~7B | no disponible | mistral-5-ecosystem-open-weight-license | HF, comunidad (0 descargas) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B | ~7B | no disponible | mistral-5-ecosystem-open-weight-license | HF, oficial |
| Alternativas MoE de ~100B con ~7B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint derivado no oficial: la conversión la realiza un usuario de la comunidad (davidflanagancomm), no Mistral. No hay garantía de soporte ni de validación por parte del autor original.
- Layout expandido de expertos: requiere un loader compatible con el formato MXFP8 expandido; los motores de inferencia estándar pueden no cargarlo sin adaptaciones.
- No recupera precisión previa: la conversión de MXFP4 a MXFP8 preserva los valores publicados, pero no restaura la precisión anterior a la cuantización original; la calidad es la del checkpoint MXFP4 de Mistral.
- Tamaño del repo (110 GB): requiere almacenamiento y ancho de banda considerables; no apto para entornos con VRAM limitada.
- Licencia restrictiva: mistral-5-ecosystem-open-weight-license impone condiciones para uso comercial; es necesario revisar el archivo LICENSE.md antes de desplegar en producción.
- Idiomas y contexto no documentados en esta ficha: no se dispone de información sobre la ventana de contexto efectiva ni sobre el soporte multilingüe del modelo base.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; deben medirse antes de usar en producción.
- Sin benchmarks publicados: no hay evidencia empírica en este repositorio sobre calidad tras la conversión FP8.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/davidflanagancomm/NemoChonk-Nano-95B-A7B-Preview-FP8
- Modelo base en Hugging Face: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Checkpoint original (revisión concreta): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/9cd610c3f4de49ebdaed5ca745acee74757713d6
- Licencia Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
