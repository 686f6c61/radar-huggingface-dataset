# fastforks/convnext-base-fb-in22k-ft-in1k-384-fp16

## Resumen

`fastforks/convnext-base-fb-in22k-ft-in1k-384-fp16` es una conversion a precision mixta (FP16) del checkpoint `timm/convnext_base.fb_in22k_ft_in1k_384`, una red neuronal convolucional ConvNeXt-Base entrenada por los autores de ConvNeXt y distribuida por la libreria `timm` bajo licencia Apache-2.0. El modelo original se preentreno en ImageNet-22k y posteriormente se ajusto fino en ImageNet-1k a resolucion 384x384, por lo que es un backbone de vision para clasificacion de imagenes y extraccion de caracteristicas.

La conversion la ha realizado el usuario `fastforks` sin reentrenamiento, reduciendo el checkpoint de 354,40 MB a 263,36 MB. Los vectores y determinados tensores sensibles a la precision (en particular los pesos de salida de la MLP, que la trunk CUDA multiplica por LayerScale antes de redondear) se mantienen en FP32, mientras que la mayor parte de los pesos pasa a FP16. El objetivo es reducir el tamano de descarga y almacenamiento manteniendo salidas identicas al original en inferencia CUDA FP16.

Es relevante para desarrolladores que despliegan clasificadores de imagen o backbones de vision en produccion con requisitos de almacenamiento y ancho de banda ajustados, ya que permite sustituir el checkpoint original por una version mas ligera sin cambios en el pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (CNN pura basada en bloques tipo transformer, con convoluciones depthwise 7x7 y LayerScale) |
| Parametros totales | no disponible (el modelo base ConvNeXt-Base ronda los 89 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 384x384 en el modelo base) |
| Tipos de cuantizacion | FP16 con tensores seleccionados en FP32 (precision mixta); el checkpoint original esta en precision completa |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (con aviso MIT del proyecto ConvNeXt original en NOTICE) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es ConvNeXt-Base, una red convolucional pura que moderniza el diseno de ResNet incorporando elementos propios de los transformers: kernels de convolucion depthwise de 7x7, normalizacion LayerNorm en lugar de BatchNorm, activacion GELU, menos capas de normalizacion y LayerScale en cada bloque. El checkpoint `fb_in22k_ft_in1k_384` corresponde a un preentrenamiento en ImageNet-22k seguido de ajuste fino en ImageNet-1k a 384x384.

Esta version concreta no reentrena el modelo: aplica una conversion a FP16 sobre el checkpoint original de `timm`. Segun la model card, los pesos de salida de la MLP (`mlp.fc2`) se conservan en FP32 porque la trunk CUDA los multiplica por LayerScale antes del redondeo, y los pesos de la cabeza de clasificacion se preservan donde existen. La validacion realizada en una RTX 5060 Ti indica que el checkpoint original cargado en CUDA FP16 y esta copia producen tensores de runner y salidas golden identicas en los modos `portable` (344 tensores, 1 llamada golden) y `kernels` (381 tensores, 1 llamada golden). El SHA-256 esperado del fichero convertido es `bba8d164e25d81e8092bff92801b44c1b2168af159eaa4157aae3e4b9ed46819`.

## Capacidades

- Clasificacion de imagenes a resolucion 384x384 (cabeza de clasificacion de ImageNet-1k en el modelo base).
- Extraccion de caracteristicas visuales como backbone para tareas downstream (deteccion, segmentacion, recuperacion de imagenes), siempre que se use sin la cabeza de clasificacion.
- Inferencia en precision mixta FP16 en CUDA con salidas equivalentes al checkpoint original en FP16.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es un modelo exclusivamente de vision.
- No dispone de modo thinking, vision generativa, audio ni capacidades conversacionales.

## Casos de uso

- Clasificacion de imagenes en produccion: el modelo puede etiquetar imagenes en categorias de ImageNet-1k a 384x384, y la version FP16 reduce el peso del artefacto desplegado de 354,40 MB a 263,36 MB sin cambiar las salidas respecto al original en CUDA FP16.
- Backbone para fine-tuning downstream: se puede cargar con `timm` y sustituir la cabeza de clasificacion para tareas de deteccion, segmentacion o clasificacion especifica de dominio, aprovechando el preentrenamiento en ImageNet-22k.
- Servicio de inferencia con restricciones de almacenamiento: en entornos con cuotas de disco o ancho de banda limitados (edge, contenedores, CI), el checkpoint FP16 reduce el coste de descarga y almacenamiento manteniendo la precision de inferencia en FP16.
- Extraccion de embeddings para busqueda visual: usando la salida de la penultima capa como vector de caracteristicas para recuperacion de imagenes por similitud.
- Moderacion o filtrado de contenido visual: clasificacion rapida de imagenes en categorias predefinidas como primera etapa de un pipeline de moderacion.
- Validacion de pipelines de conversion: el modelo sirve como referencia para verificar que una conversion FP16 reproduce tensores y salidas golden del checkpoint original, con los modos `portable` y `kernels` documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la validacion de equivalencia funcional frente al checkpoint original (tensores y llamadas golden identicos en modos `portable` y `kernels` en una RTX 5060 Ti), sin metricas de precision como top-1 o top-5 en ImageNet.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint pesa 263,36 MB en FP16, por lo que la huella en GPU es del orden de cientos de MB mas activaciones a 384x384.
- GPU recomendadas: la validacion se realizo en una RTX 5060 Ti; cualquier GPU CUDA con soporte FP16 es adecuada.
- Cabe en GPU consumer: si, el modelo base ConvNeXt-Base es pequeno y la version FP16 ocupa 263,36 MB en disco.
- Opciones de despliegue: carga mediante `timm` (modelo base `timm/convnext_base.fb_in22k_ft_in1k_384`) y ejecucion en CUDA FP16; la model card menciona modos `portable` y `kernels` de la trunk CUDA. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| `fastforks/convnext-base-fb-in22k-ft-in1k-384-fp16` | no disponible (ConvNeXt-Base, ~89 M en el base, no confirmado) | 384x384 | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| `timm/convnext_base.fb_in22k_ft_in1k_384` | no disponible (mismo backbone) | 384x384 | Apache-2.0 | Hugging Face (checkpoint original, 354,40 MB) |
| Otras variantes ConvNeXt-Base de `timm` (p. ej. `fb_in1k`) | no disponible | 224x224 | Apache-2.0 | Hugging Face |

La unica diferencia documentada frente al checkpoint original es el formato de precision (FP16 con tensores seleccionados en FP32) y el tamano del fichero (263,36 MB frente a 354,40 MB). No se dispone de datos de rendimiento comparativo con otras arquitecturas (ViT, EfficientNet, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de vision: no procesa texto ni tiene capacidades linguisticas, de razonamiento o de generacion.
- La conversion a FP16 puede introducir diferencias numericas frente al checkpoint original en precision completa; la model card recomienda usar el original para precision completa.
- Los pesos de salida de la MLP y la cabeza de clasificacion se mantienen en FP32 por sensibilidad a la precision; no debe asumirse que todos los tensores estan en FP16.
- La validacion de equivalencia se realizo en una unica GPU (RTX 5060 Ti) y con una llamada golden por modo; no hay evidencia publicada de comportamiento en otras GPU o entornos.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en 2026-12-17: no hay historial de uso en produccion ni soporte comunitario documentado.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso MIT del proyecto ConvNeXt original incluido en NOTICE.
- Riesgo de alucinacion no aplica (no es un modelo generativo), pero si existe riesgo de clasificacion erronea propio de cualquier clasificador de ImageNet-1k.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo hereda los sesgos del dataset ImageNet-22k/1k del checkpoint original.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/convnext-base-fb-in22k-ft-in1k-384-fp16
- Modelo base en timm: https://huggingface.co/timm/convnext_base.fb_in22k_ft_in1k_384
- Model card del modelo base: https://huggingface.co/timm/convnext_base.fb_in22k_ft_in1k_384/blob/2b2698d86523262ca8065d0957c7f80d963bb43f/README.md
- Checkpoint original: https://huggingface.co/timm/convnext_base.fb_in22k_ft_in1k_384/resolve/2b2698d86523262ca8065d0957c7f80d963bb43f/model.safetensors
- Herramientas de conversion FastForks: https://github.com/kleinicke/fastforks/tree/cae8bce0c26dc834e68cc19e595fc15a5a434b0f/tools
- Licencia Apache-2.0: https://huggingface.co/fastforks/convnext-base-fb-in22k-ft-in1k-384-fp16/blob/main/LICENSE
- Licencia de conversion Apache-2.0: https://huggingface.co/fastforks/convnext-base-fb-in22k-ft-in1k-384-fp16/blob/main/LICENSE-conversion
- Aviso NOTICE: https://huggingface.co/fastforks/convnext-base-fb-in22k-ft-in1k-384-fp16/blob/main/NOTICE
- Configuracion: https://huggingface.co/fastforks/convnext-base-fb-in22k-ft-in1k-384-fp16/blob/main/config.json
