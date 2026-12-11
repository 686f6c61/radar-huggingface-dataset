# fastforks/regnet

## Resumen

RegNet (RegNetY) es una familia de redes neuronales convolucionales para clasificacion de imagenes presentada por Radosavovic et al. en 2020. Este repositorio de Hugging Face, publicado por el usuario `fastforks`, no aloja pesos propios: es una model card que describe el empaquetado del checkpoint oficial `regnety_160.tv2_in1k` (RegNetY-16GF entrenado en ImageNet-1k) dentro de la libreria `fastforks`, que descarga los pesos del autor original desde `download.pytorch.org` y los verifica mediante SHA-256.

El modelo resuelve la tarea de clasificacion de imagenes en 1000 clases de ImageNet-1k a partir de una unica imagen RGB de 224x224 pixeles, devolviendo logits. Su interes actual no reside en la arquitectura (que data de 2020) sino en la infraestructura de inferencia que lo rodea: `fastforks` ofrece backends `portable` y `kernels` (kernels CUDA propios) con mejoras de velocidad de hasta 6,5x frente al codigo original en fp32, ademas de comprobaciones de paridad numerica contra la implementacion de referencia de `pytorch/vision`.

La relevancia practica es acotada: se trata de un clasificador de imagenes "clasico" de tipo CNN, util como baseline o componente en pipelines de vision, no de un modelo generativo ni multimodal. El repositorio tiene 12 descargas y 0 likes en el momento de la consulta, y la model card esta generada automaticamente por la herramienta `fastforks-card`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetY (CNN con etapas residuales de convoluciones agrupadas y squeeze-excite) |
| Parametros totales | no disponible (la variante es RegNetY-16GF; el numero exacto de parametros no se indica en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 224x224) |
| Tipos de cuantizacion | no disponible (la model card solo menciona ejecucion en fp16 y fp32) |
| Idiomas soportados | no aplica (clasificacion de imagenes; etiquetas en ingles por ImageNet-1k) |
| Licencia | codigo BSD-3-Clause; los pesos no tienen licencia separada declarada por los autores (la model card indica "other" / "see-model-card") |
| Formato de pesos | `.pth` (PyTorch); no se ofrece safetensors ni GGUF |

## Arquitectura y entrenamiento

RegNetY es una CNN disenada mediante busqueda de arquitectura sobre un espacio de diseno parametrizado (ancho, profundidad, grupos de convolucion y factor de cuello de botella). La variante `regnety_160` emplea etapas residuales con convoluciones agrupadas y modulos squeeze-excite. La entrada es una imagen RGB redimensionada por el lado corto a 232 pixeles y recortada al centro a 224x224.

El entrenamiento se realizo sobre ImageNet-1k (ILSVRC 2012, clasificacion) segun la model card. No se detalla en la informacion proporcionada el numero de tokens (no aplica), la composicion exacta del dataset mas alla de ImageNet-1k, ni si hubo fases de ajuste fino adicionales. La innovacion tecnica destacable de este empaquetado no esta en el modelo sino en la infraestructura: backends `portable` y `kernels` con kernels CUDA propios (`cudnn_hacc`, `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3`), verificacion SHA-256 de los pesos descargados y comprobacion de paridad numerica contra el codigo original (error maximo absoluto <= 0,002 en CPU fp32; error medio <= 0,02 y p99 <= 0,08 en GPU fp16).

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1k; salida como logits.
- Entrada de una unica imagen RGB a resolucion fija 224x224 (redimensionado lado corto 232 + recorte central).
- Ejecucion en CPU (fp32) y GPU (fp16 por defecto) con backends `portable` y `kernels`.
- Seleccion automatica de backend (`mode="auto"`) segun mediciones registradas.
- API de conveniencia: `result.top(5)` devuelve las 5 clases mas probables.
- No soporta tool calling, agentes, razonamiento multi-paso, vision generativa, audio ni capacidades multilingues: es un clasificador discriminativo puro.
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Clasificacion de imagenes en produccion: el modelo devuelve logits de ImageNet-1k con 83,7 % top-1 en validacion; adecuado como componente de etiquetado automatico en pipelines de ingestion de imagenes.
- Baseline para investigacion en vision: sirve como referencia CNN clasica frente a modelos mas recientes (ViT, ConvNeXt) en experimentos comparativos, con la ventaja de un coste de inferencia bajo (1,87 ms por imagen con backend `kernels` en RTX 5060 Ti).
- Filtrado y moderacion de contenido visual: clasificacion rapida de categorias de ImageNet para descartar o enrutar imagenes antes de un modelo mas costoso.
- Preprocesado en sistemas de recuperacion de imagenes: generar etiquetas de clase que alimenten indices o busquedas por categoria.
- Despliegue en hardware consumer: con 0,3 GiB de memoria pico en fp16 cabe en GPUs de gama media; util para demos, prototipos y entornos con recursos limitados.
- Evaluacion de infraestructura de inferencia: el repositorio incluye mediciones comparativas de backend `portable`, `kernels`, `torch.compile` y TensorRT, por lo que sirve para validar stacks de aceleracion en GPUs nuevas (probado en sm_120, RTX 5060 Ti).
- Extraccion de caracteristicas (con matices): aunque la model card solo documenta la salida de logits, la red puede emplearse como extractor de caracteristicas, si bien esta capacidad no esta verificada en la informacion disponible.

## Benchmarks y rendimiento

Precision en ImageNet-1k val (5000 imagenes aleatorias, top-1 / top-5 %):

| Variante | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `regnety_160.tv2_in1k` | 83,62 / 96,56 | 83,62 / 96,54 | 83,64 / 96,64 | 83,62 / 96,64 | 83,70 / 96,64 |

Latencia y memoria (entrada 224x224, RTX 5060 Ti 16 GB, sm_120):

| Modelo | Tiempo original fp32 | Original | Portable | Kernels | Aceleracion kernels vs original | Memoria pico (MiB, alloc/reserved) original / portable / kernels |
|---|---|---|---|---|---|---|
| `regnety_160.tv2_in1k` | 12,1 ms | 12,2 ms | 8,08 ms | 1,87 ms | 6,5x vs original, 4,3x vs portable | 512/524 · 208/250 · 202/276 |

Comparativa con `torch.compile` y TensorRT:

| Modelo | Portable | Compile | TensorRT (fp16) | Kernels | Preparacion compile (cold) | ONNX + engine build | Memoria pico portable / compile / kernels / TensorRT |
|---|---|---|---|---|---|---|---|
| `regnety_160.tv2_in1k` | 8,08 ms | 5,42 ms | 1,78 ms | 1,87 ms | 8,01 s | 28,1 s | 208/250 · 236/290 · 202/276 · 364/420 MiB |

Arranque y primera llamada:

| Modelo | Carga original / portable / kernels | Primera llamada original / portable / kernels |
|---|---|---|
| `regnety_160.tv2_in1k` | 3,07 s / 2,94 s / 2,74 s | 0,48 s / 0,24 s / 0,05 s |

Paridad con el codigo original: CPU fp32 max |diff| <= 0,002; GPU fp16 (portable y kernels) media |diff| <= 0,02 y p99 <= 0,08 sobre los logits.

## Requisitos de hardware

- VRAM estimada: 0,3 GiB de memoria pico asignada en fp16 con backend portable en RTX 5060 Ti 16 GB (0,3 GiB reservada). Con TensorRT el pico conjunto (engine + torch) es de 364/420 MiB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA reciente; probado en RTX 5060 Ti 16 GB (sm_120). El backend `kernels` requiere un kernel precompilado para la arquitectura de la GPU y un driver NVIDIA reciente; si no existe, lanza `BackendUnavailableError` sin fallback silencioso.
- Cabe holgadamente en GPU consumer: 0,3 GiB en fp16 deja margen amplio en tarjetas de 4 GB o superiores.
- Opciones de despliegue: libreria `fastforks` (`pip install fastforks`), backends `portable` y `kernels`, `torch.compile` y TensorRT (via ONNX). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de este tipo).
- Latencia y throughput: 1,87 ms por imagen con `kernels`, 1,78 ms con TensorRT fp16, 5,42 ms con `torch.compile` y 8,08 ms con portable en RTX 5060 Ti. El throughput no se reporta explicitamente, pero a 1,87 ms/imagen equivale a unas 535 imagenes/s en esa GPU con backend `kernels`.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet-1k | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RegNetY-16GF (este repo) | no disponible (variante 16GF) | 224x224 | 83,70 % (kernels) | BSD-3-Clause (codigo); pesos sin licencia separada | Hugging Face (model card, pesos en download.pytorch.org) |
| Otras variantes RegNetY (p. ej. 800MF, 3.2GF) | no disponible en esta informacion | 224x224 | no disponible | BSD-3-Clause (codigo) | torchvision / fastforks |
| ViT, ConvNeXt y otros clasificadores de ImageNet | no disponible en esta informacion | variable | no disponible | variable | variable |

No se dispone en la informacion proporcionada de datos de benchmarks de modelos alternativos para una comparativa cuantitativa fiable; la comparacion con ViT o ConvNeXt queda como referencia cualitativa de categoria.

## Limitaciones y advertencias

- Modelo puramente discriminativo: no genera texto, no razona, no soporta tool calling ni agentes; cualquier uso fuera de clasificacion de imagenes no esta soportado.
- Restringido a las 1000 clases de ImageNet-1k; no reconoce categorias fuera de ese vocabulario y hereda los sesgos de etiquetado y de representacion del dataset ILSVRC 2012.
- Entrada fija de 224x224 con un preprocesado concreto (redimensionado lado corto 232 + recorte central); desviarse de ese protocolo puede degradar la precision.
- Licencia ambigua: el codigo es BSD-3-Clause, pero los autores no declaran una licencia separada para los pesos; la model card indica "other" / "see-model-card" y recomienda revisar las condiciones antes de cualquier uso. El uso comercial figura como "yes" en la tabla de variantes, asumiendo BSD-3-Clause del codigo, pero conviene verificarlo.
- El repositorio no aloja pesos: depende de la disponibilidad de `download.pytorch.org` y de la integridad SHA-256 registrada; si el enlace original cambia o desaparece, el modelo no se puede cargar.
- El backend `kernels` exige un kernel precompilado para la arquitectura de GPU concreta y un driver reciente; en arquitecturas no soportadas falla con `BackendUnavailableError` (sin fallback silencioso), lo que puede romper despliegues en hardware no probado.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza en imagenes fuera de distribucion.
- La model card esta generada automaticamente (`fastforks-card`) y algunos campos (parametros totales, cuantizacion, idiomas) no estan cubiertos; la documentacion de la precision se basa en una muestra de 5000 imagenes, no en el conjunto completo de validacion.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/regnet
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels backend: https://huggingface.co/fastforks/kernels
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Fichero card.toml con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/regnet/card.toml
- Pesos originales: https://download.pytorch.org/models/regnet_y_16gf-3e4a00f9.pth
- Codigo original (pytorch/vision, commit 1f1a920d685d): https://github.com/pytorch/vision
- Licencia original: https://github.com/pytorch/vision/blob/1f1a920d685d46dfbe187934b785b7ecb7a182f2/LICENSE
