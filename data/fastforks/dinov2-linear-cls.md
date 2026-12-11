# fastforks/dinov2-linear-cls

## Resumen

DINOv2 linear (fastforks) es un clasificador de imagenes derivado de DINOv2 ViT-L/14, el modelo de representaciones visuales auto-supervisado publicado por Meta AI (Oquab et al., 2023). En concreto, este repositorio empaqueta el backbone ViT-L/14 de DINOv2 junto con la cabeza lineal oficial de clasificacion sobre ImageNet-1k, aplicada sobre la concatenacion del token de clase y la media de los tokens de parche. El resultado es un clasificador de 300 clases (ImageNet-1k) que hereda las representaciones visuales de proposito general de DINOv2.

El modelo no aporta pesos propios: el repositorio `fastforks/dinov2-linear-cls` es unicamente una model card. La libreria fastforks descarga los pesos originales desde los repositorios de timm y de Meta, y los verifica contra hashes SHA-256 registrados. Se trata, por tanto, de una integracion de inferencia optimizada (backends `portable` y `kernels`) sobre el checkpoint original, no de un modelo nuevo entrenado por fastforks.

Su relevancia practica esta en el rendimiento de inferencia: sobre una RTX 5060 Ti 16 GB, el backend `portable` en fp16 ejecuta una imagen de 224x224 en 5,43 ms (frente a 22,4 ms del codigo original en fp32), con 623 MiB de memoria pico asignada. El backend `kernels` baja a 4,95 ms. La precision se mantiene practicamente identica al original (86,68 % top-1 en una muestra de 5000 imagenes de ImageNet-1k val).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/14) DINOv2 + cabeza lineal de clasificacion |
| Parametros totales | no disponible (ViT-L/14, aproximadamente 300 M en el backbone, dato no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija de imagen 224x224) |
| Tipos de cuantizacion | fp32 y fp16 (soportados en los backends portable y kernels) |
| Idiomas soportados | no aplica (clasificacion de imagenes, sin salida de texto) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | safetensors (backbone, via timm) y .pth (cabeza lineal, via Meta) |

## Arquitectura y entrenamiento

El backbone es un Vision Transformer ViT-L/14 de DINOv2, entrenado de forma auto-supervisada por Meta AI sobre el conjunto LVD-142M (imagenes web curadas, no liberado publicamente). La cabeza de clasificacion es la cabeza lineal oficial de DINOv2, entrenada sobre ImageNet-1k (ILSVRC 2012) y aplicada sobre la concatenacion del token de clase `[CLS]` con la media de los tokens de parche. La entrada es fija: imagen RGB redimensionada con lado corto 256 y recorte central a 224x224.

La innovacion de este repositorio no esta en el entrenamiento (que es el original de DINOv2), sino en la capa de inferencia de fastforks: kernels CUDA propios (`cudnn_hacc`, `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3`) que aceleran la ejecucion, un backend `portable` en PyTorch y verificacion de paridad numerica contra el codigo original fijado a un commit concreto. La paridad reportada es max |diff| <= 0,002 en CPU fp32 y mean |diff| <= 0,02 (p99 <= 0,08) en GPU fp16 sobre los logits de salida.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k, con salida de logits.
- Extraccion de representaciones visuales de proposito general (el backbone DINOv2 es reutilizable para tareas downstream como deteccion, segmentacion o recuperacion, aunque este repositorio solo expone la cabeza de clasificacion).
- Inferencia en GPU con backends `portable` (PyTorch) y `kernels` (kernels CUDA propios), con seleccion automatica via `mode="auto"`.
- Soporte de fp16 y fp32; verificacion de paridad numerica frente al codigo original.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un clasificador de vision puro.
- No tiene capacidades multilingues ni de audio.

## Casos de uso

- Moderacion de contenido visual: clasificar imagenes entrantes en categorias de ImageNet como paso previo a filtros mas especificos, aprovechando la latencia de 5,43 ms por imagen en `portable` para procesar lotes grandes.
- Etiquetado automatico de catalogos de producto: usar las 1000 clases de ImageNet como taxonomia aproximada para pre-etiquetar imagenes de e-commerce antes de una revision humana.
- Preprocesado en pipelines de vision: emplear el backbone DINOv2 como extractor de features congelado para tareas downstream (deteccion, segmentacion, recuperacion por similitud), ya que las representaciones son de proposito general.
- Filtrado rapido en datasets: clasificar muestras de un dataset de imagenes para detectar clases dominantes o anomalias antes del entrenamiento de un modelo propio.
- Despliegue en edge con GPU consumer: el modelo cabe en una RTX 5060 Ti 16 GB con 623 MiB de memoria pico en `portable`, lo que permite ejecutarlo en estaciones de trabajo modestas o servidores de inferencia de bajo coste.
- Benchmarking de infraestructura: usar el modelo como carga de referencia para medir throughput y latencia de GPUs o backends de inferencia, dado que el repositorio publica tiempos comparativos entre `portable`, `kernels`, `torch.compile` y TensorRT.

## Benchmarks y rendimiento

Precision en ImageNet-1k val (5000 imagenes aleatorias, top-1 / top-5 %):

| Variante | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| dinov2_vitl14_lc | 86,68 / 97,78 | 86,62 / 97,78 | 86,68 / 97,80 | 86,74 / 97,82 | 86,74 / 97,78 |

Rendimiento de inferencia (RTX 5060 Ti 16 GB, sm_120, entrada 224x224):

| Metrica | Original fp32 | Original | Portable | Kernels | torch.compile | TensorRT fp16 |
|---|---|---|---|---|---|---|
| Tiempo (ms) | 22,4 | 10,8 | 5,43 | 4,95 | 5,09 | 4,22 |
| Memoria pico asignada (MiB) | 1782 | no disponible | 623 | 623 | 660 | 1233 |

Tiempos de arranque y primera llamada:

| Metrica | Original | Portable | Kernels |
|---|---|---|---|
| Carga (s) | 5,80 | 3,34 | 3,94 |
| Primera llamada (s) | 0,32 | 0,02 | 0,10 |

## Requisitos de hardware

- VRAM estimada: 623 MiB de memoria pico asignada en fp16 con el backend `portable` o `kernels` (1228 MiB reservada en `portable`, 672 MiB en `kernels`). En fp32 el original consume 1782 MiB asignados.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA reciente; los benchmarks se hicieron en una RTX 5060 Ti 16 GB (sm_120). Para el backend `kernels` se requiere un kernel precompilado para la arquitectura de la GPU, descargado desde `fastforks/kernels`.
- Cabe en GPU consumer: si, con amplio margen (menos de 1 GiB en fp16). Cualquier GPU consumer con al menos 2 GB de VRAM libre deberia poder ejecutarlo.
- Opciones de despliegue: libreria fastforks (`pip install fastforks`) con backends `portable` y `kernels`; tambien es posible usar el checkpoint original via timm o el codigo de Meta. El repositorio menciona soporte de `torch.compile` y exportacion a TensorRT/ONNX.
- Latencia y throughput: 5,43 ms/imagen en `portable` y 4,95 ms/imagen en `kernels` (fp16, 224x224). TensorRT fp16 alcanza 4,22 ms/imagen, aunque con mayor coste de preparacion (38,2 s de build del engine) y mayor memoria pico (1233 MiB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv2 linear (fastforks) | ViT-L/14 (aprox. 300 M, no confirmado) | 224x224 fijo | 86,68 % (muestra 5000) | Apache-2.0 | Hugging Face (card) + pesos via timm/Meta |
| DINOv2 ViT-L/14 (original, timm) | ViT-L/14 | 224x224 fijo | 86,68 % (misma muestra) | Apache-2.0 | Hugging Face (timm) |
| Otros clasificadores ImageNet de la familia ViT-L | no disponible | 224x224 | no disponible | no disponible | no disponible |

La comparativa directa con alternativas de la misma categoria (por ejemplo, ViT-L/16 supervisado o ConvNeXt-L) no esta disponible en la informacion proporcionada; no se aportan numeros para evitar datos no verificados.

## Limitaciones y advertencias

- El repositorio no contiene pesos: depende de la descarga de los checkpoints originales de timm y Meta, y de la verificacion de hashes SHA-256. Si esos enlaces cambian o caen, la carga puede fallar.
- La salida esta restringida a las 1000 clases de ImageNet-1k; no es un modelo de vision general ni de captioning.
- La entrada es fija a 224x224 (redimensionado con lado corto 256 y recorte central); no admite resoluciones arbitrarias sin perder paridad con el original.
- El backend `kernels` requiere un kernel precompilado para la arquitectura de GPU concreta y un driver NVIDIA reciente; si no existe, lanza `BackendUnavailableError` sin fallback silencioso.
- La licencia es Apache-2.0 para codigo y pesos, pero la model card advierte que el paquete es de "research-use" y recomienda revisar las cadenas de licencia originales antes de cualquier otro uso.
- Los datos de entrenamiento (LVD-142M) no estan liberados, por lo que no es posible auditar la composicion del dataset ni los sesgos derivados de las imagenes web utilizadas.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si hay riesgo de clasificaciones erroneas en clases ambiguas o fuera de distribucion.
- El modelo tiene solo 9 descargas y 0 likes en Hugging Face, lo que sugiere poca validacion por parte de la comunidad; conviene verificar la paridad numerica en el propio hardware antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/dinov2-linear-cls
- Repositorio de codigo fastforks: https://github.com/kleinicke/fastforks
- Kernels backend: https://huggingface.co/fastforks/kernels
- Pesos del backbone (timm): https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m
- Cabeza lineal original (Meta): https://dl.fbaipublicfiles.com/dinov2/dinov2_vitl14/dinov2_vitl14_linear_head.pth
- Codigo original (pytorch-image-models, commit 0df212b369a5): https://github.com/huggingface/pytorch-image-models
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Paper de DINOv2 (Oquab et al., 2023): no disponible enlace directo en la informacion proporcionada
