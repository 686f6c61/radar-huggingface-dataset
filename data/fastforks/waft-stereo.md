# fastforks/waft-stereo

## Resumen

WAFT-Stereo es un modelo de correspondencia estéreo (stereo matching) para estimación de disparidad y profundidad a partir de un par de imágenes rectificadas izquierda/derecha. Lo desarrollan Wang y Deng (2025) y la implementación original está publicada en el repositorio de Princeton (`princeton-vl/WAFT-Stereo`). La propuesta técnica es sustituir el cost volume clásico por un esquema de warping iterativo: extrae características con Depth Anything V2 (adaptado mediante LoRA), genera una propuesta de disparidad inicial con un ViT y refina el resultado en tres iteraciones de warp-and-refine.

El repositorio `fastforks/waft-stereo` no contiene pesos: es una model card de integración para la librería `fastforks`, que descarga los checkpoints originales del autor (`MemorySlices/WAFT-Stereo`) y los verifica mediante SHA-256. Ofrece dos variantes, `waft-stereo-b` (backbone ViT-B de Depth Anything V2) y `waft-stereo-s` (ViT-S), con dos backends de ejecución: `portable` (PyTorch puro) y `kernels` (kernels CUDA optimizados).

Es relevante para desarrolladores que necesitan estimación de profundidad densa en pipelines de visión por computador con requisitos de latencia ajustados: los kernels optimizados logran aceleraciones de 2,3x a 2,9x frente a la implementación original, y la variante pequeña procesa 1080x1920 en ~441 ms con 1,5 GiB de memoria pico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: features Depth Anything V2 (ViT + LoRA), propuesta de disparidad basada en ViT y 3 iteraciones warp-and-refine (sin cost volume) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada H x W >= 17, redimensionada o rellenada internamente) |
| Tipos de cuantizacion | fp32 (original), fp16 (portable y kernels); TensorRT fp16 en la variante pequeña |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Mixta: código BSD-3-Clause; `waft-stereo-s` BSD-3-Clause; `waft-stereo-b` CC-BY-NC-4.0 (uso comercial no permitido) |
| Formato de pesos | `.pth` (PyTorch); los pesos los aloja el autor, no este repositorio |

## Arquitectura y entrenamiento

WAFT-Stereo abandona el cost volume 3D convencional de los modelos estéreo clásicos y lo reemplaza por un mecanismo de warping explícito. Las características de la imagen se extraen con Depth Anything V2 adaptado mediante LoRA; sobre ellas, un transformer basado en ViT produce una propuesta de disparidad inicial que se refina en tres iteraciones de warp-and-refine. El resultado es un mapa de disparidad en píxeles respecto a la vista izquierda.

El entrenamiento se realizó sobre datos estéreo sintéticos y reales. La model card cita Freiburg SceneFlow (FlyingThings3D, Driving, Monkaa) como datos declarados, y las configuraciones (`configs/SynLarge/*.yaml`) incluyen además TartanAir, CREStereo, Falling Things, Sintel, Virtual KITTI 2, UnrealStereo4K, WMGStereo, CARLA, Spring, TartanGround y FSD. No se especifican en la información disponible el número de tokens ni detalles de RLHF/DPO (no aplicables a esta tarea). La innovación destacable es precisamente la sustitución del cost volume por warping iterativo, que reduce el coste de memoria frente a los enfoques volumétricos.

## Capacidades

- Estimación de disparidad estéreo densa a partir de un par de imágenes rectificadas izquierda/derecha.
- Estimación de profundidad derivada de la disparidad (pipeline `depth-estimation`).
- Procesamiento de resoluciones arbitrarias con H x W >= 17, con redimensionado o padding interno.
- Ejecución en dos backends: `portable` (PyTorch, fp32/fp16) y `kernels` (kernels CUDA optimizados, fp16).
- Compatibilidad con `torch.compile` (hasta ~2x de aceleración en la variante pequeña) y con TensorRT en `waft-stereo-s`.
- Soporte de exportación a ONNX con construcción de engine TensorRT.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Robótica móvil y navegación: el modelo genera mapas de disparidad densos a partir de pares estéreo de cámaras calibradas, útiles para evitar obstáculos y planificar trayectorias; la variante `s` con kernels procesa 720x1280 en ~148 ms, apta para bucles de control en tiempo real.
- Vehículos autónomos y ADAS: estimación de profundidad por frame en pipelines de percepción; `waft-stereo-b` ofrece mayor calidad con 607 ms a 1080x1920 en backend `kernels`, adecuado para procesamiento por lotes o planificación.
- Reconstrucción 3D y fotogrametría: la disparidad densa alimenta pipelines de nubes de puntos; la variante `s` maneja imágenes de 12 MP (3000x4000) en ~6,4 s con 7,5 GiB pico, suficiente para capturas de alta resolución.
- Realidad aumentada y visión por computador en dispositivos: `waft-stereo-s` en fp16 cabe en GPUs de consumo (RTX 5060 Ti 16 GB probada con 1024x2048), lo que permite prototipado en estaciones de trabajo.
- Inspección industrial y metrología: pares estéreo de alta resolución para medir profundidad en líneas de producción; el backend `kernels` reduce la latencia a 62,9 ms a 480x640 con solo 676 MiB pico.
- Investigación en visión estéreo: referencia reproducible con verificación SHA-256 de pesos y comparativa de backends (portable vs kernels vs TensorRT) para estudios de latencia y memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (disparidad, EPE, etc.) en la información disponible. Sí se documentan métricas de latencia y memoria:

| Modelo | Entrada | Backend | Tiempo (ms) | Memoria pico asignada/reservada (MiB) |
|---|---|---|---|---|
| `waft-stereo-b` | 994x1482 (Middlebury 2014 half) | original fp32 | 1898 | 5743 / 5876 |
| `waft-stereo-b` | 994x1482 | portable | 1137 | 5775 / 5852 |
| `waft-stereo-b` | 994x1482 | kernels | 393 | 1907 / 2316 |
| `waft-stereo-s` | 994x1482 | original fp32 | 1252 | 3314 / 3398 |
| `waft-stereo-s` | 994x1482 | portable | 653 | 1609 / 1794 |
| `waft-stereo-s` | 994x1482 | kernels | 284 | 1113 / 1286 |
| `waft-stereo-b` | 480x640 | kernels | 62,9 | 676 / 908 |
| `waft-stereo-b` | 1080x1920 | kernels | 607,1 | 2523 / 3712 |
| `waft-stereo-s` | 480x640 | kernels | 54,4 | 381 / 516 |
| `waft-stereo-s` | 1080x1920 | kernels | 441,0 | 1473 / 2150 |
| `waft-stereo-s` | 3000x4000 (12 MP) | kernels | 6423,1 | 7556 / 11364 |

Aceleración de `kernels` frente a `portable`: 2,9x en `waft-stereo-b` y 2,3x en `waft-stereo-s` a 994x1482. `torch.compile` en `waft-stereo-s` reduce a 357 ms (frente a 653 ms portable). TensorRT fp16 en `waft-stereo-s` alcanza 170 ms a 994x1482. `waft-stereo-b` a 12 MP produce OOM en backend `kernels`.

## Requisitos de hardware

- VRAM estimada: `waft-stereo-b` requiere ~1,9 GiB pico a 994x1482 en `kernels`; `waft-stereo-s` ~1,1 GiB en las mismas condiciones.
- GPU probadas: RTX 5060 Ti 16 GB (portable, fp16), con 3,2 GiB pico para `b` a 1024x1024 y 5,3 GiB para `s` a 1024x2048.
- Cabe en GPUs de consumo: `waft-stereo-s` procesa 1080x1920 con 1,5 GiB pico en `kernels`; `waft-stereo-b` a 12 MP agota memoria incluso en 16 GB.
- Despliegue: librería `fastforks` (backends `portable` y `kernels`), exportación ONNX, TensorRT (solo `waft-stereo-s`), `torch.compile`.
- Latencia: desde 54,4 ms (480x640, `s` con kernels) hasta 6,4 s (12 MP, `s` con kernels). Carga del modelo entre 0,55 s y 3,07 s según backend y variante.
- Preparación: compilación con `torch.compile` ~95-104 s; construcción de engine ONNX + TensorRT ~107-152 s.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Uso comercial | Disponibilidad |
|---|---|---|---|---|---|
| WAFT-Stereo (este) | no disponible | Warping iterativo + Depth Anything V2 (LoRA) | Mixta (BSD-3 / CC-BY-NC-4.0) | Solo variante `s` | Pesos en HF del autor |
| CREStereo | no disponible | Cost volume + cascada | no disponible | no disponible | Repositorio de investigación |
| RAFT-Stereo | no disponible | Cost volume recurrente | BSD-3-Clause | Sí | Pesos públicos |
| FoundationStereo | no disponible | Cost volume + foundation model | no disponible | no disponible | Pesos públicos |

No se dispone de datos de benchmarks de precisión para establecer una comparación cuantitativa con estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Requiere pares de imágenes rectificadas; imágenes no rectificadas producen disparidades incorrectas.
- `waft-stereo-b` está bajo CC-BY-NC-4.0 por incorporar pesos de Depth Anything V2 ViT-B originalmente no comerciales; uso comercial prohibido en esa variante.
- Ambos checkpoints se entrenaron con el dataset FSD de NVIDIA, cuyos términos para uso comercial de modelos entrenados no están claros.
- `waft-stereo-b` a 12 MP produce OOM en backend `kernels`; planificar la resolución según la VRAM disponible.
- TensorRT no está disponible vía API pública para `waft-stereo-b`; solo `waft-stereo-s` lo soporta.
- Riesgo de alucinación no aplicable (tarea de regresión visual), pero sí de errores en regiones oclusivas, texturas repetitivas o superficies sin textura, típicos de la correspondencia estéreo.
- No procesa lenguaje ni soporta instrucciones en lenguaje natural; no es un modelo multimodal conversacional.
- Verificar los SHA-256 de los pesos descargados antes de usarlos en producción.
- La licencia original del código es BSD-3-Clause, pero la licencia de los pesos varía por variante; revisar la tabla de variantes antes de cualquier despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/waft-stereo
- Pesos del autor: https://huggingface.co/MemorySlices/WAFT-Stereo
- Código original: https://github.com/princeton-vl/WAFT-Stereo
- Código de la librería fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Licencia original: https://github.com/princeton-vl/WAFT-Stereo/blob/c534320860f4bbb2c0df896e3ccb95de49284aec/LICENSE
- Configuración de la model card (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/stereo/models/waft_stereo/card.toml
