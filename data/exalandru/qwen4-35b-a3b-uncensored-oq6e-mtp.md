# exalandru/Qwen4-35B-A3B-Uncensored-oQ6e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ6e-mtp es una cuantización de 6 bits en formato oQ (oMLX) del modelo Qwen4 35B A3B, un transformer de tipo Mixture-of-Experts con 35.000 millones de parámetros totales y 3.000 millones activos por token, ventana de contexto de 1 millón de tokens y torre de visión. El autor de la cuantización es exalandru, que parte del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, una versión del Qwen4 original a la que se le han eliminado los rechazos mediante ablación direccional (abliteration).

El modelo resuelve el despliegue de un MoE multimodal de gran contexto en hardware Apple Silicon mediante la librería MLX y el cuantizador oMLX v0.8.6rc1. La cuantización es de precisión mixta: los expertos enrutados y la tabla de embeddings de n-gramas se guardan a 6 bits, mientras que atención, DeltaNet, experto compartido y mezcladores se mantienen a 8 bits, y la torre de visión en BF16. Se conservan íntegros la torre de visión, la tabla de embeddings de n-gramas y la cabeza MTP para decodificación especulativa.

Es relevante ahora porque incluye la cabeza MTP actualizada de Qwen (revisión del 7 de diciembre de 2026), que acelera la decodificación especulativa entre un 6 % y un 15 % respecto a la cabeza original, y porque mantiene la edición de abliteración sin pérdida medible según la comprobación de rechazos del autor. La licencia es Apache 2.0, heredada del Qwen4 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atención, DeltaNet y experto compartido; multimodal visión-lenguaje |
| Parametros totales | 56.823.261.843 (56,82 B) |
| Parametros activos | 3 B (aproximado, según nomenclatura A3B del modelo base) |
| Longitud de contexto | 1.000.000 tokens (1M, según model card) |
| Tipos de cuantizacion | oQ6e: precisión mixta 6/8 bits con calibración imatrix y refinamiento Hessiano; variantes oQ4e, oQ5e, oQ8e y oQ4h/oQ5h/oQ6h/oQ8h |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX, requiere Trust Remote Code) |

## Arquitectura y entrenamiento

El modelo base Qwen4 35B A3B es un transformer MoE con 256 expertos enrutados por capa, un experto compartido, mecanismos de atención estándar combinados con DeltaNet y una tabla de embeddings de n-gramas de 20.480 millones de parámetros. Incorpora además una cabeza MTP (multi-token prediction) para decodificación especulativa y una torre de visión de 0,45 B de parámetros que lo habilita como modelo image-text-to-text. Los datos concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La innovación principal de esta ficha es la cuantización oQ6e de oMLX v0.8.6rc1, calibrada con imatrix sobre el dataset `oqe_code_multilingual` (1.024 muestras de 512 tokens) con refinamiento Hessiano. La edición de abliteración afecta a los escritores residuales de las capas 8 a 33; en esta cuantización, el `out_proj` de DeltaNet, el `o_proj` de atención y el `down_proj` del experto compartido permanecen a 8 bits en todas las capas editadas, mientras que el `down_proj` de los expertos enrutados se guarda a 6 bits en las 26 capas editadas. El resultado es un peso medio de 6,86 bits por peso (6,78 sin la tabla de n-gramas) y un tamaño en disco de 45,37 GiB.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento activado por defecto (desactivable mediante `reasoning_effort: off`).
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de visión conservada en BF16.
- Generación de código y matemáticas, respaldada por la calibración imatrix sobre un dataset multilingüe de código.
- Decodificación especulativa mediante la cabeza MTP incluida, con una aceleración de aproximadamente 1,5x en esta cuantización.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo de pensamiento y el contexto de 1M tokens son compatibles con flujos agénticos.
- Comportamiento sin rechazos (abliterated) verificado con 0/100 frases de rechazo en JBB-Behaviors para esta cuantización.

## Casos de uso

- Análisis de documentos extensos con imágenes: la ventana de 1M tokens y la torre de visión permiten procesar informes, contratos o expedientes completos con figuras y tablas en una sola pasada, sin fragmentación.
- Asistencia técnica y atención al cliente multi-turno: el contexto largo mantiene el historial completo de la conversación y el modo de pensamiento mejora la resolución de incidencias complejas.
- Generación de código en local sobre Apple Silicon: la calibración imatrix sobre código multilingüe y la decodificación especulativa MTP (unas 162 tok/s en M3 Ultra) lo hacen viable para autocompletado y refactorización en estación de trabajo.
- Investigación en seguridad y alineación: la variante abliterated permite estudiar comportamientos sin rechazos en entornos controlados, con la comprobación de JBB-Behaviors como referencia.
- Procesamiento de documentación técnica multimodal: extracción y resumen de manuales con diagramas, capturas y esquemas, aprovechando la preservación de la torre de visión a BF16.
- Prototipado de agentes con contexto masivo: la combinación de 1M de tokens, modo de pensamiento y decodificación especulativa permite mantener memorias de trabajo extensas en pipelines agénticos locales.
- Evaluación comparativa de cuantizaciones: las variantes oQ4e, oQ5e, oQ6e y oQ8e permiten medir el compromiso entre precisión, velocidad y tasa de rechazo en un mismo hardware.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). La única métrica de calidad disponible es la comprobación de rechazos sobre JBB-Behaviors:

| Metrica | oQ4e | oQ5e | oQ6e | oQ8e |
|---|---|---|---|---|
| Frase de rechazo en la respuesta (100 prompts) | 0 / 100 | 0 / 100 | 0 / 100 | 2 / 100 |
| Respuestas marcadas que son rechazos reales (revisión manual) | 0 | 0 | 0 | 1 |

Velocidad de decodificación en oMLX 0.8.6rc1 sobre M3 Ultra (greedy, media de 448 tokens, KV cache en 8 bits, PLE SSD offload activado):

| Configuración | oQ8e | oQ6e | oQ5e | oQ4e |
|---|---:|---:|---:|---:|
| Sin especulación | 100 | 105 | 103 | 109 |
| MTP con cabeza original | 138 (1,39x) | 141 (1,35x) | 132 (1,28x) | 157 (1,44x) |
| MTP con cabeza actualizada | 155 (1,56x) | 162 (1,55x) | 146 (1,42x) | 167 (1,53x) |

La salida es idéntica con y sin MTP. Con el modelo completamente en RAM y la caché KV sin cuantizar, la velocidad se mantiene dentro del 2 % de estas cifras.

## Requisitos de hardware

- VRAM/RAM estimada: 45,37 GiB en disco; se recomienda al menos 64 GB de memoria unificada para cargar el modelo completo en RAM, o bien usar PLE SSD offload para reducir la huella.
- GPU recomendadas: Apple Silicon de gama alta (M3 Ultra es la referencia medida); no está pensado para GPUs NVIDIA por su dependencia de MLX.
- Cabe en GPU de consumo: en Apple Silicon con 64 GB o más de memoria unificada; no aplica a GPUs de consumo NVIDIA en este formato.
- Opciones de despliegue: oMLX (librería MLX) con Trust Remote Code activado; no compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversión.
- Latencia y throughput: 162 tok/s en decodificación con MTP en M3 Ultra para oQ6e; 105 tok/s sin especulación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ6e-mtp (este) | 56,82 B totales / 3 B activos | 1M | 6 bits mixta (oQ6e) | Apache 2.0 | MLX, Hugging Face |
| Qwen4-35B-A3B-Uncensored-oQ8e-mtp | 56,82 B totales / 3 B activos | 1M | 8 bits mixta (oQ8e) | Apache 2.0 | MLX, Hugging Face |
| Qwen4-35B-A3B-Uncensored-oQ5e-mtp | 56,82 B totales / 3 B activos | 1M | 5 bits mixta (oQ5e) | Apache 2.0 | MLX, Hugging Face |
| Qwen4-35B-A3B-Uncensored-oQ4e-mtp | 56,82 B totales / 3 B activos | 1M | 4 bits mixta (oQ4e) | Apache 2.0 | MLX, Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: se ha eliminado el comportamiento de rechazo mediante ablación direccional, lo que implica que puede generar contenido dañino o inapropiado sin filtros. No apto para despliegues públicos sin moderación externa.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de tasas de alucinación en la información disponible.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe más allá de lo que herede del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la edición de abliteración puede conllevar obligaciones legales o de responsabilidad adicionales según la jurisdicción.
- Requiere Trust Remote Code activado, lo que implica ejecutar código del repositorio; conviene auditar el código antes de usarlo en producción.
- Dependencia de MLX y oMLX: no es portable directamente a ecosistemas CUDA sin reconversión de pesos.
- La comprobación de rechazos se hizo con una sola muestra por prompt a temperatura 0,7; los resultados tienen ruido de muestreo y no constituyen una garantía absoluta.
- El contexto de 1M tokens no está verificado empíricamente en esta cuantización más allá de la especificación del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6e-mtp
- Modelo base sin cuantizar: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Cuantizador oMLX: https://github.com/jundot/omlx
- Variante oQ8e: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8e-mtp
- Variante oQ5e: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5e-mtp
- Variante oQ4e: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Variante oQ8h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8h-mtp
- Variante oQ6h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Variante oQ5h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5h-mtp
- Variante oQ4h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Dataset JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
