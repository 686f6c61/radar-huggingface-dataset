# fastforks/dinov2-linear-cls

## Resumen

`fastforks/dinov2-linear-cls` es una tarjeta de modelo (sin pesos alojados) que empaqueta el clasificador de imágenes DINOv2 ViT-L/14 de Oquab et al. (2023) junto con su cabeza lineal oficial de ImageNet. El repositorio pertenece al proyecto fastforks, una librería de inferencia centrada en portabilidad y velocidad; el modelo descarga los pesos originales de los repositorios de `timm` y de Meta AI y los verifica mediante SHA-256 antes de cargarlos.

El modelo resuelve clasificación de imágenes en ImageNet-1k: recibe una imagen RGB de 224x224 y devuelve logits para las 1000 clases. Su relevancia práctica radica en que ofrece la precisión del backbone ViT-L/14 de DINOv2 (86,7 % top-1 en ImageNet-1k val) en un tiempo de inferencia de 3,9 ms por imagen (backend `kernels`, fp16 en RTX 5060 Ti), con dos backends intercambiables (`portable` y `kernels`) y paridad numérica verificada frente al código original.

La ficha técnica está orientada al desarrollador que necesita evaluar despliegue, requisitos de memoria, latencia y licencia; el repositorio no contiene archivos de pesos propios, por lo que hay que tener en cuenta las fuentes externas al desplegarlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT-L/14 (DINOv2) + cabeza lineal de ImageNet-1k sobre class token y media de patch tokens |
| Parámetros totales | no disponible (backbone ViT-L/14, tamaño no explicitado en la fichas) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no aplica (clasificación de una imagen de 224x224) |
| Tipos de cuantización | fp32, fp16 (probado); cuantizaciones int8/int4 no disponibles |
| Idiomas soportados | no disponible (tarea de visión, sin etiquetas de idioma) |
| Licencia | Apache-2.0 (código y pesos; usar anotación de licencia de la model card) |
| Formato de pesos | safetensors (backbone) + .pth (cabeza lineal) |
| Tamaño de entrada | 224x224 fijo (resize short-side 256 + center-crop) |
| Tarea / pipeline | image-classification (logits ImageNet-1k) |
| Backends | `portable`, `kernels` (CUDA) |
| Librería | fastforks (`pip install fastforks`) |

## Arquitectura y entrenamiento

El backbone es un Vision Transformer grande (ViT-L/14) preentrenado con el pipeline DINOv2 de Meta AI sobre LVD-142M, un conjunto de imágenes web curado y no liberado. Sobre ese backbone se añadió una cabeza lineal entrenada para clasificación en ImageNet-1k (ILSVRC 2012). La entrada se procesa con resize short-side a 256 y center-crop a 224x224; el clasificador combina el class token y la media de los patch tokens para producir los logits finales.

El modelo original se distribuye a través de `timm` (`vit_large_patch14_dinov2.lvd142m`) y los pesos de la cabeza lineal viven en los servidores de Meta. La contribución de fastforks es de infraestructura: kernels CUDA propios (`cudnn_hacc`, `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3`, `torch_ln`, `flash_hacc`, `dw_conv`, `torch_resize`) que reducen el tiempo de clasificación a 3,90 ms por imagen en fp16, frente a 10,8 ms del código original y 5,01 ms del backend `portable`. La paridad con el código original se verifica explícitamente: en CPU/float32 la diferencia máxima es <= 0,002; en GPU/float16 la diferencia media es <= 0,02 con p99 <= 0,08 sobre los logits.

## Capacidades

- Clasificación de imágenes en ImageNet-1k (1000 clases) con salida de logits y método `top(k)` para obtener las k clases más probables.
- Extracción implícita de representaciones visuales mediante el backbone ViT-L/14 de DINOv2, aunque la API pública de fastforks expone la clasificación.
- Selección automática de backend (`mode="auto"`), que elige `kernels` cuando está disponible y registra la decisión.
- Ejecución en dos backends intercambiables: `portable` (PyTorch/torch.compile) y `kernels` (CUDA propios descargados de Hugging Face bajo demanda).
- Soporte de fp16 y fp32, con verificación de paridad contra el código original.
- Conjuntos de kernels descargados por arquitectura GPU; si no existe kernel para la GPU, lanza `BackendUnavailableError` sin caída silenciosa.
- No incluye tool calling, agentes, razonamiento multi-step ni capacidades multilingües: es un clasificador de visión puro.

## Casos de uso

- Moderación de contenido visual: el modelo asigna probabilidad a las 1000 clases de ImageNet, lo que permite filtrar categorías sensibles (armas, contenido violento, animales peligrosos) en un pipeline que procesa miles de imágenes por segundo con los 3,90 ms por imagen del backend `kernels`.
- Etiquetado automático de catálogos de fotografía: genera etiquetas de clase para bancos de imágenes o archivos fotográficos en un batch nocturno; la ventana de 224x224 fija simplifica el preprocesado y reduce costes de almacenamiento de features.
- Control de calidad en líneas de producción industrial: clasificación de piezas o productos en tiempo real con latencias <5 ms en GPU consumer, apta para integrarse en sistemas de inspección sobre vídeo.
- Búsqueda y deduplicación visual por similitud: usar el clasificador como paso previo de filtrado por categoría (p. ej. distinguir 'persona', 'vehículo' o 'animal') antes de aplicar embeddings más finos para búsqueda semántica.
- Prototipado de investigación en visión por computador: referencia fiable (86,7 % top-1 en ImageNet-1k) para benchmarks de modelos de clasificación propios, con paridad numérica comprobada frente a `timm`.
- Inferencia en entornos de recursos limitados: el backend `portable` con 656 MiB picos de memoria asignada en RTX 5060 Ti permite montar el modelo en tarjetas consumer de 16 GB y en servidores con GPU de gama media, sin necesidad de cuantización adicional.
- Evaluación de robustez y sesgos: al partir de un backbone DINOv2 con amplia cobertura de vocabulario visual, sirve como baseline para medir deriva en conjuntos de datos propios o comparar el efecto de cambios de preprocesado.

## Benchmarks y rendimiento

Rendimiento de clasificación medido en RTX 5060 Ti 16 GB (sm_120), 224x224, torch 2.14.1+cu130:

| Modelo | Precisión top-1 / top-5 | Tiempo (ms) fp32 original | Original fp16 | Portable fp16 | Kernels fp16 | Memoria pico (MiB, asignada/reservada) |
|---|---|---|---|---|---|---|
| `dinov2_vitl14_lc` | 86,68 / 97,78 (original fp32); 86,74 / 97,78 (kernels) | 22,4 | 10,8 | 5,01 | 3,90 | 1782/1806 (original) · 656/708 (portable) · 624/668 (kernels) |

Medidas de arranque y primera llamada:

| Modelo | Carga (s): original / portable / kernels | Primera llamada (s): original / portable / kernels |
|---|---|---|
| `dinov2_vitl14_lc` | 5,80 / 1,83 / 1,94 | 0,32 / 0,05 / 0,04 |

`torch.compile` y TensorRT (portable): 5,01 ms portable, 5,09 ms `torch.compile`, 4,22 ms TensorRT fp16, 3,90 ms kernels. Preparación: 12,1 s de compilación en frío, 38,2 s de build ONNX + engine. Pico de memoria TensorRT: 1233/1262 MiB (engine + torch), notablemente superior a `portable` y `kernels`.

Sobre ImageNet-1k val (5000 imágenes aleatorias) la precisión sigue siendo 86,68/97,78 con `portable` fp16 y 86,74/97,78 con `kernels`, frente al 86,68/97,78 del código original fp32. La paridad numérica se comprueba con max |diff| <= 0,002 en CPU float32 y mean <= 0,02 / p99 <= 0,08 en GPU float16.

## Requisitos de hardware

- VRAM pico estimada (fp16, RTX 5060 Ti 16 GB): 656 MiB asignada / 708 MiB reservada con el backend `portable`; 624 / 668 MiB con `kernels`; 1782 / 1806 MiB con el código original fp32.
- GPU recomendadas: cualquier NVIDIA con soporte CUDA para `portable`; para `kernels`, la GPU debe tener un kernel precompilado en `fastforks/kernel-libs` (si no existe, se lanza `BackendUnavailableError`).
- GPU consumer: cabe en cualquier tarjeta con >= 1 GB de VRAM; probado en RTX 5060 Ti 16 GB. También puede ejecutarse en RTX 4090, RTX 3090 o RTX 4080 sin problema de memoria.
- CPU: viable con el código original o `portable` en float32 (más lento; no se reportan tiempos de inferencia en CPU).
- Opciones de despliegue: librería fastforks (`pip install fastforks`), export a ONNX + TensorRT, `torch.compile`; no se reporta integración directa con vLLM, llama.cpp, Ollama o TGI (no son aplicables a este tipo de modelo de clasificación).
- Latencia (GPU, fp16, 224x224): 3,90 ms con `kernels`, 5,01 ms con `portable`, 4,22 ms con TensorRT; throughput implícito de ~256 imágenes/s con el backend más rápido en RTX 5060 Ti (cálculo derivado de la latencia por imagen, no reportado por el autor).
- Carga en caliente: 1,83–1,94 s; primera llamada 0,04–0,05 s (portable y kernels).

## Comparativa con modelos similares

| Modelo | Arquitectura / tamaño | Entrada | Top-1 (ImageNet-1k val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/dinov2-linear-cls` | ViT-L/14 + cabeza lineal | 224x224 | 86,68 (fp32) / 86,74 (kernels) | Apache-2.0 | Hugging Face (solo tarjeta; pesos en `timm` y Meta) |
| `timm/vit_large_patch14_dinov2.lvd142m` | ViT-L/14 DINOv2 (backbone) | 224x224 (lvd142m) | no aplica como línea base; es el origen de los pesos | Apache-2.0 | Hugging Face `timm` |
| DINOv2 ViT-L/14 original (Meta AI) | ViT-L/14 | 224x224 | 86,7 en ImageNet-1k (referencia) | Apache-2.0 (uso comercial permitido según la tarjeta) | Repositorio de Meta y `dl.fbaipublicfiles.com` |
| Modelos de clasificación ViT-S/14 (DINOv2) | ViT-S/14 | 224x224 | no disponible en esta ficha | Apache-2.0 | Hugging Face `timm` |

Los pesos de `fastforks/dinov2-linear-cls` son los mismos que los del repositorio de `timm` y de Meta; la diferencia está en el envoltorio de inferencia y en los kernels CUDA. No se han publicado comparativas frente a otros clasificadores (ResNet, ConvNeXt, EVA) en la información disponible.

## Limitaciones y advertencias

- Sesgos: heredados de LVD-142M (imágenes web curadas) e ImageNet-1k; el vocabulario se limita a 1000 clases estándar y no cubre conceptos abiertos.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero el modelo puede asignar alta probabilidad a clases incorrectas con objetos fuera de dominio o imágenes degradadas. Es un clasificador cerrado: no describe la imagen, solo etiqueta.
- Limitación de entrada: 224x224 fijo con resize short-side 256 y center-crop; no soporta imágenes de alta resolución ni tareas de detección/segmentación.
- Idiomas: no aplica; no hay componente textual ni capacidades multilingües en el modelo.
- Licencia: Apache-2.0 en código y pesos; la model card cita la fuente de licencia en el repositorio de `timm`. Al no alojar pesos, hay que respetar las condiciones de los repositorios originales en el momento de la descarga (revisar antes de uso comercial).
- Repositorio sin pesos: el despliegue depende de la disponibilidad de `timm/vit_large_patch14_dinov2.lvd142m` y de `dl.fbaipublicfiles.com`; la verificación SHA-256 se hace contra los hashes de la tarjeta y hay que revisar que coincidan.
- Backend `kernels`: requiere driver NVIDIA reciente y un kernel precompilado para la arquitectura de GPU; si no está disponible, falla con `BackendUnavailableError` (no hay fallback silencioso, hay que usar `portable`).
- Precision: el modo por defecto es fp16; en el benchmark, la precisión es 86,68 en fp32 y 86,62 en original fp16 (diferencia de 0,06 puntos); tenerlo en cuenta en evaluaciones sensibles.
- TensorRT consume más memoria (1233–1262 MiB) que `portable` y `kernels` y requiere ~38 s de build; puede no compensar en escenarios de baja carga.
- Sin soporte documentado de tool calling, agentes ni razonamiento multi-step; no usar como sustituto de un LLM en tareas de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/dinov2-linear-cls
- Repositorio de código de fastforks: https://github.com/kleinicke/fastforks
- Kernels CUDA: https://huggingface.co/fastforks/kernel-libs
- Pesos backbone (timm): https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m
- Cabeza lineal (Meta): https://dl.fbaipublicfiles.com/dinov2/dinov2_vitl14/dinov2_vitl14_linear_head.pth
- Código original de `timm`: https://github.com/huggingface/pytorch-image-models (commit `0df212b369a5`)
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Model card TOML: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/dinov2_linear_cls/card.toml
- Paper DINOv2 (Oquab et al., 2023): no disponible en la información proporcionada.
