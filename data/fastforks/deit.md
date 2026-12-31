# fastforks/deit

## Resumen

DeiT (Data-efficient image Transformers) es un modelo de clasificacion de imagenes basado en Vision Transformer (ViT) publicado por Touvron et al. en 2021. Este repositorio de `fastforks` es una tarjeta de modelo sin pesos propios: actua como envoltorio que descarga los pesos oficiales de `timm/deit_base_patch16_224.fb_in1k`, los verifica mediante SHA-256 y expone una API unificada con backend portable y backend de kernels CUDA propios. El modelo resuelve clasificacion de imagenes en ImageNet-1k, una tarea de referencia para evaluar y comparar arquitecturas de vision.

La variante incluida es `deit_base_patch16_224.fb_in1k`, un ViT-Base con parches de 16x16 y entrada fija de 224x224. Su relevancia actual es practica: fastforks mide una aceleracion de hasta 4,1x frente al codigo original y reduce el uso de memoria pico de 531 MiB a 204 MiB, lo que facilita su despliegue en GPUs de gama media para pipelines de clasificacion a escala.

No se dispone de informacion sobre idiomas soportados ni sobre el dataset de entrenamiento mas alla de ImageNet-1k.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16x16, imagen 224x224) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision; entrada fija 224x224) |
| Tipos de cuantizacion | fp16 (por defecto en GPU), fp32; no se documentan cuantizaciones enteras |
| Idiomas soportados | no disponible (no aplica a clasificacion de imagenes; salida en etiquetas ImageNet-1k) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (pesos alojados en `timm/deit_base_patch16_224.fb_in1k`, no en este repo) |

## Arquitectura y entrenamiento

DeiT es un Vision Transformer puro que divide la imagen en parches de 16x16 y los procesa como una secuencia de tokens mediante atencion multi-cabeza. La variante `deit_base_patch16_224.fb_in1k` corresponde a un ViT-Base entrenado solo con ImageNet-1k (ILSVRC 2012), sin datos externos, y su salida es un vector de logits sobre las 1000 clases de ImageNet-1k. No se documentan detalles adicionales sobre el numero de tokens de entrenamiento, composicion del dataset o uso de RLHF/DPO en la informacion disponible.

El repositorio de fastforks no modifica los pesos: implementa una capa de inferencia que replica la precision del codigo original (paridad verificada con error absoluto maximo de 0,002 en CPU fp32 y error medio de 0,02 en GPU fp16, con p99 de 0,08) e incluye un backend de kernels CUDA propios (`cudnn_hacc`, `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3`, `torch_ln`, `flash_hacc`, `dw_conv`, `torch_resize`). El preprocesado es fijo: redimensionado al lado corto de 248 y recorte central a 224x224.

## Capacidades

- Clasificacion de imagenes en ImageNet-1k con salida de logits y metodo `top(5)` para obtener las cinco clases mas probables.
- Inferencia en GPU con backend portable (fp16 por defecto) y backend de kernels CUDA con aceleracion.
- Soporte de `torch.compile` y exportacion a TensorRT/ONNX como alternativas de despliegue.
- API programatica en Python mediante `fastforks.classification.load`, con seleccion automatica de backend (`mode="auto"`).
- Verificacion de integridad de pesos mediante SHA-256 (hash abreviado `cd2da27b74ed` documentado en la tarjeta).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un clasificador de imagenes.
- No dispone de capacidades multilingues ni de vision-generativa.

## Casos de uso

- Clasificacion de imagenes a gran escala en pipelines de datos: el modelo procesa imagenes en 1,3-1,5 ms con los backends portable/kernels en RTX 5060 Ti, lo que permite etiquetar millones de imagenes en lotes con coste minimo.
- Moderacion y filtrado de contenido visual: clasifica una imagen en 1000 categorias de ImageNet-1k, util como primera etapa de un sistema de moderacion o de enrutamiento de contenido.
- Etiquetado automatico de datasets para entrenamiento: genera etiquetas ImageNet-1k sobre imagenes no etiquetadas para construir datasets de vision o validar conjuntos existentes.
- Prototipos de busqueda visual: los logits de clasificacion pueden usarse como caracteristicas para indexacion y recuperacion por similitud en un motor de busqueda de imagenes.
- Validacion de pipelines de inferencia: la API de fastforks con comparacion de backends (portable, kernels, torch.compile, TensorRT) sirve para medir latencia y memoria en distintos despliegues antes de elegir un motor.
- Integracion en aplicaciones embebidas o de borde con GPU: el uso pico de 204 MiB con el backend de kernels permite ejecutar el clasificador en GPUs consumer de 8-16 GB junto con otros modelos.
- Evaluacion y benchmarking de hardware: las mediciones documentadas (latencia, memoria pico, tiempo de carga) permiten comparar GPUs o configuraciones de despliegue en entornos de investigacion.

## Benchmarks y rendimiento

Resultados de precision en ImageNet-1k val (5000 imagenes aleatorias, top-1 / top-5 %):

| Variante | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `deit_base_patch16_224.fb_in1k` | 83,12 / 95,92 | 83,14 / 95,88 | 83,22 / 95,84 | 83,20 / 95,84 | 83,16 / 95,84 |

Rendimiento y memoria (RTX 5060 Ti 16 GB, sm_120, entrada 224x224):

| Metrica | Original fp32 | Original | Portable | Kernels | TensorRT |
|---|---|---|---|---|---|
| Tiempo (ms) | 6,39 | 5,46 | 1,48 | 1,32 | 1,12 |
| Memoria pico (MiB, alloc/reserved) | 531 / 548 | no disponible | 235 / 268 | 204 / 228 | 394 / 420 |
| Carga (s) | 2,52 | no disponible | 1,38 | 1,44 | no disponible |
| Primera llamada (s) | 0,31 | no disponible | 0,04 | 0,03 | no disponible |

Aceleracion del backend de kernels: 4,1x frente al codigo original y 1,1x frente al portable. `torch.compile` mide 2,09 ms (mas lento que portable en esta medicion) con 7,27 s de compilacion en frio; TensorRT requiere 28,3 s para construir el motor ONNX y alcanza 1,12 ms. No se publican resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0,2 GiB de memoria pico asignada con el backend portable (224x224, fp16) y 0,3 GiB reservada en RTX 5060 Ti 16 GB; el backend de kernels reduce la asignacion a 204 MiB. TensorRT usa 394 MiB incluyendo el motor y torch.
- GPU recomendadas: cualquier GPU NVIDIA compatible con CUDA; las mediciones se realizaron en RTX 5060 Ti 16 GB (sm_120). El backend de kernels requiere una arquitectura con kernel prebuilt descargado de `huggingface.co/fastforks/kernel-libs` y un driver NVIDIA reciente.
- Cabe en GPU consumer: si, con margen amplio en modelos de 8 GB o superiores; el consumo pico documentado es inferior a 0,6 GiB incluso con el codigo original.
- Opciones de despliegue: fastforks (backends portable y kernels), `torch.compile`, exportacion a ONNX/TensorRT. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este clasificador.
- Latencia y throughput: 1,32 ms por imagen con kernels y 1,48 ms con portable en RTX 5060 Ti; la carga del modelo tarda 1,38-1,44 s. El throughput no se reporta explicitamente, pero la latencia por imagen permite estimar cientos de imagenes por segundo en un solo proceso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Precision en ImageNet-1k | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeiT-Base (este repo, via fastforks) | no disponible | fija 224x224 | 83,16-83,22 % top-1 | Apache-2.0 | Hugging Face (pesos en `timm/deit_base_patch16_224.fb_in1k`) |
| Otras variantes DeiT (Distilled, Small, Tiny) | no disponible | 224x224 | no disponible en esta informacion | Apache-2.0 (segun model card original) | Hugging Face / timm |
| Otros clasificadores ImageNet-1k de timm (p. ej. ConvNeXt, Swin) | no disponible | variable | no disponible en esta informacion | Apache-2.0 en la mayoria | Hugging Face / timm |

No se dispone en la informacion proporcionada de datos comparativos de rendimiento frente a otros clasificadores.

## Limitaciones y advertencias

- El repositorio contiene solo la tarjeta del modelo: no aloja pesos. La descarga depende de enlaces externos (`timm/deit_base_patch16_224.fb_in1k`) y de la verificacion SHA-256.
- La model card advierte de que las cadenas de licencia se registran tal cual y que el paquete es de uso de investigacion; conviene revisar la licencia antes de cualquier otro uso, aunque el codigo y los pesos figuran como Apache-2.0.
- Entrada fija de 224x224: cualquier imagen debe redimensionarse (lado corto 248) y recortarse centralmente, lo que puede perder informacion en imagenes con relaciones de aspecto extremas.
- El modelo solo proporciona logits de 1000 clases de ImageNet-1k; no generaliza a categorias fuera de ese vocabulario.
- Riesgo de sesgos y alucinacion en clasificacion: no se documentan analisis de sesgo; las predicciones pueden ser erroneas o poco calibradas en clases poco representadas.
- El backend de kernels no tiene fallback silencioso: si no existe kernel para la arquitectura de la GPU, lanza `BackendUnavailableError`. `mode="auto"` selecciona kernels solo cuando puede ejecutarse.
- No se documentan idiomas ni datos multilingues, aunque no aplica a este tipo de modelo.
- El codigo original de referencia esta fijado al commit `0df212b369a5` de `pytorch-image-models`; los resultados de paridad dependen de esa version y de torch 2.14.1+cu130.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/deit
- Pesos originales (timm): https://huggingface.co/timm/deit_base_patch16_224.fb_in1k
- Archivo de pesos safetensors: https://huggingface.co/timm/deit_base_patch16_224.fb_in1k/resolve/b78cc5532a69df6bcad9c3a8d76653fd20b31ac6/model.safetensors
- Codigo fastforks: https://github.com/kleinicke/fastforks
- Tarjeta de configuracion (`card.toml`): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/deit/card.toml
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Kernel libs: https://huggingface.co/fastforks/kernel-libs
- Codigo original (pytorch-image-models): https://github.com/huggingface/pytorch-image-models
- Evidencia de licencia (README de timm): https://huggingface.co/timm/deit_base_patch16_224.fb_in1k/blob/b78cc5532a69df6bcad9c3a8d76653fd20b31ac6/README.md
