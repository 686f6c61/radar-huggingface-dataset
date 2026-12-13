# fastforks/convnext-features

## Resumen

`fastforks/convnext-features` es una ficha de modelo (model card sin pesos alojados) que expone los checkpoints ConvNeXt de Meta preentrenados en ImageNet-22k, en formato `timm`, como extractor de características de imagen. El paquete `fastforks` descarga los pesos originales de los repositorios de `timm` en Hugging Face y verifica su integridad mediante SHA-256. No se trata de un modelo nuevo ni de un fine-tuning: es una capa de empaquetado reproducible sobre ConvNeXt (Liu et al., 2022).

ConvNeXt es una red convolucional pura (sin atención) que moderniza el diseño de ResNet incorporando elementos propios de los Vision Transformers: convoluciones depthwise de 7x7, normalización LayerNorm, activación GELU y una proporción invertida de canales en el bloque. Se ofrece en cuatro variantes (tiny, small, base y large), todas preentrenadas en ImageNet-22k.

El modelo resuelve la extracción de características densas y globales de una imagen RGB, con dos salidas: `last_hidden_state` (mapa de la etapa 4 con stride 32, en formato de tokens, sin token de prefijo y sin normalizar) y `pooler_output` (LayerNorm de la media de esos tokens, equivalente al embedding pre-logits de `timm`). Es relevante para pipelines de visión que necesitan un backbone convolucional rápido, bien soportado y con licencia Apache-2.0, con backend portable y kernels optimizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (CNN pura con bloques estilo transformer: depthwise 7x7, LayerNorm, GELU) |
| Parametros totales | No disponible (cuatro variantes: tiny, small, base, large; cifras no publicadas en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de imagen de cualquier H x W >= 1) |
| Tipos de cuantizacion | fp32 (original) y fp16 (portable y kernels); no se documentan otras |
| Idiomas soportados | No aplica (modelo de vision; no procesa texto) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | safetensors (alojados en los repos de `timm`, no en este repo) |

## Arquitectura y entrenamiento

ConvNeXt es una red neuronal convolucional que adopta decisiones de diseño de los transformers de vision: parches con convoluciones no solapadas en el stem, convoluciones depthwise de kernel 7x7, LayerNorm en lugar de BatchNorm, GELU en lugar de ReLU y un bloque con proporcion de canales invertida (expansion 4x). La arquitectura produce mapas jerarquicos con strides 4, 8, 16 y 32; la etapa 4 (stride 32) es la que se expone como `last_hidden_state`.

Los pesos incluidos son los checkpoints oficiales de Meta preentrenados en ImageNet-22k (release completo de ImageNet, otono de 2011). No se documenta en la informacion proporcionada si hubo fine-tuning posterior, RLHF ni tecnicas de alineacion (no aplican a un extractor de caracteristicas). La innovacion destacable del empaquetado `fastforks` es la implementacion de dos backends (`portable` y `kernels`) con kernels optimizados que aceleran la inferencia entre 1,8x y 3,3x respecto al backend portable, y entre 3,3x y 4,2x respecto al codigo original en fp32.

## Capacidades

- Extraccion de caracteristicas densas de imagen: devuelve el mapa de la etapa 4 como tokens (`last_hidden_state`).
- Embedding global de imagen: `pooler_output` como vector pre-logits normalizado con LayerNorm.
- Procesamiento de imagenes de cualquier resolucion H x W >= 1 (redimensionado o padding interno).
- Inferencia en fp32 y fp16.
- Backends `portable` (PyTorch puro) y `kernels` (kernels optimizados).
- Compatibilidad con `torch.compile` y exportacion a ONNX/TensorRT.
- No soporta tool calling, agentes, texto, audio ni razonamiento multi-paso: es exclusivamente un backbone de vision.

## Casos de uso

- Busqueda visual y recuperacion por similitud: usar `pooler_output` como embedding de imagen para indexar y consultar un catalogo mediante similitud coseno, aprovechando el bajo coste de inferencia (1,1 ms por imagen 224x224 con `convnext_tiny` en backend `kernels`).
- Segmentacion y deteccion como backbone: `last_hidden_state` proporciona mapas de stride 32 que sirven de entrada a cabezas de deteccion o segmentacion en pipelines propios.
- Clasificacion de imagenes con cabeza personalizada: el `pooler_output` equivale al embedding pre-logits de `timm`, por lo que se puede anadir una capa lineal y fine-tunear sobre un dataset propio.
- Moderacion de contenido visual: extraer caracteristicas de imagenes subidas por usuarios y clasificarlas con un modelo ligero aguas abajo, con latencia inferior a 2 ms por imagen en GPU consumer.
- Procesamiento por lotes de imagenes de alta resolucion: el modelo acepta entradas de hasta 3000x4000 (probado en RTX 5060 Ti 16 GB) con picos de memoria de 1,9 GiB (`tiny`/`small`) a 3,8 GiB (`large`), util para teledeteccion o inspeccion industrial.
- Precalculo de features para entrenamiento de modelos downstream: generar embeddings offline de un corpus de imagenes con `convnext_base` (5,80 ms por imagen en backend portable) y reutilizarlos en modelos de recomendacion o clustering.
- Despliegue en produccion con TensorRT: exportar el modelo a ONNX y compilar un engine fp16 para obtener 1,51 ms por imagen con `convnext_base` (frente a 5,80 ms en portable).

## Benchmarks y rendimiento

Rendimiento medido en RTX 5060 Ti 16 GB (sm_120), entrada sintetica 224x224. Tiempos en ms; memoria pico en MiB (asignada / reservada).

| Modelo | Original fp32 (ms) | Portable (ms) | Kernels (ms) | Aceleracion kernels vs original | Memoria portable (MiB) | Memoria kernels (MiB) |
|---|---|---|---|---|---|---|
| convnext_tiny.fb_in22k | 3,89 | 3,26 | 1,10 | 3,5x | 93 / 108 | 88 / 110 |
| convnext_small.fb_in22k | 7,51 | 5,92 | 1,79 | 4,2x | 134 / 150 | 130 / 150 |
| convnext_base.fb_in22k | 7,68 | 5,80 | 1,96 | 3,9x | 209 / 214 | 204 / 216 |
| convnext_large.fb_in22k | 10,5 | 5,82 | 3,23 | 3,3x | 420 / 430 | 413 / 434 |

Rendimiento con `torch.compile` y TensorRT (fp16):

| Modelo | Portable (ms) | torch.compile (ms) | TensorRT (ms) | Kernels (ms) |
|---|---|---|---|---|
| convnext_tiny.fb_in22k | 3,26 | 2,08 | 0,726 | 1,10 |
| convnext_small.fb_in22k | 5,92 | 3,36 | 1,16 | 1,79 |
| convnext_base.fb_in22k | 5,80 | 3,21 | 1,51 | 1,96 |
| convnext_large.fb_in22k | 5,82 | 3,34 | 2,50 | 3,23 |

No se han publicado resultados de benchmarks de precision (accuracy top-1/top-5 en ImageNet) en la informacion disponible; la seccion de accuracy de la model card aparece truncada.

## Requisitos de hardware

- VRAM estimada en inferencia: entre 88 MiB (`tiny`, kernels, 224x224) y 413 MiB (`large`, kernels, 224x224) de memoria pico asignada.
- Imagenes de alta resolucion (3000x4000): 1,9 GiB (`tiny`/`small`), 2,5 GiB (`base`) y 3,8 GiB (`large`) de pico asignado en fp16.
- GPU recomendadas: cualquier GPU con soporte CUDA; probado en RTX 5060 Ti 16 GB. Para TensorRT, GPU con soporte de TensorRT fp16 (A100, H100, RTX 4090, RTX 5060 Ti).
- Cabe en cualquier GPU consumer con al menos 4 GB de VRAM para las variantes tiny/small/base en 224x224; la variante large requiere margen adicional en alta resolucion.
- Opciones de despliegue: backend `portable` (PyTorch), backend `kernels`, `torch.compile`, ONNX Runtime y TensorRT.
- Latencia: 0,726 ms por imagen (`tiny`, TensorRT fp16) hasta 3,23 ms (`large`, kernels) en 224x224. Carga del modelo entre 0,40 s y 2,78 s segun variante y backend; primera llamada entre 0,18 s y 0,28 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento (224x224) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/convnext-features (base) | No disponible | H x W >= 1 | 1,96 ms (kernels), 1,51 ms (TensorRT) | Apache-2.0 | Hugging Face (pesos en timm) |
| ConvNeXt original (timm) | No disponible | H x W >= 1 | 7,68 ms (fp32) | Apache-2.0 | Hugging Face (timm) |
| ResNet-50 (referencia CNN) | ~25,6 M | H x W >= 1 | No disponible en la informacion | Apache-2.0 | Hugging Face |
| ViT-B/16 (referencia transformer) | ~86 M | 224x224 fijo | No disponible en la informacion | Apache-2.0 | Hugging Face |

No se dispone de datos de precision comparada para establecer una comparativa de rendimiento frente a ResNet o ViT en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio no contiene pesos: solo la model card. La descarga de pesos depende de los repositorios de `timm` y de la verificacion SHA-256.
- Modelo exclusivamente de vision: no procesa texto, audio ni secuencias; no soporta tool calling ni agentes.
- Tier experimental: el empaquetado `fastforks` se marca como experimental, lo que implica menor garantia de estabilidad en produccion.
- Precision no documentada: la seccion de accuracy de la model card esta truncada, por lo que no se puede verificar el rendimiento en tareas downstream.
- Riesgo de sesgo: los pesos se entrenaron en ImageNet-22k, con los sesgos de representacion y etiquetado de ese dataset.
- Entrada de cualquier resolucion: el redimensionado o padding interno puede alterar caracteristicas en imagenes con relaciones de aspecto extremas.
- Licencia Apache-2.0 permite uso comercial, pero la model card advierte que las cadenas de licencia del codigo original se registran tal cual y deben revisarse antes de otros usos.
- La primera llamada en backend `portable`/`kernels` tarda entre 0,18 s y 0,28 s (compilacion/JIT), a tener en cuenta en servicios con arranque en frio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/convnext-features
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Codigo original (timm, commit 0df212b369a5): https://github.com/huggingface/pytorch-image-models
- Pesos convnext_base.fb_in22k: https://huggingface.co/timm/convnext_base.fb_in22k
- Pesos convnext_large.fb_in22k: https://huggingface.co/timm/convnext_large.fb_in22k
- Pesos convnext_small.fb_in22k: https://huggingface.co/timm/convnext_small.fb_in22k
- Pesos convnext_tiny.fb_in22k: https://huggingface.co/timm/convnext_tiny.fb_in22k
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Ficha de hashes y variantes: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/features/models/convnext_features/card.toml
