# fastforks/resnet

## Resumen

El repositorio `fastforks/resnet` de fastforks es una ficha de modelos (sin pesos alojados) que empaqueta y envuelve tres variantes de ResNet, la CNN con bloques residuales presentada por He et al. en 2015, para tareas de clasificación de imágenes sobre ImageNet-1k. fastforks actúa como capa de ejecución: descarga los checkpoints originales de PyTorch Vision desde los enlaces del autor y los valida contra el SHA-256 declarado en la ficha. Las variantes cubiertas son ResNet-18 (`tv_in1k`), ResNet-50 (`tv2_in1k`) y ResNet-152 (`tv2_in1k`), con entrada fija de 224x224 píxeles y salida de logits sobre las 1.000 clases de ImageNet-1k.

El interés de este repositorio es de ingeniería más que de arquitectura: proporciona dos backends (`portable` y `kernels`) con kernels propios en CUDA que aceleran la inferencia entre 1,4x y 1,5x respecto al backend portable, y entre 4,3x y 9,6x respecto al código original en fp32, con reducciones de memoria pico de entre el 17 % y el 60 %. Las mediciones están hechas en una RTX 5060 Ti de 16 GB (sm_120) en fp16, con protocolo documentado y reproducible.

Las tres variantes son modelos antiguos pero de referencia para clasificación de imágenes: ResNet-50 alcanza un 82,02 % de top-1 en 5.000 imágenes aleatorias de ImageNet-1k val, y ResNet-152 un 82,90 %. Resultan adecuados como línea base, extracción de características o clasificación de baja latencia en producción cuando no se requiere un ViT de última generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con bloques residuales (basic blocks en ResNet-18; bottleneck blocks en ResNet-50 y ResNet-152) |
| Parametros totales | No disponible en la informacion; las tres variantes son ResNet-18, ResNet-50 y ResNet-152 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; entrada fija de imagen 224x224 RGB, salida de logits sobre 1.000 clases |
| Tipos de cuantizacion | No se indica cuantizacion introducida; los checkpoints se usan en fp32 y se ejecutan en fp16 donde es posible |
| Idiomas soportados | No disponible (modelo de vision; sin etiquetas de idioma) |
| Licencia | `other` (see-model-card); el codigo de referencia es BSD-3-Clause y no se declara licencia separada para los pesos |
| Formato de pesos | Checkpoints `.pth` de PyTorch Vision (no alojados en el repo; `resnet18-f37072fd.pth`, `resnet50-11ad3fa6.pth`, `resnet152-f82ba261.pth`) |

## Arquitectura y entrenamiento

ResNet, publicada por He et al. en 2015, es una red neuronal convolucional que introduce conexiones residuales (atajos de identidad) en bloques basicos o bottleneck para permitir el entrenamiento de redes profundas. Este repositorio no redefine la arquitectura: envuelve las implementaciones de `torch/vision` en el commit `1f1a920d685d` con una capa de carga que verifica el SHA-256 de los checkpoints y dos backends de ejecución (`portable` y `kernels`). Las variantes `tv2_in1k` emplean los pesos de la receta v2 de torchvision sobre ImageNet-1k; la variante `tv_in1k` emplea la receta v1.

Los datos de entrenamiento son ImageNet-1k (ILSVRC 2012), un conjunto de aproximadamente 1,28 millones de imagenes de entrenamiento en 1.000 clases. No se documenta en esta ficha el número exacto de tokens, la composición interna del dataset ni el uso de RLHF/DPO (no aplica, es un modelo de vision). La innovación tecnica del empaquetado es la ejecución con kernels CUDA propios (`fastforks` kernels) que reducen la latencia por imagen y la memoria pico frente al código original: por ejemplo, ResNet-152 pasa de 12,8 ms en fp32 original a 1,33 ms en el backend kernels, con memoria pico de 152 MiB reservados frente a 378 MiB asignados en el original.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k (bebidas, animales, objetos, vehiculos, etc.).
- Salida de logits sin capa de normalizacion integrada; el usuario aplica softmax o argmax segun necesidad.
- Extraccion de caracteristicas intermedias si se usa el modelo fuente de PyTorch Vision directamente.
- Ejecucion en GPU mediante CUDA (`torch`), con backends `portable` y `kernels`.
- Compatibilidad con `torch.compile` y con exportacion a ONNX y a TensorRT (fp16).
- No soporta tool calling, ni generacion de texto, ni multi-step reasoning, ni multimodalidad mas alla de la clasificacion de imagenes.

## Casos de uso

- Clasificacion de imagenes en pipelines de produccion: usar `resnet18.tv_in1k` (0,449 ms por imagen en el backend kernels) como clasificador de baja latencia para categorizacion de contenido, moderacion o tagging automatico.
- Extraccion de etiquetas para busqueda visual: clasificar las imagenes de un catalogo con `resnet50.tv2_in1k` (82,02 % top-1) y usar las clases como metadatos indexables en un buscador.
- Filtrado previo en datasets de vision: descartar imagenes fuera de las clases objetivos antes de un entrenamiento posterior usando los logits y un umbral de confianza.
- Linea base para evaluacion de modelos: comparar nuevas arquitecturas (ViT, ConvNeXt) frente a ResNet-50 y ResNet-152 en ImageNet-1k val con el mismo protocolo de resize y recorte.
- Control de calidad industrial con clasificacion fija: clasificar piezas o imagenes de camara en linea con `resnet18.tv_in1k` en fp16 sobre una RTX 5060 Ti (58 MiB reservados).
- Servicio de inferencia empaquetado: desplegar el modelo en ONNX o TensorRT para entornos sin PyTorch en runtime, con 0,220 ms por imagen en `resnet18.tv_in1k` en TensorRT.
- Prototipado en entornos de investigación: usar el backend `portable` como referencia reproducible frente al código original en fp32.

## Benchmarks y rendimiento

Precisión sobre ImageNet-1k val (5.000 imagenes aleatorias, top-1 / top-5 en %):

| Variante | Original fp32 | Original fp16 | Portable | Kernels | TensorRT |
|---|---|---|---|---|---|
| ResNet-18 (`tv_in1k`) | 70,80 / 89,18 | 70,80 / 89,18 | 70,82 / 89,12 | 70,74 / 89,10 | — |
| ResNet-50 (`tv2_in1k`) | 82,02 / 95,32 | 82,00 / 95,30 | 81,94 / 95,30 | 81,96 / 95,34 | — |
| ResNet-152 (`tv2_in1k`) | 82,90 / 96,22 | 82,90 / 96,20 | 82,90 / 96,24 | 82,90 / 96,24 | — |

Latencia por imagen a 224x224 en RTX 5060 Ti 16 GB, fp16:

| Variante | Original fp32 | Original fp16 | Portable | Kernels | TensorRT (fp16) |
|---|---|---|---|---|---|
| ResNet-18 | 1,91 ms | 2,44 ms | 0,620 ms | 0,449 ms | 0,220 ms |
| ResNet-50 | 4,74 ms | 5,84 ms | 1,00 ms | 0,705 ms | 0,466 ms |
| ResNet-152 | 12,8 ms | 16,3 ms | 1,98 ms | 1,33 ms | 1,09 ms |

Memoria pico (MiB, asignada / reservada):

| Variante | Original | Portable | Kernels | TensorRT (motor + torch) |
|---|---|---|---|---|
| ResNet-18 | 105 / 130 | 88 / 110 | 58 / 88 | 89 / 120 |
| ResNet-50 | 180 / 192 | 115 / 160 | 86 / 142 | 152 / 166 |
| ResNet-152 | 378 / 390 | 181 / 242 | 152 / 222 | 282 / 334 |

Tiempos de carga y primera llamada: ResNet-18 carga en 0,27-0,74 s; ResNet-50 en 0,51-0,80 s; ResNet-152 en 0,91-2,34 s. La primera llamada tarda entre 0,03 y 0,06 s en los backends fastforks. La compilacion con `torch.compile` supone 4,31-8,82 s en frio; la construccion de ONNX + engine TensorRT, 14,0-24,0 s.

## Requisitos de hardware

- VRAM estimada: los pesos en fp32 del checkpoint de ResNet-50 (unos 98 MB) y de ResNet-152 (unos 230 MB) caben sobradamente en cualquier GPU consumer; la memoria pico medida es de 152 MiB reservados (ResNet-152, kernels) y 58 MiB (ResNet-18, kernels).
- GPU recomendadas: cualquier GPU NVIDIA compatible con CUDA; el protocolo se documento sobre RTX 5060 Ti 16 GB (sm_120). Por el tamano del modelo, RTX 4090, L4, A10G, L40S, A100 o H100 funcionan sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU NVIDIA con al menos 1 GB de VRAM, incluida la gama RTX 30/40/50 y GPUs de portatil.
- Opciones de despliegue: ejecucion directa con PyTorch + CUDA mediante el paquete `fastforks`, exportacion a ONNX y TensorRT, y uso de los checkpoints con `torchvision.models.resnet*`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput: 0,449 ms por imagen en ResNet-18, 0,705 ms en ResNet-50 y 1,33 ms en ResNet-152 con el backend kernels en RTX 5060 Ti; en TensorRT fp16, 0,220 / 0,466 / 1,09 ms respectivamente. El throughput no se reporta de forma agregada, pero a esas latencias el modelo admite lotes grandes en una sola GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet-1k | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResNet-18 (`fastforks/resnet`) | No disponible en la ficha | Imagen 224x224 | 70,80 % | Other (codigo BSD-3-Clause) | HF (ficha) + PyTorch Vision |
| ResNet-50 (`fastforks/resnet`) | No disponible en la ficha | Imagen 224x224 | 82,02 % | Other (codigo BSD-3-Clause) | HF (ficha) + PyTorch Vision |
| ResNet-152 (`fastforks/resnet`) | No disponible en la ficha | Imagen 224x224 | 82,90 % | Other (codigo BSD-3-Clause) | HF (ficha) + PyTorch Vision |
| ResNet original (torchvision) | 11,7 M / 25,6 M / 60,2 M (cifras de referencia de la arquitectura, no de la ficha) | Imagen 224x224 | Variable segun receta | BSD-3-Clause (codigo) | PyTorch Vision |

No se dispone en la informacion proporcionada de comparativas con otros modelos de la misma categoria (ViT, ConvNeXt, EfficientNet) medidas con el mismo protocolo.

## Limitaciones y advertencias

- El repositorio no contiene pesos: la ficha remite a enlaces externos de `download.pytorch.org`. Sin red o si esos enlaces cambian, el modelo no se puede cargar.
- Licencia ambiguia: codigo BSD-3-Clause, pero la ficha de fastforks usa `other` (see-model-card) y no declara licencia separada para los pesos. La propia ficha indica "assumed from code" para la licencia de los pesos; conviene revisarla antes de uso comercial.
- Se trata de un paquete "research-use"; la ficha advierte de que hay que comprobar las cadenas de licencia antes de cualquier otro uso.
- Clasificacion limitada a las 1.000 clases de ImageNet-1k: no reconoce objetos fuera de ese vocabulario ni devuelve localizaciones ni segmentaciones.
- Entrada fija de 224x224 con un preprocesado concreto (redimensionado del lado corto a 232 o 256 y recorte central); usar otra resolucion o recorte puede degradar la precision.
- Sin soporte de texto, idioma, audio, tool calling ni agentes.
- Los modelos ResNet tienen sesgos de ImageNet (clases sesgadas hacia contextos occidentales, desequilibrio de clases, sensibilidad a condiciones de iluminacion y dominio). No se documentan evaluaciones de robustez ni de sesgo en la ficha.
- Riesgo de alucinacion: no aplica a un clasificador, pero si la salida se usa sin umbral de confianza puede asignar una clase de ImageNet a imagenes fuera de distribucion.
- La cuantizacion no esta soportada de forma documentada; solo se reporta fp32 y fp16.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/resnet
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Definicion de la tarjeta (`card.toml`): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/resnet/card.toml
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Codigo original (PyTorch Vision, commit `1f1a920d685d`): https://github.com/pytorch/vision/tree/1f1a920d685d46dfbe187934b785b7ecb7a182f2 (enlace inferido del codigo citado; no aparece literal en la ficha)
- Licencia de PyTorch Vision: https://github.com/pytorch/vision/blob/1f1a920d685d46dfbe187934b785b7ecb7a182f2/LICENSE
- Pesos ResNet-18: https://download.pytorch.org/models/resnet18-f37072fd.pth
- Pesos ResNet-50: https://download.pytorch.org/models/resnet50-11ad3fa6.pth
- Pesos ResNet-152: https://download.pytorch.org/models/resnet152-f82ba261.pth
- Paper original de ResNet (He et al., 2015): no disponible en la informacion proporcionada (citado como "He et al. 2015" sin enlace)
