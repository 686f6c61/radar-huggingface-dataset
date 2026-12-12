# fastforks/densenet

## Resumen

DenseNet es una arquitectura de red neuronal convolucional presentada originalmente por Huang et al. en 2016, caracterizada por bloques densamente conectados en los que cada capa recibe como entrada las salidas de todas las capas anteriores del mismo bloque. Este repositorio concreto, publicado por el proyecto fastforks, no contiene pesos propios: es una model card que actúa como manifiesto de una variante concreta de DenseNet-121 preentrenada en ImageNet-1k (identificador `densenet121.tv_in1k`), cuyos pesos originales se descargan desde los enlaces oficiales de torchvision y se verifican contra un hash SHA-256.

El valor anadido de fastforks no esta en el modelo en si, sino en la capa de ejecucion que lo envuelve: ofrece backends `portable` y `kernels` (kernels CUDA propios) que aceleran la inferencia respecto al codigo original de PyTorch, manteniendo paridad numerica con el mismo checkpoint. Segun las mediciones del autor, el backend `kernels` reduce el tiempo de inferencia a 1,29 ms por imagen de 224x224 frente a los 10,7 ms del codigo original en fp32, con una precision top-1 de 75,74 % en una muestra de 5000 imagenes de validacion de ImageNet-1k.

Es relevante para desarrolladores que necesitan clasificacion de imagenes de baja latencia en produccion y quieren un envoltorio reproducible con verificacion de integridad de pesos, benchmarks publicados y seleccion automatica de backend. No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet (red convolucional con bloques densamente conectados) |
| Parametros totales | no disponible (variante DenseNet-121; el numero exacto no se indica en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de imagen 224x224) |
| Tipos de cuantizacion | no disponible (se documentan ejecuciones en fp32 y fp16; no se mencionan cuantizaciones enteras) |
| Idiomas soportados | no disponible (no aplica; salida de 1000 clases de ImageNet-1k en ingles) |
| Licencia | codigo BSD-3-Clause; pesos sin licencia separada declarada por los autores (la model card indica "see-model-card") |
| Formato de pesos | `.pth` (checkpoint PyTorch alojado en download.pytorch.org, no en este repo) |

## Arquitectura y entrenamiento

DenseNet-121 es una CNN con cuatro bloques densos en los que cada capa concatena las activaciones de todas las capas previas del bloque, lo que favorece la reutilizacion de caracteristicas, reduce el numero de parametros frente a ResNet de profundidad comparable y mitiga el problema de desvanecimiento del gradiente. La variante `tv_in1k` corresponde al checkpoint preentrenado de torchvision sobre ImageNet-1k (ILSVRC 2012), con entrada fija de 224x224 obtenida redimensionando el lado corto a 256 y aplicando un recorte central.

No se documenta en la informacion proporcionada el numero exacto de tokens ni la composicion del dataset mas alla de ImageNet-1k, ni si hubo etapas de ajuste fino adicionales. La innovacion tecnica destacable de este repositorio no esta en el entrenamiento sino en la inferencia: fastforks implementa kernels CUDA propios (`cudnn_hacc`, `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3`) que sustituyen las operaciones del grafo original, con verificacion de paridad numerica contra el codigo de referencia (diferencia maxima absoluta <= 0,002 en CPU fp32 y error medio <= 0,02 con p99 <= 0,08 en GPU fp16).

## Capacidades

- Clasificacion de imagenes RGB en 1000 clases de ImageNet-1k, con salida de logits y utilidad `top(k)` para obtener las k clases mas probables.
- Entrada de imagen unica con preprocesado fijo (resize de lado corto a 256 y recorte central a 224x224).
- Ejecucion en dos backends: `portable` (PyTorch estandar) y `kernels` (kernels CUDA propios), con seleccion automatica mediante `mode="auto"`.
- Compatibilidad con `torch.compile` y exportacion a TensorRT (documentada con tiempos de compilacion y construccion de motor).
- Verificacion de integridad de pesos mediante SHA-256 contra el manifiesto `card.toml`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generacion de texto, codigo, matematicas ni capacidades multilingues: es exclusivamente un clasificador de vision.

## Casos de uso

- Moderacion de contenido visual: clasificar imagenes subidas por usuarios en las 1000 categorias de ImageNet para enrutar casos sospechosos a revision humana, con latencia de 1,29 ms por imagen en el backend `kernels`.
- Etiquetado automatico de catalogos de producto: preclasificar fotos de inventario en categorias amplias antes de un modelo especializado, aprovechando que DenseNet-121 es ligero y cabe en GPU de consumo.
- Filtrado previo en pipelines de vision: actuar como primera etapa rapida que descarta imagenes irrelevantes antes de modelos mas costosos, gracias a su bajo consumo de memoria (53 MiB asignados en el backend `kernels`).
- Deteccion de deriva en datasets de produccion: ejecutar el clasificador sobre muestras periodicas y comparar la distribucion de clases predichas frente a una linea base para detectar cambios en los datos de entrada.
- Benchmarking de infraestructura: usar la variante como carga de trabajo de referencia para medir latencia y throughput de GPUs nuevas, ya que el repositorio publica tiempos comparativos entre backend portable, kernels, torch.compile y TensorRT.
- Prototipado de sistemas de vision en entornos con GPU consumer: validar una idea de producto con un modelo preentrenado y verificado antes de invertir en entrenamiento propio, con instalacion via `pip install fastforks`.
- Verificacion de integridad en cadena de suministro de modelos: comprobar que los pesos descargados coinciden con el hash SHA-256 publicado antes de desplegarlos en produccion.

## Benchmarks y rendimiento

Rendimiento de inferencia sobre una RTX 5060 Ti 16 GB (sm_120), imagen de 224x224, segun la model card:

| Backend | Tiempo (ms) | Aceleracion vs original | Memoria pico asignada / reservada (MiB) |
|---|---|---|---|
| Original fp32 | 10,7 | 1x | 80 / 102 |
| Original (fp16) | 13,6 | 0,79x | no disponible |
| Portable | 9,68 | 1,1x | 53 / 70 |
| Kernels | 1,29 | 8,3x | 53 / 92 |
| torch.compile | 5,49 | 1,95x | 89 / 112 |
| TensorRT (fp16) | 0,686 | 15,6x | 85 / 106 |

Precision en validacion de ImageNet-1k (5000 imagenes aleatorias, top-1 / top-5 en %):

| Variante de ejecucion | Top-1 | Top-5 |
|---|---|---|
| Original fp32 | 75,60 | 92,12 |
| Original fp16 | 75,58 | 92,14 |
| Portable | 75,64 | 92,14 |
| Portable fp32 | 75,66 | 92,16 |
| Kernels | 75,74 | 92,14 |

Tiempos de arranque y primera llamada:

| Backend | Carga (s) | Primera llamada (s) |
|---|---|---|
| Original | 1,22 | 0,56 |
| Portable | 1,71 | 0,17 |
| Kernels | 2,01 | 0,04 |

No se han publicado resultados de benchmarks frente a otros modelos de clasificacion (ResNet, EfficientNet, ViT) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 53 MiB de memoria pico asignada en el backend `kernels` y `portable` para una imagen de 224x224; 80 MiB en el codigo original fp32. Cabe holgadamente en cualquier GPU consumer actual.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA reciente. Las mediciones publicadas se hicieron en una RTX 5060 Ti 16 GB (sm_120). Para el backend `kernels` se requiere un kernel precompilado para la arquitectura de la GPU, descargado desde `fastforks/kernels` en el primer uso; si no existe, se lanza `BackendUnavailableError` sin fallback silencioso.
- GPU consumer: si, cabe en RTX 3060, RTX 4060, RTX 4090 y similares. No se documentan requisitos minimos de VRAM mas alla de los 53 MiB medidos.
- Opciones de despliegue: paquete `fastforks` (backends `portable` y `kernels`), `torch.compile`, exportacion a ONNX y TensorRT. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de vision.
- Latencia y throughput: 1,29 ms por imagen con `kernels`, 0,686 ms con TensorRT fp16, 5,49 ms con `torch.compile` y 9,68 ms con `portable`. El throughput maximo no se publica, pero a 1,29 ms por imagen el limite teorico ronda las 775 imagenes por segundo en una sola GPU.

## Comparativa con modelos similares

No se dispone de datos de comparacion con otros clasificadores (ResNet-50, EfficientNet-B0, ViT-B/16) en la informacion proporcionada. La unica comparacion documentada es contra el propio codigo original de PyTorch para el mismo checkpoint, recogida en la seccion de benchmarks.

| Modelo | Parametros | Entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenseNet-121 (fastforks) | no disponible | 224x224 | 75,74 % (muestra de 5000) | BSD-3-Clause (codigo) | Hugging Face + torchvision |
| ResNet-50 | no disponible | no disponible | no disponible | no disponible | no disponible |
| EfficientNet-B0 | no disponible | no disponible | no disponible | no disponible | no disponible |
| ViT-B/16 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un clasificador de vision, no un modelo de lenguaje: no genera texto, no razona, no soporta agentes ni tool calling. Cualquier uso fuera de clasificacion de imagenes en las 1000 clases de ImageNet-1k requiere ajuste fino.
- El repositorio no aloja pesos: depende de la disponibilidad de `download.pytorch.org` y de `huggingface.co/fastforks/kernels`. Si esos servicios caen, la carga falla.
- La licencia de los pesos no esta declarada de forma explicita por los autores originales; la model card asume BSD-3-Clause a partir del codigo. Conviene verificar antes de un uso comercial.
- El backend `kernels` requiere un kernel precompilado para la arquitectura de GPU concreta; en GPUs no cubiertas lanza error sin fallback, lo que puede romper despliegues en hardware nuevo.
- La precision reportada (75,74 % top-1) se midio sobre una muestra aleatoria de 5000 imagenes, no sobre el conjunto completo de validacion, por lo que puede diferir ligeramente del valor oficial.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si de clasificacion erronea: el modelo siempre devuelve una de las 1000 clases, incluso ante imagenes fuera de distribucion o de categorias no cubiertas por ImageNet.
- Sesgos conocidos: los derivados del dataset ImageNet-1k (desequilibrio de clases, sesgos geograficos y culturales en las imagenes), no documentados de forma especifica en la model card.
- La entrada es fija a 224x224; imagenes de otra resolucion o relacion de aspecto requieren el preprocesado documentado (resize de lado corto a 256 y recorte central), lo que puede perder informacion en imagenes muy panoramicas o muy verticales.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/densenet
- Repositorio de codigo fastforks: https://github.com/kleinicke/fastforks
- Manifiesto de la variante (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/densenet/card.toml
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Kernels CUDA precompilados: https://huggingface.co/fastforks/kernels
- Pesos originales DenseNet-121: https://download.pytorch.org/models/densenet121-a639ec97.pth
- Codigo original torchvision (commit fijado): https://github.com/pytorch/vision
- Licencia del codigo original: https://github.com/pytorch/vision/blob/1f1a920d685d46dfbe187934b785b7ecb7a182f2/LICENSE
