# gatilin/molmoweb2-4b-sft2-vision-encoder

## Resumen

MolmoWeb 2 4B SFT stage 2 vision encoder es un componente extraído de forma no oficial del modelo multimodal allenai/molmoweb2_4B_stage2, publicado por el usuario gatilin en Hugging Face. No se trata de un modelo completo, sino únicamente del codificador visual y el módulo merger del modelo original: 297 tensores correspondientes a `model.visual.*` (patch embedder, bloques transformer y merger visual). El modelo de lenguaje y el pipeline de inferencia multimodal completo no están incluidos.

El componente pesa 0,7 GB y contiene 333.514.240 parámetros, todos ellos pertenecientes a la torre visual. Su propósito es permitir la reutilización del codificador visual de MolmoWeb 2 en otros contextos, por ejemplo para extracción de características de imagen o para integrarlo en pipelines propios junto con un modelo de lenguaje separado. Se carga mediante la clase oficial `Qwen3_5VisionModel` de Transformers a través de un helper incluido en el repositorio.

Es relevante para desarrolladores que quieran experimentar con la parte visual de MolmoWeb 2 sin descargar el modelo completo, o que necesiten un extractor de características de imagen basado en la arquitectura de dicho modelo. Al ser un export independiente, no cuenta con el respaldo de los autores originales y su validación es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (clase `Qwen3_5VisionModel` de Transformers) con patch embedder, bloques transformer y merger visual |
| Parametros totales | 333.514.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (componente visual; no aplica contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente FP32/BF16; no se documentan variantes) |
| Idiomas soportados | no disponible (componente visual, sin capacidades linguisticas propias) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El componente reproduce la torre visual del modelo allenai/molmoweb2_4B_stage2 en la revisión `da292de0e3f339c5b132630ad3db6689560f8722`. Incluye el patch embedder visual, los bloques transformer de la torre visual y el merger que proyecta las características visuales hacia el espacio del modelo de lenguaje. Los nombres de los tensores y sus valores se conservan tal cual respecto al checkpoint original. El loader reconstruye los buffers RoPE no persistentes, que no forman parte del checkpoint.

No se proporciona información sobre el entrenamiento (número de tokens, composición del dataset, etapas de SFT, RLHF o DPO) más allá de la referencia al modelo base, que es un modelo en su segunda etapa de SFT. La procedencia se validó comparando metadatos del espejo en ModelScope con el SHA-256 y tamaño del shard oficial de Hugging Face, y verificando rangos seleccionados mediante lectura de salida; el archivo fuente completo no se descargó ni hasheó de forma independiente. La validación funcional consistió en una prueba de humo en CPU FP32 con una imagen de COCO128 redimensionada a 64 × 64, con salidas finitas, lo que no cubre el presupuesto de píxeles por defecto del procesador de imagen, vídeo ni la calidad de tarea de extremo a extremo.

## Capacidades

- Extracción de características de imagen: genera embeddings visuales a partir de imágenes de entrada usando el procesador de imagen del modelo fuente.
- Codificación visual para pipelines multimodales: puede combinarse con un modelo de lenguaje para construir un sistema multimodal propio, siempre que se respete la configuración visual del modelo fuente.
- Integración con Transformers: carga mediante la clase oficial `Qwen3_5VisionModel` y el helper `load_visual('.')` incluido en el repositorio.
- No responde preguntas por sí mismo, no realiza recuperación multimodal ni reproduce el comportamiento del modelo completo.
- Soporte de tool calling, agentes, razonamiento multilingüe o modos especiales: no disponible (fuera del alcance de este componente).

## Casos de uso

- Extracción de embeddings visuales para búsqueda por similitud: usar el encoder para generar vectores de imagen y construir un índice vectorial para recuperación de imágenes similares, aprovechando que el componente expone directamente la torre visual sin el coste de cargar el modelo completo.
- Preprocesamiento en pipelines multimodales propios: integrar el encoder junto con un LLM independiente para tareas de pregunta-respuesta sobre imágenes, respetando la configuración visual y el procesador de imagen del modelo fuente.
- Investigación sobre arquitecturas de visión: analizar o modificar los bloques transformer visuales y el merger de MolmoWeb 2 en experimentos controlados, dado que los tensores se conservan con sus nombres originales.
- Destilación o adaptación de la torre visual: emplear el encoder como inicialización para tareas de clasificación o detección con cabezas propias, partiendo de pesos preentrenados.
- Evaluación comparativa de encoders visuales: medir la calidad de las características extraídas frente a otros encoders en tareas de retrieval o clasificación de imágenes.
- Prototipado ligero en CPU o GPU de gama baja: con 0,7 GB de pesos, el componente se puede cargar en entornos con recursos limitados para pruebas de extracción de características, aunque la validación publicada solo cubre una imagen a 64 × 64.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única validación documentada es una prueba de humo en CPU FP32 con una imagen de COCO128 a 64 × 64, con salidas finitas, sin métricas de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en FP32 (0,33 mil millones de parámetros × 4 bytes) y alrededor de 0,7 GB en BF16/FP16; el repo ocupa 0,7 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; no se requiere hardware de gama alta para el componente aislado.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090, etc.) e incluso en CPU para pruebas.
- Opciones de despliegue: carga mediante Transformers con la clase `Qwen3_5VisionModel` y el helper `load_visual`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este componente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gatilin/molmoweb2-4b-sft2-vision-encoder | 333,5 M (solo torre visual) | no aplica | apache-2.0 | Hugging Face, 0 descargas |
| allenai/molmoweb2_4B_stage2 (modelo completo) | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face, modelo oficial |
| Encoders visuales tipo CLIP/SigLIP | no disponible en la informacion | no aplica | varía segun modelo | amplia disponibilidad |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo completo: no responde preguntas, no realiza recuperación multimodal ni reproduce el comportamiento del modelo fuente.
- Export no oficial: no está respaldado por los autores originales de MolmoWeb 2.
- Validación limitada: la prueba de humo usa una imagen a 64 × 64 y no cubre el presupuesto de píxeles por defecto, vídeo ni la calidad de tarea de extremo a extremo.
- Procedencia parcialmente verificada: los archivos fuente completos no se descargaron ni hashearon de forma independiente.
- Sin datos de sesgos, alucinación o rendimiento multilingüe, ya que el componente no genera texto.
- La licencia apache-2.0 se hereda del modelo fuente, pero se recomienda consultar la model card y el LICENSE originales para los términos completos.
- Uso comercial: permitido por apache-2.0, sujeto a los términos del modelo fuente; verificar la atribución correspondiente.
- El repositorio no tiene descargas ni likes, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/molmoweb2-4b-sft2-vision-encoder
- Modelo base: https://huggingface.co/allenai/molmoweb2_4B_stage2
