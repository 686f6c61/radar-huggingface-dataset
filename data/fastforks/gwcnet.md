# fastforks/gwcnet

## Resumen

GwcNet (Guo et al. 2019) es una red neuronal convolucional para *stereo matching* (emparejamiento estereoscópico) que estima un mapa de disparidad a partir de un par de imágenes izquierda/derecha rectificadas. El modelo combina un *cost volume* 3D construido mediante correlación por grupos (*group-wise correlation*), una pila de hourglasses 3D y una regresión final por *soft-argmin* con una disparidad máxima de 192 píxeles.

Esta ficha corresponde al paquete `fastforks/gwcnet`, un repositorio de solo *model card* publicado por el proyecto fastforks: no aloja los pesos, sino que descarga los checkpoints originales de los autores y los verifica contra hashes SHA-256. Están disponibles dos variantes (`gwcnet-g-sceneflow@1` y `gwcnet-gc-sceneflow@1`), entrenadas sobre el dataset sintético Freiburg SceneFlow (FlyingThings3D, Driving y Monkaa).

Su relevancia actual radica en la optimización de inferencia: el backend `kernels` reduce el tiempo de inferencia a 77,2 ms en 994x1482 (frente a 604 ms en la implementación original en fp32, una aceleración de 4,6x) y rebaja el pico de memoria de 5105 MiB a 1025 MiB en `gwcnet-g-sceneflow`, lo que facilita el despliegue en GPU de consumo.

## Especificaciones ténicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN de matching estéreo con cost volume 3D por correlación por grupos (*group-wise correlation*), pila de hourglasses 3D y regresión por soft-argmin (disparidad máxima 192) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada de cualquier H x W >= 32, con padding a múltiplo de 32 |
| Tipos de cuantización | no disponible (fp32 y fp16 documentados) |
| Idiomas soportados | no disponible (tarea de visión, sin componente lingüístico) |
| Licencia | Código MIT; licencia de pesos no declarada por los autores ("other", see-model-card; fastforks asume MIT a partir del código) |
| Formato de pesos | no disponible (los checkpoints originales son `.ckpt`; el repo fastforks no aloja pesos) |

## Arquitectura y entrenamiento

GwcNet construye un cost volume 3D agrupando los canales de las características extraídas de ambas vistas y calculando correlaciones por grupo, en lugar de una concatenación directa. Sobre ese volumen se aplican varias pilas de *hourglass* 3D para regularizar el coste, y finalmente una regresión *soft-argmin* que estima la disparidad de forma subpíxel, con un rango de disparidad máximo de 192 píxeles. La red acepta pares estéreo rectificados de cualquier tamaño H x W >= 32, rellenados (*padding*) hasta un múltiplo de 32.

El entrenamiento utiliza el dataset sintético Freiburg SceneFlow (FlyingThings3D, Driving y Monkaa). No se dispone de detalles sobre el número de tokens (no aplica), composición exacta del dataset, ni si se empleó RLHF/DPO (no aplica en un modelo de visión). El código original es de Guo et al. (2019) y el empaquetado fastforks ofrece dos backends: `portable` (PyTorch) y `kernels` (kernels CUDA optimizados alojados en `fastforks/kernel-libs`), además de soporte documentado para `torch.compile` y TensorRT.

## Capacidades

- Estimación de disparidad estéreo a partir de un par de imágenes izquierda/derecha rectificadas, devolviendo un mapa de disparidad en píxeles para la vista izquierda.
- Procesamiento de imágenes de alta resolución: probado hasta 3000x4000 (12 MP) en backend `portable` con fp16.
- Ejecución en dos backends: `portable` (PyTorch) y `kernels` (kernels CUDA optimizados).
- Modos de despliegue acelerado: `torch.compile` y TensorRT (fp16).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- Capacidad especial: estimación de profundidad a partir de estéreo (pipeline `depth-estimation`), con salida directa de disparidad.

## Casos de uso

- Vehículos autónomos y ADAS: la red estima disparidad densa a partir de cámaras estéreo rectificadas; su rango de disparidad de 192 píxeles y su capacidad para 1080x1920 (358,5 ms con backend `kernels`) la hacen apta para percepción en tiempo real en plataformas con GPU de consumo.
- Robótica y navegación indoor: cálculo de mapas de profundidad a partir de pares estéreo para evitación de obstáculos y planificación de trayectorias, aprovechando la resolución de entrada flexible (múltiplo de 32).
- Reconstrucción 3D y fotogrametría: generación de nubes de puntos y mallas a partir de pares estéreo capturados con cámaras calibradas, con soporte de imágenes de hasta 12 MP para detalle fino.
- Inspección industrial y metrología: medición de disparidad en líneas de producción con cámaras estéreo fijas, usando el backend `kernels` para mantener latencias bajas (50,9 ms en 480x640).
- Realidad aumentada y efectos visuales: extracción de profundidad para composición de elementos virtuales o conversión 2D a estéreo, con la ventaja de que `portable` maneja 12 MP sin agotar memoria.
- Investigación en visión por computador: referencia reproducible para comparar algoritmos de stereo matching, con hashes SHA-256 verificados y benchmarks documentados frente a la implementación original.

## Benchmarks y rendimiento

Los datos disponibles corresponden a tiempos de inferencia, memoria y precisión de disparidad, no a benchmarks de lenguaje (MMLU, HumanEval, GSM8K no aplican).

### Velocidad y memoria (Middlebury 2014 half, 994x1482; RTX 5060 Ti 16 GB)

| Modelo | Original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Pico memoria allocated/reserved (MiB): original | Portable | Kernels |
|---|---|---|---|---|---|---|---|---|
| `gwcnet-g-sceneflow` | 604 | 352 | 335 | 77,2 | 4,6x | 5105 / 5414 | 1620 / 1920 | 1025 / 1302 |
| `gwcnet-gc-sceneflow` | 632 | 365 | 353 | 257 | 1,4x | 5887 / 6214 | 2082 / 2402 | 1768 / 1962 |

### Precisión en ETH3D two-view train (bad > 1 px % / EPE)

| Variante | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `gwcnet-gc-sceneflow` | 10,97 / 1,794 | 10,97 / 1,794 | 10,95 / 1,787 | 10,97 / 1,794 | 10,96 / 1,793 |

### Tamaño fijo (tiempo ms / pico allocated / pico reserved en MiB)

| Modelo | Modo | 480x640 | 720x1280 | 1080x1920 | 3000x4000 (12 MP) |
|---|---|---|---|---|---|
| `gwcnet-g-sceneflow` | portable | 69,2 / 418 / 586 | 219,1 / 1254 / 1776 | 502,0 / 2764 / 3874 | 2911,8 (n=3) / 13647 / 15104 |
| `gwcnet-g-sceneflow` | kernels | 50,9 / 393 / 526 | 156,0 / 1112 / 1590 | 358,5 / 2412 / 3464 | OOM |
| `gwcnet-gc-sceneflow` | portable | 71,2 / 418 / 442 | 224,5 / 1255 / 1688 | 514,1 / 2766 / 3680 | 2981,7 (n=3) / 13924 / 14002 |
| `gwcnet-gc-sceneflow` | kernels | 54,9 / 394 / 468 | 167,5 / 1114 / 1534 | 385,9 / 2415 / 3300 | OOM |

Nota: los benchmark de precisión completos figuran en la model card, pero solo se ha podido extraer la fila de ETH3D mostrada; el resto de datasets queda como no disponible en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: en 1080x1920, entre 2,4 y 3,9 GiB según backend y variante; en 12 MP (3000x4000), aproximadamente 13,5–15,1 GiB con backend `portable`. Con backend `kernels` a 12 MP se produce OOM en la RTX 5060 Ti de 16 GB.
- GPU recomendadas: RTX 5060 Ti 16 GB es el hardware de referencia de los benchmarks; para 12 MP en backend `kernels` se necesitaría más VRAM (p. ej. A100/H100) o usar `portable`.
- Cabe en GPU de consumo: sí, en 480x640 y 720x1280 con cualquier backend; en 1080x1920 con `kernels` el pico es de 2412–3464 MiB.
- Opciones de despliegue: backends `portable` y `kernels` de fastforks, `torch.compile` y TensorRT. No se documenta integración con vLLM, llama.cpp ni Ollama (no aplica a este tipo de modelo).
- Latencia y throughput: 77,2 ms (g) y 257 ms (gc) en 994x1482 con `kernels`; 50,9/54,9 ms en 480x640; 156,0/167,5 ms en 720x1280; 358,5/385,9 ms en 1080x1920. Arranque: carga de 0,25–0,38 s y primera llamada de 0,04 s con `kernels`. La preparación de TensorRT requiere 66,0–117 s de build.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Disparidad máx. | Contexto de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GwcNet (fastforks) | CNN estéreo, cost volume 3D | no disponible | 192 px | H x W >= 32, padding a múltiplo de 32 | Código MIT; pesos con licencia no declarada | Pesos en Drive de los autores; repo fastforks |
| GwcNet original (Guo et al.) | CNN estéreo, cost volume 3D | no disponible | 192 px | igual | MIT (código) | GitHub xy-guo/GwcNet |
| Otras redes estéreo (PSMNet, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de resultados comparativos con modelos de la misma categoría distintos de las dos variantes de GwcNet.

## Limitaciones y advertencias

- El repositorio `fastforks/gwcnet` no aloja pesos: la descarga de checkpoints desde Google Drive depende de enlaces externos que pueden caducar o cambiar.
- La licencia de pesos no está declarada explícitamente por los autores; fastforks asume MIT a partir del código, pero conviene verificar antes de uso comercial.
- Los benchmarks se han realizado en una sola GPU (RTX 5060 Ti 16 GB, sm_120) y arquitectura; el rendimiento en otras GPU puede diferir.
- Con backend `kernels` a 12 MP (3000x4000) se produce OOM en 16 GB de VRAM.
- Requiere pares estéreo rectificados; la precisión disminuye si las imágenes no están calibradas/rectificadas correctamente.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, tool calling ni multilingüe, y las métricas tipo MMLU no aplican.
- Riesgo inherente de alucinación en zonas oclusas o sin textura: la disparidad en regiones no visibles se interpola y puede ser incorrecta.
- La disparidad máxima de 192 píxeles limita el rango de profundidad en escenas con gran paralaje.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/gwcnet
- Código fastforks: https://github.com/kleinicke/fastforks
- Kernels para backend: https://huggingface.co/fastforks/kernel-libs
- Código original GwcNet: https://github.com/xy-guo/GwcNet (commit `0987074f48b0`)
- Evidencia de licencia: https://github.com/xy-guo/GwcNet/blob/0987074f48b098c6e975a58ca5aacf233b0fb0eb/README.md#L27
- `card.toml` con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/stereo/models/gwcnet/card.toml
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Pesos `gwcnet-g-sceneflow`: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1qiOTocPfLaK9effrLmBadqNtBKT4QX4S
- Pesos `gwcnet-gc-sceneflow`: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1qiOTocPfLaK9effrLmBadqNtBKT4QX4S
