# fastforks/convnext-large-fb-in22k-ft-in1k-384-fp16

## Resumen

`fastforks/convnext-large-fb-in22k-ft-in1k-384-fp16` es una conversión a precisión mixta (FP16) del checkpoint `timm/convnext_large.fb_in22k_ft_in1k_384`, un modelo de visión por computador de la familia ConvNeXt Large entrenado por los autores de ConvNeXt y distribuido por la librería `timm`. No se trata de un modelo nuevo ni de un reentrenamiento: es una recodificación de pesos realizada por el proyecto FastForks el 17 de diciembre de 2026 para reducir el tamaño del artefacto y facilitar la inferencia en FP16 sobre CUDA.

El modelo original es un backbone convolucional moderno (ConvNeXt) de aproximadamente 197,8 millones de parámetros, preentrenado en ImageNet-22k y ajustado después en ImageNet-1k a resolución 384×384. La conversión reduce el checkpoint de 791,10 MB a 587,60 MB manteniendo en FP32 los tensores sensibles a la precisión (vectores y los pesos de salida de las capas MLP, que se multiplican por LayerScale antes del redondeo), así como la cabeza de clasificación cuando está presente.

Su relevancia es práctica: permite descargar y almacenar un backbone de clasificación de imágenes de alta resolución con menor huella en disco y memoria, sin cambios funcionales verificados respecto al original, y con licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura con bloques tipo transformer: depthwise conv 7×7, LayerNorm, MLP invertida y LayerScale) |
| Parametros totales | ~197,8 M (modelo base ConvNeXt Large; no indicado explícitamente en la ficha, dato estándar de la arquitectura) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 384×384 píxeles) |
| Tipos de cuantizacion | FP16 mixto (tensores seleccionados en FP32); el checkpoint original está en FP32 |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 (con aviso MIT del proyecto ConvNeXt original en NOTICE) |
| Formato de pesos | safetensors (`convnext_large.fb_in22k_ft_in1k_384-fp16.safetensors`, SHA-256 `2d02e7888e9d3dc44cdf0d5cc6b283d0bbfdd3290dbad2e06a2bed9e52e2d11c`) |

## Arquitectura y entrenamiento

La arquitectura es ConvNeXt Large, una red convolucional diseñada para competir con Vision Transformers modernizando el bloque ResNet: convoluciones depthwise de kernel 7×7, normalización por capas, MLP invertida con activación GELU, LayerScale y downsample por convolución 2×2. El modelo base se preentrenó en ImageNet-22k y se ajustó en ImageNet-1k a 384×384 (`fb_in22k_ft_in1k_384`), según la nomenclatura de `timm`.

La conversión de FastForks no implica reentrenamiento: se aplica un script (`convert_fp16.py`) que convierte a FP16 los tensores del checkpoint original y conserva en FP32 los vectores, la cabeza de clasificación (`head.fc.`) y los pesos de salida de las MLP de todos los bloques (`stages.*.blocks.*.mlp.fc2.`), porque el tronco CUDA los multiplica por LayerScale antes del redondeo. La validación se realizó en una RTX 5060 Ti comparando el checkpoint original cargado en CUDA FP16 con esta copia: se obtuvieron tensores de runner idénticos y las mismas salidas golden en los modos `portable` (344 tensores, 1 llamada golden) y `kernels` (381 tensores, 1 llamada golden).

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k a resolución 384×384.
- Extracción de características visuales como backbone para tareas downstream (detección, segmentación, recuperación de imágenes) mediante fine-tuning o uso congelado.
- Representaciones visuales de alta calidad gracias al preentrenamiento en ImageNet-22k y al ajuste a 384 px.
- Inferencia en FP16 sobre CUDA con reducción de memoria y tamaño de descarga respecto al checkpoint FP32.
- No soporta generación de texto, razonamiento, código, matemáticas, visión-lenguaje ni tool calling: es un modelo puramente visual de clasificación/backbone.
- No dispone de modo thinking, capacidades de audio ni multilingües.

## Casos de uso

- Clasificación de imágenes en producción: servir el modelo con la cabeza de clasificación para etiquetar imágenes en 1.000 categorías con entrada 384×384, aprovechando el checkpoint FP16 para reducir memoria en GPU.
- Backbone para fine-tuning en dominios específicos: sustituir la cabeza `head.fc` y ajustar el modelo en datasets propios (médico, industrial, satelital) partiendo de las características preentrenadas en ImageNet-22k.
- Extracción de embeddings visuales: usar las salidas de las etapas finales como representaciones para búsqueda por similitud, clustering o sistemas de recomendación visual.
- Detección y segmentación como columna vertebral: integrar el tronco ConvNeXt Large en frameworks como Detectron2 o MMDetection para tareas de detección de objetos o segmentación semántica.
- Moderación de contenido visual: clasificar imágenes entrantes en pipelines de subida para filtrar categorías no permitidas, con latencia baja en GPU consumer.
- Control de calidad industrial: clasificación de defectos en líneas de fabricación mediante fine-tuning sobre imágenes de cámara a 384 px, donde la resolución superior del ajuste ayuda a detectar defectos pequeños.
- Prototipado en equipos con VRAM limitada: el formato FP16 mixto permite cargar el modelo en GPUs de gama media para experimentación y evaluación rápida antes de pasar a FP32 en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única validación reportada es de equivalencia funcional: en una RTX 5060 Ti, el checkpoint original cargado en CUDA FP16 y esta copia produjeron tensores de runner idénticos y las mismas salidas golden en los modos `portable` y `kernels`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB para los pesos en FP16 (587,60 MB de checkpoint) más activaciones y overhead de runtime; el checkpoint original FP32 ocupa 791,10 MB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA FP16; la validación se hizo en una RTX 5060 Ti. Para entrenamiento o fine-tuning se recomiendan A100, H100 o RTX 4090 por memoria y throughput.
- Cabe en GPU consumer: sí, en tarjetas con al menos 2-4 GB de VRAM para inferencia por lotes pequeños; el modelo es de ~198 M de parámetros.
- Opciones de despliegue: el checkpoint está pensado para el runtime FastForks (modos `portable` y `kernels`); el modelo base `timm/convnext_large.fb_in22k_ft_in1k_384` es compatible con `timm` y PyTorch, y puede exportarse a ONNX o TensorRT para servir con Triton u otros runtimes.
- Latencia y throughput estimados: no disponible (no se reportan cifras de latencia ni throughput en la información proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| fastforks/convnext-large-fb-in22k-ft-in1k-384-fp16 (este) | ~197,8 M | 384×384 | Apache-2.0 | Hugging Face, runtime FastForks | Conversión FP16 mixta del checkpoint timm |
| timm/convnext_large.fb_in22k_ft_in1k_384 | ~197,8 M | 384×384 | Apache-2.0 | Hugging Face, timm | Checkpoint original en FP32 (791,10 MB) |
| ConvNeXt Large (versión ImageNet-1k, `convnext_large.fb_in1k`) | ~197,8 M | 224×224 | Apache-2.0 | timm | Preentrenamiento solo en ImageNet-1k, menor resolución |
| ViT-Large/16 (ImageNet-22k) | ~304 M | 224×224 o 384×384 | Apache-2.0 (según variante) | timm, Hugging Face | Alternativa transformer con más parámetros |

## Limitaciones y advertencias

- Es un modelo de clasificación de imágenes: no genera texto ni responde preguntas; no debe evaluarse como modelo de lenguaje.
- La conversión a FP16 es de precisión mixta y no ha sido reentrenada; para máxima fidelidad numérica debe usarse el checkpoint original en FP32.
- La validación de equivalencia se limita a una GPU (RTX 5060 Ti) y a una llamada golden por modo; no hay evaluación exhaustiva de precisión en ImageNet tras la conversión.
- Riesgo de sesgos heredados del entrenamiento en ImageNet-22k/1k: sesgos de representación por clase, geografía y contexto de las imágenes de entrenamiento.
- Uso comercial permitido por la licencia Apache-2.0, pero debe conservarse el aviso MIT del proyecto ConvNeXt original incluido en NOTICE.
- El runtime `fastforks` es específico del proyecto; fuera de él, debe usarse el checkpoint original de `timm` o convertir el formato.
- No se incluyen imágenes de entrenamiento en el repositorio; el modelo no puede reentrenarse desde cero con este artefacto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado; su madurez en producción no está contrastada.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/convnext-large-fb-in22k-ft-in1k-384-fp16
- Modelo base en timm: https://huggingface.co/timm/convnext_large.fb_in22k_ft_in1k_384
- Checkpoint original: https://huggingface.co/timm/convnext_large.fb_in22k_ft_in1k_384/resolve/1c3c222eca50028b09e888e12746ac10f2403a36/model.safetensors
- Herramientas de conversión FastForks: https://github.com/kleinicke/fastforks/tree/0432b01e2f2acfe6705d1c9f8a892da156bfe70f/tools
- Paper ConvNeXt (referencia del modelo base): no disponible en la información proporcionada
