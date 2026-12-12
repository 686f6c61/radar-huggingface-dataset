# fastforks/nmrf

## Resumen

NMRF (Neural Markov Random Field) es un modelo de estimación de disparidad estéreo presentado por Guan et al. en 2024. Dada una pareja de imágenes izquierda/derecha rectificadas, produce un mapa de disparidad en píxeles de la vista izquierda, que puede convertirse en profundidad conocidos los parámetros de calibración de la cámara. El modelo combina un campo aleatorio de Markov neuronal con propuestas de disparidad extraídas de un volume de coste agrupado, propagación de etiquetas mediante CSWin y una etapa de refinamiento a resolución 1/4 sobre una inferencia con atención de ventana a 1/8 de resolución.

El repositorio `fastforks/nmrf` no aloja pesos: es una model card de integración dentro del ecosistema Fastforks. La librería descarga los pesos originales de los autores y los verifica mediante SHA-256, ofreciendo dos backends (`portable` y `kernels`) con paridad numérica respecto al código original. La variante disponible es `nmrf-sceneflow@1`, entrenada sobre Freiburg SceneFlow (FlyingThings3D, Driving, Monkaa).

Es relevante para desarrolladores que necesitan un estimador de disparidad estéreo de alta resolución con soporte CUDA, comparables en velocidad a implementaciones compiladas (TensorRT, `torch.compile`) y con un consumo de memoria moderado: 11,0 GiB de pico para una entrada de 12 MP en el backend `portable`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Neural Markov Random Field (NMRF): propuestas de disparidad desde volume de coste agrupado, propagación de etiquetas CSWin, inferencia con atención de ventana a 1/8 de resolución y refinamiento a 1/4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje); entrada de cualquier H x W >= 9, con padding a múltiplo de 8 |
| Tipos de cuantizacion | fp32 (referencia), fp16 (por defecto en GPU) |
| Idiomas soportados | no aplica (modelo de visión estéreo) |
| Licencia | Código MIT; pesos sin licencia separada declarada por los autores (el repositorio indica "MIT (assumed from code)" y "see-model-card") |
| Formato de pesos | `.pth` (PyTorch), descargados desde enlace externo de los autores; no se alojan en Hugging Face |
| Tarea | Stereo matching / depth estimation |
| Salida | Mapa de disparidad `[H, W]` float32 a resolución de entrada |
| Backends | `portable`, `kernels` |
| Variantes | `nmrf-sceneflow@1` (SHA-256 abreviado `e7c4a0a4bfe5`) |

## Arquitectura y entrenamiento

NMRF es un modelo de correspondencia estéreo basado en un campo aleatorio de Markov neuronal. Genera propuestas de disparidad a partir de un volume de coste agrupado (group-wise cost volume), propaga etiquetas mediante un esquema CSWin y realiza la inferencia con atención de ventana a resolución 1/8, seguida de una etapa de refinamiento a 1/4. La entrada puede ser de cualquier tamaño H x W >= 9, con padding a múltiplo de 8.

El checkpoint `nmrf-sceneflow` se entrenó sobre el dataset Freiburg SceneFlow, compuesto por las secuencias FlyingThings3D, Driving y Monkaa. No se detalla en la información disponible el número de tokens ni la composición exacta del dataset, ni si se aplicaron etapas de ajuste fino adicionales. La integración en Fastforks envuelve el código original (commit `a50bd8f407ae`) y verifica la paridad numérica: en CPU con float32 la diferencia máxima absoluta es <= 0,05 frente al original; en GPU con float16 la diferencia media es <= 0,05 px y el p99 <= 0,5 px.

## Capacidades

- Estimación de disparidad estéreo densa a partir de una pareja de imágenes rectificadas izquierda/derecha.
- Salida a resolución completa de entrada (`[H, W]` float32), apta para conversión posterior a profundidad.
- Procesamiento de entradas de hasta 12 MP (3000x4000) en una GPU de 16 GiB.
- Dos backends intercambiables (`portable` y `kernels`) con selección automática (`mode="auto"`).
- Ejecución en fp16 por defecto en GPU y fp32 en CPU.
- Compatibilidad con `torch.compile` y exportación a ONNX/TensorRT (con una salvedad de resolución de empates top-k en ONNX Runtime).
- No soporta tool calling, agentes, razonamiento multi-step, capacidades multilingües ni modo thinking: es un modelo puramente visual.

## Casos de uso

- Reconstrucción 3D a partir de pares estéreo calibrados: el mapa de disparidad se convierte en profundidad con los parámetros intrínsecos y la línea base, adecuado para pipelines de fotogrametría y robótica.
- Vehículos autónomos y ADAS: estimación de profundidad por par estéreo en tiempo casi real (por ejemplo, 31,7 ms a 480x640 o 112,1 ms a 720x1280 con el backend `kernels` en RTX 5060 Ti).
- Robótica de manipulación: percepción de profundidad de corto alcance con cámaras estéreo, donde el refinamiento a 1/4 de resolución ayuda a preservar bordes de objetos.
- Inspección industrial y metrología: pares de imágenes de alta resolución (hasta 12 MP) para medición de disparidad con precisión de subpíxel (EPE ~0,31 px en ETH3D).
- Realidad aumentada y captura volumétrica: generación de mapas de profundidad densos por fotograma para composición de escenas.
- Procesamiento por lotes en servidores con GPU consumer: el consumo moderado (784 MiB asignados a 994x1482 con `kernels`) permite ejecutar varias instancias en una sola GPU.
- Investigación en visión por computador: referencia reproducible con paridad numérica verificada frente al código original, útil para comparativas de algoritmos estéreo.

## Benchmarks y rendimiento

### Precisión en datasets públicos

| Variante | Dataset | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|---|
| `nmrf-sceneflow` | ETH3D two-view train, bad > 1 px % / EPE | 3,78 / 0,311 | 3,81 / 0,312 | 3,81 / 0,311 | 3,78 / 0,311 | 3,81 / 0,311 |
| `nmrf-sceneflow` | Middlebury 2014 trainingH, bad > 2 px % / EPE | 13,36 / 2,920 | 13,35 / 2,914 | 13,35 / 2,915 | 13,36 / 2,921 | 13,35 / 2,915 |

Medido en NVIDIA GeForce RTX 5060 Ti, torch 2.14.1+cu130, fastforks 468fba10, 2026-11-05.

### Velocidad y memoria (Middlebury 2014 half, 994x1482)

| Modelo | Original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Aceleración kernels vs portable | Memoria pico original (MiB) | Portable (MiB) | Kernels (MiB) |
|---|---|---|---|---|---|---|---|---|---|
| `nmrf-sceneflow` | 445 | 313 | 216 | 196 | 1,6x | 1,1x | 1656 / 2054 | 1186 / 1270 | 784 / 970 |

### Velocidad y memoria a tamaños fijos

| Modelo | Modo | 480x640 | 720x1280 | 1080x1920 | 12 MP (3000x4000) |
|---|---|---|---|---|---|
| `nmrf-sceneflow` | portable | 35,9 ms / 390 / 454 MiB | 124,3 ms / 953 / 1094 MiB | 315,1 ms / 2040 / 2402 MiB | 2021,2 ms / 11263 / 13666 MiB |
| `nmrf-sceneflow` | kernels | 31,7 ms / 247 / 298 MiB | 112,1 ms / 626 / 800 MiB | 286,8 ms / 1356 / 1814 MiB | 1834,3 ms / 7543 / 10866 MiB |

Celdas: tiempo (ms) / memoria pico asignada / reservada (MiB).

### Compilación y TensorRT (994x1482)

| Modelo | Portable | `torch.compile` | TensorRT (fp16) | Kernels | Compilación en frío | Build ONNX + engine |
|---|---|---|---|---|---|---|
| `nmrf-sceneflow` | 216 ms | 161 ms | 184 ms | 196 ms | 84,8 s | 142 s |

### Arranque y primera llamada

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| `nmrf-sceneflow` | 0,21 (375x1242) | 0,17 | 0,16 | 0,77 (375x1242) | 0,88 | 0,85 |

## Requisitos de hardware

- VRAM estimada: 247 MiB asignados (298 reservados) a 480x640 con `kernels`; 784 MiB asignados (970 reservados) a 994x1482; 7543 MiB asignados (10866 reservados) a 12 MP con `kernels`; 11263 MiB asignados (13666 reservados) a 12 MP con `portable`.
- GPU recomendadas: RTX 5060 Ti 16 GB (hardware de referencia, sm_120); cualquier GPU NVIDIA con soporte CUDA y al menos 4 GB de VRAM para resoluciones pequeñas; 16 GB o más para 12 MP.
- Cabe en GPU consumer: sí, en tarjetas de 8-16 GB según resolución de entrada y backend.
- Opciones de despliegue: librería `fastforks` (`pip install fastforks`), backend `portable` (PyTorch), backend `kernels` (kernels optimizados del paquete `fastforks/kernels`), `torch.compile`, TensorRT fp16 y ONNX Runtime.
- Latencia: 31,7 ms a 480x640, 112,1 ms a 720x1280, 286,8 ms a 1080x1920 y 1834,3 ms a 12 MP con `kernels` en RTX 5060 Ti; con `torch.compile` 161 ms a 994x1482.
- Throughput: no disponible de forma explícita; se puede derivar de las latencias anteriores.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| NMRF (`nmrf-sceneflow`) | Estéreo denso (NMRF) | no disponible | Cualquier H x W >= 9, múltiplo de 8 | Código MIT; pesos sin licencia separada | Pesos en enlace externo de los autores, integración Fastforks | EPE ~0,31 px en ETH3D; 196 ms a 994x1482 con `kernels` |
| Alternativas estéreo clásicas (SGM, etc.) | Algoritmos no aprendidos | no aplica | Configurable | Variable | Amplia | No se dispone de comparativa numérica en la información proporcionada |
| Otros modelos estéreo aprendidos | CNN/transformer | no disponible | Variable | Variable | Variable | No se dispone de datos comparativos en la información proporcionada |

No se han publicado en la información disponible comparativas directas con otros modelos estéreo aprendidos (por ejemplo, CREStereo, RAFT-Stereo o IGEV-Stereo).

## Limitaciones y advertencias

- El repositorio no aloja pesos: la descarga depende de un enlace externo de Google Drive de los autores, lo que puede afectar a la reproducibilidad y disponibilidad a largo plazo.
- La licencia de los pesos no está declarada de forma separada por los autores; el repositorio indica "MIT (assumed from code)" y remite a la licencia del código. Verificar antes de cualquier uso comercial.
- Requiere parejas de imágenes rectificadas; no corrige distorsiones ni desalineaciones.
- Entrada mínima H x W >= 9 y padding a múltiplo de 8.
- ONNX Runtime resuelve empates top-k de forma distinta a PyTorch en pares con ruido: diferencias de hasta 0,56 px (media 0,006) en un par sintético texturizado.
- El modo fp16 no es compatible con la implementación original en algunos casos (error de tipos); usar `portable` o `kernels`.
- Rendimiento degradado en regiones oclusivas, sin textura o con reflejos, típico de la correspondencia estéreo; EPE de 2,92 px en Middlebury 2014 trainingH frente a 0,31 px en ETH3D.
- No soporta texto, idiomas ni tareas de lenguaje: es exclusivamente un modelo de visión.
- No se dispone de información sobre sesgos del dataset de entrenamiento (SceneFlow es sintético, lo que puede producir una brecha de dominio frente a imágenes reales).

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/nmrf
- Repositorio Fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original de NMRF: https://github.com/aeolusguan/NMRF
- Commit de referencia del código original: https://github.com/aeolusguan/NMRF/tree/a50bd8f407ae481c38f95cf141e1b5256e962cb7
- Evidencia de licencia: https://github.com/aeolusguan/NMRF/blob/a50bd8f407ae481c38f95cf141e1b5256e962cb7/README.md#L103
- Metadatos de la variante (`card.toml`): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/stereo/models/nmrf/card.toml
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Pesos `sceneflow.pth`: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1VI-vyMIeNs_jMD6TVTNqFl70nQVgMSIR
