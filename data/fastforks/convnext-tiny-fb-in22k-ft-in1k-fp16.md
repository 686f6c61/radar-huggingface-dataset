# fastforks/convnext-tiny-fb-in22k-ft-in1k-fp16

## Resumen

`fastforks/convnext-tiny-fb-in22k-ft-in1k-fp16` es una conversión a precisión mixta (FP16) del checkpoint `timm/convnext_tiny.fb_in22k_ft_in1k`, un modelo de visión por computador de la familia ConvNeXt en su variante "tiny", originalmente desarrollado por el equipo de ConvNeXt (Liu et al., FAIR/Meta) y distribuido por la librería `timm`. El modelo base está preentrenado en ImageNet-22k y ajustado fino en ImageNet-1k, por lo que es un backbone de clasificación de imágenes listo para uso o para servir como extractor de características en tareas de visión.

La conversión la realiza el proyecto FastForks sin reentrenamiento: únicamente reduce la precisión de los tensores a FP16, manteniendo en FP32 los vectores y ciertos tensores sensibles a la precisión (en particular los pesos de salida de las MLP, que se multiplican por LayerScale antes del redondeo en el trunk CUDA). El resultado es un checkpoint de 84,74 MB frente a los 114,37 MB del original, lo que reduce el tamaño de descarga y almacenamiento para inferencia en CUDA FP16.

Es relevante ahora porque permite desplegar un backbone ConvNeXt-Tiny en GPUs con FP16 de forma directa y con validación de equivalencia numérica frente al checkpoint original, manteniendo la licencia Apache-2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional moderna con diseño tipo transformer) |
| Parametros totales | no disponible (variante "tiny" del backbone ConvNeXt) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | FP16 (precisión mixta; tensores sensibles en FP32) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es ConvNeXt-Tiny en la configuración `fb_in22k_ft_in1k`: una red convolucional pura inspirada en el diseño de Vision Transformers (parches grandes, profundidad, normalización LayerNorm, activación GELU y LayerScale), preentrenada en ImageNet-22k y posteriormente ajustada fino en ImageNet-1k. El checkpoint distribuido por `timm` incluye la cabeza de clasificación cuando está presente.

Esta versión concreta no introduce cambios arquitectónicos ni reentrenamiento: es una conversión de precisión realizada por FastForks el 2026-12-17. Los tensores se convierten a FP16 salvo los vectores, la cabeza de clasificación (`head.fc`) y los pesos de salida de las MLP de cada bloque (`stages.*.blocks.*.mlp.fc2`), que permanecen en FP32 porque el trunk CUDA los multiplica por LayerScale antes del redondeo. La conversión es reproducible mediante las herramientas de FastForks y se verifica con el SHA-256 del fichero resultante.

## Capacidades

- Clasificación de imágenes (ImageNet-1k como tarea de ajuste fino).
- Extracción de características visuales para tareas downstream (detección, segmentación, recuperación, etc.) usando el backbone.
- Inferencia en CUDA FP16 con equivalencia numérica validada frente al checkpoint original.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.
- No dispone de modo "thinking", visión generativa, audio ni otras capacidades multimodales más allá del procesamiento de imagen de entrada.

## Casos de uso

- Clasificación de imágenes en producción: el modelo puede etiquetar imágenes en categorías ImageNet-1k directamente, con un checkpoint de 84,74 MB adecuado para despliegues con requisitos de tamaño reducido en GPUs CUDA FP16.
- Extracción de características para búsqueda visual: usar el backbone ConvNeXt-Tiny como extractor de embeddings y construir un índice vectorial para recuperación de imágenes similares.
- Backbone para ajuste fino en tareas específicas: partir de este checkpoint FP16 (o del original en FP32) para entrenar clasificadores o detectores en dominios concretos con menos recursos de almacenamiento.
- Inferencia en el borde con GPU consumer: al caber en GPUs como la RTX 5060 Ti citada en la validación, es adecuado para prototipos y despliegues de visión en estaciones de trabajo.
- Preprocesado en pipelines de datos: clasificar o filtrar grandes volúmenes de imágenes antes de etapas más costosas, aprovechando el menor tamaño del checkpoint.
- Validación de conversiones de precisión: servir como referencia reproducible (SHA-256 y comparación de tensores golden) para verificar que una conversión FP16 no altera las salidas del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una validación de equivalencia numérica en una RTX 5060 Ti: el checkpoint original cargado en CUDA FP16 y esta copia produjeron tensores de runner y salidas golden idénticos en cada modo.

| Modo | Tensores | Llamadas golden |
|---|---:|---:|
| portable | 182 | 1 |
| kernels | 201 | 1 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ocupa 84,74 MB en disco en FP16, por lo que la huella en VRAM es del orden de cientos de MB incluyendo activaciones, según el tamaño de lote y la resolución de entrada.
- GPU recomendadas: cualquier GPU CUDA con soporte FP16; la validación se realizó en una RTX 5060 Ti.
- Cabe en GPU consumer: sí, al tratarse de un modelo "tiny" de visión.
- Opciones de despliegue: el modelo se distribuye vía la librería `fastforks` y es compatible con el ecosistema `timm`/PyTorch para carga del checkpoint; no se detallan otros servidores de inferencia en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/convnext-tiny-fb-in22k-ft-in1k-fp16 | no disponible (ConvNeXt-Tiny) | no aplica | equivalencia validada con el original en FP16 | Apache-2.0 | Hugging Face (fastforks) |
| timm/convnext_tiny.fb_in22k_ft_in1k | no disponible (ConvNeXt-Tiny) | no aplica | checkpoint original en FP32 | Apache-2.0 | Hugging Face (timm) |
| Otras variantes ConvNeXt (small/base/large) | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (timm) |

La comparativa se limita a variantes de la misma familia; no se dispone de datos de benchmarks para comparar con arquitecturas alternativas como ResNet o ViT en esta información.

## Limitaciones y advertencias

- Es un modelo de visión: no procesa texto ni mantiene conversaciones; no debe evaluarse con criterios de LLM.
- La conversión a FP16 puede introducir diferencias numéricas en contextos distintos al validado (RTX 5060 Ti, modos portable y kernels); para máxima fidelidad debe usarse el checkpoint original en FP32.
- Los pesos de salida de las MLP y la cabeza de clasificación se mantienen en FP32 por sensibilidad a la precisión; no debe asumirse que todo el modelo está en FP16.
- No se han publicado métricas de precisión (top-1/top-5 en ImageNet) en la información disponible; deben consultarse en la model card del modelo base.
- Sesgos conocidos: no disponibles en la información proporcionada; al estar entrenado en ImageNet, hereda los sesgos de ese dataset.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificaciones erróneas en imágenes fuera de la distribución de entrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial; se retiene el aviso MIT del proyecto ConvNeXt original en el fichero NOTICE.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto recién creado y sin adopción verificada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/convnext-tiny-fb-in22k-ft-in1k-fp16
- Modelo base: https://huggingface.co/timm/convnext_tiny.fb_in22k_ft_in1k
- Herramientas de conversión FastForks: https://github.com/kleinicke/fastforks/tree/2fd065f7ebbcd9b87f46be0fa00fd9c32189ea08/tools
