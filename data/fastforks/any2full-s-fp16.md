# fastforks/any2full-s-fp16

## Resumen

`fastforks/any2full-s-fp16` es una conversión a FP16 del checkpoint ViT-Small del modelo Any2Full, desarrollado por el equipo de zhiyuandaily. Any2Full resuelve una tarea de visión por computador concreta: la reconstrucción de mapas de profundidad densos a partir de una imagen RGB y un conjunto disperso de mediciones de profundidad. El modelo base es un Vision Transformer de tamaño Small (ViT-S) que combina la imagen con las medidas dispersas mediante un mecanismo de prompt depth embedding.

Esta ficha describe la variante publicada por fastforks, que no implica reentrenamiento alguno: se limita a extraer los 325 tensores del checkpoint original (`Any2Full_vits.pth.tar`) y convertir a FP16 aquellos pesos que no degradan la inferencia, manteniendo en FP32 las capas sensibles (proyecciones de atención, capas MLP y la salida de la cabeza de profundidad). El resultado reduce el tamaño del modelo plano de 134,07 MB a 88,35 MB, lo que facilita su despliegue en GPUs de consumo.

La relevancia de esta publicación es de tipo práctico: ofrece una versión ligera y verificada del checkpoint original para pipelines de inferencia en CUDA FP16 con el framework FastForks, con validación de equivalencia numérica frente al original en una NVIDIA RTX 5060 Ti. No se trata de un modelo de lenguaje, sino de un modelo de estimación de profundidad, por lo que las secciones de contexto, idiomas o benchmarks de texto no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer Small (ViT-S) con prompt depth embedding |
| Parametros totales | no disponible (checkpoint plano de 134,07 MB en el original, 88,35 MB en FP16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP16 (con capas selectivas retenidas en FP32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint aplanado) |

## Arquitectura y entrenamiento

Any2Full Small es un Vision Transformer de tamaño Small (ViT-S) diseñado para la tarea de completar mapas de profundidad a partir de una imagen RGB y mediciones dispersas de profundidad. La arquitectura procesa la imagen mediante bloques transformer estándar (atención multi-cabeza y MLP) e incorpora las medidas de profundidad dispersas a través de un módulo específico denominado `prompt_depth_embedding`, que actúa como prompt condicionante. La salida se genera mediante una cabeza de profundidad (`depth_head`) con una convolución de salida (`output_conv2`).

El entrenamiento original corresponde a los autores de Any2Full (zhiyuandaily), y no se dispone en la información proporcionada de detalles sobre el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de visión). La conversión de fastforks no realiza reentrenamiento: extrae 325 tensores del checkpoint original y convierte a FP16 todos los pesos excepto un conjunto explícito de capas que se mantienen en FP32 para preservar los resultados de inferencia (proyecciones de atención `attn.proj`, capas `mlp.fc2` de los 12 bloques, `prompt_depth_embedding` y `depth_head.scratch.output_conv2.2`).

## Capacidades

- Estimación de profundidad densa a partir de una imagen RGB y mediciones dispersas de profundidad.
- Fusión de información visual (RGB) con medidas de profundidad dispersas mediante prompt depth embedding.
- Inferencia en CUDA FP16 con resultados numéricamente equivalentes al checkpoint original en FP32.
- Compatible con los modos de ejecución `portable` y `kernels` del framework FastForks.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües ni modos de pensamiento (no es un modelo de lenguaje).
- No dispone de capacidades de audio ni de visión general más allá de la tarea de profundidad.

## Casos de uso

- Reconstrucción de profundidad en robótica móvil: el modelo combina la imagen de una cámara RGB con lecturas dispersas de un sensor LiDAR o de profundidad para generar un mapa denso utilizable en navegación y evitación de obstáculos, aprovechando su tamaño ViT-S para ejecutarse en hardware embebido con GPU.
- Realidad aumentada en dispositivos de consumo: a partir de la cámara RGB y unos pocos puntos de profundidad (por ejemplo, de un sensor ToF de baja resolución), el modelo completa la escena para colocar objetos virtuales con oclusión correcta; la versión FP16 de 88,35 MB cabe en GPUs de gama media como la RTX 5060 Ti.
- Reconstrucción 3D y fotogrametría: en pipelines de captura de escenas, el modelo densifica nubes de puntos dispersas obtenidas por Structure from Motion, reduciendo el número de mediciones necesarias por fotograma.
- Automoción y ADAS: fusión de imagen de cámara con retornos dispersos de LiDAR para obtener mapas de profundidad densos en tiempo real, con la ventaja de que la conversión FP16 mantiene la equivalencia numérica validada frente al original.
- Inspección industrial y metrología visual: estimación de profundidad de superficies a partir de imágenes y unos pocos puntos de referencia medidos, útil en control de calidad donde no se dispone de escáner denso.
- Investigación en visión por computador: punto de partida ligero para experimentar con la tarea de depth completion sin necesidad de descargar el checkpoint completo en FP32, gracias a la reducción de tamaño y a los scripts de conversión reproducibles incluidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única validación reportada es de equivalencia numérica: en una NVIDIA RTX 5060 Ti, cada modo CUDA FP16 (`portable` con 303 tensores y 1 llamada de referencia; `kernels` con 355 tensores y 1 llamada de referencia) produjo tensores materializados y salidas de referencia idénticos entre el checkpoint original y el convertido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint plano en FP16 ocupa 88,35 MB, por lo que el modelo cabe holgadamente en cualquier GPU con unos pocos cientos de MB libres, incluidas GPUs integradas.
- GPU recomendadas: NVIDIA RTX 5060 Ti (validada por el autor de la conversión); cualquier GPU NVIDIA con soporte CUDA FP16 es adecuada.
- Cabe en GPU de consumo: sí, en cualquier GPU NVIDIA moderna con CUDA; el tamaño reducido permite incluso despliegue en equipos de gama baja.
- Opciones de despliegue: framework FastForks (modos `portable` y `kernels`), con carga automática de esta copia FP16 en descargas CUDA FP16 nuevas; para precisión completa debe usarse el checkpoint original.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/any2full-s-fp16 | ViT-S (checkpoint 88,35 MB FP16) | no aplica | Equivalente al original en FP16 (validado en RTX 5060 Ti) | Apache 2.0 | Hugging Face |
| zhiyuandaily/Any2Full (original) | ViT-S (checkpoint 134,07 MB FP32) | no aplica | Referencia en FP32 | Apache 2.0 | Hugging Face |
| Otros modelos de depth completion | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (depth completion) en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier uso fuera de la estimación de profundidad no está contemplado.
- La conversión FP16 retiene selectivamente capas en FP32; usar el checkpoint original si se requiere precisión completa.
- La validación de equivalencia se realizó únicamente en una NVIDIA RTX 5060 Ti y con una llamada de referencia por modo; no hay garantía de equivalencia en otras GPUs o configuraciones.
- Requiere una versión de FastForks que liste este archivo en la model card; no es un checkpoint autónomo utilizable con frameworks genéricos sin adaptación.
- El modelo base solo cubre la variante Small (ViT-S); no se incluyen variantes mayores en esta publicación.
- Sesgos conocidos y riesgo de alucinación: no disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; deben respetarse los archivos LICENSE y NOTICE del repositorio y la licencia original del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/any2full-s-fp16
- Modelo base: https://huggingface.co/zhiyuandaily/Any2Full
- Model card original: https://huggingface.co/zhiyuandaily/Any2Full/blob/5c8271e2e38b55abc2fc2292c9d390ed3b443507/README.md
- Checkpoint original: https://huggingface.co/zhiyuandaily/Any2Full/resolve/5c8271e2e38b55abc2fc2292c9d390ed3b443507/checkpoints/Any2Full_vits.pth.tar
- Licencia original: https://huggingface.co/zhiyuandaily/Any2Full/resolve/5c8271e2e38b55abc2fc2292c9d390ed3b443507/LICENSE
- Repositorio FastForks: https://github.com/kleinicke/fastforks
- Conversor fijado: https://github.com/kleinicke/fastforks/blob/47dd4043046cfa45de29d74bea052a6264776a14/tools/flatten_checkpoint.py
