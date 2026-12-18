# gatilin/visionpsy2-850m-vision-encoder

## Resumen

VisionPsy2-850M vision encoder es un componente extraido de forma no oficial del modelo multimodal qvac/VisionPsy2-850M (revision `b7281d837ca9cc9e76c956cdb37ee050ad0fffe8`). Lo publica el usuario gatilin como un export independiente que contiene unicamente el codificador visual y el merger: 153 tensores `model.visual.*` que incluyen el patch embedder, los bloques transformer y el merger visual. No incluye el modelo de lenguaje ni el pipeline multimodal completo.

El componente pesa 100.592.896 parametros (aproximadamente 0,2 GB en el repositorio) y esta pensado para tareas de `image-feature-extraction`, es decir, extraer representaciones visuales que despues se conectan a un LLM o a otro cabezal. Su interes practico es que permite reutilizar el torre visual de VisionPsy2 sin cargar el modelo completo, y que el autor aporta analisis comparativos detallados frente a la variante de 490M y frente al codificador visual de Qwen3.5-0.8B.

La licencia es Apache 2.0, heredada del modelo fuente. El modelo se publico en diciembre de 2026 y no registra descargas ni likes en el momento de la consulta. No es una release oficial de los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (clase `Qwen3_5VisionModel` de Transformers) con patch embedder, bloques transformer y merger visual |
| Parametros totales | 100.592.896 (solo torre visual y merger) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un encoder visual; depende del presupuesto de pixeles del preprocesador) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | no disponible (encoder visual, sin salida de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (153 tensores) |

## Arquitectura y entrenamiento

El componente corresponde al torre visual de VisionPsy2-850M, basado en la clase `Qwen3_5VisionModel` de la libreria Transformers. Incluye el patch embedder, los bloques transformer de atencion visual y el merger que proyecta las caracteristicas visuales al espacio de entrada del modelo de lenguaje. Los nombres de tensor y los valores almacenados se preservan respecto al checkpoint original; los buffers RoPE no persistentes se reconstruyen en el loader porque no forman parte del checkpoint.

No hay informacion disponible sobre el dataset de entrenamiento, el numero de tokens, el proceso de alineacion (RLHF/DPO) ni innovaciones de entrenamiento del modelo fuente. El autor del export si documenta una validacion: carga estricta de los 153 tensores en la clase oficial de Transformers y un smoke test en CPU en FP32 con una imagen de COCO128 redimensionada a 64x64 usando el patch, la normalizacion y la configuracion de merge del modelo fuente, con salidas finitas. Esa prueba no cubre el presupuesto de pixeles por defecto del procesador de imagen completo, ni video, ni el modelo de lenguaje, ni la calidad end-to-end.

## Capacidades

- Extraccion de caracteristicas visuales: genera embeddings de imagen a partir de un patch embedder, bloques transformer y merger visual.
- Integracion con Transformers: se carga mediante el helper `load_visual('.')` del repositorio, que instancia `Qwen3_5VisionModel`.
- Compatibilidad con el preprocesador del modelo fuente: el autor indica usar el image processor y la configuracion visual originales (`source_config.json`, `preprocessor_config.json`).
- No responde preguntas, no realiza recuperacion multimodal ni reproduce el comportamiento completo del modelo fuente.
- No incluye modelo de lenguaje, tool calling, agentes, modo thinking, audio ni generacion de texto.
- Capacidades multilingues: no aplica (encoder visual sin salida textual).

## Casos de uso

- Extraccion de embeddings para busqueda visual: el encoder produce representaciones de imagen que pueden indexarse en un motor vectorial para recuperacion por similitud; es adecuado porque expone directamente la salida del torre visual sin cargar el LLM.
- Componente de un pipeline multimodal propio: se puede conectar la salida del merger a un LLM distinto del original para experimentar con alineacion visual-lenguaje, ya que el export aisla el torre visual.
- Analisis de atencion visual en investigacion: el autor publica scripts y datos de comparacion de mapas de atencion entre variantes (850M, 490M y Qwen3.5-0.8B), utiles para estudiar diferencias de representacion entre checkpoints.
- Destilacion o adaptacion de encoders visuales: al ser un componente ligero (100,6 M de parametros), sirve como inicializacion para fine-tuning de tareas visuales concretas con presupuesto reducido.
- Clasificacion y etiquetado de imagenes con cabezal propio: congelando el encoder y anadiendo una cabeza lineal se pueden construir clasificadores o detectores de bajo coste.
- Validacion de reproducibilidad de checkpoints: el repositorio incluye `extraction.json`, `tensor_mapping.json` y `validation.json`, lo que permite auditar la correspondencia entre tensores extraidos y el modelo fuente en revision fijada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor si aporta metricas descriptivas de comparacion de pesos y de atencion:

| Comparacion | Metrica | Valor |
|---|---|---|
| Pesos 850M vs 490M | Diferencia absoluta media ponderada por parametro | ~0,00025317 |
| Pesos 850M vs 490M | Similitud coseno global | ~0,99997268 |
| Pesos 850M vs 490M | Tensores identicos / distintos | 24 / 129 de 153 |
| Atencion 850M vs 490M (COCO128, 128x128) | Divergencia Jensen-Shannon media en capas 0, 5 y 11 | 0,000551 / 0,003493 / 0,017413 nats |
| Atencion Qwen3.5-0.8B vs 850M (128x128) | Divergencia Jensen-Shannon media en capas 0, 5 y 11 | 0,000214 / 0,002476 / 0,017040 nats |
| Atencion Qwen3.5-0.8B vs 490M (128x128) | Divergencia Jensen-Shannon media en capas 0, 5 y 11 | 0,000543 / 0,004508 / 0,023133 nats |
| Atencion Qwen3.5-0.8B vs 850M (256x256) | Divergencia Jensen-Shannon media en capas 0, 5 y 11 | 0,000264 / 0,005159 / 0,031445 nats |
| Atencion Qwen3.5-0.8B vs 490M (256x256) | Divergencia Jensen-Shannon media en capas 0, 5 y 11 | 0,000674 / 0,007218 / 0,035987 nats |

El autor advierte que estas metricas son descriptivas: no miden patrones de atencion condicionados por lenguaje, importancia causal ni calidad end-to-end, y usan COCO128 como conjunto de conveniencia con resoluciones reducidas. La reconstruccion de atencion se verifico contra el modulo oficial con error absoluto maximo inferior a 5e-6.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa aproximadamente 0,2 GB en el repositorio; en FP32 los 100,6 M de parametros suponen unos 0,4 GB, y en FP16/BF16 unos 0,2 GB, mas activaciones segun resolucion y batch.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente para el encoder aislado; no requiere A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para pruebas pequenas.
- Opciones de despliegue: carga via Transformers con el helper `component.load_visual`; el autor no documenta soporte en vLLM, llama.cpp, Ollama ni TGI, y al ser un componente parcial no es directamente servible como modelo generativo.
- Latencia y throughput: no disponibles. Solo se reporta un smoke test en CPU FP32 con una imagen de 64x64 y salidas finitas, sin mediciones de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatilin/visionpsy2-850m-vision-encoder | 100,6 M (solo torre visual) | Presupuesto de pixeles del preprocesador fuente; no especificado | Sin benchmarks de tarea; metricas de atencion frente a 490M y Qwen3.5-0.8B | Apache 2.0 | Hugging Face, export no oficial |
| qvac/VisionPsy2-850M (modelo fuente) | No disponible en la informacion | No disponible | No disponible | Apache 2.0 | Hugging Face, release oficial |
| VisionPsy2 variante 490M (torre visual) | No disponible en la informacion | No disponible | Comparada por divergencia de atencion con la 850M | Apache 2.0 (heredada) | Referenciada en el export |
| Qwen3.5-0.8B (torre visual) | No disponible en la informacion | No disponible | Usada como baseline en las comparaciones de atencion | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Componente incompleto: no incluye el modelo de lenguaje ni el pipeline multimodal; no puede responder preguntas ni ejecutar tareas end-to-end por si solo.
- Export no oficial: no es una release de los autores originales de VisionPsy2; la correspondencia con el modelo fuente se basa en la revision fijada y en los ficheros de mapeo del autor, no en una descarga y hash independientes del fichero original completo.
- Validacion limitada: el unico test publicado es un smoke test en CPU FP32 con una imagen de 64x64; no cubre el presupuesto de pixeles por defecto, video, ni calidad de tarea.
- Riesgo de alucinacion: no aplica directamente al encoder, pero cualquier LLM acoplado aguas abajo hereda sus propios riesgos.
- Sesgos: no hay informacion disponible sobre sesgos del modelo fuente ni del dataset de entrenamiento.
- Idioma: no aplica; el componente no genera texto.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar la model card y el LICENSE del modelo fuente para los terminos completos y la atribucion.
- Caveat de produccion: al no existir benchmarks de tarea ni mediciones de latencia, no hay evidencia publicada de calidad downstream; debe validarse en el caso de uso concreto antes de desplegar.
- Los analisis de atencion usan COCO128, un conjunto de conveniencia, con resoluciones reducidas y comparacion estructural de indices de cabeza; no establecen contribuciones causales ni rendimiento downstream.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/visionpsy2-850m-vision-encoder
- Modelo fuente: https://huggingface.co/qvac/VisionPsy2-850M
- Revision fuente fijada: `b7281d837ca9cc9e76c956cdb37ee050ad0fffe8`
- Ficheros de procedencia y validacion en el repo: `extraction.json`, `tensor_mapping.json`, `validation.json`, `source_config.json`, `preprocessor_config.json`
- Comparativas de pesos y atencion en el repo: `comparison_with_850m_statistics.json`, `comparisons/attention_128_summary.json`, `comparisons/attention_128.json`, `comparisons/attention_128_summary.png`, `comparisons/received_maps_128.npz`, `comparisons/qwen35_three_model_attention_128_summary.json`, `comparisons/qwen35_three_model_attention_128.json`, `comparisons/qwen35_three_model_attention_128_summary.png`, `comparisons/qwen35_three_model_received_maps_128.npz`, `comparisons/qwen35_three_model_resolution_comparison.json`, `comparisons/qwen35_three_model_resolution_comparison.png`, `comparisons/qwen35_three_model_attention_256px_128images.json`
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
