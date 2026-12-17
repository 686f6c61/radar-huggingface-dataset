# MCG-NJU/TimeLens2-2B

## Resumen

TimeLens2-2B es un modelo multimodal de lenguaje (MLLM) de vídeo desarrollado por MCG-NJU (Multimedia Computing Group, Universidad de Nanjing) y presentado en el artículo "TimeLens2: Generalist Video Temporal Grounding with Multimodal LLMs", aceptado en ICLR 2027. Su tarea principal es el *temporal grounding*: dado un vídeo y una consulta textual, devuelve todos los intervalos temporales (en segundos) que contienen la evidencia visual relevante para esa consulta.

El modelo se construye mediante ajuste fino sobre Qwen3-VL-2B-Instruct y tiene 2.438.696.960 parámetros (aproximadamente 2,44 mil millones). Con ese tamaño compacto, el autor reporta un rendimiento medio de 44,5 mIoU en siete benchmarks de temporal grounding, superando a las tres líneas base de tamaño comparable y también a TimeLens-8B en 2,4 mIoU de media.

Su relevancia actual radica en que demuestra que un modelo de 2B puede alcanzar estado del arte en localización temporal de vídeo, lo que lo hace desplegable en GPUs de consumo y adecuado para pipelines de búsqueda y anotación de vídeo a gran escala sin depender de modelos de decenas de miles de millones de parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Multimodal de vídeo y texto basada en Qwen3-VL (transformador con codificador visual y LLM; detalles internos no disponibles) |
| Parámetros totales | 2.438.696.960 (~2,44B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se detallan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

TimeLens2-2B es un modelo de la familia Qwen3-VL, con pipeline `video-text-to-text` y arquitectura `qwen3_vl` según los metadatos del Hub. Se obtiene por ajuste fino de Qwen3-VL-2B-Instruct, por lo que hereda el codificador visual y el LLM subyacente de ese modelo base. La model card no detalla la composición exacta del dataset de entrenamiento, el número de tokens vistos ni si se emplearon técnicas de RLHF o DPO.

La innovación principal es la especialización en *temporal grounding* generalista: el modelo recibe un vídeo muestreado a una tasa de fotogramas configurable (el ejemplo de la model card usa 2,0 fps con límites de píxeles por fotograma y un presupuesto total de píxeles) y devuelve una lista JSON de pares `[inicio, fin]` en segundos. El prompt de inferencia de la model card fuerza ese formato de salida. La decodificación recomendada es prácticamente determinista (`temperature=0.01`, `top_p=0.001`, `top_k=1`, `repetition_penalty=1.0`, `max_new_tokens=4096`), lo que sugiere que el autor prioriza la estabilidad del formato de intervalos sobre la diversidad generativa. No se mencionan en la información disponible innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Localización temporal de vídeo (*temporal grounding*): devuelve todos los intervalos `[inicio, fin]` en segundos relevantes para una consulta textual.
- Comprensión multimodal de vídeo y texto: entrada de vídeo con muestreo configurable de fps y presupuesto de píxeles.
- Salida estructurada: formato JSON de array de pares `[start, end]` forzado por prompt.
- Razonamiento multimodal heredado de Qwen3-VL-2B-Instruct (capacidades generales del modelo base no detalladas en la información disponible).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento (*thinking*): no disponible.
- Visión en imagen fija: el pipeline es `video-text-to-text`; no se detalla soporte de imagen suelta.

## Casos de uso

- Búsqueda de momentos concretos en archivos de vídeo: dado un corpus de grabaciones y una consulta como "un hombre abre la nevera", el modelo devuelve los intervalos exactos donde ocurre la acción, lo que permite indexar y recuperar fragmentos sin visionar el vídeo completo.
- Anotación automática de datasets de vídeo: generación de etiquetas temporales para entrenar o validar modelos de reconocimiento de acciones, reduciendo el coste de anotación manual gracias a la salida JSON estructurada.
- Edición y montaje asistido: localización de tomas relevantes para generar cortes preliminares o *rough cuts* a partir de una descripción textual.
- Moderación y cumplimiento en plataformas de vídeo: detección de intervalos que contienen contenido descrito en una política, con marcas temporales para revisión humana.
- Sistemas de vigilancia y análisis de grabaciones: localización de eventos en vídeo de cámaras con consultas en lenguaje natural, aprovechando el tamaño de 2B para despliegue en hardware modesto.
- Resumen y navegación de vídeo largo: división de un vídeo en segmentos relevantes para una consulta y posterior generación de capítulos o índices navegables.
- Integración en pipelines de recuperación aumentada (RAG) sobre vídeo: combinación con un índice de texto para responder preguntas indicando el instante exacto de la evidencia.

## Benchmarks y rendimiento

La model card reporta un resultado agregado, sin desglose numérico por benchmark en el texto disponible:

| Métrica | Valor |
|---|---|
| mIoU medio en 7 benchmarks de temporal grounding | 44,5 |
| Comparación con TimeLens-8B | +2,4 mIoU de media a favor de TimeLens2-2B |
| Comparación con líneas base de tamaño similar (3) | superadas en todos los benchmarks |

No se han publicado en la información disponible los resultados individuales por benchmark (por ejemplo, Charades-STA, ActivityNet Captions u otros), ni comparativas numéricas con modelos de otros tamaños. El desglose aparece únicamente en una imagen SVG referenciada en la model card, cuyos valores no están disponibles en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,44B parámetros en safetensors (repo de 4,9 GB), la inferencia en fp16/bf16 requiere del orden de 5-6 GB de VRAM para los pesos, más el coste de los fotogramas de vídeo procesados (que depende de `fps`, `min_pixels`, `max_pixels` y `total_pixels`). En cuantización de 8 bits o 4 bits (no publicada por el autor) bajaría a rangos de 3-4 GB y 2-3 GB respectivamente.
- GPU recomendadas: A100, H100 o L40S para procesamiento por lotes de vídeo; RTX 4090, RTX 3090 o RTX A6000 para inferencia individual con margen amplio.
- GPU de consumo: cabe en GPUs de consumo con 8 GB o más en precisión reducida; el ejemplo oficial usa `flash_attention_2`, que requiere GPU Ampere o superior para funcionar de forma óptima.
- Opciones de despliegue: `transformers` (>=4.57.0) con `qwen-vl-utils[decord]>=0.0.14`, `accelerate` y `flash-attn`; el tag `endpoints_compatible` indica compatibilidad con Inference Endpoints del Hub. No se documentan recetas para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. La model card no publica tiempos de inferencia ni métricas de rendimiento por segundo de vídeo.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TimeLens2-2B | 2,44B | Temporal grounding de vídeo | no disponible | 44,5 mIoU medio (7 benchmarks) | Apache 2.0 | Hugging Face |
| TimeLens-8B | ~8B (según nombre) | Temporal grounding de vídeo | no disponible | 2,4 mIoU por debajo de TimeLens2-2B en media | no disponible | no disponible en la información |
| Qwen3-VL-2B-Instruct (modelo base) | ~2B (según nombre) | Multimodal imagen/vídeo-texto general | no disponible | no disponible | no disponible | Hugging Face |
| Líneas base de tamaño similar (3) | ~2B | Temporal grounding de vídeo | no disponible | superadas por TimeLens2-2B en todos los benchmarks | no disponible | no disponible |

La comparativa se limita a lo que menciona la model card: TimeLens2-2B supera a las tres líneas base de tamaño comparable y a TimeLens-8B en media. No se dispone de nombres ni cifras de esas líneas base en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta sesgos demográficos, culturales ni de contenido.
- Riesgo de alucinación: el modelo devuelve intervalos temporales; existe riesgo de inventar marcas de tiempo o de omitir intervalos relevantes, especialmente con consultas ambiguas o vídeos con evidencia dispersa. La decodificación casi determinista recomendada reduce la variabilidad, no el riesgo de error factual.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados; no se puede asumir buen rendimiento multilingüe ni en vídeos muy largos sin verificación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; conviene revisar las condiciones del modelo base Qwen3-VL-2B-Instruct, cuya licencia no se detalla en la información disponible.
- Caveats para producción: el formato de salida depende del prompt (JSON de pares `[start, end]`); cambios en el prompt pueden degradar el cumplimiento del formato. El muestreo de vídeo (fps y presupuesto de píxeles) afecta directamente a la precisión temporal y al coste computacional. El soporte de `flash_attention_2` limita el despliegue en GPUs antiguas. No hay datos publicados de latencia ni de throughput para dimensionar un servicio en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MCG-NJU/TimeLens2-2B
- Artículo (arXiv): https://arxiv.org/abs/2607.17423
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Imagen de resultados de benchmarks: https://huggingface.co/MCG-NJU/TimeLens2-2B/resolve/main/assets/benchmark_results.svg
