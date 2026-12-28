# fastforks/locotrack

## Resumen

LocoTrack es un modelo de seguimiento de puntos en vídeo (tracking any point) publicado en ECCV 2024 por Cho et al. y distribuido en este repositorio de Hugging Face por fastforks. A diferencia de los enfoques en línea, LocoTrack resuelve el seguimiento de forma offline sobre el vídeo completo: toma un vídeo y una serie de puntos de consulta `(t, x, y)` y devuelve, para cada punto, su posición en todos los fotogramas junto a una probabilidad de visibilidad. Su diseño es del tipo TAPIR, con una correlación 4D local en lugar de la correlación 4D completa, lo que reduce el coste computacional manteniendo el alcance global del vídeo.

El repositorio de fastforks no aloja los pesos: es una model card y una capa de integración que descarga los pesos de los autores y los verifica contra hashes SHA-256 incluidos en la card. Se distribuyen dos variantes, `locotrack-b@1` y `locotrack-s@1`, con pesos bajo licencia Apache-2.0. El paquete se marca como experimental (`Tier: experimental`) y soporta dos backends, `portable` y `kernels`, con distintas prestaciones y kernels CUDA optimizados.

Es relevante ahora porque cubre una tarea (seguimiento de puntos a largo plazo con visibilidad y corrección global de la trayectoria) con implementaciones rápidas: según las mediciones del autor en una RTX 5060 Ti de 16 GB, el backend `kernels` alcanza 48,0 ms para `locotrack-b` frente a 203 ms del código original en entrada 480x854 (4,2x de mejora), con algo menos de 400 MiB de memoria pico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con codificador ResNet multi-resolución, volúmenes de coste y correlación 4D local; atención ALiBi sobre los fotogramas de cada trayectoria |
| Parametros totales | No disponible (dos variantes: `locotrack-b` y `locotrack-s`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesa el vídeo completo offline. Resolución mínima de entrada H x W >= 32, con relleno a múltiplos de 32; probado hasta 3000x4000 |
| Tipos de cuantizacion | No disponible (la card reporta ejecuciones en fp16 y fp32; no describe cuantización int8/int4) |
| Idiomas soportados | No aplica / no disponible (modelo de vídeo) |
| Licencia | Apache-2.0 (código y pesos; el paquete original de investigación indica que se revise antes de altri usos) |
| Formato de pesos | Checkpoints `.ckpt` de PyTorch (no incluidos en este repo; enlazados a `hamacojr/LocoTrack-pytorch-weights` con verificación SHA-256) |

## Arquitectura y entrenamiento

La arquitectura sigue la línea de TAPIR pero sustituye la correlación 4D global por una correlación 4D local. Un ResNet codifica cada fotograma de 256 x 256 a tres resoluciones. Con las características de la consulta se construyen dos volúmenes de coste que proporcionan la posición inicial, la visibilidad y la incertidumbre. Después se aplican cuatro refinamientos: cada uno correlaciona la vecindad 7 x 7 de cada punto de trayectoria con el soporte 7 x 7 de su consulta, generando una correlación 4D que se codifica con convoluciones pequeñas. Finalmente, un transformer con atención ALiBi sobre los fotogramas de cada trayectoria corrige toda la trayectoria de una vez, lo que le permite aprovechar información temporal bidireccional del vídeo completo.

El entrenamiento utilizó las secuencias sintéticas de Kubric MOVi-E con movimiento de panorama (panning), publicadas como `hamacojr/LocoTrack-panning-MOVi-E`. La card no indica el número de tokens ni el volumen de datos de entrenamiento, ni si hubo etapas de RLHF o DPO (tampoco aplican de forma estándar a un modelo de tracking). Tampoco detalla el número de parámetros de cada variante. Las innovaciones destacadas son la correlación 4D local, el transformer temporal con ALiBi sobre trayectorias y la disponibilidad de kernels CUDA propios y backend `portable` para entornos sin extensiones personalizadas.

## Capacidades

- Seguimiento de puntos en vídeo (tracking any point) en modo offline sobre el vídeo completo.
- Salida de trayectorias (`tracks`) y probabilidad de visibilidad (`visibility`) por punto y fotograma.
- Acepta puntos de consulta `(t, x, y)` en cualquier fotograma, no solo en el primero.
- Funciona con resoluciones de entrada desde 32x32 (con relleno a múltiplos de 32) hasta 3000x4000 en las variantes probadas.
- Dos backends: `portable` (sin kernels personalizados) y `kernels` (kernels CUDA optimizados para el paquete `kernels`).
- Compatible con `torch.compile` y con exportación y ejecución en TensorRT (fp16).
- Soporte de precisión fp16 y fp32.
- No dispone de capacidades de generación de texto, razonamiento, código, llamada a herramientas ni multilingüismo por ser un modelo de visión puramente de seguimiento.

## Casos de uso

- Seguimiento de objetos en vídeo con corrección temporal: se introducen puntos de consulta sobre objetos de interés y el modelo devuelve trayectorias consistentes en todo el vídeo. La corrección global mediante el transformer ALiBi reduce la deriva acumulada frente a rastreadores frame a frame.
- Efectos visuales y rotoscopia asistida: los artistas marcan puntos clave en un fotograma y obtienen el seguimiento para composición de capas, estabilización o seguimiento de cámara. La probabilidad de visibilidad sirve para descartar puntos ocultos y limpiar el resultado.
- Análisis biomecánico y deportivo: seguimiento de articulaciones o marcadores a lo largo de un plano secuencia, aprovechando la ventana de procesamiento de vídeo completo y la salida de visibilidad para descartar oclusiones inesperadas.
- Robótica y vídeo de manipuladores: rastreo de puntos de agarre o piezas en secuencias capturadas para generar datos de anotación en entrenamiento de políticas; la correlación 4D local es adecuada para objetos con aspecto similar y poco texturizados.
- Monitorización industrial y de tráfico: seguimiento de puntos en cámaras fijas para medir desplazamientos, vibraciones o delineado de flujos, con la variante `locotrack-s` a 35,9 ms por fotograma en el backend `kernels` en hardware de consumo.
- Piggyback de anotación automática para efectos de interior y retoque: puntos en rostros o ropa para ajustar deformaciones o trackeo de prendas en vídeos largos.
- Investigación en TAP-Vid: reproducir y extender experimentos de tracking any point con pesos verificados por SHA-256 y dos backends comparables bajo protocolo público (TAP-Vid con fotogramas redimensionados a 256 x 256, PIL Lanczos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión en la informacion disponible. La card incluye mediciones de velocidad y memoria, no de exactitud.

### Tiempo y memoria, entrada única 480x854 (sintética)

| Modelo | Tiempo original (ms) | Tiempo portable (ms) | Tiempo kernels (ms) | Aceleración kernels vs. original | Aceleración kernels vs. portable | Memoria pico original (MiB, alloc/reserved) | Memoria pico portable (MiB) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|---|---|---|
| `locotrack-b` | 203 | 165 | 48,0 | 4,2x | 3,4x | 719 / 784 | 513 / 584 | 398 / 476 |
| `locotrack-s` | 193 | 140 | 35,9 | 5,4x | 3,9x | 706 / 812 | 507 / 584 | 386 / 502 |

### Tiempo y memoria, vídeo 8x480x854

| Modelo | Tiempo original fp32 (ms) | Tiempo original (ms) | Tiempo portable (ms) | Tiempo kernels (ms) | Aceleración kernels vs. original | Aceleración kernels vs. portable | Memoria pico original (MiB) | Memoria pico portable (MiB) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|---|---|---|---|
| `locotrack-b` | 42,6 | 40,4 | 27,2 | 17,4 | 2,3x | 1,6x | 279 / 334 | 241 / 278 | 232 / 290 |
| `locotrack-s` | 39,6 | 36,2 | 25,3 | 15,5 | 2,3x | 1,6x | 265 / 316 | 229 / 280 | 220 / 286 |

### Arranque y primera llamada (8x480x854)

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| `locotrack-b` | 0,14 | 0,15 | 0,35 | 0,77 | 0,66 | 0,27 |
| `locotrack-s` | 0,11 | 0,16 | 0,32 | 0,78 | 0,62 | 0,26 |

### `torch.compile` y TensorRT

| Modelo | Entrada | portable (ms) | compile (ms) | TensorRT fp16 (ms) | kernels (ms) | Preparación compile (s) | Preparación ONNX+engine (s) |
|---|---|---|---|---|---|---|---|
| `locotrack-b` | 480x854 | 165 | 78,1 | 65,8 (24 fotogramas, 256 consultas) | 48,0 | — | 170 |
| `locotrack-b` | 8x480x854 | 27,2 | 9,16 (módulo fijo 8 fotogramas, 16 consultas) | 6,12 (módulo fijo 8 fotogramas, 16 consultas) | 17,4 | 48,8 | — |
| `locotrack-s` | 480x854 | 140 | 68,8 | 49,8 (24 fotogramas, 256 consultas) | 35,9 | — | 159 |
| `locotrack-s` | 8x480x854 | 25,3 | 8,84 (módulo fijo 8 fotogramas, 16 consultas) | 5,66 (módulo fijo 8 fotogramas, 16 consultas) | 15,5 | 46,7 | 51,4 |

Las mediciones se tomaron en una RTX 5060 Ti de 16 GB (arquitectura sm_120). La memoria pico es el asignado y reservado del asignador de PyTorch. No se detalla hardware alternativo.

## Requisitos de hardware

- VRAM estimada: con el backend `kernels`, menos de 400 MiB asignados para `locotrack-b` a 480x854 y algo más de 380 MiB para `locotrack-s`; con `portable`, alrededor de 510 MiB y 510 MiB respectivamente. Para entrada 3000x4000 en `portable` fp16: pico de 5,5 GiB asignado y 5,9 reservado en `locotrack-b`; 5,4 GiB asignado y 5,8 reservado en `locotrack-s`.
- GPU recomendadas: no hay recomendaciones del autor. Las pruebas se hicieron en RTX 5060 Ti de 16 GB; el modelo cabe en GPU de consumo con margen amplio para resoluciones habituales (480x854 o similares) y necesita alrededor de 6 GiB para 3000x4000.
- Consumer GPU: sí, cualquier GPU con soporte CUDA y al menos 2 GiB de VRAM libre para resoluciones bajas y fp16; se requiere saber que las variantes con `kernels` dependen de extensiones CUDA compatibles y del paquete `kernels`.
- Opciones de despliegue: librería `fastforks` (backends `portable` y `kernels`), `torch.compile` y exportación a ONNX con motor TensorRT. No se menciona soporte de vLLM, llama.cpp ni Ollama, que no encajan con esta tarea.
- Latencia y throughput: fotograma único 480x854 entre 35,9 y 203 ms según modelo y backend; vídeo de 8 fotogramas entre 15,5 y 17,4 ms con `kernels`; compilado o TensorRT reduce a 5,7-9,2 ms para módulos de tamaño fijo. La compilación de TensorRT puede tardar entre 51,4 y 170 s la primera vez.

## Comparativa con modelos similares

| Modelo | Categoría | Parámetros | Contexto / alcance | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| LocoTrack `locotrack-b` / `locotrack-s` | Tracking any point offline | No disponible | Vídeo completo; resolución mínima 32x32, probado hasta 3000x4000 | Apache-2.0 | Pesos en enlace externo con verificación SHA-256; paquete fastforks | Correlación 4D local, transformer ALiBi sobre trayectorias, backends portable y kernels |
| TAPIR (referencia de arquitectura) | Tracking any point offline | No disponible en la información | Vídeo completo | No disponible | No disponible en la información | Base citada por LocoTrack; usa correlación 4D global en lugar de local |
| AllTracker | Tracking any point | No disponible en la información | No disponible | No disponible | No disponible en la información | Mencionado en la card como referencia del protocolo TAP-Vid |
| Otros rastreadores de puntos de la familia TAP (TAPNet, BootsTAP) | Tracking any point | No disponible en la información | No disponible | No disponible | No disponible en la información | No se incluyen datos comparativos en la información disponible |

## Limitaciones y advertencias

- No hay resultados de precisión (TAP-Vid u otros) en la información disponible; no se puede evaluar su calidad frente a alternativas sin ejecutar benchmarks propios.
- Sesgos: el entrenamiento se realizó exclusivamente con secuencias sintéticas de Kubric MOVi-E con movimiento de panorama. El rendimiento en vídeo real sin ese tipo de cámara y con dominios muy distintos no está documentado.
- Riesgo de alucinación de trayectorias: como todo modelo de tracking, puede producir puntos con deriva progresiva; la salida de visibilidad mitiga pero no elimina el problema.
- Idiomas/texto: no aplica; el modelo solo procesa vídeo y coordenadas.
- Restricciones de licencia: código Apache-2.0 y pesos Apache-2.0, con uso comercial permitido según la tabla de la card. Sin embargo, la card advierte de que el paquete de investigación original debe revisarse antes de otros usos y que los strings literales de licencia se registran tal cual.
- El repositorio no contiene los pesos; requiere descargar checkpoints externos (posible dependencia de disponibilidad del enlace de terceros) y comprobar los SHA-256.
- Estado experimental (`Tier: experimental`): la API y los backends pueden cambiar. Los kernels CUDA pueden no estar disponibles en todas las arquitecturas, y `torch.compile` o TensorRT exigen módulos de tamaño fijo (por ejemplo, 8 fotogramas y 16 consultas) y un tiempo de preparación considerable.
- Resolución: la entrada debe rellenarse a múltiplos de 32 y el mínimo es 32x32; las imágenes por debajo del mínimo no se pueden procesar sin redimensionar.
- Las cifras de velocidad dependen de la GPU empleada (RTX 5060 Ti 16 GB, sm_120); no se han publicado mediciones en A100, H100 ni RTX 4090.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/locotrack
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Código original de LocoTrack (KU-CVLAB): https://github.com/KU-CVLAB/LocoTrack (commit `3385a233a270160b253a69050c6a3934527f7775`)
- Pesos originales (dataset): https://huggingface.co/datasets/hamacojr/LocoTrack-pytorch-weights (commit `a8754d0edfd9e53713dcb31ee21734aac8b727cf`)
- Licencia en el dataset de pesos: https://huggingface.co/datasets/hamacojr/LocoTrack-pytorch-weights/blob/a8754d0edfd9e53713dcb31ee21734aac8b727cf/README.md
- Licencia del código original: https://github.com/KU-CVLAB/LocoTrack/blob/3385a233a270160b253a69050c6a3934527f7775/LICENSE
- Card de especificaciones (`card.toml`, hashes completos): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/tracking/models/locotrack/card.toml
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Secuencias de entrenamiento: https://huggingface.co/datasets/hamacojr/LocoTrack-panning-MOVi-E
