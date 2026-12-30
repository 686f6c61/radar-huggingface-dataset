# fastforks/efficientnetv2

## Resumen

EfficientNetV2 es una arquitectura de red neuronal convolucional para clasificacion de imagenes publicada originalmente por Mingxing Tan y Quoc V. Le en 2021. Este repositorio de `fastforks` no aloja pesos propios: actua como model card y capa de integracion que descarga los pesos oficiales de `torchvision` (variante `efficientnet_v2_s.tv_in1k`, entrenada sobre ImageNet-1k) y los valida mediante SHA-256.

La propuesta de valor de `fastforks` es ofrecer dos backends de ejecucion sobre GPU NVIDIA: `portable` (implementacion en PyTorch, fp16) y `kernels` (kernels CUDA propios para convoluciones, MBConv, depthwise y resize). Segun las mediciones del autor, el backend `kernels` reduce el tiempo de inferencia a 1,36 ms frente a los 16,6 ms de la implementacion original en fp16 (aceleracion de 8,9x) y a 2,60 ms del backend `portable` (1,9x), con una precision practicamente identica.

Es relevante para desarrolladores que necesitan clasificacion de imagenes de baja latencia en produccion y quieren una via de ejecucion optimizada sin reentrenar ni cambiar de checkpoint, manteniendo paridad numerica con la implementacion de referencia de `torchvision`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN EfficientNetV2 (fused-MBConv en etapas iniciales, MBConv en etapas posteriores) |
| Parametros totales | No disponible; la model card no desglosa el numero de parametros de `efficientnet_v2_s` |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; modelo de vision con entrada de imagen fija |
| Tipos de cuantizacion | fp32 y fp16 (el backend `portable` ejecuta en fp16 por defecto; `TensorRT` en fp16) |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades de texto) |
| Licencia | `other` / `see-model-card`; licencia del codigo BSD-3-Clause; licencia de los pesos no declarada de forma separada (asumida BSD-3-Clause segun la model card) |
| Formato de pesos | `.pth` (PyTorch) descargado de `download.pytorch.org`; sin pesos alojados en el repositorio |
| Entrada | Imagen RGB unica, resized (lado corto 384) y centre-crop fijo a 384x384 |
| Salida | Logits de 1.000 clases (ImageNet-1k) |
| Backends | `portable`, `kernels` (CUDA) |
| Libreria | `fastforks` |
| Pipeline (Hugging Face) | `image-classification` |

## Arquitectura y entrenamiento

EfficientNetV2 combina bloques fused-MBConv en las primeras etapas con bloques MBConv en las posteriores, segun la descripcion de Tan y Le (2021). El checkpoint usado (`efficientnet_v2_s.tv_in1k@1`) corresponde a la variante `s` de la familia EfficientNetV2 entrenada sobre ImageNet-1k (ILSVRC 2012) y es el checkpoint oficial de `torchvision` (commit `1f1a920d685d`).

No hay en la informacion disponible detalles sobre el numero de tokens o de imagenes, la composicion exacta del dataset de entrenamiento, ni sobre tecnicas de post-entrenamiento o regularizacion especificas. El protocolo de evaluacion usa resize (lado corto 384) y centre-crop fijo a 384x384. El autor verifica paridad numerica frente a la implementacion de referencia: en CPU float32, diferencia maxima absoluta <= 0,002 en los logits; en GPU float16, error medio <= 0,02 y p99 <= 0,08.

La innovacion diferencial de este repositorio no esta en la arquitectura sino en la ejecucion: `fastforks` implementa kernels CUDA propios (`cudnn_hacc`, `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3`, `dw_conv`, `torch_resize`) que se distribuyen como librerias precompiladas segun la arquitectura de GPU desde `fastforks/kernel-libs`.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k, con salida de logits y helper `result.top(5)` para obtener las 5 clases mas probables.
- Prediccion top-1 y top-5 sobre una imagen RGB unica.
- Ejecucion en GPU via dos backends: `portable` (PyTorch fp16/fp32) y `kernels` (kernels CUDA propios).
- Seleccion automatica de backend con `mode="auto"`, basada en mediciones registradas.
- Compatibilidad con `torch.compile` y exportacion a `TensorRT` (mediciones incluidas en la model card).
- No soporta tool calling, function calling, generacion de texto, razonamiento, codigo, matematicas, vision generativa, audio ni modo thinking.

## Casos de uso

- Moderacion de contenido en pipelines de subida: clasificacion en 1.000 clases con inferencia de 1,36 ms por imagen en el backend `kernels`, lo que permite procesar lotes grandes en tiempo real sin cuello de botella en GPU.
- Etiquetado automatico de catalogos de e-commerce: asignacion de categorias top-5 a imagenes de producto con un modelo ya entrenado en ImageNet-1k que sirve de base para clasificadores fine-tuned.
- Filtrado previo en datasets de investigacion: clasificacion rapida para descartar o clasificar grandes volumenes de imagenes antes de un pipeline de anotacion humana.
- Deteccion de contenido no deseado en plataformas UGC: clasificacion en primera linea con latencia subsegundo y memoria reducida (81 MiB pico en el backend `kernels`), ideal para instancias GPU compartidas.
- Extraccion de caracteristicas y transferencia de aprendizaje: uso del checkpoint `efficientnet_v2_s` como backbone congelado para entrenar cabezas de clasificacion en tareas especificas.
- Clasificacion de imagen medica o industrial de bajo riesgo como prueba de concepto: prototipado rapido con `fastforks` y migracion posterior a `TensorRT` si se necesita 1,35 ms por imagen en produccion.
- Servicio de inferencia dentro de un servidor Python existente: integracion directa mediante `fastforks.classification.load(...)` sin necesidad de empaquetar un servicio adicional.

## Benchmarks y rendimiento

Precision sobre ImageNet-1k val (5.000 imagenes aleatorias), top-1 / top-5 en porcentaje:

| Variante | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `efficientnet_v2_s.tv_in1k` | 85,00 / 96,90 | 84,96 / 96,90 | 84,96 / 96,86 | 84,94 / 96,86 | 84,92 / 96,84 |

Latencia y memoria (entrada 224x224, GPU RTX 5060 Ti 16 GB, sm_120):

| Modelo | Original fp32 | Original | Portable | Kernels | Aceleracion kernels vs original | vs portable | Memoria pico (MiB alloc/reserved): original | portable | kernels |
|---|---|---|---|---|---|---|---|---|---|
| `efficientnet_v2_s.tv_in1k` | 12,1 ms | 16,6 ms | 2,60 ms | 1,36 ms | 8,9x | 1,9x | 159/176 | 110/148 | 81/108 |

Tiempos de carga y primera llamada (segundos):

| Modelo | Carga: original | portable | kernels | Primera llamada: original | portable | kernels |
|---|---|---|---|---|---|---|
| `efficientnet_v2_s.tv_in1k` | 1,48 | 0,97 | 1,07 | 0,97 | 0,41 | 0,05 |

Comparativa con `torch.compile` y TensorRT (entrada 224x224):

| Modelo | Portable | compile | TensorRT (fp16) | kernels | Compilacion (primera llamada en frio) | ONNX + engine build | Memoria pico (alloc/reserved, MiB): portable | compile | kernels | TensorRT (engine + torch) |
|---|---|---|---|---|---|---|---|---|---|---|
| `efficientnet_v2_s.tv_in1k` | 2,60 ms | 5,39 ms | 1,35 ms | 1,36 ms | 12,1 s | 32,0 s | 110/148 | 116/146 | 81/108 | 149/198 |

Estas mediciones provienen de una unica GPU (RTX 5060 Ti 16 GB, torch 2.14.1+cu130) y de commits concretos de `fastforks`; no se han publicado resultados en otros modelos de GPU ni en CPU.

## Requisitos de hardware

- Memoria VRAM: la model card reporta 0,1 GiB de memoria asignada en pico para `efficientnet_v2_s.tv_in1k` a 384x384 en `portable` fp16. En las mediciones a 224x224, el pico asignado es de 81 MiB en `kernels`, 110 MiB en `portable` y 149 MiB con `TensorRT`.
- Cabe en cualquier GPU consumer: la propia referencia es una RTX 5060 Ti 16 GB (sm_120). Tambien es compatible con GPU NVIDIA de arquitecturas anteriores, siempre que haya un kernel precompilado para la arquitectura en `fastforks/kernel-libs`.
- El backend `kernels` requiere driver NVIDIA reciente y una libreria precompilada para la arquitectura de GPU; si no existe, lanza `BackendUnavailableError` y nunca hace fallback silencioso.
- Opciones de despliegue: `fastforks` (API Python con `classification.load`), `torch.compile`, exportacion a ONNX y `TensorRT`, o el backend de `torchvision` original.
- Latencia: 1,36 ms por imagen en `kernels` (fp16) y 1,35 ms en `TensorRT`; 2,60 ms en `portable`; la primera llamada en `kernels` es de 0,05 s.
- Arranque: carga del modelo en 0,97-1,07 s segun backend; compilacion `torch.compile` de 12,1 s; build de ONNX + engine de 32,0 s.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Precision (top-1 ImageNet-1k) | Latencia (ms, GPU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `efficientnet_v2_s` via `fastforks` (kernels) | no disponible en la model card | 384x384 | 84,92-85,00 | 1,36 (RTX 5060 Ti, backend `kernels`) | Código BSD-3-Clause; pesos sin licencia separada declarada | Hugging Face (wrapper) + `pytorch.org` (pesos) |
| `efficientnet_v2_s` via `fastforks` (portable) | no disponible en la model card | 384x384 | 84,96-85,00 | 2,60 (RTX 5060 Ti) | Igual que arriba | Igual que arriba |
| `efficientnet_v2_s` original (`torchvision`) | no disponible en la model card | 384x384 | 85,00 (fp32) / 84,96 (fp16) | 16,6 (fp16) / 12,1 (fp32) | BSD-3-Clause (codigo) | GitHub `pytorch/vision` |
| Otras variantes de EfficientNetV2 (m, l, xl) | no disponible en la informacion | no disponible | no disponible | no disponible | BSD-3-Clause (codigo) | no disponible en este repositorio |

No hay en la model card comparativas frente a arquitecturas alternativas (ResNet, ConvNeXt, Swin, ViT), solo frente a la implementacion original del mismo checkpoint.

## Limitaciones y advertencias

- Repositorio sin pesos: es una model card/capa de integracion; los pesos se descargan de `download.pytorch.org` y se verifican por SHA-256, por lo que la reproducibilidad depende de la disponibilidad de ese host.
- Licencia ambigua: la model card indica `other` / `see-model-card`, con codigo BSD-3-Clause y autores que no declaran una licencia de pesos separada. Para uso comercial conviene confirmar el estado legal de los pesos con el titular de `torchvision`.
- Solo una variante soportada (`efficientnet_v2_s.tv_in1k`); no se publican pesos de las variantes `m`, `l` o `xl` en este repositorio.
- Entrada fija a 384x384 con resize del lado corto y centre-crop; imagenes con aspect ratio muy distinto o contenido en los bordes puede perder informacion.
- Sesgos heredados de ImageNet-1k: clasificacion en 1.000 clases de fotografia generica, con las clases desbalanceadas y sesgos demograficos y culturales propios del dataset; no es adecuado para categorias fuera de ese espacio sin fine-tuning.
- Riesgo de alucinacion conceptual: el modelo siempre devuelve una de las 1.000 clases aunque la imagen no encaje en ninguna; no se han publicado umbrales ni calibracion para deteccion de fuera de dominio.
- Sin soporte multiidioma ni texto: no es un modelo multimodal.
- El backend `kernels` no hace fallback a `portable` si el kernel no existe para la GPU; el usuario debe gestionar el error.
- Todas las mediciones se han obtenido en una unica GPU (RTX 5060 Ti 16 GB); el rendimiento en otras GPUs no esta documentado.
- La paridad numerica solo se garantiza en los rangos reportados (CPU fp32: max |diff| <= 0,002; GPU fp16: mean <= 0,02, p99 <= 0,08); no se ha validado en otros formatos de precision.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/efficientnetv2
- Codigo de `fastforks`: https://github.com/kleinicke/fastforks
- Kernels precompilados: https://huggingface.co/fastforks/kernel-libs
- `card.toml` con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/efficientnetv2/card.toml
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Pesos `efficientnet_v2_s.tv_in1k@1`: https://download.pytorch.org/models/efficientnet_v2_s-dd5fe13b.pth
- Codigo y licencia originales de `torchvision`: https://github.com/pytorch/vision/blob/1f1a920d685d46dfbe187934b785b7ecb7a182f2/LICENSE
