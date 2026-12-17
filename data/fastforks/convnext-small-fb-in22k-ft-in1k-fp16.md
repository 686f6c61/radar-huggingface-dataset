# fastforks/convnext-small-fb-in22k-ft-in1k-fp16

## Resumen

`fastforks/convnext-small-fb-in22k-ft-in1k-fp16` es una conversión a precisión mixta (FP16) del checkpoint `timm/convnext_small.fb_in22k_ft_in1k`, un ConvNeXt-Small de la familia ConvNeXt entrenado por los autores del modelo (Facebook AI Research) sobre ImageNet-22k y ajustado posteriormente sobre ImageNet-1k. El modelo original se distribuye a través de la librería `timm` bajo licencia Apache-2.0, y esta variante la publica el usuario `fastforks` como una copia optimizada para inferencia en CUDA con FP16.

El propósito de esta ficha no es presentar un modelo nuevo, sino documentar una versión reducida del checkpoint original: el archivo pasa de 200,93 MB a 149,39 MB sin reentrenamiento, manteniendo en FP32 los tensores sensibles a la precisión (pesos de salida de las MLP, LayerScale y la cabeza de clasificación). Es relevante para desarrolladores que despliegan clasificadores de imagen con `timm` y quieren reducir el tamaño de descarga y almacenamiento manteniendo salidas equivalentes al checkpoint original en modo FP16.

ConvNeXt-Small es una red convolucional pura de tipo transformerizado (modern ConvNet), con unos 50 millones de parámetros, pensada para clasificación de imágenes y tareas de visión por computador derivadas (detección, segmentación, extracción de características). No es un modelo de lenguaje ni tiene capacidades de generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional moderna con diseño inspirado en transformers) |
| Parametros totales | Aproximadamente 50 M (variante Small de ConvNeXt; cifra no explícita en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP16 con tensores seleccionados en FP32 (precisión mixta); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 (checkpoint original de timm); se conserva aviso MIT del proyecto ConvNeXt original en NOTICE |
| Formato de pesos | safetensors (`convnext_small.fb_in22k_ft_in1k-fp16.safetensors`) |
| Libreria | fastforks |
| Modelo base | timm/convnext_small.fb_in22k_ft_in1k |
| Tamano del repo | 0,1 GB (149,39 MB el archivo de pesos) |
| SHA-256 esperado | `c05d79ad5d61d4103ff3200480a9b5124a5208d1a641b442856efa86d0283d93` |

## Arquitectura y entrenamiento

ConvNeXt es una red neuronal convolucional diseñada por Facebook AI Research que adopta decisiones de diseño propias de los transformers (parches grandes con convoluciones 7x7 depthwise, normalización LayerNorm en lugar de BatchNorm, activación GELU, menos capas de normalización y más ancho de canal). La variante Small tiene cuatro etapas con relaciones de canal 96-192-384-768 y profundidades 3-3-27-3, lo que arroja del orden de 50 millones de parámetros.

El entrenamiento del checkpoint base consistió en preentrenamiento sobre ImageNet-22k y ajuste fino posterior sobre ImageNet-1k (`fb_in22k_ft_in1k`). Esta variante concreta no ha sido reentrenada: `fastforks` aplicó una conversión de precisión sobre el checkpoint original, manteniendo en FP32 los tensores que la multiplicación por LayerScale o la cabeza de clasificación hacen sensibles al redondeo. La conversión se realizó con las herramientas de `fastforks` bajo Apache-2.0, y se valida comparando tensores y salidas doradas frente al original en una RTX 5060 Ti.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k (cabeza de clasificación incluida en el checkpoint).
- Extracción de características visuales para tareas downstream (detección, segmentación, recuperación de imágenes, clustering).
- Backbone para fine-tuning en tareas de visión personalizadas.
- Inferencia en CUDA FP16 con salidas equivalentes al checkpoint original en el mismo modo.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión generativa ni audio.

## Casos de uso

- Clasificación de imágenes en producción: el modelo puede etiquetar imágenes en 1.000 clases de ImageNet con un backbone ConvNeXt-Small de ~50 M de parámetros, adecuado para servir en GPU de gama media con latencia baja.
- Backbone para fine-tuning en dominios específicos: al ser un checkpoint preentrenado en ImageNet-22k y ajustado en ImageNet-1k, sirve como punto de partida para clasificación médica, industrial o de producto con datasets propios.
- Extracción de embeddings visuales: las características de la penúltima capa pueden usarse para búsqueda por similitud, deduplicación de imágenes o sistemas de recomendación visual.
- Detección y segmentación como backbone: ConvNeXt-Small se integra en frameworks como Detectron2 o MMDetection como tronco convolucional para tareas densas.
- Despliegue con ahorro de almacenamiento: la versión FP16 reduce el archivo de 200,93 MB a 149,39 MB, útil en entornos con cuotas de descarga o almacenamiento ajustadas.
- Validación de pipelines de conversión: el repositorio incluye el script de conversión y el SHA-256 esperado, lo que permite reproducir y verificar la conversión en entornos CI.
- Inferencia en GPU consumer: cabe holgadamente en tarjetas como RTX 4090 o RTX 5060 Ti, donde el autor validó la equivalencia de salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente documenta una validación de equivalencia funcional entre el checkpoint original y esta conversión FP16:

| Modo | Tensores | Llamadas doradas |
|---|---:|---:|
| portable | 344 | 1 |
| kernels | 381 | 1 |

La validación se realizó en una RTX 5060 Ti, comparando ambos archivos en el mismo modo de precisión (CUDA FP16) y obteniendo tensores y salidas doradas idénticos.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de 0,3-0,6 GB en FP16 para el modelo (~50 M de parámetros), más el espacio de activaciones según el tamaño de lote y la resolución de entrada.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA FP16; el autor validó en RTX 5060 Ti. Tarjetas como RTX 4090, A100 o H100 son sobradas para este tamaño.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna con al menos 2 GB de VRAM.
- Opciones de despliegue: inferencia vía `timm` en PyTorch con CUDA FP16; el formato safetensors es compatible con los cargadores estándar de PyTorch y `timm`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/convnext-small-fb-in22k-ft-in1k-fp16 | ~50 M (Small) | No aplica | Equivalente al original en FP16 (validado) | Apache-2.0 | Hugging Face (fastforks) |
| timm/convnext_small.fb_in22k_ft_in1k | ~50 M (Small) | No aplica | Checkpoint de referencia | Apache-2.0 | Hugging Face (timm) |
| ConvNeXt-Tiny (timm) | ~28 M | No aplica | Menor precisión que Small | Apache-2.0 | Hugging Face (timm) |
| ResNet-50 (timm) | ~25 M | No aplica | Inferior a ConvNeXt-Small en ImageNet | Apache-2.0 | Hugging Face (timm) |

La comparativa se limita a modelos de la misma familia y categoría (clasificadores de imagen convolucionales); no se dispone de cifras de precisión detalladas en la información proporcionada para cuantificar diferencias.

## Limitaciones y advertencias

- Es una conversión de precisión, no un modelo nuevo: cualquier sesgo o limitación del checkpoint original de ConvNeXt se hereda íntegramente.
- Los tensores mantenidos en FP32 (pesos de salida de MLP, LayerScale y cabeza de clasificación) deben conservarse para reproducir las salidas; modificar esa selección puede degradar la equivalencia.
- Solo se ha validado la equivalencia en CUDA FP16 sobre una RTX 5060 Ti; no hay validación publicada en otras GPU, modos de precisión ni backends.
- El modelo está entrenado para clasificación de imágenes en ImageNet-1k; su uso fuera de ese dominio requiere fine-tuning y puede degradarse notablemente.
- No tiene capacidades de lenguaje, generación de texto ni multilingüismo; no debe emplearse en tareas de NLP.
- La licencia Apache-2.0 permite uso comercial, pero el aviso MIT del proyecto ConvNeXt original debe conservarse según indica el NOTICE.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se documentan datos de entrenamiento, composición del dataset ni métricas de precisión en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/convnext-small-fb-in22k-ft-in1k-fp16
- Modelo base (timm): https://huggingface.co/timm/convnext_small.fb_in22k_ft_in1k
- Herramientas de conversión de FastForks: https://github.com/kleinicke/fastforks/tree/2fd065f7ebbcd9b87f46be0fa00fd9c32189ea08/tools
- Checkpoint original (safetensors): https://huggingface.co/timm/convnext_small.fb_in22k_ft_in1k/resolve/fe6b358aa409414cdb522ae3d43a2c9922f7cc1b/model.safetensors
- README del modelo base: https://huggingface.co/timm/convnext_small.fb_in22k_ft_in1k/blob/fe6b358aa409414cdb522ae3d43a2c9922f7cc1b/README.md
