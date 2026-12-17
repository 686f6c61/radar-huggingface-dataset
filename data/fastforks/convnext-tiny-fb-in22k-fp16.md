# fastforks/convnext-tiny-fb-in22k-fp16

## Resumen

`fastforks/convnext-tiny-fb-in22k-fp16` es una conversión a precisión mixta (FP16) del checkpoint `timm/convnext_tiny.fb_in22k`, el ConvNeXt-Tiny preentrenado por los autores de ConvNeXt sobre ImageNet-22k y distribuido por el proyecto `timm` bajo licencia Apache-2.0. No es un modelo de lenguaje: se trata de una red neuronal convolucional moderna para visión por computador, concretamente para clasificación de imágenes y como backbone de extracción de características.

El modelo lo publica el usuario `fastforks`, que aplica una conversión de pesos sin reentrenamiento: los tensores sensibles a precisión (vectores y las salidas de las MLP, que el tronco CUDA multiplica por LayerScale antes del redondeo) permanecen en FP32, mientras que el resto se almacena en FP16. El resultado reduce el checkpoint de 178,48 MB a 148,85 MB, lo que abarata la descarga y el almacenamiento para inferencia en CUDA con FP16.

Su relevancia es práctica: permite obtener el mismo comportamiento numérico que el checkpoint original cargado en FP16 en CUDA, con un artefacto más pequeño, y sirve como ejemplo reproducible de conversión de precisión mixta con verificación de SHA-256 y comparación de salidas doradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (CNN moderna basada en transformer, con depthwise convolutions y LayerScale) |
| Parametros totales | no disponible (ConvNeXt-Tiny ronda los 28 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP16 con tensores seleccionados en FP32 (precision mixta); el checkpoint original esta en precision completa |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | Apache-2.0 (con aviso MIT del proyecto ConvNeXt original en NOTICE) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es ConvNeXt-Tiny, una red convolucional pura diseñada para competir con Vision Transformers: usa kernels depthwise de 7x7, normalización LayerNorm, activación GELU, estructura de bloques invertidos y LayerScale. El checkpoint base `timm/convnext_tiny.fb_in22k` fue entrenado por los autores de ConvNeXt sobre ImageNet-22k (preentrenamiento a gran escala) y distribuido por `timm`.

Esta versión concreta no introduce cambios arquitectónicos ni reentrenamiento: es una conversión de precisión mixta realizada el 2026-12-17. Los pesos de salida de las MLP (`mlp.fc2` de cada bloque) y la cabeza de clasificación (`head.fc`) se mantienen en FP32 porque el tronco CUDA los multiplica por LayerScale antes del redondeo; el resto de tensores pasa a FP16. La conversión es reproducible mediante las herramientas de FastForks y se valida comparando tensores y salidas doradas frente al checkpoint original cargado en FP16 en CUDA.

## Capacidades

- Clasificación de imágenes (ImageNet-1k/22k y fine-tuning sobre dominios específicos).
- Extracción de características visuales como backbone para detección, segmentación y tareas densas.
- Inferencia en CUDA con FP16 manteniendo equivalencia numérica con el checkpoint original en el mismo modo.
- Modos de ejecución "portable" (180 tensores) y "kernels" (199 tensores), validados con salidas doradas.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo exclusivamente visual.

## Casos de uso

- Clasificación de imágenes en producción: el modelo puede etiquetar imágenes en un pipeline de inferencia CUDA FP16 con un checkpoint un 16,6 % más pequeño que el original, reduciendo costes de descarga y almacenamiento.
- Backbone para fine-tuning visual: se puede partir de este checkpoint para entrenar clasificadores o detectores sobre datasets propios, aprovechando el preentrenamiento en ImageNet-22k.
- Extracción de embeddings para búsqueda visual: las características del tronco ConvNeXt sirven para indexar imágenes y recuperar similares por similitud.
- Moderación de contenido visual: clasificación rápida de imágenes en flujos de subida de contenido, con latencia baja al ser un modelo Tiny.
- Prototipado en equipos con GPU consumer: cabe holgadamente en tarjetas como RTX 4090 o RTX 5060 Ti (donde el autor validó la conversión), permitiendo experimentar sin infraestructura de datacenter.
- Reproducción y auditoría de conversiones de precisión: el script de conversión y la verificación SHA-256 permiten replicar el proceso y comprobar la equivalencia numérica en entornos CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única validación reportada es de equivalencia numérica: en una RTX 5060 Ti, el checkpoint original cargado en CUDA FP16 y esta copia produjeron tensores de runner y salidas doradas idénticos en cada modo (portable: 180 tensores, 1 llamada dorada; kernels: 199 tensores, 1 llamada dorada).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint ocupa 148,85 MB en disco y el modelo ConvNeXt-Tiny cabe en menos de 1 GB de VRAM en FP16.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA FP16; el autor validó en RTX 5060 Ti. Funciona también en RTX 4090, A100, H100 y GPUs consumer de gama media.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU NVIDIA moderna (y en CPU para inferencia básica).
- Opciones de despliegue: carga directa con `timm`/PyTorch en CUDA FP16; el ecosistema FastForks selecciona automáticamente esta versión si aparece listada en la model card. No se documentan integraciones con vLLM, llama.cpp ni Ollama (no aplican a un modelo de visión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/convnext-tiny-fb-in22k-fp16 | no disponible (ConvNeXt-Tiny) | no aplica | Equivalente al original en CUDA FP16 (validado) | Apache-2.0 | Hugging Face (fastforks) |
| timm/convnext_tiny.fb_in22k | no disponible (ConvNeXt-Tiny) | no aplica | Checkpoint de referencia | Apache-2.0 | Hugging Face (timm) |
| ConvNeXt-Tiny original (facebookresearch) | no disponible | no aplica | Preentrenado en ImageNet-22k | MIT | GitHub / Hugging Face |

La diferencia principal frente al checkpoint de `timm` es el tamaño (148,85 MB frente a 178,48 MB) y el formato de precisión mixta; el comportamiento numérico en CUDA FP16 es idéntico según la validación del autor.

## Limitaciones y advertencias

- Es un modelo de visión, no de lenguaje: no genera texto ni soporta instrucciones conversacionales.
- La conversión a FP16 puede introducir diferencias numéricas fuera de CUDA FP16; para precisión completa debe usarse el checkpoint original.
- Los tensores `mlp.fc2` y `head.fc` se mantienen en FP32 por requisitos del tronco CUDA; no es una conversión FP16 pura.
- No se documentan sesgos específicos ni evaluación de robustez; hereda los sesgos del preentrenamiento en ImageNet-22k.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí existe riesgo de clasificación errónea en dominios alejados de ImageNet.
- Licencia Apache-2.0 permite uso comercial; se conserva el aviso MIT del proyecto ConvNeXt original en NOTICE.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en 2026-12-17: es un artefacto reciente sin adopción comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/convnext-tiny-fb-in22k-fp16
- Modelo base: https://huggingface.co/timm/convnext_tiny.fb_in22k
- Checkpoint original (safetensors): https://huggingface.co/timm/convnext_tiny.fb_in22k/resolve/342f2588bb2ea79d793d0712c9be16ec6ae0149a/model.safetensors
- Herramientas de conversión FastForks: https://github.com/kleinicke/fastforks/tree/2fd065f7ebbcd9b87f46be0fa00fd9c32189ea08/tools
- Licencia de conversión: LICENSE-conversion en el repositorio de Hugging Face
