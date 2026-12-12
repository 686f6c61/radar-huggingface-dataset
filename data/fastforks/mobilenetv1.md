# fastforks/mobilenetv1

## Resumen

MobileNetV1 es una arquitectura de red neuronal convolucional para clasificación de imágenes presentada por Howard et al. en 2017, diseñada para ser eficiente en dispositivos con recursos limitados mediante convoluciones separables en profundidad (depthwise-separable convolutions). El repositorio `fastforks/mobilenetv1` no contiene pesos propios: es una model card que documenta la integración del checkpoint oficial de `timm` (`mobilenetv1_100.ra4_e3600_r224_in1k`) dentro del framework fastforks, que descarga los pesos del autor y los verifica mediante SHA-256.

El modelo clasifica una imagen RGB de 224x224 píxeles en una de las 1000 clases de ImageNet-1k, devolviendo logits. Su relevancia actual no reside en la novedad de la arquitectura (de 2017), sino en la infraestructura que lo envuelve: fastforks ofrece backends `portable` y `kernels` (kernels CUDA propios) con mediciones reproducibles de latencia, memoria y precisión, además de paridad numérica verificada frente al código original de `timm`.

La ficha corresponde a un clasificador de imágenes, no a un modelo generativo: no hay ventana de contexto, ni capacidades multimodales de salida, ni tool calling. El checkpoint reporta un top-1 de aproximadamente 76,5 % en ImageNet-1k val (5000 imágenes) y latencias de 0,176 ms con TensorRT fp16 en una RTX 5060 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con convoluciones separables en profundidad (MobileNet V1, Howard et al. 2017) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 224x224) |
| Tipos de cuantizacion | fp32 y fp16 medidos; cuantizacion entera no documentada (no disponible) |
| Idiomas soportados | no aplica (clasificacion de imagenes); no disponible |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | safetensors (pesos alojados en `timm/mobilenetv1_100.ra4_e3600_r224_in1k`) |
| Tarea | image-classification (ImageNet-1k, 1000 clases) |
| Entrada | una imagen RGB, redimensionada lado corto 256 y recorte central a 224x224 |
| Salida | logits de 1000 clases |
| Backends | `portable`, `kernels` (CUDA propios: `cudnn_hacc`, `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3`) |
| Variante documentada | `mobilenetv1_100.ra4_e3600_r224_in1k@1` |
| SHA-256 (prefijo) | `15c2f1411deb` |

## Arquitectura y entrenamiento

MobileNetV1 sustituye las convoluciones estándar por convoluciones separables en profundidad, que factorizan una convolución en una depthwise (un filtro por canal) seguida de una pointwise 1x1. Esto reduce el coste computacional y el número de parámetros frente a una CNN convencional del mismo ancho, a cambio de una ligera pérdida de precisión. El checkpoint `mobilenetv1_100.ra4_e3600_r224_in1k` es el resultado del recetario de entrenamiento de `timm` sobre ImageNet-1k (ILSVRC 2012), con resolución de entrenamiento 224 y evaluacion a 224.

No se documenta en la informacion proporcionada el numero de tokens ni la composicion exacta del dataset mas alla de ImageNet-1k, ni si hubo tecnicas de ajuste fino adicionales (RLHF/DPO no aplican a un clasificador). La innovacion destacable del repositorio no esta en el modelo sino en el runtime: fastforks verifica los pesos contra un SHA-256, comprueba paridad numerica con el codigo original de `timm` (commit `0df212b369a5`) —max |diff| <= 0,002 en CPU fp32 y error absoluto medio <= 0,08 en GPU fp16— y ofrece kernels CUDA propios con aceleraciones de hasta 5,7x frente al codigo original.

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1k, devolviendo logits y un metodo `top(k)` para obtener las k clases mas probables.
- Inferencia en GPU (CUDA) con backends `portable` (fp16 por defecto) y `kernels` (kernels CUDA especializados).
- Seleccion automatica de backend con `mode="auto"`, que elige `kernels` cuando puede ejecutarse y registra la decision.
- Verificacion de integridad de pesos mediante SHA-256 antes de la carga.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues, de vision generativa, audio ni modo thinking.
- No procesa texto ni secuencias: la entrada es una unica imagen de tamano fijo.

## Casos de uso

- Clasificacion de imagenes en produccion con requisitos de baja latencia: con TensorRT fp16 el modelo infiere en 0,176 ms por imagen en una RTX 5060 Ti, lo que permite procesar miles de imagenes por segundo en un solo dispositivo.
- Preetiquetado de datasets de vision: usar el modelo para generar etiquetas ImageNet preliminares sobre grandes volumenes de imagenes antes de la revision humana, gracias a su bajo coste de memoria (43-44 MiB asignados en `portable` y `kernels`).
- Filtrado y moderacion de contenido por categoria: clasificar imagenes subidas por usuarios en las 1000 clases de ImageNet para enrutar o bloquear contenido segun la categoria detectada.
- Baseline para experimentos de eficiencia: servir como referencia reproducible para comparar backends (portable, kernels, torch.compile, TensorRT) con las metricas ya publicadas de latencia y memoria.
- Despliegue en dispositivos con VRAM limitada: al necesitar menos de 1 GiB en fp16, cabe en GPUs de consumo y en entornos con presupuesto de memoria ajustado, incluidas tarjetas de gama media.
- Pipeline de vision embebido en aplicaciones de escritorio o edge: la carga del modelo tarda entre 1,34 y 2,22 s segun backend, y la primera llamada con `kernels` es de 0,05 s, adecuado para arranques frecuentes.
- Validacion de integridad en entornos regulados: el chequeo SHA-256 de los pesos y la paridad numerica documentada facilitan la trazabilidad en auditorias de modelos.

## Benchmarks y rendimiento

Clasificacion en ImageNet-1k val (5000 imagenes aleatorias), top-1 / top-5 en porcentaje:

| Variante | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `mobilenetv1_100.ra4_e3600_r224_in1k` | 76,44 / 92,02 | 76,46 / 92,08 | 76,48 / 92,04 | 76,38 / 92,02 | 76,50 / 92,12 |

Latencia y memoria (entrada 224x224, sintetica, RTX 5060 Ti 16 GB, sm_120):

| Configuracion | Tiempo (ms) | Memoria pico asignada / reservada (MiB) |
|---|---|---|
| Original fp32 | 2,19 | 58 / 74 |
| Original (fp16) | 2,96 | no disponible |
| Portable | 1,77 | 44 / 70 |
| Kernels | 0,382 | 43 / 72 |
| torch.compile | 1,21 | 77 / 90 |
| TensorRT fp16 | 0,176 | 77 / 106 (motor + torch) |

Aceleracion de `kernels`: 5,7x frente al original y 4,6x frente a `portable`. Carga y primera llamada: original 1,34 s / 1,50 s; portable 1,80 s / 0,35 s; kernels 2,22 s / 0,05 s. Preparacion de torch.compile: 4,59 s (primera llamada en frio); construccion de ONNX + engine TensorRT: 14,1 s.

## Requisitos de hardware

- VRAM estimada: menos de 1 GiB en fp16; memoria pico del asignador de torch de 43-44 MiB asignados y 70-72 MiB reservados en `portable` y `kernels`.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA reciente; las mediciones se realizaron en una RTX 5060 Ti 16 GB (sm_120). El backend `kernels` requiere un kernel precompilado para la arquitectura de la GPU, descargado desde `fastforks/kernels` en el primer uso.
- Cabe en GPU de consumo: si, incluidas tarjetas de gama media y baja con al menos ~1 GiB de VRAM; el modelo probado ocupa 0,0 GiB de pico asignado en fp16.
- Opciones de despliegue: libreria `fastforks` (`pip install fastforks`), backends `portable` y `kernels`; exportacion a ONNX y TensorRT documentada en las mediciones. vLLM, llama.cpp, Ollama y TGI no aplican a este modelo de clasificacion.
- Latencia y throughput: 0,176 ms por imagen con TensorRT fp16, 0,382 ms con `kernels` y 1,77 ms con `portable`; el throughput maximo no se documenta de forma explicita, pero a 0,382 ms por imagen el limite teorico supera las 2500 imagenes por segundo en un solo dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet-1k | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobileNetV1 (este repo, via timm) | no disponible | 224x224 | 76,50 % (kernels) | Apache-2.0 | Hugging Face (pesos en `timm`) |
| MobileNetV2 | no disponible en la informacion proporcionada | 224x224 | no disponible | Apache-2.0 (timm) | Hugging Face (timm) |
| MobileNetV3 | no disponible en la informacion proporcionada | 224x224 | no disponible | Apache-2.0 (timm) | Hugging Face (timm) |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada; la comparativa se limita a la familia MobileNet por categoria y licencia. Para alternativas fuera de esta familia (ResNet, EfficientNet, ViT) no hay datos disponibles en esta ficha.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es solo una model card; la inferencia depende de descargar los pesos desde `timm/mobilenetv1_100.ra4_e3600_r224_in1k` y de la disponibilidad de esa URL.
- El modelo solo reconoce las 1000 clases de ImageNet-1k; cualquier imagen fuera de ese vocabulario se asignara a la clase mas cercana, con riesgo de etiquetas erroneas.
- Entrada fija de 224x224 con redimensionado y recorte central: objetos pequenos o relaciones de aspecto extremas pueden perder informacion.
- Arquitectura de 2017: su precision (~76,5 % top-1) es inferior a la de clasificadores mas modernos; no es adecuada para tareas que exijan alta precision por clase.
- El backend `kernels` exige un kernel precompilado para la arquitectura de la GPU y un driver NVIDIA reciente; si no esta disponible lanza `BackendUnavailableError` y no hace fallback silencioso.
- La model card indica que el paquete es de uso en investigacion y que las cadenas de licencia del codigo original deben comprobarse antes de cualquier otro uso, aunque la licencia declarada es Apache-2.0 y el uso comercial figura como permitido.
- No se documentan sesgos especificos del modelo; al entrenarse sobre ImageNet-1k hereda los sesgos de anotacion y representacion de ese dataset.
- No se documentan limitaciones de idioma porque el modelo no procesa texto.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/mobilenetv1
- Pesos del autor (timm): https://huggingface.co/timm/mobilenetv1_100.ra4_e3600_r224_in1k
- Pesos en safetensors: https://huggingface.co/timm/mobilenetv1_100.ra4_e3600_r224_in1k/resolve/6e88b523abded44469eafcd52f7832d5e0300b1b/model.safetensors
- README de licencia del autor: https://huggingface.co/timm/mobilenetv1_100.ra4_e3600_r224_in1k/blob/6e88b523abded44469eafcd52f7832d5e0300b1b/README.md
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Codigo original (pytorch-image-models): https://github.com/huggingface/pytorch-image-models
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Definicion de la variante (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/mobilenetv1/card.toml
