# fastforks/fast-acvnet

## Resumen

Fast-ACVNet es un modelo de estimación de disparidad estéreo (stereo matching) que, a partir de un par de imágenes estéreo rectificadas, produce un mapa de disparidad en píxeles correspondiente a la vista izquierda. Fue propuesto originalmente por Xu et al. (2022) y esta ficha corresponde a la integración mantenida por el proyecto `fastforks`, que distribuye únicamente la model card y descarga los pesos originales de los autores verificándolos con SHA-256.

El modelo emplea características extraídas con una red MobileNetV2, un volumen de correlación y mecanismos de atención para seleccionar las 24 disparidades más probables, seguidas de una red 3-D en forma de reloj de arena y un post-procesado con soft-argmax top-2 y sobremuestreo por superpíxeles, con disparidad máxima de 192 píxeles. Existen dos familias: Fast-ACVNet y Fast-ACVNet+, con pesos específicos para distintos dominios (generalización, KITTI 2012, KITTI 2015 y SceneFlow).

Es relevante porque el paquete `fastforks` ofrece backends `portable` y `kernels` con aceleración CUDA, reduciendo la latencia de inferencia de decenas de milisegundos a alrededor de 20 ms en resoluciones de 994x1482 (hasta 3,3x más rápido que el backend portable) y con picos de memoria en torno a 533–685 MiB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red de matching estéreo con encoder MobileNetV2, volumen de correlación con pesos de atención, selección de top-24 disparidades, red 3-D hourglass y soft-argmax top-2 con sobremuestreo por superpíxeles |
| Parámetros totales | No disponible (no se especifica en la información proporcionada) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; resolución de entrada mínima 32x32, redondeada a múltiplo de 32 (probada hasta 3000x4000) |
| Tipos de cuantización | fp32 y fp16 (según la información sobre rendimiento) |
| Idiomas soportados | No disponible (modelo de visión; no procesa texto) |
| Licencia | Código MIT; licencia de pesos no declarada explícitamente por los autores (`other`, `see-model-card`, referenciada a LICENSE.md del repositorio original) |
| Formato de pesos | Checkpoints `.ckpt` de los autores (no se hostean en el repositorio de Hugging Face) |

## Arquitectura y entrenamiento

Fast-ACVNet extrae características con MobileNetV2 y construye un volumen de correlación agrupado a resolución 1/8 que se propaga a 1/4 (en Fast-ACVNet+ la atención se calcula directamente a 1/4). A partir de ese volumen se generan pesos de atención que seleccionan las 24 disparidades más probables de un volumen de concatenación. Sobre esa selección opera una red 3-D en forma de reloj de arena (3-D hourglass), seguida de un soft-argmax top-2 y un sobremuestreo por superpíxeles, con una disparidad máxima de 192 píxeles. La salida es un mapa de disparidad en píxeles para la vista izquierda.

El entrenamiento se realizó sobre datos de Freiburg SceneFlow (FlyingThings3D, Driving y Monkaa). La información disponible no detalla el número de tokens o épocas, la composición exacta de los datasets, ni si se aplicaron fases de RLHF o DPO, que en cualquier caso no aplican a un modelo de visión.

## Capacidades

- Estimación de disparidad estéreo a partir de un par de imágenes rectificadas, con salida de mapa de disparidad en píxeles para la vista izquierda.
- Soporte de entrada de cualquier resolución H x W mayor o igual a 32, redondeada a múltiplo de 32; probado hasta 3000x4000.
- Variantes especializadas: generalización, KITTI 2012, KITTI 2015 y SceneFlow, para contextos de conducción, escenas sintéticas y dominios generales.
- Dos familias de modelos: Fast-ACVNet y Fast-ACVNet+, con la segunda usando atención a resolución 1/4.
- Ejecución en dos backends: `portable` y `kernels` (acelerado con CUDA).
- Soporte de precisión fp16, con reducción de memoria y latencia.
- No dispone de: generación de texto, razonamiento, tool calling, capacidades de agente ni procesamiento de lenguaje natural.

## Casos de uso

- Visión estéreo en robótica y drones: el modelo convierte pares de cámaras estéreo calibradas en mapas de profundidad para navegación y evitación de obstáculos, con latencias de en torno a 20 ms en el backend `kernels` a resolución 994x1482.
- Conducción autónoma y ADAS: apreciación de distancia a vehículos y peatones mediante disparidad estéreo, utilizando las variantes KITTI 2012 y KITTI 2015, entrenadas en entornos de conducción.
- Reconstrucción 3-D de interiores: combinando el mapa de disparidad con los parámetros intrínsecos de las cámaras, se genera una nube de puntos para modelado de espacios.
- Inspección industrial: estimación de altura o separación de componentes en cadenas de producción mediante cámaras estéreo de alta resolución, aprovechando que el modelo gestiona entradas de hasta 3000x4000.
- Generación de datos sintéticos: uso de las variantes SceneFlow para generar mapas de disparidad de referencia sobre imágenes sintéticas, como paso previo a entrenamiento o validación de otros modelos.
- Investigación en visión por computador: reproducción de resultados de Fast-ACVNet y Fast-ACVNet+ con el backend `portable` o `kernels`, gracias a que el repo incluye hashes SHA-256 para verificar pesos.
- Productos con GPU consumer: despliegue en tarjetas con poca VRAM, ya que el modelo consume en torno a 533–685 MiB a 994x1482 y alrededor de 4,9–5,0 GiB en el caso extremo de 3000x4000 en fp16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (por ejemplo, D1-all sobre KITTI o Middlebury) en la información disponible. Sí hay datos de velocidad y memoria medidos por el proveedor del paquete:

| Modelo | Resolución | Original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs portable | Memoria pico portable (MiB alloc/reserv) | Memoria pico kernels (MiB alloc/reserv) |
|---|---|---|---|---|---|---|---|---|
| fast-acvnet-generalization | Middlebury 2014 half, 994x1482 | 101 | 60,6 | – | – | – | 1421 / 1506 | – |
| fast-acvnet-plus-generalization | Middlebury 2014 half, 994x1482 | 138 | 80,9 | – | – | – | 1441 / 1522 | – |
| fast-acvnet-generalization | Sintético, 994x1482 | – | – | 53,2 | 20,6 | 2,6x | 685 / 796 | 536 / 636 |
| fast-acvnet-plus-generalization | Sintético, 994x1482 | – | – | 63,8 | 19,3 | 3,3x | 683 / 776 | 533 / 658 |
| fast-acvnet-plus-kitti12 | Sintético, 994x1482 | – | – | 63,9 | 19,3 | 3,3x | 683 / 776 | 533 / 658 |
| fast-acvnet-plus-sceneflow | Sintético, 994x1482 | – | – | 63,9 | 19,4 | 3,3x | 683 / 776 | 533 / 658 |

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| fast-acvnet-generalization | 0,24 | 0,24 | 0,36 | 1,73 | 0,78 | 0,18 |

Las mediciones se realizaron sobre una RTX 5060 Ti de 16 GB con fp16 y resolución 375x1242 para los tiempos de carga y primera llamada.

## Requisitos de hardware

- VRAM estimada: aproximadamente 685 MiB asignados (796 reservados) en backend `portable` y 536 MiB asignados (636 reservados) en `kernels` para 994x1482 en fp16. En resoluciones extremas de 3000x4000 en fp16, alrededor de 4,9–5,0 GiB asignados y 7,9 GiB reservados.
- GPU recomendadas: para uso ligero, cualquier GPU NVIDIA con CUDA y al menos 2 GB de VRAM libre; para resoluciones altas, al menos 8 GB. Las pruebas del proveedor se hicieron con una RTX 5060 Ti de 16 GB.
- GPU consumer: cabe con holgura en tarjetas como RTX 3060, RTX 4060, RTX 4090 y RTX 5060 Ti, siempre que se disponga de CUDA para el backend `kernels`.
- Opciones de despliegue: backends `portable` (compatible con PyTorch) y `kernels` (aceleración CUDA mediante las librerías de `fastforks/kernel-libs`).
- Latencia y throughput: 19–21 ms por par de imágenes a 994x1482 en `kernels` sobre RTX 5060 Ti 16 GB; entre 53 y 64 ms en `portable` a la misma resolución. La carga tarda menos de 0,4 s y la primera llamada entre 0,18 y 0,78 s según el backend.

## Comparativa con modelos similares

| Modelo | Familia / tarea | Resolución de entrada | Disparidad máxima | Licencia | Latencia / puntos de referencia |
|---|---|---|---|---|---|
| Fast-ACVNet (esta ficha) | Matching estéreo denso | Cualquiera >=32, múltiplo de 32; probado hasta 3000x4000 | 192 | Código MIT; pesos sin licencia explícita | 20,6 ms kernels / 53,2 ms portable a 994x1482 |
| Fast-ACVNet+ | Matching estéreo denso | Igual | 192 | Igual | 19,3 ms kernels / 63,8 ms portable a 994x1482 |
| Alternativas comparables | No disponible en la información proporcionada | – | – | – | – |

No se dispone de datos de otros modelos estéreo (como ACVNet original, RAFT-Stereo o IGEV-Stereo) en la información proporcionada, por lo que la comparación queda limitada a las dos variantes disponibles aquí.

## Limitaciones y advertencias

- Uso previsto para investigación según la documentación del repositorio original; aunque el código es MIT y el paquete `fastforks` indica que el uso comercial es posible, la licencia de los pesos no está declarada explícitamente por los autores, por lo que conviene revisar el LICENSE.md antes de desplegar en producción.
- La entrada debe ser un par de imágenes estéreo rectificadas; si la calibración o la rectificación no son correctas, la precisión del mapa de disparidad se degrada.
- Resolución mínima 32x32 y redondeo a múltiplos de 32: entradas no múltiplos de 32 requieren padding, lo que puede introducir artefactos en los bordes.
- Disparidad máxima de 192 píxeles: escenas con disparidades mayores (objetos muy cercanos) pueden quedar saturadas o mal estimadas.
- El modelo está entrenado sobre datasets de conducción y sintéticos (Freiburg SceneFlow y KITTI); su generalización a dominios muy distintos (interiores, microscopía, escenas médicas) puede ser limitada.
- El repositorio de Hugging Face no contiene pesos, solo la model card; el uso depende de descargar los checkpoints desde los enlaces de Google Drive indicados, lo que añade un paso externo y un riesgo de disponibilidad.
- El backend `kernels` depende de CUDA y de las librerías de `fastforks/kernel-libs`; en entornos sin NVIDIA se debe usar `portable`, con una latencia 2,6x–3,3x mayor.
- No es un modelo de lenguaje: no admite instrucciones de texto, razonamiento, tool calling ni conversación; todo uso debe limitarse a estimación de disparidad.
- No se han publicado métricas de precisión detalladas (D1-all, EPE) en la información disponible, por lo que cualquier evaluación de calidad requiere reproducción propia sobre el dataset objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/fast-acvnet
- Código del paquete `fastforks`: https://github.com/kleinicke/fastforks
- Repositorio original Fast-ACVNet: https://github.com/gangweix/Fast-ACVNet
- Licencia original (referencia): https://github.com/gangweix/Fast-ACVNet/blob/61d5375e1816f124f4417cea506eeaddac1504e4/LICENSE.md
- Librerías de kernels: https://huggingface.co/fastforks/kernel-libs
- Pesos Fast-ACVNet generalization: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1lWdOoNIY2YGfoKPhRAmekoU05RDW4orK
- Pesos Fast-ACVNet KITTI 2012: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1NzUgZkfvzqbB_4GLIvr1Kpvfr1aZiq1O
- Pesos Fast-ACVNet KITTI 2015: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1Mq8G4bNLip238IKI3Z3F4hQYfJ-dTvqN
- Pesos Fast-ACVNet+ generalization: https://drive.usercontent.google.com/download?export=download&confirm=t&id=138iDN7m-DUzgk9okzAoASh93dSTE8IoA
- Pesos Fast-ACVNet+ KITTI 2012: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1oqkrVLc-mzCZwjBSTse1zZaEuFl4SL-z
- Pesos Fast-ACVNet+ KITTI 2015: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1LiIreLmQfOzsjTY-4V8ygcbsgS-k_0rt
- Pesos Fast-ACVNet+ SceneFlow: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1VQMJg2scaRLspIzIBB9ErTC86TvfJTSH
- Pesos Fast-ACVNet SceneFlow: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1NUByydKfHWB6k8VBmhCDjrbQ9Uk8XRvu
