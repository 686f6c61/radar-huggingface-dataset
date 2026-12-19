# IFM/K2-Horizon-32B-FP8

## Resumen

K2-Horizon-32B-FP8 es la versión cuantizada en FP8 de K2-Horizon-32B, un modelo de lenguaje denso de tipo decoder-only desarrollado por IFM (Instituto de Fundaciones de Modelos / IFM AI). Con 32,2 mil millones de parámetros sin contar embeddings y LM head (34,8 mil millones contando esas capas), está diseñado como el miembro grande y denso de la familia K2-Horizon, que también incluye variantes MoE.

El modelo destaca por su ventana de contexto nativa de 524.288 tokens (512K), una longitud poco habitual en modelos densos de este tamaño, y por su enfoque completamente abierto: tanto los datos de entrenamiento como el código de entrenamiento y evaluación son públicos. Esta versión FP8 reduce la huella de memoria y acelera la inferencia en hardware compatible con FP8 (GPU Hopper y posteriores) manteniendo un rendimiento cercano al modelo BF16 original.

La relevancia actual radica en que ofrece una alternativa densa de código abierto con contexto extremo, licencia Apache 2.0 y receta de entrenamiento reproducible, orientada a tareas agénticas, programación y razonamiento. El checkpoint publicado corresponde a la etapa 1 del entrenamiento final; según la model card, el checkpoint final está pendiente de publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (custom_code, k2_horizon) |
| Parametros totales | 32,2B (sin embeddings ni LM head) / 34,8B (con ellos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 524.288 tokens (512K) nativos |
| Tipos de cuantizacion | FP8 (pesos estáticos, escala por bloque 128x128; activaciones dinámicas, escala por grupo 1x128 en el canal de entrada); todas las capas lineales excepto `lm_head` |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con compressed-tensors) |

## Arquitectura y entrenamiento

K2-Horizon-32B es un transformer decoder-only denso de 32B parámetros. La cuantización FP8 de esta versión aplica pesos estáticos FP8 con una escala por cada bloque de 128x128 y activaciones dinámicas FP8 con una escala por cada grupo de 1x128 a lo largo de la dimensión de canales de entrada, dejando `lm_head` sin cuantizar. Según el autor, el rendimiento en sus evaluaciones es cercano al del modelo BF16 original.

El entrenamiento se realizó en etapas: una fase de midtraining que extiende el contexto hasta 512K tokens, de modo que todos los checkpoints posteriores al final del midtraining soportan la ventana completa. Los conjuntos de datos públicos referenciados son IFM/TxT360-v2, IFM/Code-Reasoning, IFM/Math-Reasoning y IFM/Pretrain-Behaviors, con datos de recogida y receta disponibles a través de DATA_NAVIGATOR. El checkpoint publicado corresponde a la etapa 1 del entrenamiento final; la model card indica que la etapa 2 se publicará próximamente. No se dispone de detalles sobre número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto en inglés con razonamiento multi-paso y contexto largo (hasta 512K tokens).
- Programación y razonamiento sobre código, respaldado por el dataset Code-Reasoning.
- Razonamiento matemático, respaldado por el dataset Math-Reasoning.
- Comportamiento conversacional (tag conversational en los metadatos).
- Capacidad agéntica: el modelo se evalúa en benchmarks agénticos según la model card.
- Soporte de tool calling y function calling: no disponible de forma explícita en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el modelo es solo de texto.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Análisis de repositorios completos y refactorización de código: con 512K tokens de contexto, el modelo puede ingerir múltiples ficheros, dependencias y documentación en una sola pasada para tareas de comprensión y modificación de código.
- Agentes de programación autónomos: el modelo está evaluado en benchmarks agénticos y puede integrarse en bucles de planificación y ejecución de tareas de desarrollo, aunque el soporte explícito de tool calling debe verificarse en la documentación del checkpoint final.
- Razonamiento matemático y resolución de problemas: útil en pipelines de generación de soluciones paso a paso, verificación de demostraciones o tutoría técnica.
- Procesamiento de documentos extensos: resumen, extracción de información y preguntas y respuestas sobre contratos, informes o libros técnicos que superan la ventana de modelos de 128K.
- Asistentes conversacionales técnicos: atención a desarrolladores con conversaciones multi-turno largas donde se mantiene el contexto de toda la sesión.
- Evaluación e investigación de entrenamiento: al publicarse checkpoints intermedios y la receta completa, el modelo sirve como objeto de estudio de la evolución de capacidades a lo largo del entrenamiento.
- Despliegue en producción con hardware FP8: la cuantización FP8 permite servir el modelo con menor huella de memoria y mayor throughput en GPU Hopper o posteriores, adecuado para APIs internas de generación de texto.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con modelos densos de pesos abiertos, pero los valores numéricos de las métricas no estaban presentes en la información proporcionada. Los modelos de comparación listados son Qwen3.8-27B (27B), Muse Glimmer-30B (30B) e IBM Granite 4.2 30B (30B), frente a K2-Horizon-32B-Stage1 (32B). Los resultados corresponden a la etapa 1 del entrenamiento final; los de la etapa 2 se anuncian como próximos.

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 35 GB en FP8 para los pesos (34,8B parámetros a 1 byte por parámetro) más memoria para el KV cache; con contexto de 512K el KV cache puede requerir decenas de GB adicionales según el batch.
- GPU recomendadas: H100, H200, B200 o cualquier GPU con soporte nativo FP8 (Hopper o posterior). En GPU sin FP8 nativo la cuantización no aporta aceleración y puede requerir de-cuantización.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en FP8 sin offloading; sería necesario dividir el modelo entre varias GPU o usar cuantizaciones adicionales (no disponibles en este repo).
- Opciones de despliegue: transformers con compressed-tensors; vLLM, TGI, llama.cpp u Ollama no están confirmados en la información proporcionada para este formato FP8.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| K2-Horizon-32B-FP8 | 32B (34,8B con embeddings) | 512K | Apache 2.0 | Pesos abiertos en Hugging Face |
| Qwen3.8-27B | 27B | No disponible | No disponible | No disponible |
| Muse Glimmer-30B | 30B | No disponible | No disponible | No disponible |
| IBM Granite 4.2 30B | 30B | No disponible | No disponible | No disponible |

Los tres modelos de comparación aparecen en la tabla de benchmarks de la model card como modelos densos de pesos abiertos de tamaño similar, pero no se dispone de sus especificaciones detalladas (contexto, licencia) en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- El checkpoint publicado es la etapa 1 del entrenamiento final; el comportamiento puede cambiar en la etapa 2 y no debe tratarse como versión definitiva para producción.
- El modelo es denso de 32B: el coste de inferencia es alto comparado con MoE de parámetros activos equivalentes, y el contexto de 512K incrementa notablemente el consumo de KV cache.
- Riesgo de alucinación no cuantificado en la información disponible; como todo LLM, requiere verificación en tareas factuales.
- La cuantización FP8 puede introducir degradaciones menores frente al BF16 original; el autor afirma que el rendimiento es cercano, pero no se aportan métricas numéricas en la información disponible.
- El soporte de tool calling y modos de razonamiento no está confirmado explícitamente; conviene validarlo antes de diseñar agentes sobre el modelo.
- La licencia Apache 2.0 permite uso comercial, pero debe revisarse el código personalizado (`custom_code`) y las dependencias de compressed-tensors para el despliegue.
- El tamaño del repo (74,7 GB) no coincide con el número de parámetros porque los tensores cuantizados van empaquetados con tensores de escala adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/IFM/K2-Horizon-32B-FP8
- Modelo base: https://huggingface.co/IFM/K2-Horizon-32B
- Código de entrenamiento: https://github.com/ifm-ai/xllm
- Código de evaluación: https://github.com/ifm-ai/Eval360
- DATA_NAVIGATOR: https://github.com/ifm-ai/DATA_NAVIGATOR
- Colección de datos de entrenamiento: https://huggingface.co/collections/IFM/k2-horizon-training-data
- Paper (arXiv): 2611.21003
