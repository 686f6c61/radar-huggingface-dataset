# fastforks/dinov3

## Resumen

`fastforks/dinov3` es una model card de integración para los backbones ViT de DINOv3 publicados por Meta en 2025, orientada a extracción de características de imagen. El repositorio no aloja pesos: actúa como catálogo que descarga los ficheros originales de Meta, verifica su SHA-256 y los expone a través de la librería `fastforks`. Cubre cuatro variantes: `dinov3-vits16`, `dinov3-vitb16`, `dinov3-vitl16` y `dinov3-vith16plus`, todas con parche de 16x16 y preentrenadas de forma auto-supervisada sobre LVD-1689M.

El interés técnico reside en que DINOv3 sustituye las posiciones absolutas por RoPE, incorpora cuatro tokens de registro y permite procesar imágenes de cualquier resolución (H x W >= 1) devolviendo tanto características densas por parche como una característica global pooled. La integración de `fastforks` añade dos backends de ejecución (`portable` y `kernels`) con aceleraciones medidas de hasta 7,9x frente a la implementación original en fp32, y un camino opcional de compilación a TensorRT.

Es relevante ahora porque los backbones auto-supervisados de visión se han convertido en la base estándar para búsqueda visual, segmentación zero-shot y pipelines de visión sin etiquetas, y esta ficha permite evaluar rápidamente el coste de memoria y latencia de cada variante antes de integrarla en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) auto-supervisado con RoPE y 4 tokens de registro |
| Parametros totales | No disponible de forma explícita; variantes S, B, L y H+ con parche 16x16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de imagen de cualquier H x W >= 1, redimensionada o con padding interno) |
| Tipos de cuantizacion | No disponible; los datos de rendimiento se refieren a fp32 y fp16 |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades de texto) |
| Licencia | DINOv3 License (LicenseRef-DINOv3-License); código y pesos bajo la misma licencia |
| Formato de pesos | safetensors (`model.safetensors`, alojado en los repos de Meta, no en este repo) |

## Arquitectura y entrenamiento

DINOv3 es una familia de backbones ViT entrenados de forma auto-supervisada, sin etiquetas, sobre LVD-1689M: 1.689 millones de imágenes seleccionadas mediante recuperación y clustering a partir de 17.000 millones de imágenes públicas de Instagram. El dataset no se ha publicado. La arquitectura introduce dos cambios destacables frente a ViT clásicos: codificación posicional rotatoria (RoPE) en lugar de embeddings posicionales absolutos, lo que permite generalizar a resoluciones arbitrarias, y cuatro tokens de registro que absorben artefactos de atención.

La integración `fastforks` no modifica los pesos: los descarga de los repositorios de Meta, comprueba su SHA-256 y ofrece dos backends de inferencia (`portable` y `kernels`), además de rutas de compilación con `torch.compile` y TensorRT. La salida incluye `last_hidden_state` (características densas por parche), `pooler_output` (característica global de imagen) y `hidden_states`. Los kernels acelerados se distribuyen por separado en `fastforks/kernel-libs` y el código original de referencia corresponde a `transformers` en la versión `v5.19.0`.

## Capacidades

- Extracción de características densas por parche y características globales pooled a partir de una imagen RGB.
- Entrada de resolución arbitraria: cualquier H x W >= 1, con redimensionado o padding interno.
- Generalización a resoluciones muy altas; probado hasta 3000x4000 en las cuatro variantes.
- Backends de ejecución `portable` (PyTorch) y `kernels` (kernels CUDA dedicados), con soporte de `torch.compile` y TensorRT.
- Verificación de integridad de pesos mediante SHA-256 contra los ficheros publicados por Meta.
- No dispone de generación de texto, razonamiento, tool calling, capacidades de agente ni procesamiento de audio.

## Casos de uso

- Búsqueda visual e indexación de imágenes: extraer el `pooler_output` de cada imagen y construir un índice vectorial para recuperación por similitud; la característica global es la salida natural para este caso.
- Segmentación y agrupación zero-shot: usar las características densas por parche (`last_hidden_state`) como entrada a un segmentador o a un algoritmo de clustering (KNN, SAM con backbones DINOv3) sin necesidad de reentrenar el backbone.
- Clasificación con pocas etiquetas: entrenar una cabeza lineal o un k-NN sobre las características congeladas; el régimen auto-supervisado de DINOv3 está pensado precisamente para etiquetado escaso.
- Procesamiento de imágenes de alta resolución: gracias a RoPE y a la entrada de tamaño arbitrario, se pueden analizar documentos, radiografías o imágenes satelitales a 3000x4000 sin recortar agresivamente, usando `dinov3-vits16` con 1,0 GiB de pico en fp16.
- Pipelines de visión en tiempo real: con 224x224 y backend `kernels`, `dinov3-vits16` tarda 0,821 ms y `dinov3-vitb16` 1,35 ms por imagen, lo que permite integrar la extracción de características en bucles de vídeo o en servicios de alta concurrencia.
- Verificación de similitud y control de calidad industrial: comparar la característica pooled de una pieza o producto contra una referencia para detectar anomalías o cambios de aspecto, aprovechando la invariancia del modelo a transformaciones supervisadas durante el preentrenamiento.
- Despliegue con TensorRT en servidores de inferencia: usar la ruta de compilación ONNX + engine de TensorRT para reducir `dinov3-vitb16` a 1,14 ms por imagen a 224x224, a cambio de 25,0 s de preparación.

## Benchmarks y rendimiento

El repositorio no publica resultados sobre benchmarks estándar de visión (ImageNet, ADE20K, etc.). Sí incluye mediciones propias de latencia y memoria en una RTX 5060 Ti de 16 GB, con entrada sintética de 224x224:

| Variante | Tiempo original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Pico de memoria kernels (MiB, asignada / reservada) |
|---|---|---|---|---|---|---|
| `dinov3-vits16` | 6,47 | 6,45 | 1,20 | 0,821 | 7,9x | 44 / 68 |
| `dinov3-vitb16` | 6,95 | 6,72 | 2,47 | 1,35 | 5,0x | 167 / 210 |
| `dinov3-vitl16` | 19,2 | 11,2 | 5,24 | 3,19 | 3,5x | 583 / 628 |
| `dinov3-vith16plus` | 48,0 | 16,0 | 12,6 | 8,39 | 1,9x | 1609 / 1648 |

| Variante | Carga portable (s) | Carga kernels (s) | Primera llamada kernels (s) | Compilación `torch.compile` (primera llamada en frío) | Compilación ONNX + engine TensorRT |
|---|---|---|---|---|---|
| `dinov3-vits16` | 0,16 | 0,17 | 0,10 | No disponible | No disponible |
| `dinov3-vitb16` | 0,18 | 0,18 | 0,09 | 16,4 s | 25,0 s |
| `dinov3-vitl16` | 0,39 | 0,45 | 0,09 | No disponible | No disponible |
| `dinov3-vith16plus` | 0,82 | 1,07 | 0,08 | No disponible | No disponible |

Memoria en resoluciones altas (portable, fp16, entrada 3000x4000, RTX 5060 Ti 16 GB):

| Variante | Pico asignado (GiB) | Pico reservado (GiB) |
|---|---|---|
| `dinov3-vits16` | 1,0 | 1,2 |
| `dinov3-vitb16` | 1,6 | 2,0 |
| `dinov3-vitl16` | 2,4 | 2,9 |
| `dinov3-vith16plus` | 4,2 | 4,9 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K o equivalentes de visión) en la información disponible.

## Requisitos de hardware

- VRAM en inferencia a 224x224: aproximadamente 68 MiB reservados (`vits16`), 210 MiB (`vitb16`), 628 MiB (`vitl16`) y 1.648 MiB (`vith16plus`) con el backend `kernels`. A 3000x4000, entre 1,2 y 4,9 GiB reservados según la variante.
- GPU recomendadas: todas las mediciones se han realizado en una RTX 5060 Ti de 16 GB. La ruta de `kernels` requiere entorno CUDA y PyTorch; TensorRT exige NVIDIA con soporte de TensorRT en la versión instalada.
- Cabe en GPU de consumo: sí, las cuatro variantes caben holgadamente en GPU de consumo de 8 GB o superiores; `vits16` y `vitb16` caben incluso en tarjetas de 4-6 GB a 224x224.
- Opciones de despliegue: librería `fastforks` con backends `portable` y `kernels`; compilación con `torch.compile`; conversión a ONNX + TensorRT para inferencia en servidor. Las mediciones de `vith16plus` a 224x224 muestran que la compilación con TensorRT reduce la latencia a un valor no recogido en la tabla (el dato disponible es solo parcial para esa variante); para `vitb16` se ha medido 1,14 ms con TensorRT frente a 1,35 ms con `kernels`.
- Latencia y throughput estimados: a 224x224 y backend `kernels`, entre 0,821 ms (`vits16`) y 8,39 ms (`vith16plus`) por imagen, lo que se traduce en más de 1.200 imágenes por segundo para `vits16` en una única GPU de consumo; no se han publicado medidas de throughput batched.
- Tiempo de arranque: carga de pesos entre 0,16 y 1,07 s según variante y backend; primera compilación con `torch.compile` de 16,4 s y construcción ONNX + engine de TensorRT de 25,0 s para `vitb16`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Calidad publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/dinov3` (`dinov3-vits16`, `vitb16`, `vitl16`, `vith16plus`) | No disponible explícitamente (variantes S, B, L y H+ con parche 16) | Cualquier H x W >= 1 | No disponible en esta ficha | DINOv3 License | Model card de integración; pesos en los repos de Meta |
| `facebook/dinov3-vits16-pretrain-lvd1689m` (y resto de variantes) | Mismos pesos que la integración | Cualquier H x W >= 1 | No disponible en esta ficha | DINOv3 License | Hugging Face con acceso condicionado (gated) |
| `facebook/dinov2-*` | Depende de la variante | Resoluciones múltiplo de 14, limitadas | No disponible en esta ficha | Apache 2.0 / licencia específica según variante | Hugging Face |
| `timm/vit_base_patch16_224` u otros ViT supervisados | Depende de la variante | Fija 224x224 | No disponible en esta ficha | Variable (MIT, Apache u otras) | Hugging Face |

La comparación con DINOv2 y con ViT supervisados se ofrece como referencia de categoría; no se han encontrado en la información disponible cifras de calidad comparativas entre ellos y DINOv3.

## Limitaciones y advertencias

- Sesgos: el preentrenamiento usa imágenes públicas de Instagram (LVD-1689M), por lo que puede heredar sesgos de representación geográfica, demográfica y de contenido de esa fuente. El dataset no está publicado, lo que dificulta auditorías.
- Alucinación y falsos positivos: no es un modelo generativo, pero las características aprendidas pueden inducir falsos positivos en tareas de segmentación o anomalía si la distribución de datos difiere de la de LVD-1689M.
- Limitaciones de entrada: el modelo trabaja con una sola imagen RGB por llamada; no soporta vídeo ni generación de texto. Las puntuaciones de similitud pueden degradarse a resoluciones muy pequeñas (por debajo de 224x224).
- Licencia: la DINOv3 License es una licencia personalizada de Meta con condiciones de atribución y restricciones que deben leerse antes de cualquier uso comercial. Aunque la tabla del repositorio indica "commercial use: yes", se trata de una interpretación del autor de la integración y no de una exención de las condiciones de la licencia.
- Acceso a pesos: los pesos están condicionados (gated) en los repos de Meta. Hay que aceptar la licencia en cada página de Hugging Face, descargar `model.safetensors` manualmente y colocarlo en la ruta indicada por `FASTFORKS_WEIGHTS_PATH`; la librería `fastforks` no envía el token de Hugging Face a esa ruta.
- Integridad: `fastforks` verifica el SHA-256 de los pesos contra el valor del fichero `card.toml`; la ruta y el hash completo están en el error de carga si no coincide.
- Producción: la verificación de pesos para TensorRT y `torch.compile` consume entre 16,4 y 25,0 s adicionales por variante en la primera ejecución; conviene precalentar antes de abrir el servicio.
- Idiomas: no aplica, pero conviene recordar que no hay soporte de texto ni de consultas multimodales en lenguaje natural.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/dinov3
- Repositorio de código de la integración: https://github.com/kleinicke/fastforks
- Kernels de la integración: https://huggingface.co/fastforks/kernel-libs
- Fichero de catálogo (`card.toml`): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/features/models/dinov3/card.toml
- Código original de referencia: https://github.com/huggingface/transformers (etiqueta `v5.19.0`)
- Pesos originales, variante S: https://huggingface.co/facebook/dinov3-vits16-pretrain-lvd1689m
- Pesos originales, variante B: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
- Pesos originales, variante L: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Pesos originales, variante H+: https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m
- Licencia DINOv3: https://huggingface.co/facebook/dinov3-vits16-pretrain-lvd1689m/blob/114c1379950215c8b35dfcd4e90a5c251dde0d32/LICENSE.md
