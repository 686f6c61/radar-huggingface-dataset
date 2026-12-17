# fastforks/efficientformerv2-l-snap-dist-in1k-fp16

## Resumen

`fastforks/efficientformerv2-l-snap-dist-in1k-fp16` es una conversión a precisión mixta (FP16) del checkpoint `timm/efficientformerv2_l.snap_dist_in1k`, un EfficientFormerV2-L desarrollado por Snap Research y distribuido a través de la librería timm. EfficientFormerV2 es una familia de backbones de visión de tipo transformer eficiente, diseñada para obtener una relación calidad/latencia superior a la de los ViT convencionales en tareas de clasificación de imágenes y extracción de características visuales.

El modelo original está preentrenado y ajustado en ImageNet-1k (`in1k`) con destilación (`snap_dist`), y esta variante mantiene exactamente los pesos del original, pero con los tensores convertidos a FP16 salvo aquellos sensibles a la precisión, que permanecen en FP32. El resultado es un checkpoint más pequeño (de 106,23 MB a 87,17 MB) pensado para inferencia en CUDA FP16, sin reentrenamiento.

Su relevancia es acotada: no es un modelo de lenguaje ni un modelo generativo, sino un backbone visual empaquetado para el ecosistema FastForks. Resulta útil para quien necesite un clasificador de imágenes ligero con pesos reducidos y compatibilidad con el loader de FastForks, no como sustituto de un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientFormerV2-L (backbone de visión híbrido conv/attention) |
| Parametros totales | no disponible (checkpoint de 87,17 MB en FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | FP16 con tensores sensibles retenidos en FP32 |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato FastForks con metadatos de BatchNorm) |

## Arquitectura y entrenamiento

EfficientFormerV2 es una arquitectura de visión que combina bloques convolucionales y mecanismos de atención (token mixer con proyecciones q/k/v, `talking_head`, `stride_conv` y `v_local`) organizados en etapas con downsample entre ellas. El checkpoint base `timm/efficientformerv2_l.snap_dist_in1k` procede de Snap Research y fue entrenado con destilación sobre ImageNet-1k; los detalles exactos de tokens, composición del dataset y esquema de optimización no están disponibles en la información proporcionada.

La conversión realizada por FastForks no implica reentrenamiento: se pliegan 181 capas BatchNorm en capas adyacentes y se convierten los tensores a FP16, manteniendo en FP32 un conjunto fijo de tensores sensibles a la precisión. El proceso se valida comparando tensores y salidas golden en dos modos (portable, con 494 tensores y 1 llamada golden; kernels, con 551 tensores y 2 llamadas golden) sobre una RTX 5060 Ti en CUDA FP16, con resultados idénticos al checkpoint original.

## Capacidades

- Clasificación de imágenes (ImageNet-1k) y extracción de características visuales como backbone.
- Inferencia en CUDA FP16 con pesos reducidos respecto al checkpoint original.
- Compatibilidad con el loader de FastForks, que selecciona automáticamente esta variante para inferencia CUDA FP16.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni de entrada de audio.

## Casos de uso

- Clasificación de imágenes en producción: usar el modelo como clasificador ImageNet-1k o como backbone congelado para extraer embeddings visuales en pipelines de etiquetado automático.
- Búsqueda visual y recuperación por similitud: extraer características de imágenes y construir índices vectoriales para búsqueda por contenido.
- Preprocesado en sistemas de visión: emplear el backbone como extractor de características en etapas previas de modelos de detección o segmentación.
- Inferencia en GPU de consumo: desplegar en CUDA FP16 en tarjetas como la RTX 5060 Ti, donde el autor validó la equivalencia con el checkpoint original.
- Reducción de huella de almacenamiento y descarga: sustituir el checkpoint original por esta variante FP16 para ahorrar aproximadamente un 18 % de tamaño (106,23 MB frente a 87,17 MB).
- Prototipado con FastForks: integrar el modelo en flujos que usen el loader de FastForks y requieran selección automática de la versión FP16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ocupa 87,17 MB en disco en FP16, por lo que la huella en memoria es reducida.
- GPU recomendadas: el autor validó la conversión en una RTX 5060 Ti en CUDA FP16; no se especifican otras GPU.
- Cabe en GPU de consumo: sí, al menos en RTX 5060 Ti según la validación del autor.
- Opciones de despliegue: loader de FastForks (modos portable y kernels); el checkpoint usa metadatos de BatchNorm propios de FastForks y requiere un loader compatible. Para uso general se recomienda el checkpoint original de timm.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/efficientformerv2-l-snap-dist-in1k-fp16 | no disponible | no disponible | validado idéntico al original en CUDA FP16 | apache-2.0 | Hugging Face (FastForks) |
| timm/efficientformerv2_l.snap_dist_in1k | no disponible | no disponible | referencia original | apache-2.0 | Hugging Face (timm) |
| Otras variantes EfficientFormerV2 de timm | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face (timm) |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni soporta tareas conversacionales, de código o de razonamiento.
- El checkpoint usa metadatos de BatchNorm específicos de FastForks y requiere un loader compatible; para uso general-purpose debe emplearse el checkpoint original.
- La conversión a FP16 retiene tensores sensibles en FP32; no se garantiza equivalencia fuera de los modos y hardware validados (RTX 5060 Ti, CUDA FP16).
- No se han publicado benchmarks propios en la información disponible; el rendimiento debe inferirse del checkpoint base de timm.
- Sesgos conocidos: no disponibles en la información proporcionada; al estar entrenado en ImageNet-1k, hereda los sesgos de dicho dataset.
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí existe riesgo de errores de clasificación propios de un modelo visual.
- Restricciones de licencia: Apache-2.0, permite uso comercial con atribución y cumplimiento de la licencia.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/efficientformerv2-l-snap-dist-in1k-fp16
- Modelo base: https://huggingface.co/timm/efficientformerv2_l.snap_dist_in1k
- Repositorio FastForks: https://github.com/kleinicke/fastforks
- Conversor FP16: https://github.com/kleinicke/fastforks/blob/168ae069eea5d5df39e875eb302b0d234b7fa943/tools/fp16_autokeep.py
