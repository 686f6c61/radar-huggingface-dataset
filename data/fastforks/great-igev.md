# fastforks/great-igev

## Resumen

GREAT-IGEV es un modelo de estimación de disparidad estéreo (stereo matching) presentado por Li et al. en 2025. Se trata de una evolución de IGEV-Stereo que incorpora mecanismos de atención global sobre el volumen de coste, combinando atención espacial, emparejamiento por filas epipolares y atención sobre el volumen. El resultado es un volumen de coste ponderado por excitación que alimenta las actualizaciones ConvGRU de IGEV durante 32 iteraciones, produciendo un mapa de disparidad de la vista izquierda.

El repositorio `fastforks/great-igev` no aloja pesos: es una model card de distribución que documenta cómo descargar los pesos originales de los autores y verificarlos mediante SHA-256. El código de referencia es el del proyecto GREAT-Stereo (JarvisLee0423), empaquetado por el proyecto fastforks con dos backends de ejecución (`portable` y `kernels`) y kernels CUDA optimizados.

Es relevante para quienes necesitan estimación de profundidad estéreo de alta calidad en resolución elevada (hasta 3000x4000) sobre GPU de consumo, con variantes especializadas por dominio (ETH3D, KITTI, Middlebury, SceneFlow) y un backend acelerado que reduce el tiempo de inferencia hasta 3,7 veces frente a la implementación original en fp32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red estéreo basada en IGEV-Stereo con atención global (espacial, emparejamiento por filas epipolares y atención de volumen) y actualizaciones ConvGRU (32 iteraciones) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada H x W >= 32, múltiplo de 32; probado hasta 3000x4000 |
| Tipos de cuantizacion | fp32 (original), fp16 (portable y kernels); TensorRT fp16 y fp32 documentados |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Código Apache-2.0; pesos sin licencia separada declarada por los autores (`see-model-card`); uso comercial indicado como "yes" en la tabla de variantes bajo supuesto Apache-2.0 |
| Formato de pesos | `.pth` (PyTorch) distribuidos por los autores vía Google Drive; no alojados en el repo |

## Arquitectura y entrenamiento

GREAT-IGEV extiende IGEV-Stereo añadiendo atención global en el proceso de construcción del volumen de coste. La arquitectura combina atención espacial, emparejamiento por filas epipolares y atención sobre el volumen de coste para generar un volumen ponderado por excitación, que posteriormente se refina mediante las actualizaciones iterativas ConvGRU características de IGEV, con 32 iteraciones de refinamiento. La salida es un mapa de disparidad en píxeles de la vista izquierda, a partir de un par de imágenes rectificadas izquierda/derecha.

El entrenamiento se realizó sobre el dataset Freiburg SceneFlow, compuesto por FlyingThings3D, Driving y Monkaa. No se detalla en la información disponible el número total de tokens ni la composición exacta del dataset más allá de esas tres fuentes sintéticas. El proyecto fastforks proporciona dos backends: `portable`, compatible con ejecución estándar en PyTorch, y `kernels`, con kernels CUDA optimizados que aceleran la inferencia hasta 3,7 veces frente a la implementación original en fp32. También se documenta compatibilidad con `torch.compile` y TensorRT (con limitaciones en la variante Middlebury).

## Capacidades

- Estimación de disparidad estéreo densa a partir de un par de imágenes rectificadas izquierda/derecha.
- Generación de mapas de profundidad por disparidad en la vista izquierda (pipeline `depth-estimation`).
- Procesamiento de resoluciones variables: cualquier H x W >= 32, con padding a múltiplo de 32; probado hasta 3000x4000.
- Cuatro variantes especializadas por dominio: ETH3D, KITTI, Middlebury y SceneFlow.
- Ejecución en fp32 y fp16, con backend `portable` y backend `kernels` acelerado por CUDA.
- Compatibilidad con `torch.compile` y exportación a ONNX/TensorRT (con caveats en Middlebury).
- Verificación de integridad de pesos mediante SHA-256 documentado en la model card.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües: es un modelo puramente visual de correspondencia estéreo.

## Casos de uso

- Reconstrucción 3D y fotogrametría: a partir de pares estéreo rectificados, el modelo genera mapas de disparidad que se convierten en nubes de puntos para reconstrucción de escenas; la variante ETH3D está orientada a escenas de interior y exteriores de alta resolución.
- Vehículos autónomos y ADAS: la variante KITTI está especializada en escenas de conducción; el modelo produce disparidad por frame para percepción de profundidad en tiempo real con backend `kernels` (396 ms a 994x1482).
- Robótica de manipulación: estimación de profundidad a partir de cámaras estéreo en brazos robóticos, usando la variante SceneFlow como base generalista y ejecución en GPU de consumo (RTX 5060 Ti 16 GB documentada).
- Inspección industrial y metrología: la variante Middlebury, con `max_disp` 768, permite resolver disparidades grandes en escenas de alta resolución (probado a 1988x2880) para medición de precisión.
- Realidad aumentada y captura volumétrica: generación de mapas de profundidad por frame para oclusión y composición en tiempo real, aprovechando el backend `kernels` y fp16 para reducir latencia.
- Procesamiento por lotes de pares estéreo a gran escala: el backend `portable` permite desplegar en pipelines PyTorch estándar con verificación de pesos por SHA-256, adecuado para curaduría de datasets y generación de ground-truth sintético.
- Investigación en visión por computador: reproducción de resultados de GREAT-IGEV sobre los cuatro benchmarks con pesos oficiales verificados, útil para comparativas y ablaciones.

## Benchmarks y rendimiento

Los datos disponibles son de velocidad y memoria, no de precisión (no se publican métricas como EPE o D1 en la información proporcionada).

Estéreo, Middlebury 2014 half, 994x1482:

| Modelo | Original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB alloc/reserved) | Memoria pico kernels (MiB alloc/reserved) |
|---|---|---|---|---|---|---|---|
| great-igev-eth3d | 2252 | 1458 | 1085 | 393 | 3,7x | 1402 / 1678 | 1192 / 1564 |
| great-igev-middlebury (max_disp 768) | OOM | OOM | 1785 | 579 | – | 1875 / 2078 | 1553 / 1744 |

Estéreo sintético, 994x1482:

| Modelo | Portable (ms) | Kernels (ms) | Aceleración kernels vs portable | Memoria pico portable (MiB) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|
| great-igev-eth3d | – | 397 | – | 1134 / 1302 | – |
| great-igev-kitti | – | 396 | – | 1134 / 1302 | – |
| great-igev-middlebury (max_disp 768) | 1789 | 580 | 3,1x | 1602 / 1878 | 1472 / 1642 |

Arranque y primera llamada (375x1242):

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| great-igev-eth3d | 0,44 | 0,32 | 0,70 | 4,60 | 1,10 | 1,14 |
| great-igev-kitti | 0,44 | 0,32 | 0,65 | 4,60 | 1,10 | 0,70 |
| great-igev-middlebury (max_disp 768) | 0,39 | – | 1,02 | 4,59 | 1,79 | 0,73 |
| great-igev-sceneflow | 0,44 | 0,32 | 0,64 | 4,60 | 1,10 | 0,70 |

torch.compile y TensorRT (994x1482):

| Modelo | Portable (ms) | Compile (ms) | TensorRT fp16 (ms) | Kernels (ms) | Preparación compile (s) | Preparación ONNX+engine (s) | Memoria pico TensorRT (MiB) |
|---|---|---|---|---|---|---|---|
| great-igev-eth3d | 1085 | 829 | 940 | 397 | 224 | 685 | 6151 / 6172 |
| great-igev-kitti | 1085 | 830 | 942 | 396 | 225 | 687 | 6155 / 6234 |
| great-igev-middlebury (max_disp 768) | 1789 | 1676 | falla (contexto de ejecución no soportado) | 580 | 326 | – | – |

## Requisitos de hardware

- VRAM estimada: 11,1 GiB pico asignados (14,8 reservados) a 3000x4000 en fp16 con backend portable para ETH3D, KITTI y SceneFlow; 7,1 GiB pico (11,3 reservados) para Middlebury a 1988x2880.
- A 994x1482, el backend portable usa ~1,4 GiB y el backend kernels ~1,2 GiB (ETH3D/KITTI/SceneFlow); Middlebury con `max_disp` 768 requiere ~1,9 GiB portable y ~1,6 GiB kernels.
- GPU recomendadas: RTX 5060 Ti 16 GB validada por el autor de la card; cualquier GPU con >= 16 GB para resoluciones máximas; para 994x1482 basta con ~2 GiB, por lo que cabe en GPU de consumo de gama media.
- Cabe en GPU de consumo: sí, documentado en RTX 5060 Ti 16 GB; resoluciones de ~1 MP caben en GPUs con 4-8 GB.
- Opciones de despliegue: PyTorch con backend `portable`, backend `kernels` (kernels CUDA en `fastforks/kernels`), `torch.compile`, exportación ONNX + TensorRT (fp16 y fp32; Middlebury falla en TensorRT a 994x1482).
- Latencia y throughput: 393-397 ms por par a 994x1482 con backend kernels (ETH3D/KITTI/SceneFlow); 579-580 ms para Middlebury con `max_disp` 768; 829-830 ms con `torch.compile`; 940-944 ms con TensorRT fp16. La primera llamada tarda 0,70-1,14 s con kernels y la carga 0,32-1,02 s. La compilación con `torch.compile` tarda ~224-326 s y la construcción de ONNX+engine ~685-687 s.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GREAT-IGEV (este) | Estéreo con atención global + ConvGRU | H x W >= 32, probado hasta 3000x4000 | 393-580 ms a 994x1482 (kernels) | Código Apache-2.0; pesos sin licencia separada | Pesos vía Google Drive, verificados por SHA-256 |
| IGEV-Stereo | Estéreo con ConvGRU iterativo (base de GREAT-IGEV) | Resoluciones estándar de benchmark | No disponible en esta información | No disponible | Código público del proyecto original |
| RAFT-Stereo | Estéreo con correlación y refinamiento iterativo | Resoluciones estándar | No disponible en esta información | No disponible | Código público |

No se dispone de datos comparativos de precisión (EPE, D1) entre estos modelos en la información proporcionada; la comparativa se limita a arquitectura y disponibilidad.

## Limitaciones y advertencias

- Requiere pares de imágenes estéreo rectificadas; no funciona con imágenes no rectificadas ni con una sola vista.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- El repositorio no aloja pesos; depende de enlaces externos (Google Drive) que pueden dejar de estar disponibles.
- La licencia de los pesos no está declarada de forma explícita por los autores; la model card asume Apache-2.0 "asumido del código" y marca uso comercial como "yes", pero esto no es una garantía legal. Verificar antes de uso comercial.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí de artefactos en regiones ocluidas, texturas repetitivas o superficies sin textura, donde la disparidad puede ser incorrecta.
- La variante Middlebury con `max_disp` 768 falla en TensorRT a 994x1482 (el motor se construye pero el contexto de ejecución no es soportado).
- El backend portable no está documentado para Middlebury en la tabla de carga/primera llamada (celdas vacías).
- Resoluciones muy altas (3000x4000) requieren ~15 GiB de VRAM reservada en fp16, lo que excluye GPUs de consumo de gama media para ese caso.
- Los benchmarks publicados son de velocidad y memoria, no de precisión; no hay métricas EPE/D1 en la información disponible.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/great-igev
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código de fastforks: https://github.com/kleinicke/fastforks
- Fichero de definición de variantes (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/stereo/models/great_igev/card.toml
- Código original GREAT-Stereo: https://github.com/JarvisLee0423/GREAT-Stereo
- Evidencia de licencia (README original): https://github.com/JarvisLee0423/GREAT-Stereo/blob/2a6b1efede8c3a9eec9540790c2700ea2f3dee7d/README.md#L558
- Pesos ETH3D: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1wvR4a07-cQOXNaNa2Y1XxUVZIKqUyT9H
- Pesos KITTI: https://drive.usercontent.google.com/download?export=download&confirm=t&id=10XYu8RWa-HpUbiGwDp3AvyRzJvYNEbMb
- Pesos Middlebury: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1OPRHwfLid56J4Bvo7Lzx_7wkJujGD40f
- Pesos SceneFlow: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1G2y1ClXWlHf8YuP19E1HFNzyZ5D6T73f
