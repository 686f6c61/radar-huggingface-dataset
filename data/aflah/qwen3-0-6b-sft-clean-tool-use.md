# aflah/Qwen3-0.6B-SFT-Clean-Tool-Use

## Resumen

Qwen3-0.6B-SFT-Clean-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parámetros completos en precisión BF16 sobre el modelo base Qwen/Qwen3-0.6B, publicado por el usuario aflah en Hugging Face. Su propósito declarado no es la producción generalista, sino servir como artefacto de investigación para estudiar si los modelos de lenguaje ceden ante respuestas incorrectas de herramientas (el fenómeno conocido como tool deference). El modelo se entrenó con 10.000 trayectorias limpias de uso de herramientas del conjunto de datos aflah/dolci-tool-use-10k-clean.

El modelo conserva la arquitectura y el tamaño del Qwen3-0.6B original: 596.049.920 parámetros totales, lo que lo sitúa en la categoría de modelos muy pequeños, aptos para ejecución en GPU de consumo y para experimentación rápida. El repositorio ocupa 1,2 GB en el Hub y se distribuye en formato safetensors con la librería transformers, incluyendo tokenizador y plantilla de chat.

Su relevancia actual es metodológica: proporciona un punto de partida controlado y reproducible (semilla 42, receta documentada) para analizar el comportamiento de un modelo pequeño ante errores en las respuestas de herramientas, un área emergente en el diseño de agentes fiables. No se trata de un modelo pensado para despliegue comercial, sino de una referencia experimental dentro de una colección de checkpoints de análisis de errores en tool calling.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-0.6B) |
| Parámetros totales | 596.049.920 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (la longitud máxima de secuencia usada en entrenamiento fue de 4.096 tokens) |
| Tipos de cuantización | no disponible (el checkpoint se publica en BF16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer denso de aproximadamente 596 millones de parámetros. Sobre él se realizó un ajuste fino supervisado de parámetros completos (full-parameter SFT) en precisión BF16, sin congelar capas ni usar adaptadores. El entrenamiento empleó 10.000 ejemplos de trayectorias de uso de herramientas del dataset aflah/dolci-tool-use-10k-clean, muestreadas de forma determinista con semilla 42 y limitadas a 4.096 tokens renderizados.

La receta de entrenamiento está documentada con detalle: 1 época y 625 pasos de optimizador, longitud máxima de secuencia de 4.096 tokens, packing deshabilitado, microbatch de 1 por GPU con acumulación de gradientes de 16 pasos (tamaño efectivo de batch de 16), tasa de aprendizaje de 1e-5 con scheduler coseno, weight decay de 0,1, atención FlashAttention 2, gradient checkpointing para memoria de activaciones y ejecución en una sola GPU. El checkpoint se publica consolidado (no como estado de entrenamiento fragmentado) e incluye tokenizador y plantilla de chat. No se mencionan técnicas de RLHF, DPO ni innovaciones arquitectónicas adicionales; el interés técnico reside en la reproducibilidad de la receta y en el objetivo de estudio del comportamiento de deferencia ante errores de herramientas.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3-0.6B.
- Soporte de tool calling y function calling, reforzado mediante el ajuste fino sobre trayectorias de uso de herramientas.
- Capacidad de seguir plantillas de chat con roles y llamadas a herramientas, gracias a la plantilla de chat incluida en el checkpoint.
- Razonamiento multi-paso dentro de trayectorias de uso de herramientas, limitado a secuencias de hasta 4.096 tokens en entrenamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de pensamiento (thinking): no disponible en la información proporcionada; el modelo base Qwen3 lo soporta, pero no se documenta su comportamiento tras el ajuste fino.
- Visión y audio: no disponibles.

## Casos de uso

- Investigación sobre tool deference: el modelo sirve como sujeto experimental para medir en qué medida acepta respuestas incorrectas de herramientas frente a respuestas correctas, comparando su comportamiento con el del Qwen3-0.6B base. Su receta reproducible y su semilla fija lo hacen adecuado para este fin.
- Evaluación de robustez de agentes: permite construir experimentos controlados donde se inyectan errores en las salidas de herramientas y se observa si el modelo los detecta, los corrige o los propaga en la respuesta final.
- Prototipado rápido de pipelines de tool calling en entornos con recursos limitados: con menos de 600 millones de parámetros en BF16, el modelo cabe en GPU de consumo y permite iterar sobre plantillas de chat y esquemas de herramientas sin infraestructura dedicada.
- Generación de datos sintéticos de trayectorias de herramientas: el modelo puede usarse para producir borradores de llamadas a funciones que luego se filtran y revisan, aprovechando su ajuste específico en formato de tool use.
- Banco de pruebas para comparativas de ajuste fino: al estar construido sobre un modelo base público y con hiperparámetros documentados, sirve como línea base para comparar recetas de SFT en tareas de uso de herramientas.
- Docencia y formación en agentes: su tamaño reducido y su documentación detallada lo hacen útil para demostrar el ciclo completo de SFT de tool calling en cursos y talleres, incluyendo la carga con transformers y la inspección de la plantilla de chat.
- Análisis de fallos en cadenas multi-paso: con secuencias de hasta 4.096 tokens, se pueden estudiar trayectorias de varias llamadas encadenadas y localizar el punto donde el modelo deja de verificar las respuestas de las herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,2 GB para los pesos (596 millones de parámetros a 2 bytes por parámetro), más overhead de activaciones y caché KV; en la práctica, entre 2 y 3 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,6 GB para pesos, con overhead adicional; en 4 bits, alrededor de 0,3 GB. No se documentan cuantizaciones oficiales del checkpoint.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16; RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter como A100 o H100 son sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas de gama media y baja con 4 GB o más de VRAM, e incluso en CPU con cuantización.
- Opciones de despliegue: transformers (método documentado por el autor), text-generation-inference (el repositorio incluye la etiqueta text-generation-inference y endpoints_compatible), y en principio llama.cpp u Ollama si se generan conversiones GGUF, aunque no se documentan en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-SFT-Clean-Tool-Use | 596.049.920 | no disponible (entrenado con 4.096 tokens) | no disponible | SFT de tool calling para estudio de tool deference | Hugging Face, safetensors |
| Qwen/Qwen3-0.6B (base) | ~596 millones | no disponible en la información proporcionada | no disponible | Modelo base generalista con soporte de razonamiento y tool calling | Hugging Face |
| Otros checkpoints de la colección tool-error-analysis-finetuning | no disponible | no disponible | no disponible | Variantes del mismo estudio de errores en herramientas | Colección en Hugging Face |

La comparación principal es con el modelo base Qwen/Qwen3-0.6B: mismo tamaño y arquitectura, pero el checkpoint de aflah está especializado en trayectorias limpias de tool use y orientado a experimentación sobre errores de herramientas. No se dispone de datos de rendimiento comparativo ni de otros modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- Tamaño muy reducido (596 millones de parámetros): la capacidad de razonamiento, conocimiento factual y generalización es limitada en comparación con modelos de mayor escala; no es adecuado para tareas complejas de producción sin validación exhaustiva.
- Riesgo de alucinación inherente a modelos de este tamaño, especialmente en contextos largos o con llamadas a herramientas ambiguas.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse antes de cualquier despliegue productivo, incluyendo la licencia del modelo base Qwen/Qwen3-0.6B.
- Idiomas soportados no disponibles: no se documenta el comportamiento multilingüe tras el ajuste fino.
- Longitud de contexto no documentada en el checkpoint: el entrenamiento se limitó a 4.096 tokens; el uso con secuencias más largas puede degradar el rendimiento.
- Orientado a investigación: el objetivo declarado es estudiar tool deference, no ofrecer un asistente generalista; su comportamiento en tareas ajenas al tool calling no está evaluado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento frente al modelo base ni frente a alternativas.
- Descargas y likes nulos en el momento de la consulta: el modelo es reciente y no ha sido validado por la comunidad.
- La etiqueta tool-deference (escrita como tool-deference en el repositorio) indica que el modelo puede exhibir el comportamiento estudiado de ceder ante respuestas incorrectas de herramientas; en producción habría que mitigarlo con verificaciones externas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/Qwen3-0.6B-SFT-Clean-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/aflah/dolci-tool-use-10k-clean
- Repositorio de código del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Colección de modelos del estudio: https://huggingface.co/collections/aflah/tool-error-analysis-finetuning-6b24226618bf76c18acb5cc6
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
