# gatilin/visionpsy2-490m-vision-encoder

## Resumen

VisionPsy2-490M vision encoder es un componente extraido de forma no oficial del modelo multimodal qvac/VisionPsy2-490M, publicado por el usuario gatilin en Hugging Face. Contiene unicamente la torre visual del modelo original: el embedder de parches, los bloques transformer y el merger visual, con 153 tensores `model.visual.*` que suman 100.592.896 parametros. No incluye el modelo de lenguaje ni el pipeline multimodal completo.

El componente se distribuye como checkpoint de safetensors (0,2 GB) bajo licencia Apache 2.0 y se carga mediante la clase oficial `Qwen3_5VisionModel` de Transformers a traves de un helper incluido en el repositorio. Su interes practico es acotado: sirve para estudiar o reutilizar la torre visual de VisionPsy2 de forma aislada, y el autor aporta comparaciones detalladas de pesos y mapas de atencion frente a la variante de 850M y frente al encoder visual de Qwen3.5-0.8B.

Es relevante como artefacto de analisis reproducible mas que como modelo listo para produccion: documenta la procedencia exacta (revision fijada del modelo fuente), la validacion de carga estricta de los 153 tensores y estudios de divergencia de atencion sobre COCO128. No es una release oficial de los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder transformer (clase `Qwen3_5VisionModel`) con patch embedder y visual merger |
| Parametros totales | 100.592.896 (153 tensores `model.visual.*`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (es un encoder de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors en su dtype original) |
| Idiomas soportados | no disponible (componente visual, sin modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El componente corresponde a la torre visual de VisionPsy2-490M, construida sobre la arquitectura `Qwen3_5VisionModel` de Transformers. Incluye el embedder de parches de imagen, los bloques transformer visuales (con atencion y RoPE reconstruido por el loader, ya que los buffers no persistentes no forman parte del checkpoint) y el merger visual que proyecta las representaciones hacia el espacio del modelo de lenguaje. El checkpoint contiene 153 tensores con nombres y valores preservados respecto al modelo fuente en la revision `5a6e1d464f8cda4cbef532d097f936200f7da27c`.

No se dispone de informacion sobre el entrenamiento del modelo fuente (numero de tokens, composicion del dataset, uso de RLHF o DPO). El autor del componente documenta unicamente la extraccion y validacion: los 153 tensores cargan estrictamente en la clase visual oficial, y una prueba de humo en CPU FP32 con una imagen de COCO128 redimensionada a 64 x 64 produjo salidas finitas. Esa prueba reducida no cubre el presupuesto de pixeles por defecto del procesador de imagenes, video, modelo de lenguaje ni calidad de tarea extremo a extremo.

## Capacidades

- Extraccion de caracteristicas visuales de imagen: el encoder produce representaciones visuales a partir de parches de imagen usando el procesador y la configuracion visual del modelo fuente (`source_config.json`, `preprocessor_config.json`).
- Integracion con la clase oficial `Qwen3_5VisionModel` de Transformers mediante el helper `load_visual`.
- Reconstruccion determinista de buffers RoPE no persistentes por parte del loader.
- No responde preguntas por si mismo, no realiza recuperacion multimodal ni reproduce el comportamiento completo del modelo original.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues propias (dependen del modelo de lenguaje, no incluido).
- No incluye modo thinking, vision de video ni audio.

## Casos de uso

- Analisis comparativo de torres visuales: cargar el encoder aislado y comparar sus activaciones o mapas de atencion frente a la variante de 850M o frente al encoder de Qwen3.5-0.8B, como hace el propio autor con COCO128.
- Investigacion de destilacion o poda visual: usar los 100,6 M de parametros como punto de partida para estudiar que tensores difieren entre variantes (24 de 153 identicos, 129 distintos respecto a 850M).
- Extraccion de features para retrieval de imagenes: emplear el encoder como extractor de embeddings visuales en pipelines de busqueda o clustering, siempre que se valide la calidad con el procesador del modelo fuente.
- Reutilizacion en modelos multimodales propios: combinar esta torre visual con un modelo de lenguaje distinto, aprovechando que el merger ya proyecta al espacio esperado por la arquitectura Qwen3.5.
- Auditoria de procedencia y reproducibilidad: verificar el mapeo de tensores (`tensor_mapping.json`, `extraction.json`) y la SHA-256 del componente para trazabilidad en entornos de investigacion.
- Docencia y experimentacion: estudiar el funcionamiento interno de un vision encoder transformer (atencion por capas, RoPE, merger) con un checkpoint pequeno (0,2 GB) que cabe en CPU.
- Benchmarking de sensibilidad a resolucion: reproducir los experimentos del autor a 128 x 128 y 256 x 256 para medir divergencia de atencion entre variantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea en la informacion disponible. El autor aporta metricas descriptivas de comparacion de pesos y atencion, no de rendimiento en tareas:

| Comparacion | Metrica | Valor |
|---|---|---|
| Pesos 490M vs 850M (dtype original) | Tensores identicos / distintos | 24 / 129 de 153 |
| Pesos 490M vs 850M | Diferencia absoluta media ponderada | ~0,00025317 |
| Pesos 490M vs 850M | Similitud coseno global | ~0,99997268 |
| Atencion 490M vs 850M (COCO128, 128x128) | JSD capas 0 / 5 / 11 | 0,000551 / 0,003493 / 0,017413 nats |
| Atencion base Qwen3.5 vs 490M (128x128) | JSD capas 0 / 5 / 11 | 0,000543 / 0,004508 / 0,023133 nats |
| Atencion base Qwen3.5 vs 490M (256x256) | JSD capas 0 / 5 / 11 | 0,000674 / 0,007218 / 0,035987 nats |

El autor advierte que estas cifras son estadisticas descriptivas de pesos y atencion sobre un dataset de conveniencia (COCO128) y no miden calidad de tarea, atencion condicionada por lenguaje ni importancia causal.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en FP32 (100,6 M de parametros) y unos 0,2 GB en FP16/BF16, sin contar activaciones ni el procesador de imagenes.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien funciona en CPU (el autor ejecuto una prueba de humo en CPU FP32).
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 1 GB o mas de VRAM (GTX 1650, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: carga directa con Transformers mediante la clase `Qwen3_5VisionModel` y el helper `load_visual`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este componente aislado.
- Latencia y throughput estimados: no disponibles. La unica referencia es una prueba de humo con una imagen de 64 x 64 en CPU FP32 con salidas finitas, sin medicion de tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VisionPsy2-490M vision encoder (este) | 100,6 M (solo torre visual) | no disponible | sin benchmarks de tarea | Apache 2.0 | Hugging Face, componente no oficial |
| VisionPsy2-850M vision encoder | no disponible (misma estructura, 153 tensores) | no disponible | sin benchmarks de tarea | Apache 2.0 (heredada del fuente) | referenciado en la model card |
| Qwen3.5-0.8B visual encoder | no disponible | no disponible | sin benchmarks de tarea en la informacion | no disponible | Hugging Face (modelo base oficial) |

La comparativa se limita a las tres torres visuales mencionadas en la documentacion del componente; no hay datos de rendimiento de tarea para ninguna de ellas en la informacion disponible.

## Limitaciones y advertencias

- Componente incompleto: no incluye el modelo de lenguaje ni el pipeline multimodal, por lo que no puede responder preguntas ni ejecutar tareas extremo a extremo.
- Exportacion no oficial: no es una release de los autores originales de VisionPsy2; la procedencia se basa en rangos leidos de la revision fijada, sin descarga ni hash independiente del archivo fuente completo.
- Validacion limitada: la prueba de humo usa una sola imagen a 64 x 64 en CPU FP32; no cubre el presupuesto de pixeles por defecto, video ni calidad de tarea.
- Las comparaciones de atencion usan COCO128 (dataset de conveniencia), resoluciones reducidas e indices de cabeza estructurales; no establecen comportamiento condicionado por lenguaje ni rendimiento downstream.
- Riesgo de alucinacion: no aplica directamente al encoder, pero cualquier modelo de lenguaje acoplado aguas abajo introducira sus propios riesgos.
- Sesgos conocidos: no disponibles; dependen de los datos de entrenamiento del modelo fuente, no documentados aqui.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene consultar la model card y la licencia del modelo fuente qvac/VisionPsy2-490M para terminos completos y atribucion.
- En produccion, usar este componente exige aportar por separado el procesador de imagenes, la configuracion visual y el resto del pipeline multimodal.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/visionpsy2-490m-vision-encoder
- Modelo fuente: https://huggingface.co/qvac/VisionPsy2-490M
- Revision fijada del fuente: `5a6e1d464f8cda4cbef532d097f936200f7da27c`
- Archivos de validacion y comparacion en el repo: `extraction.json`, `tensor_mapping.json`, `validation.json`, `comparison_with_850m.json`, `comparison_with_850m_statistics.json`, `comparisons/attention_128_summary.json`, `comparisons/qwen35_three_model_attention_128_summary.json`
