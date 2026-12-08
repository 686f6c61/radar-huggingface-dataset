# gatilin/qwen3.5-4b-vision-encoder

## Resumen

`gatilin/qwen3.5-4b-vision-encoder` es un componente extraído de forma no oficial del modelo multimodal Qwen/Qwen3.5-4B. No se trata de un modelo completo, sino de un export aislado del codificador visual (vision encoder) y del merger que conecta la torre de visión con el modelo de lenguaje. Contiene 297 tensores correspondientes a los parámetros `model.visual.*` del modelo original, incluyendo el patch embedder, los bloques transformer visuales y el merger, con un total de 333.514.240 parámetros (aproximadamente 333,5 millones).

El componente resuelve un problema muy concreto: permitir reutilizar la torre de visión de Qwen3.5-4B de forma independiente, por ejemplo para extracción de características de imagen, investigación sobre arquitecturas multimodales o experimentos de alineación visión-lenguaje, sin necesidad de cargar el modelo completo. Está pensado para desarrolladores e investigadores que quieran trabajar con la parte visual de forma aislada.

Es relevante por su naturaleza de "componente extraído": preserva nombres y valores de los tensores originales, se carga con la clase oficial `Qwen3_5VisionModel` de Transformers y se distribuye bajo licencia Apache 2.0. No obstante, no incluye el modelo de lenguaje ni el pipeline multimodal completo, por lo que no responde preguntas ni reproduce el comportamiento del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision transformer (componente visual de Qwen3.5-4B: patch embedder, bloques transformer y merger) |
| Parámetros totales | 333.514.240 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (componente visual, sin contexto de texto) |
| Tipos de cuantización | No disponible (pesos en safetensors, presumiblemente FP32/BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El componente corresponde a la torre visual del modelo Qwen3.5-4B, extraída en la revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`. Incluye el patch embedder visual, los bloques transformer de la torre de visión y el merger que proyecta las características visuales al espacio del modelo de lenguaje. Los 297 tensores se cargan estrictamente en la clase oficial `Qwen3_5VisionModel` de Transformers. Los buffers RoPE no persistentes y deterministas se reconstruyen en el loader, ya que no forman parte del checkpoint.

No se dispone de información sobre el entrenamiento (número de tokens, composición del dataset, RLHF/DPO) porque el componente es un export de pesos, no un modelo entrenado de forma independiente. La procedencia se validó comparando metadatos SHA-256 y tamaño del fichero espejo en ModelScope con el shard oficial de Hugging Face; los rangos seleccionados se comprobaron por readback de salida, aunque los ficheros fuente completos no se descargaron ni hashearon de forma independiente. Se realizó un smoke test en CPU FP32 con una imagen COCO128 redimensionada a 64 × 64 usando el patch, normalización y ajustes de merge del modelo fuente, con salidas finitas.

## Capacidades

- Extracción de características de imagen (image feature extraction) mediante la torre visual.
- Codificación de parches visuales y proyección al espacio del modelo de lenguaje a través del merger.
- Integración con el procesador de imágenes y la configuración visual del modelo fuente (`source_config.json`, `preprocessor_config.json`).
- Carga mediante la clase oficial `Qwen3_5VisionModel` de Transformers.
- No incluye generación de texto, razonamiento, código, matemáticas ni tool calling (el modelo de lenguaje no está incluido).
- No soporta agentes ni razonamiento multi-paso de forma autónoma.
- Capacidades multilingües: no aplica (componente visual).
- No responde preguntas ni realiza recuperación multimodal por sí mismo.

## Casos de uso

- Extracción de embeddings visuales para sistemas de búsqueda o recuperación de imágenes: el encoder genera características que pueden indexarse y compararse por similitud, aprovechando que el merger proyecta al espacio del modelo fuente.
- Investigación sobre alineación visión-lenguaje: permite estudiar cómo se comporta la torre visual de Qwen3.5-4B de forma aislada antes de conectarla a un LLM.
- Prototipado de pipelines multimodales personalizados: se puede emparejar el encoder con otro modelo de lenguaje para experimentar con arquitecturas propias.
- Clasificación o etiquetado de imágenes mediante cabezas adicionales entrenadas sobre las características extraídas.
- Evaluación de la calidad del export: comparar las salidas del componente con las del modelo original para validar la fidelidad de la extracción.
- Docencia y divulgación: estudiar la estructura interna de una torre visual multimodal real sin cargar el modelo completo.
- Reducción de huella de memoria: usar solo la parte visual (333,5 M parámetros) en lugar del modelo completo de 4B para tareas que solo requieren procesamiento de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de validación es un smoke test en CPU FP32 con una imagen COCO128 a 64 × 64, con salidas finitas, que no cubre el presupuesto de píxeles por defecto del procesador de imágenes, vídeo, modelo de lenguaje ni calidad de tarea extremo a extremo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en FP32 (333,5 M parámetros × 4 bytes) y unos 0,7 GB en BF16/FP16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU para pruebas.
- Cabe en GPU consumer sin problema, incluso en tarjetas con 4-8 GB de VRAM.
- Opciones de despliegue: carga mediante la clase oficial `Qwen3_5VisionModel` de Transformers con el helper `load_visual`; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI para este componente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gatilin/qwen3.5-4b-vision-encoder | 333,5 M | No aplica | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (completo) | ~4 B | No disponible | Apache 2.0 | Hugging Face |
| Otros encoders visuales (p. ej. SigLIP, CLIP ViT) | Variable | No aplica | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo completo: no responde preguntas, no realiza recuperación multimodal ni reproduce el comportamiento del modelo original.
- El smoke test se hizo a 64 × 64, por debajo del presupuesto de píxeles por defecto del procesador de imágenes; no cubre vídeo ni calidad de tarea extremo a extremo.
- Los ficheros fuente completos no se descargaron ni hashearon de forma independiente; la validación se basa en metadatos del espejo de ModelScope y readback de rangos seleccionados.
- Export no oficial, no publicado por los autores originales de Qwen.
- Riesgo de sesgos heredados del modelo fuente, no evaluados en este componente.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda consultar la model card y LICENSE del modelo fuente para los términos completos.
- Idiomas soportados no especificados.
- Sin descargas ni likes en el momento de la consulta, lo que limita la evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/qwen3.5-4b-vision-encoder
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
