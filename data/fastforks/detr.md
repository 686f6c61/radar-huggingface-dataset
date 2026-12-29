# fastforks/detr

## Resumen

DETR (Detection Transformer) es un modelo de deteccion de objetos end-to-end publicado originalmente por Facebook AI Research (Carion et al., 2020). A diferencia de los detectores clasicos basados en anchors y supresion de no-maximos (NMS), DETR formula la deteccion como un problema de prediccion de conjuntos: un backbone ResNet-50 o ResNet-101 extrae caracteristicas y un encoder-decoder transformer de 6+6 capas procesa 100 object queries para producir directamente cajas y clases. El repositorio `fastforks/detr` es una implementacion portada por el proyecto fastforks que no aloja los pesos, sino que descarga los checkpoints originales de los autores y los verifica mediante SHA-256.

El modelo resuelve deteccion de objetos e instancias sobre las 80 clases de COCO, devolviendo cajas, puntuaciones, etiquetas y, segun la variante, mascaras de instancia. Su relevancia actual reside en que fastforks ofrece backends optimizados (`portable` y `kernels`) que aceleran la inferencia hasta 10,7x respecto al codigo original en fp32 y reducen el uso de memoria pico, manteniendo una paridad numerica con el codigo de referencia (max |diff| <= 0,002 en CPU float32). Existen dos variantes: `detr-r50-coco@1` y `detr-r101-coco@1`, ambas con licencia Apache-2.0 y uso comercial permitido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (6+6 capas) con backbone ResNet-50 o ResNet-101 y 100 object queries |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada de cualquier H x W >= 32, con padding a multiplo de 32 |
| Tipos de cuantizacion | fp32, fp16 (soportado por los backends portable y kernels); TensorRT fp16 |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | `.pth` (checkpoints PyTorch originales de los autores, no alojados en el repo); exportacion a ONNX y TensorRT |

## Arquitectura y entrenamiento

DETR combina un backbone convolucional ResNet (50 o 101) con un transformer encoder-decoder de 6 capas cada uno. El backbone extrae un mapa de caracteristicas que se aplana y se pasa al encoder; el decoder recibe 100 object queries aprendidas y predice, mediante matching bipartito con la funcion de perdida hungariana, un conjunto de cajas normalizadas y logits de clase sin necesidad de NMS. La implementacion de fastforks expone `module()` como la red completa (logits de clase y cajas normalizadas) y ofrece dos backends: `portable` (PyTorch estandar) y `kernels` (kernels optimizados alojados en `fastforks/kernel-libs`).

El entrenamiento original se realizo sobre COCO 2017 (split train, anotaciones de instancia) durante 500 epochs, con el backbone ResNet inicializado desde un modelo de clasificacion ImageNet-1k (ILSVRC 2012) de torchvision. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de ajuste por preferencias, algo esperable en un modelo de vision. La innovacion principal del port es el rendimiento: en una RTX 5060 Ti 16 GB, `detr-r101-coco` pasa de 78,9 ms (original fp32) a 7,38 ms con el backend `kernels` a 800x1344, con memoria pico de 246 MiB asignados frente a 531 MiB del original.

## Capacidades

- Deteccion de objetos en imagenes RGB con las 80 clases de COCO.
- Prediccion de cajas delimitadoras normalizadas, etiquetas de clase y puntuaciones de confianza.
- Segmentacion de instancias (mencionada en la model card y en los tags; la salida incluye mascaras de instancia).
- Inferencia end-to-end sin NMS ni post-procesado de anchors.
- Procesamiento de imagenes de cualquier resolucion H x W >= 32 (con padding a multiplo de 32); probado hasta 3000x4000 (12 MP).
- Ejecucion en fp32 y fp16, con backends `portable` y `kernels`, y exportacion a ONNX y TensorRT.
- No dispone de capacidades de generacion de texto, razonamiento, codigo ni tool calling.

## Casos de uso

- **Moderacion de contenido visual**: el modelo clasifica objetos en imagenes de usuario con las 80 clases de COCO; su ejecucion en 5-20 ms por imagen en GPU consumer permite filtrar flujos de subida en tiempo real.
- **Analisis de imagenes de alta resolucion**: al soportar entradas de hasta 3000x4000 con 0,6 GiB de memoria pico, es adecuado para inspeccion de imagenes satelitales, aereas o fotografias de vigilancia donde los objetos pequenos requieren resolucion completa.
- **Automatizacion de inventario y retail**: la deteccion de las clases de COCO (personas, vehiculos, productos cotidianos) permite contar y localizar elementos en estanterias o almacenes sin necesidad de entrenamiento adicional.
- **Preprocesado para pipelines de vision**: el modelo sirve como etapa de region proposal para sistemas posteriores (OCR, reconocimiento facial, clasificacion fina) gracias a la salida de cajas y puntuaciones.
- **Conduccion autonoma y robotica (prototipado)**: la deteccion de peatones, vehiculos y senales de trafico a baja latencia (menos de 10 ms con `kernels`) lo hace util para pruebas de percepcion en vehiculos o robots con GPU embebida.
- **Segmentacion de instancias en imagenes medicas o industriales**: la variante con mascaras permite aislar instancias individuales en escenas con multiples objetos solapados, util para conteo celular o inspeccion de defectos.
- **Despliegue en produccion con TensorRT**: la exportacion a TensorRT fp16 (4,40 ms en `detr-r50-coco` a 800x1344) permite integrar el modelo en servicios de inferencia de baja latencia sobre GPUs NVIDIA.

## Benchmarks y rendimiento

Precision en COCO val2017 (cada 10a imagen), box mAP con pycocotools COCOeval (top 100 detecciones):

| Variante | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `detr-r50-coco` | 43,59 | 43,53 | 43,59 | 43,56 | 43,62 |
| `detr-r101-coco` | 44,04 | 44,00 | 44,11 | 44,05 | 44,05 |

Rendimiento y memoria (RTX 5060 Ti 16 GB, sm_120, entrada 800x1344):

| Modelo | Original fp32 | Original | Portable | Kernels | Memoria pico (MiB) original / portable / kernels |
|---|---|---|---|---|---|
| `detr-r101-coco` | 78,9 ms | 80,8 ms | 18,4 ms | 7,38 ms | 531 / 307 / 246 |
| `detr-r50-coco` | 55,5 ms | 62,0 ms | 12,1 ms | 5,18 ms | 459 / 270 / 210 |

Rendimiento a resoluciones fijas (tiempo ms / memoria asignada / reservada MiB):

| Modelo | Modo | 480x640 | 720x1280 | 1080x1920 | 3000x4000 |
|---|---|---|---|---|---|
| `detr-r101-coco` | portable | 14,4 / 278 / 332 | 17,6 / 307 / 356 | 18,3 / 320 / 416 | 23,8 / 636 / 676 |
| `detr-r101-coco` | kernels | 10,5 / 228 / 278 | 13,0 / 248 / 294 | 13,3 / 262 / 354 | 19,8 / 637 / 678 |
| `detr-r50-coco` | portable | 9,5 / 241 / 296 | 11,6 / 270 / 320 | 12,2 / 283 / 380 | 18,7 / 599 / 640 |
| `detr-r50-coco` | kernels | 7,7 / 191 / 240 | 8,9 / 211 / 256 | 9,8 / 225 / 316 | 16,7 / 600 / 640 |

Aceleracion con `torch.compile` y TensorRT (800x1344, fp16): `detr-r101-coco` alcanza 14,7 ms con compile y 6,60 ms con TensorRT; `detr-r50-coco` alcanza 9,27 ms con compile y 4,40 ms con TensorRT. Los tiempos de preparacion son de 17,7-21,7 s para compile y 33,4-35,0 s para la construccion de ONNX + engine.

## Requisitos de hardware

- VRAM estimada: unos 200-350 MiB asignados en fp16 con los backends portable o kernels para resoluciones hasta 1080p; hasta unos 640 MiB en imagenes de 12 MP (3000x4000), segun las mediciones en RTX 5060 Ti.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y sm_120 (las mediciones se hicieron en RTX 5060 Ti 16 GB); el modelo cabe holgadamente en GPUs consumer como RTX 3060, RTX 4060, RTX 4090 o RTX 5060 Ti.
- Cabe en GPU consumer: si, sin problema, incluso en tarjetas con 4-8 GB de VRAM para resoluciones tipicas.
- Opciones de despliegue: fastforks con backends `portable` y `kernels`; exportacion a ONNX y TensorRT; `torch.compile`. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a un modelo de vision).
- Latencia y throughput: entre 5,18 y 18,4 ms por imagen a 800x1344 en RTX 5060 Ti (4,40 ms con TensorRT en `detr-r50-coco`); hasta 23,8 ms en imagenes de 12 MP. La carga del modelo tarda entre 0,31 y 2,55 s segun backend y variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/detr` (r50/r101) | no disponible | cualquier H x W >= 32 (probado hasta 3000x4000) | box mAP 43,59-44,11 en COCO val2017; 5-18 ms por imagen en RTX 5060 Ti | Apache-2.0 | Hugging Face (card) + pesos en dl.fbaipublicfiles.com |
| DETR original (facebookresearch) | no disponible | igual que fastforks (mismo checkpoint) | box mAP 43,59-44,04; 78,9 ms en fp32 | Apache-2.0 | GitHub facebookresearch/detr |
| Otros detectores YOLO/SSD | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con detectores como YOLO no se puede completar con los datos proporcionados; no se han incluido metricas ni especificaciones de alternativas.

## Limitaciones y advertencias

- El repositorio `fastforks/detr` es solo la model card: no aloja los pesos. La inferencia requiere descargar los checkpoints de los enlaces de los autores y verificar su SHA-256.
- La model card cita que el codigo original es un paquete de uso de investigacion y recomienda comprobar las condiciones de licencia antes de cualquier otro uso; aunque el codigo y los pesos figuran como Apache-2.0, conviene revisar el archivo `LICENSE` del repositorio original.
- DETR es un modelo de vision: no procesa texto ni lenguajes naturales, por lo que no tiene cobertura multilingue ni capacidades de generacion.
- Al tratarse de un detector entrenado exclusivamente en COCO 2017, su vocabulario se limita a 80 clases y puede degradarse en dominios fuera de distribucion (imagenes medicas, satelitales, industriales).
- La precision reportada se midio sobre cada 10a imagen de COCO val2017, no sobre el conjunto completo, lo que introduce un margen de variacion respecto a las cifras oficiales.
- La paridad numerica con el codigo original se verifico en CPU float32 (max |diff| <= 0,002); en fp16 la model card no detalla el margen de error.
- El uso de TensorRT y `torch.compile` requiere tiempos de compilacion de 17-35 s, lo que puede penalizar entornos con arranques frecuentes.
- Riesgo de sesgos y alucinaciones: no se documentan evaluaciones de sesgo ni de robustez frente a imagenes adversariales en la informacion disponible.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/detr
- Repositorio de codigo fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Codigo original de DETR (commit 29901c51d7fe): https://github.com/facebookresearch/detr
- Licencia del codigo original: https://github.com/facebookresearch/detr/blob/29901c51d7fe8712168b8d0d64351170bc0f83e0/README.md
- Pesos `detr-r101-coco`: https://dl.fbaipublicfiles.com/detr/detr-r101-2c7b67e5.pth
- Pesos `detr-r50-coco`: https://dl.fbaipublicfiles.com/detr/detr-r50-e632da11.pth
- Datos de benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Archivo card.toml con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/detection/models/detr/card.toml
