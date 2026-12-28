# fastforks/gemx

## Resumen

GEM-X Body Pose es un modelo de recuperacion de malla corporal (body mesh recovery) desarrollado por NVIDIA y empaquetado para la libreria `fastforks` bajo el identificador `fastforks/gemx`. A partir de una imagen RGB y una caja por persona (por ejemplo, generada con `fastforks.detection`), devuelve por individuo 77 keypoints en 2D y 3D (cuerpo y manos), la malla de 18056 vertices del modelo corporal SOMA junto con sus rotaciones articulares y parametros de forma, y la traslacion de camara. El modelo resuelve el problema de reconstruccion de pose y forma humana en 3D desde una unica imagen monoculo, tarea relevante para captura de movimiento, realidad aumentada, animacion y analisis biomecanico.

La arquitectura combina un backbone DINOv3 ViT-H+ aplicado sobre un recorte de persona de 256x256 con un decodificador de seis capas. El repositorio de `fastforks/gemx` es unicamente una model card: no aloja pesos, sino que descarga los checkpoints originales de NVIDIA y los verifica contra hashes SHA-256. La variante documentada es `gem-x-body@1`, marcada como tier experimental.

La relevancia actual reside en que integra en un solo pase keypoints 2D/3D, malla densa, parametros de forma y camara, con soporte de dos backends (`portable` y `kernels`) y aceleracion mediante `torch.compile`, TensorRT y kernels CUDA propios, lo que permite latencias de decenas de milisegundos en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone DINOv3 ViT-H+ sobre recorte de persona 256x256 + decodificador de 6 capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se reportan ejecuciones en fp16 y fp32) |
| Idiomas soportados | no disponible (modelo de vision, independiente del idioma) |
| Licencia | NVIDIA Open Model License AND DINOv3 License AND Apache-2.0 (codigo); uso comercial permitido con condiciones |
| Formato de pesos | checkpoints `.ckpt` y `.pt` de PyTorch; malla SOMA en `.npz`, `.usda` y `.json` |

## Arquitectura y entrenamiento

GEM-X utiliza un backbone DINOv3 ViT-H+ que procesa un recorte de persona de 256x256 y un decodificador de seis capas que produce conjuntamente keypoints 2D/3D con scores de confianza, los 18056 vertices de la malla SOMA, rotaciones locales, parametros de forma (`shape_params`), parametros de escala, traslacion de camara y focal. El modelo acepta intrinsics de camara opcionales (`K` de 3x3 en pixeles de la entrada, o un tensor `[B, 3, 3]`); si no se proporcionan, se asume una camara por defecto. La entrada admite cualquier resolucion H x W >= 32, rellenada a multiplo de 32.

Segun la model card, el entrenamiento emplea video sintetico de movimiento humano renderizado a partir de datos de captura de movimiento internos de NVIDIA combinados con datos visuales del mundo real bajo licencias que permiten uso comercial; los datasets concretos no se nombran. No se documenta en la informacion disponible el numero de tokens ni si hubo etapas de RLHF o DPO. Como innovaciones tecnicas destacables, el paquete `fastforks` ofrece dos backends (`portable` y `kernels` con kernels CUDA propios), compatibilidad con `torch.compile` y exportacion a TensorRT y ONNX.

## Capacidades

- Estimacion de pose humana 2D y 3D con 77 keypoints por persona (cuerpo y manos) y scores de confianza.
- Recuperacion de malla corporal densa de 18056 vertices del modelo SOMA.
- Prediccion de rotaciones articulares (`local_rotations`), parametros de forma, escala y traslacion de camara.
- Estimacion de camara: traslacion y focal, con soporte de intrinsics externos o camara por defecto.
- Procesamiento multi-persona: acepta una caja por persona y devuelve resultados individuales.
- Soporte de entrada de resolucion variable (H x W >= 32, multiplo de 32 tras padding).
- Backends de ejecucion `portable` y `kernels`, con aceleracion por `torch.compile` y TensorRT.
- No es un modelo de lenguaje: no ofrece generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Captura de movimiento sin marcadores: a partir de video monoculo con cajas de deteccion, el modelo reconstruye la malla SOMA y las rotaciones articulares por fotograma, permitiendo animar avatares 3D sin trajes especiales.
- Realidad aumentada y filtros: la prediccion de traslacion de camara, focal y pose 3D permite anclar objetos virtuales al cuerpo del usuario en aplicaciones moviles o de escritorio.
- Analisis biomecanico y deportivo: los 77 keypoints 2D/3D con scores de confianza permiten medir angulos articulares y trayectorias de manos y cuerpo para evaluacion tecnica.
- Animacion y videojuegos: la salida de malla densa con parametros de forma y rotaciones puede retargetearse directamente a rigs SOMA para generar animaciones en produccion.
- Interaccion persona-ordenador: el seguimiento de manos y cuerpo en 3D habilita control gestual en entornos interactivos, con latencias de 100-220 ms en GPU de consumo.
- Higiene postural y ergonomia: el modelo puede procesar imagenes de camaras fijas para detectar posturas de riesgo, gracias a la salida de keypoints 3D y parametros de forma por persona.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (MPJPE, PA-MPJPE u otros) en la informacion disponible. Si se documentan mediciones de latencia y memoria en una RTX 5060 Ti 16 GB (sm_120), en fp16:

| Escenario | portable | kernels | TensorRT (fp16) | Notas |
|---|---|---|---|---|
| Inferencia, 1080x1920 | 222 ms | 110 ms | 59.3 ms (red solo sobre recortes) | kernels 2.0x vs portable |
| Inferencia, 360x640 | 76.8 ms | 39.2 ms | 37.8 ms (red solo sobre recortes) | compile: 78.5 ms |
| Primera llamada, 360x640 | 0.30 s | 0.15 s | no disponible | |
| Carga del modelo | 4.34 s | 4.55 s | no disponible | |

| Metrica de memoria (peak, MiB) | portable | kernels | TensorRT (engine + torch) |
|---|---|---|---|
| 360x640 | 2054 / 2086 | 1905 / 1988 | 3728 / 3774 |
| 1080x1920 | 2177 / 2224 | 1951 / 1988 | 3783 / 3826 |

Tiempos de preparacion: `torch.compile` 29.0-37.1 s (primera llamada en frio); construccion ONNX + engine de TensorRT 61.6-69.6 s.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2.0-2.2 GiB asignados en pico (portable) y 1.9-2.0 GiB con kernels; con TensorRT el pico conjunto engine + torch sube a unos 3.7-3.8 GiB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el modelo se ha medido en una RTX 5060 Ti 16 GB (sm_120).
- Cabe en GPU de consumo: si, con amplio margen en tarjetas de 8 GB o superiores; no se documentan pruebas en GPU sin CUDA.
- Opciones de despliegue: backends `portable` y `kernels` de `fastforks`, `torch.compile`, exportacion a ONNX y TensorRT; el backend `kernels` requiere los kernels de `fastforks/kernel-libs`.
- Latencia y throughput: 110-222 ms por imagen 1080x1920 en portable/kernels, 39-77 ms a 360x640; con TensorRT fp16 y red ejecutada solo sobre recortes de persona, 37.8-59.3 ms. No se reporta throughput en imagenes por segundo.

## Comparativa con modelos similares

La model card menciona el modelo hermano `sam-3d-body-dinov3-h`, que comparte tarea de colocacion de personas en camara. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

| Modelo | Arquitectura | Salidas | Licencia | Disponibilidad |
|---|---|---|---|---|
| GEM-X (`gem-x-body@1`) | DINOv3 ViT-H+ + decodificador 6 capas | 77 keypoints 2D/3D, malla SOMA 18056 vertices, camara | NVIDIA Open Model License + DINOv3 + Apache-2.0 | Pesos en `nvidia/GEM-X` y `nvidia/SOMA-X`; card en `fastforks/gemx` |
| `sam-3d-body-dinov3-h` | no disponible | coloca personas en camara (segun la card de GEM-X) | no disponible | no disponible |
| Otros modelos de pose 3D | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Tier experimental: la propia model card marca el modelo como experimental, por lo que su fiabilidad en produccion no esta garantizada.
- El repositorio `fastforks/gemx` no aloja pesos; la descarga depende de los repositorios de NVIDIA y de la verificacion SHA-256. Sin red o con cambios en los enlaces, el modelo no se puede cargar.
- Riesgo de alucinacion de pose en oclusiones severas, recortes parciales o personas muy pequenas: las salidas incluyen scores de confianza, pero no se documenta su calibracion.
- Licencia con condiciones: el uso comercial esta permitido por la NVIDIA Open Model License, pero requiere revisar sus terminos; el checkpoint incluye un backbone DINOv3 ViT-H+ y se asume que la DINOv3 License (Meta) tambien aplica, aunque el upstream no lo menciona.
- Requiere CUDA y PyTorch; no se documentan ejecuciones en CPU ni en aceleradores no NVIDIA.
- No se han publicado metricas de precision en la informacion disponible, por lo que no se puede comparar cuantitativamente con otros estimadores de pose 3D.
- La entrada debe rellenarse a multiplo de 32 y el backbone trabaja sobre recortes de 256x256, lo que puede degradar el detalle de manos en imagenes de baja resolucion.
- El rendimiento reportado corresponde a una unica GPU (RTX 5060 Ti 16 GB, sm_120); en arquitecturas anteriores el backend `kernels` puede no estar disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/gemx
- Pesos originales (GEM-X): https://huggingface.co/nvidia/GEM-X
- Pesos SOMA-X: https://huggingface.co/nvidia/SOMA-X
- Model card de NVIDIA GEM-X (referencia de licencia): https://huggingface.co/nvidia/GEM-X/blob/b111f2dcf3ebcf57965fd53499cb645dfa5ba25c/README.md
- Model card de NVIDIA SOMA-X: https://huggingface.co/nvidia/SOMA-X/blob/d281db2d01553f7230c56e764cec00fe27ef23f7/README.md
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Configuracion y hashes (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/pose/models/gemx/card.toml
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Codigo original de NVIDIA: https://github.com/NVlabs/GEM-X (commit `4aef1452e5df`)
- Checkpoint `body_s240000.ckpt`: https://huggingface.co/nvidia/GEM-X/resolve/b111f2dcf3ebcf57965fd53499cb645dfa5ba25c/body_s240000.ckpt
