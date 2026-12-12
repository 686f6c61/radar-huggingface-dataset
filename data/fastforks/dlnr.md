# fastforks/dlnr

## Resumen

DLNR es una red neuronal para estimación de disparidad estéreo (stereo matching) propuesta por Zhao et al. en 2023, distribuida en el ecosistema fastforks. El modelo toma un par de imágenes rectificadas izquierda/derecha y produce un mapa de disparidad en píxeles de la vista izquierda, a partir del cual puede derivarse profundidad mediante la focal y la línea base de la cámara. Combina un extractor de características Restormer con atención de canal, una pirámide de correlación 1-D al estilo RAFT-Stereo y actualizaciones LSTM de tres niveles con refinamiento por normalización, ejecutando 10 iteraciones.

Este repositorio de Hugging Face no contiene pesos: es únicamente una ficha de modelo (model card) del proyecto fastforks, que descarga los pesos originales de los autores y los verifica contra un SHA-256. La relevancia práctica está en el rendimiento medido: sobre Middlebury 2014 a 994x1482, el backend `kernels` reduce el tiempo de inferencia a 214 ms frente a los 978 ms del código original en fp32, con un pico de memoria de 1236 MiB frente a 3004 MiB.

El modelo se ofrece en dos variantes de pesos (`dlnr-middlebury@1` y `dlnr-sceneflow@1`), ambas con licencia de código MIT y uso comercial indicado como permitido (asumiendo la licencia del código original). Está pensado para investigación y producción en visión por computador estéreo, con soporte de entrada de cualquier resolución mayor o igual a 32 píxeles, redondeada a múltiplo de 32.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red estéreo híbrida: extractor Restormer con atención de canal, pirámide de correlación 1-D estilo RAFT-Stereo, actualizaciones LSTM de 3 niveles con refinamiento por normalización, 10 iteraciones |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de cualquier H x W >= 32, múltiplo de 32) |
| Tipos de cuantización | fp32, fp16 (soportado en backend portable y kernels); ONNX + TensorRT fp16 |
| Idiomas soportados | no aplica (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Código MIT; pesos sin licencia separada declarada por los autores; uso comercial indicado como permitido (asumido de la licencia del código) |
| Formato de pesos | `.pth` (PyTorch); exportable a ONNX y TensorRT |
| Tarea | depth-estimation / stereo-matching |
| Salida | mapa de disparidad (píxeles, vista izquierda) |
| Backends | `portable`, `kernels` |
| Variantes | `dlnr-middlebury@1` (SHA-256 `57e46b8fed66`), `dlnr-sceneflow@1` (SHA-256 `76e5e6669491`) |
| Datos de entrenamiento | Freiburg SceneFlow (FlyingThings3D, Driving, Monkaa) |
| Librería | fastforks |

## Arquitectura y entrenamiento

DLNR sigue el paradigma iterativo de RAFT-Stereo. El extractor de características emplea bloques Restormer con atención de canal para obtener representaciones multi-escala de cada imagen del par estéreo. Sobre esas representaciones se construye una pirámide de correlación 1-D que captura la similitud a lo largo del eje de disparidad. Un módulo de actualización basado en LSTM opera en tres niveles de resolución y refina iterativamente el mapa de disparidad, con un paso final de refinamiento por normalización. El número de iteraciones es fijo en 10.

El entrenamiento utiliza el dataset sintético Freiburg SceneFlow, compuesto por FlyingThings3D, Driving y Monkaa. No se documenta en la información disponible el número de tokens ni la composición detallada del dataset, ni si hubo etapas de ajuste fino con RLHF o DPO (no aplicables a esta tarea). La innovación principal del trabajo original es el uso de atención de canal de alta frecuencia en el extractor, orientado a preservar detalles finos en regiones con textura y bordes.

El paquete fastforks añade dos backends de ejecución: `portable` (implementación PyTorch estándar, fp16 o fp32) y `kernels` (kernels optimizados, con aceleración de hasta 2,8x frente al código original y 1,9x frente a portable). También se documenta la exportación a ONNX y la construcción de motores TensorRT fp16.

## Capacidades

- Estimación de disparidad estéreo densa a partir de un par de imágenes rectificadas izquierda/derecha.
- Generación de mapas de profundidad derivados de la disparidad (con focal y línea base conocidas).
- Procesamiento de entradas de cualquier resolución H x W mayor o igual a 32, redondeada a múltiplo de 32.
- Ejecución en fp32 y fp16, con backend portable y kernels optimizados.
- Exportación a ONNX y TensorRT para despliegue de baja latencia.
- Dos checkpoints especializados: `dlnr-middlebury` (ajustado a escenas Middlebury) y `dlnr-sceneflow` (entrenado en SceneFlow).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.

## Casos de uso

- Reconstrucción 3D y fotogrametría: a partir del mapa de disparidad se obtiene la profundidad por píxel, lo que permite generar nubes de puntos densas para modelado de escenas, escaneo de objetos o documentación de patrimonio. El modelo es adecuado por su resolución densa y su bajo consumo de memoria en el backend kernels (1236 MiB a 994x1482).
- Robótica móvil y navegación: un par estéreo calibrado alimenta al modelo para obtener profundidad en tiempo real. Con 52,8 ms a 480x640 en backend kernels, es viable en bucles de control a más de 15 FPS en una RTX 5060 Ti.
- Vehículos autónomos y ADAS: detección de obstáculos y estimación de distancia a partir de cámaras estéreo. La variante `dlnr-sceneflow` está entrenada en escenas de conducción (Driving de SceneFlow), lo que la hace adecuada para este dominio.
- Inspección industrial y metrología: medición de profundidad en líneas de producción con cámaras estéreo fijas, aprovechando la consistencia del backend kernels y la posibilidad de exportar a TensorRT (241 ms a 994x1482).
- Realidad aumentada y captura volumétrica: generación de mapas de profundidad por fotograma para oclusión y composición. La latencia de 126,7 ms a 720x1280 en kernels permite procesamiento cuasi-interactivo.
- Drones y UAV: estimación de profundidad a bordo con GPUs de consumo. El modelo cabe en 16 GB y procesa 1080x1920 en 297,2 ms con 1617 MiB de pico en kernels.
- Investigación en visión estéreo: reproducción de resultados con verificación SHA-256 de pesos, útil para comparativas reproducibles frente a otros métodos estéreo.

## Benchmarks y rendimiento

Los datos disponibles son de velocidad, memoria y precisión del propio modelo; no se comparan con otros modelos estéreo en la información proporcionada.

### Precisión en datasets públicos

| Variante | Dataset | Original fp32 (bad > 1 px % / EPE) | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|---|
| `dlnr-sceneflow` | ETH3D two-view train | 30,26 / 5,931 | 30,27 / 5,924 | 30,26 / 5,935 | 30,26 / 5,940 | 30,27 / 5,944 |
| `dlnr-sceneflow` | Middlebury 2014 trainingH (bad > 2 px % / EPE) | 11,42 / 1,650 | 11,43 / 1,650 | no disponible | no disponible | no disponible |

### Velocidad y memoria (Middlebury 2014 half, 994x1482, RTX 5060 Ti 16 GB)

| Modelo | Tiempo original fp32 | Original | Portable | Kernels | Aceleración kernels vs original | vs portable | Pico memoria original (MiB) | Portable | Kernels |
|---|---|---|---|---|---|---|---|---|---|
| `dlnr-middlebury` | 978 ms | 598 ms | 398 ms | 214 ms | 2,8x | 1,9x | 3004 / 3552 | 2635 / 3142 | 1236 / 1606 |

### Velocidad y memoria a tamaños fijos

| Modelo | Modo | 480x640 | 720x1280 | 1080x1920 | 12 MP (3000x4000) |
|---|---|---|---|---|---|
| `dlnr-middlebury` | portable | 81,8 ms / 623 / 774 MiB | 235,4 ms / 1651 / 2134 MiB | 548,9 ms / 3617 / 4726 MiB | OOM |
| `dlnr-middlebury` | kernels | 52,8 ms / 372 / 470 MiB | 126,7 ms / 815 / 1070 MiB | 297,2 ms / 1617 / 1958 MiB | 1775,1 ms / 8572 / 12080 MiB |
| `dlnr-sceneflow` | portable | 81,8 ms / 623 / 774 MiB | 235,2 ms / 1651 / 2134 MiB | 549,1 ms / 3617 / 4726 MiB | OOM |
| `dlnr-sceneflow` | kernels | 52,9 ms / 372 / 470 MiB | 126,8 ms / 815 / 1070 MiB | 297,4 ms / 1617 / 1958 MiB | 1775,1 ms / 8572 / 12080 MiB |

### torch.compile y TensorRT (994x1482)

| Modelo | Portable | Compile | TensorRT fp16 | Kernels | Preparación compile | ONNX + engine | Pico MiB portable | Compile | Kernels | TensorRT |
|---|---|---|---|---|---|---|---|---|---|---|
| `dlnr-middlebury` | 399 ms | 303 ms | 241 ms | 215 ms | 67,9 s | 156 s | 1502 / 1976 | 1343 / 1692 | 851 / 982 | 1455 / 1546 |
| `dlnr-sceneflow` | 398 ms | 301 ms | 241 ms | 214 ms | 69,0 s | 161 s | 2635 / 3142 | 1343 / 1672 | 1236 / 1606 | 1711 / 1784 |

### Carga y primera llamada (375x1242)

| Modelo | Carga original | Portable | Kernels | Primera llamada original | Portable | Kernels |
|---|---|---|---|---|---|---|
| `dlnr-middlebury` | 0,83 s | 0,55 s | 0,79 s | 1,71 s | 1,05 s | 0,57 s |
| `dlnr-sceneflow` | 0,83 s | 0,63 s | 0,26 s | 1,71 s | 0,40 s | 0,21 s |

## Requisitos de hardware

- VRAM estimada: 372 MiB de pico asignado a 480x640 en backend kernels; 815 MiB a 720x1280; 1617 MiB a 1080x1920; 8572 MiB a 12 MP (3000x4000). En backend portable, 3617 MiB de pico a 1080x1920 y OOM a 12 MP.
- GPU recomendadas: RTX 5060 Ti 16 GB es el hardware de referencia de los benchmarks (sm_120). Cualquier GPU con al menos 4 GB de VRAM puede ejecutar resoluciones moderadas en backend kernels; para 12 MP se recomienda 12 GB o más.
- Cabe en GPU de consumo: sí, en RTX 3060, 4060, 4090, etc. La resolución máxima práctica depende de la VRAM; a 1988x2880 se midieron 10,1 GiB de pico asignado y 12,7 GiB reservado.
- Opciones de despliegue: fastforks con backends `portable` y `kernels`; exportación a ONNX y TensorRT fp16; `torch.compile` (303 ms a 994x1482 frente a 399 ms en portable).
- Latencia y throughput: 52,8 ms a 480x640 en kernels (unas 19 FPS); 126,7 ms a 720x1280 (unas 8 FPS); 297,2 ms a 1080x1920 (unas 3,4 FPS); 214 ms a 994x1482 en Middlebury. La primera llamada en kernels es de 0,21 a 0,57 s.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de benchmarks frente a otros modelos estéreo (por ejemplo, RAFT-Stereo, CREStereo o IGEV-Stereo), por lo que no es posible establecer una comparativa numérica fiable. Los datos de precisión y velocidad disponibles corresponden únicamente a DLNR en sus distintas configuraciones de backend.

| Modelo | Parámetros | Contexto | Precisión ETH3D | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DLNR (`dlnr-sceneflow`) | no disponible | no aplica | 30,26 bad > 1 px % / 5,931 EPE (fp32) | MIT (código) | Hugging Face (ficha) + GitHub autores |
| RAFT-Stereo | no disponible | no aplica | no disponible | no disponible | no disponible |
| CREStereo | no disponible | no aplica | no disponible | no disponible | no disponible |
| IGEV-Stereo | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene pesos: solo la ficha del modelo. La descarga de pesos se realiza desde los enlaces de los autores y se verifica contra SHA-256; sin esa verificación no hay garantía de integridad.
- La licencia de los pesos no está declarada de forma separada por los autores. El uso comercial se indica como permitido asumiendo la licencia MIT del código, pero conviene revisar los términos antes de un despliegue en producción.
- El modelo requiere pares de imágenes rectificadas y calibradas; no realiza rectificación ni calibración por sí mismo.
- La entrada debe ser múltiplo de 32 en ambas dimensiones; resoluciones no múltiplos requieren padding, lo que puede afectar a los bordes.
- En backend portable, la resolución de 12 MP (3000x4000) produce OOM en el hardware de referencia; para resoluciones muy altas es necesario el backend kernels o TensorRT.
- El modelo está entrenado en datos sintéticos (SceneFlow) y ajustado en Middlebury; puede degradarse en dominios visuales muy distintos (condiciones nocturnas, imágenes térmicas, escenas sin textura).
- No hay información sobre sesgos demográficos ni geográficos, pero al ser un modelo de visión pueden aparecer sesgos derivados de la composición del dataset de entrenamiento.
- No se documentan métricas de robustez ante oclusiones, superficies reflectantes o regiones sin textura, que son casos habitualmente problemáticos en stereo matching.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/dlnr
- Código fastforks: https://github.com/kleinicke/fastforks
- Kernels para backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original (High-frequency-Stereo-Matching-Network): https://github.com/David-Zhao-1997/High-frequency-Stereo-Matching-Network
- Commit de referencia del código original: https://github.com/David-Zhao-1997/High-frequency-Stereo-Matching-Network/tree/c10475fe30ff198781ecc7c712c24c781ff05096
- Licencia del código original (README, línea 84): https://github.com/David-Zhao-1997/High-frequency-Stereo-Matching-Network/blob/c10475fe30ff198781ecc7c712c24c781ff05096/README.md#L84
- Pesos `DLNR_Middlebury.pth`: https://github.com/David-Zhao-1997/High-frequency-Stereo-Matching-Network/releases/download/v1.0.0/DLNR_Middlebury.pth
- Pesos `DLNR_SceneFlow.pth`: https://github.com/David-Zhao-1997/High-frequency-Stereo-Matching-Network/releases/download/v1.0.0/DLNR_SceneFlow.pth
- Hashes completos (`card.toml`): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/stereo/models/dlnr/card.toml
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
