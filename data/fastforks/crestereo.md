# fastforks/crestereo

## Resumen

CREStereo es un modelo de *stereo matching* (correspondencia estereoscópica) publicado originalmente por Megvii Research en 2022 (Li et al.), diseñado para estimar mapas de disparidad a partir de un par de imágenes rectificadas izquierda/derecha. Esta ficha corresponde al repositorio `fastforks/crestereo`, que no aloja pesos propios: actúa como tarjeta de modelo y gestor de descarga de los pesos originales de los autores, verificándolos mediante SHA-256 contra el fichero `card.toml` del proyecto. El modelo se integra en el ecosistema `fastforks`, una librería de inferencia con backends `portable` (PyTorch puro) y `kernels` (kernels CUDA optimizados).

La relevancia actual del repositorio no reside en el modelo en sí, sino en la infraestructura que lo envuelve: ofrece una implementación compatible con GPUs modernas (sm_120, RTX 50xx) donde el código original basado en MegEngine 1.13 no compila, y consigue aceleraciones de hasta 7x frente al código original en fp32 y 3.2x frente al backend portable. La tarea es exclusivamente de visión por computador (depth estimation vía disparidad), sin capacidades de lenguaje, generación de texto ni razonamiento.

El checkpoint disponible es `crestereo-eth3d@1`, entrenado (entre otros datasets) con imágenes públicas de ETH3D, por lo que los resultados en ese conjunto no son zero-shot. El modelo acepta entradas de cualquier resolución H x W >= 33, con padding a múltiplo de 32, y ha sido probado hasta 3000x4000 píxeles en fp16 sobre una RTX 5060 Ti de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CREStereo: cascada recurrente (GRU) con correlación de grupo adaptativa, búsqueda local 2-D/1-D, offsets aprendidos y cross attention a 1/16; cascada 1/16 -> 1/8 -> 1/4; dos pasadas (mitad y resolución completa) de 20 iteraciones cada una |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada H x W >= 33, padding a múltiplo de 32) |
| Tipos de cuantizacion | fp32 y fp16 (soportados y verificados); no se documentan otras cuantizaciones (int8, GGUF, etc.) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Código: Apache-2.0. Pesos: los autores no declaran licencia separada; el repositorio registra "research-use package" y remite al README original (ver sección de limitaciones) |
| Formato de pesos | `.mge` (formato original de MegEngine); descarga desde enlace de Google Drive del autor, verificado por SHA-256 (`6a11b16a121d...`) |

## Arquitectura y entrenamiento

CREStereo emplea una arquitectura de *stereo matching* en cascada. La primera etapa construye una correlación de grupo adaptativa con búsqueda local 2-D y 1-D, offsets aprendidos y cross attention a resolución 1/16. Sobre esa representación opera una cascada de unidades GRU que refina progresivamente a 1/16, 1/8 y 1/4, y finalmente se ejecutan dos pasadas completas (primero a media resolución, después a resolución completa) de 20 iteraciones cada una. La salida es un mapa de disparidad en píxeles referido a la vista izquierda.

El entrenamiento original utilizó, según el README de los autores, el dataset sintético de CREStereo (Megvii), Freiburg SceneFlow (FlyingThings3D, Driving, Monkaa), MPI Sintel stereo, Middlebury stereo 2014, ETH3D two-view stereo, KITTI stereo y optical flow 2012/2015, NVIDIA Falling Things (FAT), InStereo2K y HR-VS (Yang et al., CVPR 2019). El repositorio advierte que no está declarado qué subconjunto exacto de esos datasets vio el checkpoint liberado. No se documenta RLHF, DPO ni entrenamiento por preferencias (no aplica a esta tarea).

La innovación técnica del wrapper `fastforks` es la reimplementación en PyTorch con kernels CUDA propios, que permite ejecutar el modelo en GPUs sin soporte de MegEngine 1.13 (por ejemplo, sm_120). Se verifica paridad numérica con el código original: en CPU y float32, diferencia máxima <= 0.002; en GPU y float16, diferencia media <= 0.02 px y p99 <= 0.25 px.

## Capacidades

- Estimación de disparidad estéreo a partir de un par de imágenes rectificadas izquierda/derecha.
- Generación de mapas de profundidad (depth estimation) derivados de la disparidad.
- Procesamiento de imágenes de alta resolución: probado hasta 3000x4000 píxeles (12 MP) en fp16.
- Ejecución en dos backends: `portable` (PyTorch puro, compatible con `torch.compile` y exportación a ONNX/TensorRT) y `kernels` (kernels CUDA optimizados).
- Soporte de precisión fp32 y fp16, con verificación de paridad numérica frente al código original.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, multilingüismo, thinking mode, visión general, audio ni generación de texto.

## Casos de uso

- Reconstrucción 3D y nubes de puntos: el mapa de disparidad alimenta la triangulación estéreo para generar profundidad métrica en pipelines de fotogrametría; el modelo es adecuado por su resolución completa y su bajo error EPE (0.184 en ETH3D).
- Robótica móvil y navegación: percepción de profundidad en tiempo real a 720x1280 con 145 ms por frame en backend `kernels`, suficiente para planificación de trayectorias a baja velocidad.
- Inspección industrial y metrología: pares estéreo calibrados de alta resolución (hasta 12 MP) para medir dimensiones con precisión subpíxel; el modelo mantiene 1767 ms por frame a 3000x4000.
- Vehículos autónomos y ADAS (prototipado): estimación de profundidad densa en escenas de conducción, ya que el entrenamiento incluyó KITTI stereo y Driving de SceneFlow.
- Realidad aumentada y captura volumétrica: generación de mapas de profundidad por frame para oclusión y anclaje de objetos virtuales, con latencia de 61.8 ms a 480x640.
- Investigación en visión estéreo: banco de pruebas reproducible con paridad numérica verificada frente al código original, útil para comparar nuevas arquitecturas de matching.
- Digitalización de patrimonio y agricultura de precisión: estéreo de alta resolución en entornos controlados donde la geometría es conocida y la iluminación estable.

## Benchmarks y rendimiento

Resultados de velocidad y memoria sobre Middlebury 2014 half (994x1482), GPU RTX 5060 Ti 16 GB, sm_120:

| Modelo | Tiempo original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Aceleración kernels vs portable | Memoria pico original (MiB alloc/reserved) | Portable | Kernels |
|---|---|---|---|---|---|---|---|---|---|
| `crestereo-eth3d` | 1980 | 1597 | 724 | 229 | 7.0x | 3.2x | 1541 / 1752 | 810 / 946 | 644 / 732 |

Precisión en datasets públicos (bad > 1 px % / EPE y bad > 2 px % / EPE):

| Variante | Dataset | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|---|
| `crestereo-eth3d` | ETH3D two-view train (bad > 1 px % / EPE) | 1.40 / 0.185 | 1.39 / 0.185 | 1.39 / 0.184 | 1.40 / 0.185 | 1.39 / 0.184 |
| `crestereo-eth3d` | Middlebury 2014 trainingH (bad > 2 px % / EPE) | 4.89 / 0.693 | 4.86 / 0.693 | 4.84 / 0.699 | 5.05 / 0.717 | 4.86 / 0.693 |

Nota: ambos resultados son sobre datasets vistos en entrenamiento (no zero-shot). El "original" en estas tablas es el port comunitario a PyTorch, ya que MegEngine 1.13 no tiene build para sm_120.

Rendimiento a tamaños fijos (tiempo ms / memoria pico alloc / reserved en MiB):

| Modo | 480x640 | 720x1280 | 1080x1920 | 12 MP (3000x4000) |
|---|---|---|---|---|
| Portable | 142.5 / 214 / 284 | 427.8 / 556 / 740 | 1022.9 / 1172 / 1568 | 6466.7 (n=3) / 6508 / 8990 |
| Kernels | 61.8 / 216 / 292 | 145.2 / 552 / 792 | 311.2 / 1162 / 1638 | 1767.7 / 6427 / 9362 |

Aceleración con `torch.compile` y TensorRT a 994x1482: portable 724 ms, compile 398 ms, TensorRT fp16 298 ms, kernels 229 ms. Tiempos de preparación: compile 120 s (primera llamada en frío), ONNX + engine build 224 s.

## Requisitos de hardware

- VRAM estimada: 810 MiB (portable) y 644 MiB (kernels) a 994x1482; 6.4 GiB (kernels) y 6.5 GiB (portable) a 12 MP en fp16.
- GPU recomendadas: RTX 5060 Ti 16 GB (hardware de referencia de los benchmarks); cualquier GPU CUDA con soporte sm_120 o superior para el backend `kernels`. Para el backend `portable` basta con una GPU con PyTorch compatible, o incluso CPU (con paridad float32 verificada).
- Cabe en GPUs de consumo: sí, con amplio margen hasta 1080x1920 (menos de 1.7 GiB reservados); a 12 MP requiere al menos 10 GiB reservados.
- Opciones de despliegue: `fastforks` con backends `portable` y `kernels`; exportación a ONNX y TensorRT; `torch.compile`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput: 61.8 ms/frame a 480x640 (kernels), 145.2 ms a 720x1280, 311.2 ms a 1080x1920 y 1767.7 ms a 12 MP. Carga del modelo: 0.03 s (kernels), 0.16 s (portable); primera llamada: 0.23 s (kernels), 1.21 s (portable).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de otros modelos estéreo (RAFT-Stereo, LEAStereo, ACVNet, etc.) en la información proporcionada, por lo que no es posible establecer una comparativa numérica fiable. Los únicos puntos de comparación documentados son el propio código original de CREStereo (MegEngine) y su port comunitario a PyTorch, ya recogidos en la sección de benchmarks.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CREStereo (fastforks) | no disponible | no aplica | ver benchmarks | Apache-2.0 (código); pesos sin licencia declarada | Hugging Face + GitHub |
| CREStereo original (MegEngine) | no disponible | no aplica | 1597 ms (fp16) / 1980 ms (fp32) a 994x1482 | Apache-2.0 (código) | GitHub Megvii |
| Port comunitario PyTorch | no disponible | no aplica | 1597 ms (fp16) a 994x1482 | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere pares de imágenes estéreo rectificadas; no funciona con imágenes monoscópicas ni con pares sin calibrar.
- Los resultados en ETH3D y Middlebury no son zero-shot: el checkpoint fue entrenado con imágenes públicas de esos datasets, por lo que las métricas están sesgadas al alza.
- La salida en CUDA (float16, kernels, float32 con convoluciones TF32 por defecto de PyTorch) difiere de la del código original; la paridad verificada es <= 0.02 px de media y p99 <= 0.25 px, no igualdad exacta.
- La licencia de los pesos no está declarada de forma explícita por los autores; el repositorio registra "research-use package" y remite al README original. Es necesario revisar la licencia antes de cualquier uso comercial, aunque la tabla de variantes marca "commercial use: yes" asumiendo Apache-2.0 del código.
- El checkpoint liberado no declara qué subconjunto exacto de los datasets de entrenamiento vio, lo que impide evaluar generalización real.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni razonamiento multi-paso; cualquier caso de uso que requiera esas capacidades queda fuera de su alcance.
- El backend `kernels` requiere GPUs modernas (sm_120 o superior); en GPUs antiguas debe usarse el backend `portable`, con menor rendimiento.
- A resoluciones de 12 MP la latencia supera 1.7 s por frame y el consumo de memoria reservada se acerca a 9.4 GiB, lo que puede provocar OOM en GPUs de 8 GB.
- Riesgo de artefactos en regiones ocluidas, superficies repetitivas o sin textura, inherente al matching estéreo; no se documentan métricas específicas de robustez en esos escenarios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/crestereo
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original de CREStereo (Megvii): https://github.com/megvii-research/CREStereo
- Commit fijado del código original: https://github.com/megvii-research/CREStereo/tree/ad3a1613bdedd88b93247e5f002cb7c80799762d
- Licencia en el README original: https://github.com/megvii-research/CREStereo/blob/ad3a1613bdedd88b93247e5f002cb7c80799762d/README.md#L82
- Fichero `card.toml` con hashes SHA-256 completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/stereo/models/crestereo/card.toml
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Pesos `crestereo_eth3d.mge` (Google Drive del autor): https://drive.usercontent.google.com/download?id=1Wx_-zDQh7BUFBmN9im_26DFpnf3AkXj4&export=download&confirm=t
