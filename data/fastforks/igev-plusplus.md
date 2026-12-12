# fastforks/igev-plusplus

## Resumen

IGEV++ es un modelo de estimación de disparidad estéreo (stereo matching) desarrollado por Xu et al. y publicado en 2025. Resuelve el problema de calcular un mapa de profundidad a partir de un par de imágenes rectificadas izquierda/derecha, una tarea fundamental en visión por computador para robótica, conducción autónoma y reconstrucción 3D. La implementación aquí referenciada es un fork de infraestructura (fastforks) que no aloja pesos propios, sino que descarga y verifica los pesos originales de los autores mediante SHA-256.

La arquitectura se basa en IGEV-Stereo con volúmenes de codificación geométrica (geometry encoding volumes) que cubren rangos de disparidad pequeños, medianos y grandes, con 48 bins cada uno a resolución 1/4 y hasta 768 píxeles. Estos volúmenes se agregan por separado y se mezclan por píxel en la actualización del ConvGRU, con 32 iteraciones de refinamiento. El modelo está pensado para inferencia en GPU con soporte CUDA y ofrece dos backends de ejecución: `portable` y `kernels`.

El fork resulta relevante para desarrolladores porque estandariza la distribución de los pesos originales, documenta hashes de verificación y proporciona métricas de rendimiento y memoria en distintos backends (portable, kernels, torch.compile, TensorRT). Existen cinco variantes de pesos entrenadas en distintos datasets: ETH3D, KITTI 2012, KITTI 2015, Middlebury y SceneFlow.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IGEV-Stereo con volúmenes de codificación geométrica (ConvGRU, 32 iteraciones) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp32, fp16 (TensorRT fp16); no se documentan otras |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Código MIT; pesos sin licencia separada declarada por los autores; uso comercial asumido como permitido |
| Formato de pesos | `.pth` (PyTorch); exportable a ONNX y TensorRT |

## Arquitectura y entrenamiento

IGEV++ es una evolución de IGEV-Stereo que construye volúmenes de codificación geométrica a tres escalas de disparidad (pequeña, mediana y grande), cada una con 48 bins a resolución 1/4 y cobertura de hasta 768 píxeles. Estos volúmenes se agregan de forma independiente y se combinan por píxel dentro de la actualización del ConvGRU, que ejecuta 32 iteraciones de refinamiento. La entrada es un par de imágenes rectificadas izquierda/derecha de cualquier tamaño H x W >= 32, con padding a múltiplo de 32. La salida es un mapa de disparidad en píxeles de la vista izquierda.

El entrenamiento se realizó sobre Freiburg SceneFlow (FlyingThings3D, Driving y Monkaa). No se documenta en la información disponible el número exacto de tokens ni composición detallada del dataset, ni si hubo etapas de RLHF/DPO (no aplica en un modelo de visión). Las cinco variantes de pesos corresponden a ajustes sobre distintos datasets de evaluación: ETH3D, KITTI 2012, KITTI 2015, Middlebury y SceneFlow. La innovación técnica principal es la separación de volúmenes por rango de disparidad y su mezcla adaptativa por píxel, que mejora la precisión en escenas con disparidades muy dispares.

## Capacidades

- Estimación de disparidad estéreo a partir de un par de imágenes rectificadas izquierda/derecha.
- Generación de mapas de profundidad (disparity map) en píxeles de la vista izquierda.
- Procesamiento de imágenes de entrada de cualquier tamaño H x W >= 32 (con padding a múltiplo de 32).
- Manejo de rangos de disparidad pequeños, medianos y grandes mediante volúmenes separados.
- Ejecución en dos backends: `portable` (PyTorch) y `kernels` (kernels CUDA optimizados).
- Compatibilidad con exportación a ONNX y TensorRT para aceleración en producción.
- Soporte de torch.compile para optimización de la inferencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Conducción autónoma y ADAS: el modelo genera mapas de disparidad densos a partir de pares estéreo de cámaras frontales, útiles para estimar distancias a obstáculos y peatones. La variante `kitti15` está ajustada al dataset KITTI, referencia en este dominio.
- Robótica móvil: integración en pipelines de percepción para navegación y evitación de obstáculos, usando la variante `sceneflow` para escenas sintéticas o `eth3d` para interiores.
- Reconstrucción 3D y fotogrametría: conversión de mapas de disparidad en nubes de puntos para modelado de escenas, aprovechando la resolución de entrada de hasta 1988x2880 píxeles.
- Inspección industrial y metrología: medición de profundidad en entornos controlados con la variante `middlebury`, entrenada en el dataset de referencia para evaluación estéreo de alta precisión.
- Realidad aumentada y visión estéreo en tiempo real: el backend `kernels` reduce el tiempo de inferencia a 394-395 ms a 994x1482, adecuado para aplicaciones interactivas con aceleración GPU.
- Investigación en visión por computador: banco de pruebas para comparar backends (portable, kernels, torch.compile, TensorRT) y reproducir resultados con hashes SHA-256 verificables.
- Despliegue en producción con TensorRT: la exportación a TensorRT fp16 reduce el tiempo a 494 ms con un consumo de memoria de aproximadamente 3.8 GiB, adecuado para servidores con GPU dedicada.

## Benchmarks y rendimiento

Rendimiento en estéreo sintético a 994x1482 (tiempos en ms y memoria en MiB):

| Modelo | Original fp32 | Portable | Kernels | Aceleración kernels vs portable | Memoria portable (alloc/reserved) | Memoria kernels (alloc/reserved) |
|---|---|---|---|---|---|---|
| `igev-plusplus-eth3d` | – | 1079 | 394 | 2.7x | 1583 / 1696 | 970 / 1154 |
| `igev-plusplus-kitti12` | – | 1080 | 395 | 2.7x | 1583 / 1696 | 970 / 1154 |
| `igev-plusplus-sceneflow` | – | 1079 | 395 | 2.7x | 1583 / 1696 | 970 / 1154 |

Rendimiento en Middlebury 2014 half a 994x1482:

| Modelo | Original fp32 (ms) | Original (ms) | Memoria original (alloc/reserved) |
|---|---|---|---|
| `igev-plusplus-eth3d` | 2012 | 1278 | 2891 / 3108 |

Comparativa de aceleración a 994x1482 (variante `eth3d`):

| Backend | Tiempo (ms) | Memoria (alloc/reserved MiB) | Preparación |
|---|---|---|---|
| Portable | 1079 | 1583 / 1696 | – |
| torch.compile | 716 | 952 / 1074 | 159 s (primera llamada en frío) |
| TensorRT fp16 | 494 | 3765 / 3786 | 425 s (ONNX + build del engine) |
| Kernels | 394 | 970 / 1154 | – |

Tiempos de carga y primera llamada a 375x1242 (variante `eth3d`): carga original 0.42 s, portable 0.69 s, kernels 0.68 s; primera llamada original 2.33 s, portable 0.84 s, kernels 0.57 s.

No se han publicado resultados de benchmarks de precisión (EPE, D1, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 6.0 GiB de pico asignado y 10.2 GiB reservado para entradas de 1988x2880 en fp16 con backend portable (probado en RTX 5060 Ti 16 GB).
- Para 994x1482: aproximadamente 1.6 GiB asignados en portable y 0.97 GiB en kernels.
- GPU recomendadas: RTX 5060 Ti 16 GB (probada), A100, H100, RTX 4090 para cargas mayores o mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 5060 Ti 16 GB y superiores; para resoluciones grandes se recomienda al menos 12-16 GB de VRAM.
- Opciones de despliegue: backend `portable` (PyTorch), backend `kernels` (kernels CUDA), torch.compile, exportación a ONNX y TensorRT.
- Latencia: 394-395 ms con kernels a 994x1482; 494 ms con TensorRT fp16; 716 ms con torch.compile; 1079 ms en portable.
- Throughput: no disponible de forma explícita; se puede inferir de los tiempos por imagen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IGEV++ (este) | no disponible | no aplica | 394 ms (kernels) a 994x1482 | MIT (código); pesos sin licencia separada | Hugging Face (este fork) + pesos de autores |
| IGEV-Stereo (base) | no disponible | no aplica | 1278 ms (original) a 994x1482 | MIT | Repo original de los autores |
| RAFT-Stereo | no disponible | no aplica | no disponible en la información | BSD-3 (habitual) | Repo oficial |
| CREStereo | no disponible | no aplica | no disponible en la información | MIT (habitual) | Repo oficial |

No se dispone de datos de precisión comparativos en la información proporcionada para establecer una comparativa cuantitativa rigurosa con RAFT-Stereo o CREStereo.

## Limitaciones y advertencias

- Requiere pares de imágenes rectificadas; no funciona con imágenes sin rectificar ni con una sola vista.
- El tamaño de entrada debe ser H x W >= 32 y múltiplo de 32 tras el padding; resoluciones muy grandes incrementan el consumo de memoria (hasta 10.2 GiB reservados a 1988x2880).
- Los pesos no están alojados en este repositorio: se descargan de enlaces de Google Drive de los autores y se verifican por SHA-256, lo que introduce dependencia de disponibilidad externa.
- La licencia de los pesos no está declarada explícitamente por los autores; el fork asume MIT a partir del código, por lo que el uso comercial debe verificarse con los términos originales.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí puede producir mapas de disparidad erróneos en regiones ocluidas, texturas repetitivas o superficies sin textura.
- No se han publicado métricas de precisión (EPE, D1) en la información disponible, lo que limita la evaluación objetiva frente a alternativas.
- El backend `kernels` requiere compilación y es específico de CUDA; el backend `portable` es más lento pero más portable.
- La exportación a TensorRT consume aproximadamente 3.8 GiB adicionales y requiere un proceso de build de 425 s.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/igev-plusplus
- Código del fork: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original de IGEV++: https://github.com/gangweix/IGEV-plusplus
- Referencia de licencia original: https://github.com/gangweix/IGEV-plusplus/blob/099dec97989780d151700459c682df1cc2c18e88/README.md#L23
- Hashes completos (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/stereo/models/igev_plusplus/card.toml
