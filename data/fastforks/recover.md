# fastforks/recover

## Resumen

ReCoVEr es un modelo de estimación de flujo óptico (optical flow) publicado en ICCV 2025 por Kiefhaber, Roth y Schaub-Meyer, y empaquetado en el repositorio `fastforks/recover` como tarjeta de modelo para el ecosistema fastforks. Su innovación principal es prescindir del cost volume y de la pirámide de correlación: en lugar de calcular correlaciones entre características de ambos fotogramas, un codificador de contexto procesa las dos imágenes concatenadas (6 canales, stride 8) y regresa un flujo inicial que un bloque de actualización tipo SEA-RAFT refina en 4 iteraciones con upsampling convexo. Esto reduce drásticamente el coste computacional y de memoria frente a arquitecturas comparables.

El repositorio no aloja pesos: actúa como tarjeta de modelo que apunta a los checkpoints originales de `visinf/ReCoVEr` y verifica su integridad mediante SHA-256. Se ofrecen tres variantes con distintos codificadores de contexto: `recover-cx` (ConvNeXt-T, la más precisa), `recover-rn` (ResNet34) y `recover-mn` (MobileNetV3-Large, la más rápida). Según el autor, la variante CX alcanza precisión de estado del arte con 1,2x la velocidad y 1/6 de la memoria de modelos comparables, mientras que MN procesa Full HD a 20 FPS en 500 MB.

Es relevante ahora porque demuestra que es posible mantener precisión competitiva en flujo óptico eliminando componentes costosos (correlación y cost volume), lo que facilita el despliegue en tiempo real en GPUs de consumo y en pipelines de visión por computador en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de flujo óptico sin cost volume: codificador de contexto (ConvNeXt-T / ResNet34 / MobileNetV3-Large) + bloque de actualización tipo SEA-RAFT con 4 iteraciones y upsampling convexo |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de cualquier H x W >= 64, con padding a múltiplo de 8) |
| Tipos de cuantizacion | fp16 y fp32 (según la model card); no se mencionan cuantizaciones de enteros |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | BSD-3-Clause (código y pesos) |
| Formato de pesos | `.pth` (PyTorch), descargados desde los releases de `visinf/ReCoVEr`; este repositorio no aloja pesos |

## Arquitectura y entrenamiento

ReCoVEr elimina el cost volume y la pirámide de correlación presentes en arquitecturas clásicas de flujo óptico como RAFT. En su lugar, un codificador de contexto procesa ambos fotogramas concatenados (6 canales de entrada) y regresa un flujo inicial; después, un bloque de actualización inspirado en SEA-RAFT refina ese flujo durante 4 iteraciones, aplicando upsampling convexo al final. Como el entrenamiento elimina la entrada de correlación, en inferencia no se ejecuta ningún codificador de características ni pirámide de correlación, lo que explica la reducción de memoria y latencia. El modelo se porta desde el código original de `visinf/ReCoVEr` (commit `503a27e38bad`).

El entrenamiento sigue las etapas del repositorio original: primero TartanAir, luego FlyingChairs (Freiburg), después FlyingThings3D (parte de SceneFlow) y finalmente una mezcla de FlyingThings3D, Sintel, KITTI 2015 y HD1K (TSKH). Los datasets empleados incluyen TartanAir, FlyingChairs, Freiburg SceneFlow (FlyingThings3D, Driving, Monkaa), MPI Sintel, KITTI stereo/optical flow 2012 y 2015, y HCI HD1K. No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de visión.

## Capacidades

- Estimación de flujo óptico denso entre dos fotogramas RGB consecutivos: devuelve por píxel el desplazamiento (dx, dy en píxeles) del primer fotograma al segundo.
- Tres variantes con distinto compromiso precisión/velocidad: `recover-cx` (más precisa), `recover-rn` (intermedia) y `recover-mn` (más rápida).
- Entrada de tamaño arbitrario: cualquier H x W >= 64, con padding a múltiplo de 8.
- Ejecución en fp16 y fp32; soporte de `torch.compile` y TensorRT (fp16).
- Backends `portable` (PyTorch) y `kernels` (kerneels personalizados en `fastforks/kernels`).
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües; es un modelo puramente de visión.
- No se menciona modo de pensamiento (thinking), visión de lenguaje, audio ni otras capacidades especiales.

## Casos de uso

- Estimación de movimiento en vídeo en tiempo real: `recover-mn` procesa Full HD (1080x1920) a unos 42 ms por par en backend `kernels` (≈20 FPS) con 580 MiB de memoria asignada, adecuado para vigilancia, análisis de tráfico o robótica embebida con GPU de consumo.
- Estabilización de vídeo y postproducción: el flujo denso por píxel permite calcular trayectorias de movimiento para estabilización, interpolación de fotogramas o retiming; `recover-cx` ofrece la mayor precisión para aplicaciones donde la calidad prima sobre la latencia.
- Odometría visual y navegación de robots o vehículos: el flujo entre fotogramas consecutivos alimenta estimación de ego-movimiento y detección de obstáculos; la baja memoria (≈0,7 GiB pico en `recover-cx` a 1080x1920) facilita su integración en plataformas con recursos limitados.
- Análisis de escenas deportivas o de multitudes: el flujo denso permite cuantificar velocidad y dirección de movimiento de personas u objetos, útil en analítica de vídeo y seguimiento.
- Compresión y codificación de vídeo: el flujo óptico se emplea como vector de movimiento para predicción inter-fotograma; la variante `recover-mn` ofrece el mejor equilibrio velocidad/memoria para pipelines de codificación.
- Detección de anomalías y eventos en vídeo: cambios bruscos en el campo de flujo (p. ej. caídas, colisiones, intrusiones) pueden detectarse comparando el flujo estimado entre fotogramas consecutivos con patrones esperados.
- Interpolación de fotogramas para vídeo a cámara lenta: el flujo denso entre dos fotogramas permite sintetizar fotogramas intermedios; `recover-cx` con TensorRT (47,5 ms a 1080x1920) reduce la latencia en pipelines de producción.

## Benchmarks y rendimiento

La model card incluye datos de velocidad y memoria en una RTX 5060 Ti 16 GB (sm_120), en resolución 1080x1920 sobre datos sintéticos. No se han publicado en la información disponible resultados completos de benchmarks de precisión (EPE / Fl-all) para todas las variantes: la tabla de precisión aparece truncada en la model card proporcionada.

### Velocidad y memoria (1080x1920, RTX 5060 Ti 16 GB)

| Modelo | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Aceleración vs original | Memoria pico portable (MiB alloc/reserved) |
|---|---|---|---|---|---|
| `recover-cx` | 179 | 107 | 89,8 | 2,0x | 733 / 892 |
| `recover-mn` | 103 | 45,5 | 41,8 | 2,5x | 580 / 676 |
| `recover-rn` | 130 | 64,1 | 51,3 | 2,5x | 590 / 672 |

### Con `torch.compile` y TensorRT (1080x1920)

| Modelo | Portable (ms) | Compile (ms) | TensorRT fp16 (ms) | Kernels (ms) | Memoria pico compile (MiB) | Memoria pico TensorRT (MiB) |
|---|---|---|---|---|---|---|
| `recover-cx` | 107 | 89,9 | 47,5 | 89,8 | 504 / 572 | 603 / 632 |
| `recover-mn` | 45,5 | 32,2 | 21,2 | 41,8 | 365 / 416 | 425 / 466 |
| `recover-rn` | 64,1 | 48,8 | 28,9 | 51,3 | 375 / 432 | 419 / 466 |

### Arranque y primera llamada (375x1242)

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| `recover-cx` | 3,28 | 0,19 | 0,47 | 0,74 | 0,46 | 0,35 |
| `recover-mn` | 2,03 | 0,26 | 0,48 | 0,53 | 1,08 | 1,05 |
| `recover-rn` | 2,44 | 0,18 | 0,60 | 0,51 | 0,49 | 0,36 |

### Precisión (fragmento disponible)

| Variante | Dataset | Original fp32 (EPE / Fl-all %) | Original fp16 (EPE / Fl-all %) | Portable (EPE / Fl-all %) |
|---|---|---|---|---|
| `recover-cx` | KITTI 2015 train | 1,044 / 2,86 | 1,045 / 2,86 | (dato truncado en la información disponible) |

No se han publicado en la información disponible el resto de resultados de precisión (Sintel, KITTI, HD1K, etc.) para las tres variantes.

## Requisitos de hardware

- VRAM estimada para inferencia a 1080x1920: `recover-cx` ≈ 0,7 GiB asignados (0,9 GiB reservados); `recover-mn` y `recover-rn` ≈ 0,6 GiB asignados (0,7 GiB reservados), en backend portable fp16.
- Con `torch.compile` la memoria pico baja a 365–504 MiB asignados según variante; con TensorRT (fp16) se sitúa en 419–603 MiB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; los benchmarks se realizaron en una RTX 5060 Ti 16 GB (sm_120). El modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 o superiores, y también en GPUs de datacenter (A100, H100) aunque el modelo es pequeño y no las aprovecha.
- Cabe en GPUs de consumo con 4 GB o más de VRAM, dado el bajo pico de memoria (≈0,6–0,9 GiB).
- Opciones de despliegue: PyTorch (backend portable), kernels personalizados de `fastforks/kernels`, `torch.compile`, TensorRT (fp16) mediante exportación ONNX + construcción de engine. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput estimados a 1080x1920 en RTX 5060 Ti 16 GB: `recover-cx` 89,8 ms con kernels (≈11 FPS) y 47,5 ms con TensorRT fp16 (≈21 FPS); `recover-mn` 41,8 ms con kernels (≈24 FPS) y 21,2 ms con TensorRT fp16 (≈47 FPS); `recover-rn` 51,3 ms con kernels (≈19 FPS) y 28,9 ms con TensorRT fp16 (≈35 FPS).
- Tiempo de carga: 0,18–0,60 s en backend portable o kernels (frente a 2,0–3,3 s del código original).
- Preparación de TensorRT: 34–57 s de construcción de engine ONNX + TensorRT según variante; `torch.compile` en frío: 9–14 s.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de benchmarks comparativos con otros modelos de flujo óptico (como RAFT, SEA-RAFT o FlowFormer) más allá de las afirmaciones del autor de que `recover-cx` alcanza precisión de estado del arte con 1,2x la velocidad y 1/6 de la memoria de modelos comparables. La tabla de precisión de la model card está truncada, por lo que no es posible ofrecer una comparativa numérica fiable.

| Modelo | Parametros | Contexto | Precisión (EPE KITTI 2015) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `recover-cx` | no disponible | no aplica | 1,044 (fp32) | BSD-3-Clause | Pesos en `visinf/ReCoVEr` |
| `recover-rn` | no disponible | no aplica | no disponible | BSD-3-Clause | Pesos en `visinf/ReCoVEr` |
| `recover-mn` | no disponible | no aplica | no disponible | BSD-3-Clause | Pesos en `visinf/ReCoVEr` |
| Modelos comparables (RAF T, SEA-RAFT, FlowFormer) | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio `fastforks/recover` no aloja pesos: solo contiene la tarjeta de modelo. Es necesario descargar los checkpoints desde los releases de `visinf/ReCoVEr` y verificar su SHA-256 (hashes completos en `card.toml`).
- La model card califica el modelo como "experimental" (tier: experimental); no debe asumirse estabilidad de API ni de resultados en producción sin validación previa.
- La licencia BSD-3-Clause permite uso comercial, pero la model card advierte que el paquete original es de uso de investigación ("research-use package; check them before any other use"); conviene revisar los ficheros de licencia antes de un despliegue comercial.
- La información de precisión (EPE / Fl-all) está truncada en la model card proporcionada; no es posible verificar el rendimiento en Sintel, KITTI o HD1K para todas las variantes.
- No se dispone de información sobre sesgos del modelo ni sobre su comportamiento en dominios distintos a los datasets de entrenamiento (TartanAir, FlyingChairs, FlyingThings3D, Sintel, KITTI, HD1K); el rendimiento fuera de esos dominios no está garantizado.
- El modelo solo procesa pares de imágenes RGB consecutivas; no maneja secuencias largas ni mantiene estado entre fotogramas.
- La entrada debe tener H y W >= 64 y se rellena (padding) a múltiplo de 8; resoluciones muy pequeñas o no múltiplos de 8 pueden requerir preprocesado adicional.
- No se mencionan cuantizaciones de enteros (int8, int4); el despliegue en fp16 requiere GPU con soporte de fp16 (o TensorRT fp16).
- El backend `kernels` requiere los kernels personalizados de `fastforks/kernels`; el backend `portable` es la opción por defecto sin dependencias adicionales.
- Los benchmarks se realizaron en una RTX 5060 Ti 16 GB (sm_120); el rendimiento en otras GPUs puede variar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/recover
- Código fastforks: https://github.com/kleinicke/fastforks
- Kernels fastforks: https://huggingface.co/fastforks/kernels
- Código original ReCoVEr: https://github.com/visinf/ReCoVEr (commit `503a27e38bad`)
- Pesos originales (releases): https://github.com/visinf/ReCoVEr/releases/download/0.1/ckpt.tar.gz
- Licencia original: https://github.com/visinf/ReCoVEr/blob/503a27e38bad1080bd29da91df74c5523e11f8d8/LICENSE
- Benchmarks fastforks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- `card.toml` con hashes SHA-256: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/flow/models/recover/card.toml
- Paper: Kiefhaber, Roth & Schaub-Meyer, ICCV 2025 (referenciado en la model card; no se proporciona URL directa en la información disponible)
