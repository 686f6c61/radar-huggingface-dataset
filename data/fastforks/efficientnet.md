# fastforks/efficientnet

## Resumen

`fastforks/efficientnet` es una tarjeta de modelo (model card) que describe y verifica las variantes de EfficientNet distribuidas por el proyecto `fastforks`. No aloja pesos propios: los descarga de los enlaces oficiales de `download.pytorch.org` y los comprueba con un SHA-256 registrado en `card.toml`. EfficientNet, propuesto por Tan y Le en 2019, es una familia de redes convolucionales MBConv con módulos *squeeze-excite*, escaladas de forma compuesta (profundidad, anchura y resolución).

La tarea es clasificación de imágenes: recibe una imagen RGB y devuelve logits sobre las 1000 clases de ImageNet-1k. El repositorio expone dos variantes estables, `efficientnet_b0.tv_in1k@1` (entrada fija de 224x224) y `efficientnet_b4.tv_in1k@1` (entrada fija de 380x380), con dos backends de ejecución: `portable` y `kernels`.

Es relevante ahora por su enfoque de rendimiento en GPU: el backend `kernels` reduce el tiempo de inferencia a 0,639 ms para B0 y 1,47 ms para B4 en una RTX 5060 Ti (16 GB), con hasta 8,8x y 7,6x de aceleración frente al código original en formato fp32. La licencia del código es BSD-3-Clause y la tarjeta estima uso comercial permitido, aunque la licencia de los pesos no está declarada de forma separada por los autores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional EfficientNet (MBConv con squeeze-excite, escalado compuesto) |
| Parametros totales | no disponible (no se indican en la informacion proporcionada) |
| Parametros activos | no aplica: no es MoE |
| Longitud de contexto | no aplica: entrada fija por variante (B0 224x224, B4 380x380); no es un transformer de contexto |
| Tipos de cuantizacion | no disponible; se mencionan ejecuciones en fp32 y fp16 |
| Idiomas soportados | no disponible (modelo de vision; no se listan idiomas) |
| Licencia | Código: BSD-3-Clause; licencia de pesos no declarada por los autores (la tarjeta asume BSD-3-Clause y registra "commercial use: yes") |
| Formato de pesos | PyTorch (`.pth`); pesos remotos, no alojados en el repo |
| Tarea | image-classification (ImageNet-1k, 1000 clases) |
| Salida | `logits` de 1000 clases |
| Backends | `portable`, `kernels`; también se reportan `torch.compile` y TensorRT (fp16) |
| Librería | fastforks |
| Variantes | `efficientnet_b0.tv_in1k@1` (224x224, short side 256 + centre crop); `efficientnet_b4.tv_in1k@1` (380x380, short side 384 + centre crop) |
| SHA-256 (prefijo 12 hex) | B0: `7f5810bc96de`; B4: `23ab8bcd5bdb` |

## Arquitectura y entrenamiento

Arquitectura EfficientNet de Tan y Le (2019): bloques MBConv (Mobile Inverted Bottleneck) con conexiones residuales y módulos de atención *squeeze-excite*, escalados de forma compuesta. El repositorio no añade capas: verifica la paridad numérica con el código original de `pytorch/vision` en el commit `1f1a920d685d`. La implementación original es la de TorchVision; esta tarjeta referencia dos checkpoints (`efficientnet_b0_rwightman-7f5810bc.pth` y `efficientnet_b4_rwightman-23ab8bcd.pth`) con SHA-256 truncado a 12 dígitos hexadecimales y deducción de que provienen del port para TorchVision.

Datos de entrenamiento: ImageNet-1k (ILSVRC 2012 classification). No se indica el número de tokens (no aplica; no es un LM) ni detalles de composición del dataset más allá del uso de ImageNet-1k. No se documentan técnicas de RLHF, DPO ni ajuste por retroalimentación. La innovación destacable del repo es de inferencia: kernels propios que aceleran la ejecución (0,639 ms en B0 frente a 7,91 ms del código original en fp32; 1,47 ms en B4 frente a 15,7 ms) y verifican paridad: en GPU fp16, mean |diff| <= 0,02 y p99 <= 0,08 en logits; en CPU fp32, max |diff| <= 0,002.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k; salida en forma de logits.
- Dos variantes de tamaño: B0 (224x224) y B4 (380x380), con mayor resolución y por tanto más precisión en B4.
- Ejecución acelerada en GPU con backends `portable` y `kernels`; opciones de `torch.compile` y TensorRT (fp16).
- Carga y ejecución verificada frente al código original de TorchVision.
- No soporta tool calling, function calling ni razonamiento agente: es un clasificador de vision.
- Capacidades multilingües: no aplica / no disponibles.
- No dispone de modo *thinking*, vision generativa ni audio: solo clasificación.

## Casos de uso

- Clasificación de imágenes en produccion: usar `efficientnet_b0.tv_in1k` con el backend `kernels` (0,639 ms por imagen en RTX 5060 Ti, 48 MiB de memoria asignada) para etiquetar lotes de imagenes en pipelines de moderacion o indexado.
- Deteccion de contenido y filtrado automatico: integrar B4 (84,02 % top-1 en ImageNet-1k, 380x380) en un servicio que revise fotos subidas por usuarios, aprovechando su mayor resolucion para objetos pequenos.
- Clasificacion en el borde con TensorRT: exportar a TensorRT fp16 (0,536 ms en B0) y desplegar en equipos con GPU consumer o embebida para inspeccion de producto.
- Búsqueda visual y etiquetado de catalogos: usar los logits como features de clasificacion rapida para categorizar inventario en comercio electronico sin reentrenar.
- Investigacion en vision: cargar los pesos originales con el SHA-256 verificado para reproducir resultados de ImageNet-1k y comparar baselines de MBConv frente a ViT.
- Control de calidad industrial: clasificar imagenes de camaras en tiempo real con B0 (0,639 ms en kernels) para detectar defectos o categorias de piezas; B4 si hace falta mayor resolucion.
- Prototipado rapido en Python: `from fastforks import classification; model = classification.load("efficientnet_b0.tv_in1k")` para obtener top-5 clases en unas pocas lineas con paridad numerica frente a TorchVision.
- Benchmark de infraestructura: usar los datos de velocidad y memoria del repo como referencia de latencia y consumo para comparar backends (`portable` vs `kernels` vs TensorRT) en una RTX 5060 Ti.

## Benchmarks y rendimiento

Precision en ImageNet-1k (5000 imagenes aleatorias de validacion, top-1 / top-5 %):

| Variante | Original fp32 | Original fp16 | portable | portable fp32 | kernels |
|---|---|---|---|---|---|
| `efficientnet_b0.tv_in1k` | 78,62 / 93,86 | 78,62 / 93,86 | 78,60 / 93,86 | 78,56 / 93,86 | 78,56 / 93,88 |
| `efficientnet_b4.tv_in1k` | 84,04 / 96,82 | 84,02 / 96,86 | 84,02 / 96,86 | 84,00 / 96,84 | 84,02 / 96,86 |

Velocidad y memoria (sintetico, 224x224, RTX 5060 Ti 16 GB, sm_120):

| Modelo | original fp32 (ms) | original (ms) | portable (ms) | kernels (ms) | aceleracion kernels vs original | vs portable |
|---|---|---|---|---|---|---|
| `efficientnet_b0.tv_in1k` | 5,64 | 7,91 | 1,12 | 0,639 | 8,8x | 1,8x |
| `efficientnet_b4.tv_in1k` | 11,1 | 15,7 | 3,14 | 1,47 | 7,6x | 2,1x |

Memoria pico (MiB asignada / reservada): B0 — original 64/84, portable 76/98, kernels 48/78; B4 — original 147/174, portable 106/154, kernels 90/138.

Arranque y primera llamada (s): B0 — carga 1,25 (original) / 0,81 (portable) / 0,91 (kernels), primera llamada 2,86 / 0,56 / 0,07; B4 — carga 0,41 / 1,02 / 1,14, primera llamada 1,72 / 0,78 / 0,05.

`torch.compile` y TensorRT (B0, 224x224): portable 1,12 ms, compile 2,88 ms, TensorRT 0,536 ms, kernels 0,639 ms; preparacion: compile 9,12 s, ONNX + engine 25,8 s. B4: portable 3,14 ms, compile 5,39 ms, TensorRT 1,63 ms, kernels 1,47 ms; preparacion 13,8 s y 34,9 s.

Paridad con el codigo original: CPU float32, max |diff| <= 0,002; GPU float16 (portable y kernels), mean |diff| <= 0,02 y p99 <= 0,08.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguage en la informacion disponible: es un modelo de clasificacion de imagenes.

## Requisitos de hardware

- VRAM: minima; pruebas en RTX 5060 Ti 16 GB con pico asignado de 48 MiB (B0 kernels), 76 MiB (B0 portable), 90 MiB (B4 kernels), 106 MiB (B4 portable). TensorRT en B4 llego a 157/200 MiB (engine + torch).
- GPU recomendadas: cualquier GPU NVIDIA con CUDA; el repo probó una RTX 5060 Ti 16 GB (sm_120). No hay datos de A100/H100 en la informacion proporcionada.
- Cabe en GPU consumer: si, con margen amplio; cualquier GPU con unos cientos de MiB de VRAM es suficiente.
- Opciones de despliegue: libreria `fastforks` (backends `portable` y `kernels`), codigo original de PyTorch/TorchVision, `torch.compile` y TensorRT (via ONNX). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a clasificacion de imagenes).
- Latencia: 0,639 ms (B0 kernels) y 1,47 ms (B4 kernels) sinteticos en 224x224; TensorRT fp16 0,536 ms (B0) y 1,63 ms (B4). Throughput no reportado de forma explicita, pero se deduce alto al ser latencias sub-milisegundo.
- Memoria: pico de allocator en decenas de MiB; no requiere cuantizacion para caber.

## Comparativa con modelos similares

| Modelo | Variante/tamano | Entrada | Top-1 ImageNet-1k | Top-5 | Backends | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| `fastforks/efficientnet` B0 | EfficientNet-B0 | 224x224 | 78,56-78,62 % | 93,86-93,88 % | portable, kernels, TensorRT | BSD-3-Clause (codigo); pesos asumidos | Hugging Face (tarjeta) + pesos en download.pytorch.org |
| `fastforks/efficientnet` B4 | EfficientNet-B4 | 380x380 | 84,00-84,04 % | 96,82-96,86 % | portable, kernels, TensorRT | BSD-3-Clause (codigo); pesos asumidos | Hugging Face (tarjeta) + pesos en download.pytorch.org |
| TorchVision EfficientNet | B0/B4 (referencia original) | 224x224 / 380x380 | 78,62 / 84,04 % (fp32) | 93,86 / 96,82 % | PyTorch nativo | BSD-3-Clause | github.com/pytorch/vision |

No se proporcionan datos de otros modelos comparables (ResNet, ConvNeXt, ViT) en la informacion disponible; la comparativa anterior se limita a las variantes y a la implementacion de referencia de TorchVision.

## Limitaciones y advertencias

- Licencia: el codigo es BSD-3-Clause, pero los autores no declaran una licencia separada para los pesos; la tarjeta asume BSD-3-Clause y marca "commercial use: yes". Verificar antes de uso comercial.
- El repositorio no cotiene pesos: depende de enlaces externos (`download.pytorch.org`) y de comprobar el SHA-256; si cambian los archivos remotos, la verificacion fallara.
- Entrada fija: B0 requiere 224x224 (resize short side 256 + centre crop) y B4 380x380 (short side 384); no admite resoluciones arbitrarias sin adaptar el pipeline.
- Solo clasificacion de imagenes RGB: no deteccion, no segmentacion, no generacion, no texto.
- Riesgo de alucinacion en sentido de clasificacion erronea: el modelo siempre asigna una de 1000 clases con logits, incluso ante imagenes fuera de dominio o de baja calidad; no hay abstención.
- Idiomas: no aplica; no hay soporte textual ni multilingüe.
- Sesgos: no se documentan en la informacion proporcionada; los sesgos de ImageNet-1k (desequilibrios de clases y anotaciones) son el unico riesgo conocido implícito.
- Rendimiento medido en una sola GPU (RTX 5060 Ti 16 GB, sm_120); los tiempos pueden variar en otras arquitecturas.
- fp16 puede no ser soportado o producir valores no finitos en algunas configuraciones; el repo indica fallback a fp32.
- La tarjeta es un contenedor de metadatos: la api de `fastforks` y las versiones fijadas (torch 2.14.1+cu130, fastforks 939adfe8) determinan la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/efficientnet
- Codigo fastforks: https://github.com/kleinicke/fastforks
- `card.toml` con hashes SHA-256 completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/efficientnet/card.toml
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Codigo original (pytorch/vision, commit 1f1a920d685d): https://github.com/pytorch/vision
- Licencia original: https://github.com/pytorch/vision/blob/1f1a920d685d46dfbe187934b785b7ecb7a182f2/LICENSE
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Pesos B0: https://download.pytorch.org/models/efficientnet_b0_rwightman-7f5810bc.pth
- Pesos B4: https://download.pytorch.org/models/efficientnet_b4_rwightman-23ab8bcd.pth
- Paper original EfficientNet (Tan y Le, 2019): no disponible en la informacion proporcionada (solo la cita "Tan and Le 2019").
