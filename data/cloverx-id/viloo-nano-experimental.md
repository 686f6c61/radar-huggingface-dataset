# cloverx-id/ViLoo-Nano-Experimental

## Resumen

ViLoo Nano Experimental es un backbone de vision compacto y agnostico a la resolucion que combina capas convolucionales con bloques Transformer, desarrollado por el usuario cloverx-id en el marco de la libreria `luminamoon`. Con solo 2,89 M de parametros en el backbone (3,15 M incluyendo la cabeza de clasificacion de 1000 clases), el modelo esta disenado para tareas de clasificacion de imagenes y, por su estructura de piramide de features (`s4`, `s8`, `s16`, `s32`), tambien como columna vertebral para deteccion de objetos.

Su interes principal es doble: por un lado, sirve como modelo de referencia muy ligero para ImageNet-1k; por otro, esta pensado para validar empiricamente los modulos de `luminamoon.nn` y el optimizador `LuminaV`. No obstante, la propia model card advierte de que se trata de una version experimental: el entrenamiento se detuvo en la epoca 22 de 50 por restricciones de presupuesto de computo, con una tasa de aprendizaje aun alta (`1,18e-03`), y la arquitectura y los pesos de una futura version estable ViLoo 1.0 podrian cambiar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida CNN + Transformer (pyramidal, con atencion bidireccional en etapas 3 y 4) |
| Parametros totales | 3,15 M (2,89 M de backbone + cabeza de clasificacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; admite entradas arbitrarias H x W, minimo 32 x 32) |
| Tipos de cuantizacion | bfloat16, fp8, int8 |
| Idiomas soportados | no disponible (modelo de vision; sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (tamano del repo: 0,1 GB; se mencionan checkpoints y estado de entrenamiento reanudable `checkpoints/last_checkpoint.pt`) |

## Arquitectura y entrenamiento

El modelo sigue un diseno hibrido por etapas. Un stem con dos convoluciones 3x3 de stride 2 lleva la imagen a `s4` (32 canales), seguido de un bloque de dos ConvBlocks con convolucion separables en profundidad (DWConv 3x3 + PWConv 1x1), normalizacion `L1BatchNorm2d` y activacion `RaGELU`. Las etapas 2, 3 y 4 reducen la resolucion con convoluciones de stride 2 y elevan los canales a 64, 128 y 256 respectivamente. Las etapas 3 (4 cabezas de atencion) y 4 (8 cabezas) sustituyen los bloques convolucionales por TransformerBlocks con atencion bidireccional (`RaAttention` con `qk_norm`), normalizacion `RaNorm` y `RaSwiGLU`. La cabeza de clasificacion aplica Global Average Pooling sobre `s32`, una `RaNorm` y una capa lineal de 256 a 1000 clases.

La caracteristica distintiva es su agnosticismo a la resolucion: en lugar de tablas de posicion aprendidas que requieren interpolacion, emplea `Sinusoidal3DEmbedding`, calculado en cada forward pass a partir de `z = log2(stride)` y coordenadas `(y * stride, x * stride)`. Esto permite aceptar entradas de cualquier tamano sin modificar los pesos, aunque la model card advierte de que la extrapolacion de coordenadas solo se entreno hasta `224 x 224` (`0..208`) y que la atencion global de la etapa 3 (`O(N^2)`) encarece el coste por encima de `1024 x 1024` sin atencion por ventanas.

El entrenamiento se realizo sobre `timm/imagenet-1k-wds` a 224 x 224 con el optimizador `LuminaV` (lr `2e-3` con warmup lineal de 1000 pasos y decaimiento coseno hasta `1e-5`, weight decay `0,05`, sin gradient clipping ni AMP/GradScaler), perdida de entropia cruzada en float32 con label smoothing `0,1`, batch size 256 y 5000 pasos por epoca. Se detuvo en la epoca 22 de 50 por limite de presupuesto de computo. La precision de entrenamiento fue bfloat16 en pesos y activaciones, con estadisticas de `L1BatchNorm2d` y perdida en float32.

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1k mediante la cabeza lineal incluida.
- Extraccion de features piramidales en cuatro escalas (`s4`: 32 canales, `s8`: 64, `s16`: 128, `s32`: 256), apta para redes de deteccion como FPN, BiFPN o PANet.
- Procesamiento de imagenes de resolucion arbitraria (minimo 32 x 32) sin reentrenamiento ni interpolacion de embeddings, gracias a `Sinusoidal3DEmbedding`.
- Soporte de `channels_last` (NHWC) y kernels Triton fusionados de `luminamoon` en la version recomendada (`>= 2.1.4rc2`), con opcion de `torch.compile`.
- Infiere en bfloat16, fp8 o int8 segun la configuracion del entorno.
- No dispone de soporte de texto, tool calling, agentes, generacion ni capacidades multilingues.

## Casos de uso

- Clasificacion de imagenes en dispositivos con recursos limitados: con 2,89 M de parametros de backbone, el modelo cabe holgadamente en GPU de consumo e incluso en entornos edge, permitiendo clasificacion en tiempo real sin infraestructura dedicada.
- Backbone para deteccion de objetos: sus cuatro niveles de piramide (`s4`, `s8`, `s16`, `s32`) con 32, 64, 128 y 256 canales se conectan directamente a cabezas FPN/BiFPN/PANet con entradas en multiplos de 32, como 640 x 640, tras fine-tuning en el dataset de deteccion.
- Prototipado de arquitecturas y ablaciones: al ser un experimento de validacion de `luminamoon.nn` y `LuminaV`, sirve para reproducir y comparar la receta del optimizador y los modulos (L1BatchNorm2d, RaAttention, RaSwiGLU) a escala ImageNet-1k con un coste de computo reducido.
- Microservicio de clasificacion con vLLM o servidores de inferencia ligeros: el peso de 0,1 GB permite despliegues multi-instancia y escalado horizontal con bajo consumo de VRAM.
- Preentrenamiento y destilacion de modelos de vision: por su tamano, puede usarse como teacher o inicializacion en pipelines de destilacion hacia clasificadores aun mas pequenos.
- Investigacion reproducible de entrenamiento en precisiones reducidas: el checkpoint reanudable (`checkpoints/last_checkpoint.pt`) permite continuar el entrenamiento desde la epoca 22 y analizar el efecto de fp8/int8 en entrenamiento o inferencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en ImageNet-1k (validacion, `timm/imagenet-1k-wds`, epoca 22), no verificados de forma independiente:

| Metrica | Valor |
|---|---|
| Top-1 Accuracy | 58,45 % |
| Top-5 Accuracy | 82,38 % |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM pico estimada: ~3,09 GB en una NVIDIA L4 con batch size 256 durante el entrenamiento; en inferencia con bfloat16 y batch pequenos, muy por debajo de 1 GB.
- GPU recomendadas: NVIDIA L4 (usada en el entrenamiento), y cualquier GPU consumer con soporte de bfloat16 (RTX 4080/4090, RTX 3000) o fp8 (H100, L4 con kernels Triton de `luminamoon`).
- Cabe en GPU consumer: si, incluso en tarjetas de gama media y baja, dado el tamano de 0,1 GB del repo.
- Opciones de despliegue: servidores de inferencia de `luminamoon` con kernels Triton fusionados (recomendado `luminamoon>=2.1.4rc2`, `use_compile=False` por defecto); experimentalmente `torch.compile`; cuantizacion a fp8 o int8 segun el soporte del backend.
- Latencia y throughput: no disponibles; la model card solo indica que con entradas de 224 x 224 la atencion de la etapa 3 opera sobre 196 tokens y que 640 x 640 (1600 tokens) es practico en una L4, mientras que superar 1024 x 1024 (4096 tokens) resulta costoso sin atencion por ventanas.

## Comparativa con modelos similares

No se dispone de datos verificados de modelos comparables en la informacion proporcionada. Los modelos de referencia habituales para este rango (como MobileNetV3, EfficientNet-B0 o vision transformers miniatura tipo ViT-Tiny) no aparecen en la documentacion del modelo, por lo que no se ofrece comparativa numerica.

| Modelo | Parametros | Contexto/entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViLoo Nano Experimental | 3,15 M | res. arbitraria (min. 32x32) | 58,45 % (declarado, no verificado) | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo experimental: el entrenamiento se interrumpio en la epoca 22 de 50 con la tasa de aprendizaje aun en `1,18e-03`; los pesos y la arquitectura de la futura ViLoo 1.0 pueden cambiar.
- Resultados declarados por el autor y marcados como no verificados (`verified: false`); no hay validacion independiente.
- Extrapolacion de coordenadas: el entrenamiento solo cubrio coordenadas hasta 224 x 224; aunque las formas de tensor coinciden a 640 x 640, el rendimiento fuera de esa escala requiere fine-tuning.
- Coste cuadratico de la atencion global en la etapa 3: por encima de 1024 x 1024 el consumo de memoria y computo crece rapidamente sin atencion por ventanas.
- Compatibilidad de versiones: en `luminamoon <= 2.1.3` es necesario fijar `use_channels_last=False`; el alias `RaBatchNorm2d` solo se mantiene hasta la version 2.5.0.
- Sin capacidades linguisticas ni multilingues; no apto para tareas de texto, agentes o tool calling.
- Riesgo de sesgo y de alucinacion en clasificacion: no se documentan analisis de sesgo; en entradas fuera de distribucion, la salida siempre sera una de las 1000 clases de ImageNet-1k.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios, sin restricciones adicionales documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/cloverx-id/ViLoo-Nano-Experimental
- Dataset: https://huggingface.co/datasets/timm/imagenet-1k-wds
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
