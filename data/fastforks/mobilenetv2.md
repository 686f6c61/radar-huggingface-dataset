# fastforks/mobilenetv2

## Resumen

MobileNetV2 es una arquitectura de red neuronal convolucional para clasificación de imágenes publicada originalmente por Sandler et al. en 2018. Este repositorio de Hugging Face, `fastforks/mobilenetv2`, no contiene pesos propios: es una model card que documenta la integración del modelo original (procedente de `torchvision`) dentro del framework `fastforks`, desarrollado por el usuario kleinicke. El modelo resuelve la tarea de clasificación de imágenes sobre ImageNet-1k, devolviendo logits para las 1000 clases del dataset ILSVRC 2012.

La relevancia de esta ficha no reside en el modelo en sí —MobileNetV2 es una arquitectura consolidada desde 2018— sino en la infraestructura que lo envuelve: `fastforks` proporciona backends alternativos (`portable` y `kernels`) con kernels CUDA propios que aceleran la inferencia. Según las mediciones del autor, el backend `kernels` reduce el tiempo de inferencia a 0,439 ms frente a los 3,60 ms del código original en fp32, lo que supone una aceleración de 8,2x sobre una RTX 5060 Ti.

El modelo opera con entrada fija de 224x224 píxeles RGB y una única variante de pesos (`mobilenet_v2.tv2_in1k@1`) con hash SHA-256 verificado. La licencia del código es BSD-3-Clause, aunque el autor no declara una licencia separada para los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con inverted residuals y linear bottlenecks (MobileNetV2, Sandler et al. 2018) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 224x224) |
| Tipos de cuantizacion | fp32, fp16 (soportados por los backends portable y kernels) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | Codigo BSD-3-Clause; pesos sin licencia separada declarada (el autor asume BSD-3-Clause) |
| Formato de pesos | `.pth` (PyTorch), descargado desde download.pytorch.org |

## Arquitectura y entrenamiento

MobileNetV2 es una red convolucional disenada para eficiencia computacional en dispositivos con recursos limitados. Su bloque principal es el inverted residual con linear bottleneck: expande canales con una convolucion 1x1, aplica una depthwise convolution 3x3 y proyecta de vuelta con otra 1x1, eliminando la no linealidad en la proyeccion final para preservar informacion. Esta estructura reduce el coste computacional y el numero de parametros frente a convoluciones estandar.

Los pesos incluidos corresponden al checkpoint `mobilenet_v2-7ebf99e0.pth` de `torchvision`, entrenado sobre ImageNet-1k (ILSVRC 2012). No se documentan en la informacion disponible detalles sobre el numero exacto de tokens de entrenamiento, composicion del dataset mas alla de ImageNet-1k, ni si se aplicaron tecnicas de RLHF o ajuste fino posterior. La innovacion destacable de esta integracion es el backend `kernels`, que implementa kernels CUDA propios (`cudnn_hacc`, `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3`) para acelerar la inferencia, con verificacion de paridad frente al codigo original (error absoluto maximo <= 0,002 en CPU fp32 y error medio <= 0,02 en GPU fp16).

## Capacidades

- Clasificacion de imagenes RGB en 1000 clases de ImageNet-1k, devolviendo logits.
- Inferencia en precision fp32 y fp16.
- Tres backends de ejecucion: `portable` (implementacion portable), `kernels` (kernels CUDA propios) y seleccion automatica via `mode="auto"`.
- Verificacion de integridad de pesos mediante SHA-256.
- Soporte de `torch.compile` y exportacion a TensorRT (documentado en las mediciones del autor).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador de imagenes puro.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Clasificacion de imagenes en produccion con requisitos de baja latencia: el backend `kernels` alcanza 0,439 ms por inferencia en una RTX 5060 Ti, adecuado para pipelines que procesan imagenes en tiempo real.
- Preprocesado en sistemas de vision por computador: usar los logits de ImageNet-1k como features o etiquetas preliminares antes de un modelo mas especializado.
- Filtrado y organizacion automatica de fototecas: clasificar imagenes por categoria (animales, objetos, escenas) para indexacion o busqueda.
- Moderacion de contenido basica: detectar categorias de imagen relevantes en flujos de subida de contenido, combinado con otras senales.
- Benchmarking de infraestructura: el modelo sirve como carga de trabajo ligera para medir rendimiento de GPUs, backends de inferencia o compiladores (torch.compile, TensorRT).
- Prototipado rapido en investigacion: validar pipelines de clasificacion con un modelo consolidado y pesos verificados antes de escalar a arquitecturas mayores.
- Despliegue en entornos con memoria limitada: el consumo pico registrado es de 43 MiB asignados en el backend portable, lo que permite ejecucion en GPUs de gama baja.

## Benchmarks y rendimiento

Resultados de precision sobre ImageNet-1k val (5000 imagenes aleatorias), top-1 / top-5 en porcentaje:

| Variante | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `mobilenet_v2.tv2_in1k` | 73,72 / 91,16 | 73,72 / 91,14 | 73,88 / 91,20 | 73,82 / 91,18 | 73,88 / 91,18 |

Rendimiento de inferencia (224x224, RTX 5060 Ti 16 GB, sm_120):

| Metrica | Original fp32 | Original | Portable | Kernels | torch.compile | TensorRT fp16 |
|---|---|---|---|---|---|---|
| Tiempo (ms) | 3,60 | 5,14 | 2,95 | 0,439 | 1,82 | 0,261 |
| Memoria pico asignada (MiB) | 54 | 43 | 43 | 75 | 77 | 76 |

Aceleracion del backend `kernels`: 8,2x frente al original fp32 y 6,7x frente al backend portable. Tiempo de carga: 1,23 s (original), 0,11 s (portable), 1,51 s (kernels). Primera llamada: 1,65 s (original), 0,03 s (portable), 0,05 s (kernels).

## Requisitos de hardware

- VRAM estimada: aproximadamente 43-75 MiB de memoria pico asignada segun backend (medido en RTX 5060 Ti 16 GB).
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA reciente; el backend `kernels` requiere una arquitectura con kernel precompilado disponible (se descarga desde `fastforks/kernels` en el primer uso).
- Cabe en GPU consumer: si, incluidas GPUs de gama baja; el modelo es extremadamente ligero.
- Opciones de despliegue: `fastforks` (backends `portable` y `kernels`), `torch.compile`, exportacion a ONNX y TensorRT.
- Latencia: 0,261 ms con TensorRT fp16, 0,439 ms con kernels, 1,82 ms con torch.compile, 2,95 ms con portable (todas medidas en RTX 5060 Ti).
- Requisito adicional: el backend `kernels` necesita un driver NVIDIA reciente y lanza `BackendUnavailableError` si no hay kernel para la arquitectura, sin fallback silencioso.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobileNetV2 (esta ficha) | no disponible | 224x224 | 73,72 % | BSD-3-Clause (codigo) | Hugging Face (card) + torchvision |
| MobileNetV3 | no disponible | 224x224 | no disponible en la informacion | BSD-3-Clause (torchvision) | torchvision |
| ResNet-50 | no disponible | 224x224 | no disponible en la informacion | BSD-3-Clause (torchvision) | torchvision |
| EfficientNet-B0 | no disponible | 224x224 | no disponible en la informacion | BSD-3-Clause (torchvision) | torchvision |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada; la comparativa se limita a la categoria (clasificadores de imagen ligeros de torchvision) y a la licencia.

## Limitaciones y advertencias

- Este repositorio no contiene pesos: es solo una model card. Los pesos se descargan desde `download.pytorch.org` y se verifican por SHA-256.
- La licencia de los pesos no esta declarada de forma separada por los autores; el autor de la card asume BSD-3-Clause a partir del codigo, lo que debe verificarse antes de uso comercial.
- El modelo solo clasifica en las 1000 clases de ImageNet-1k; no generaliza a categorias fuera de ese conjunto.
- Entrada fija de 224x224: no admite resoluciones variables sin preprocesado adicional (resize lado corto 232 y center-crop).
- Riesgo de sesgos heredados de ImageNet-1k en la representacion de clases y en el rendimiento por categoria.
- No soporta texto, audio, tool calling ni razonamiento multi-paso.
- El backend `kernels` depende de kernels precompilados por arquitectura de GPU; en arquitecturas no cubiertas falla explicitamente.
- Las mediciones de rendimiento proceden de una unica GPU (RTX 5060 Ti) y pueden no extrapolarse a otros hardware.
- El paquete `fastforks` se describe como de uso en investigacion; conviene revisar sus terminos antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/mobilenetv2
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels backend: https://hugithub.com/kleinicke/fastforks (ver nota) — enlace real: https://huggingface.co/fastforks/kernels
- Codigo original (torchvision, commit fijado): https://github.com/pytorch/vision/blob/1f1a920d685d46dfbe187934b785b7ecb7a182f2/LICENSE
- Pesos: https://download.pytorch.org/models/mobilenet_v2-7ebf99e0.pth
- Card TOML con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/mobilenetv2/card.toml
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
