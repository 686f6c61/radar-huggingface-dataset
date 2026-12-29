# fastforks/great-igev

## Resumen

GREAT-IGEV es un modelo de estimación de disparidad estéreo (stereo matching) desarrollado por Li et al. (2025) y distribuido a través del ecosistema `fastforks`. Toma como entrada un par de imágenes rectificadas izquierda/derecha y devuelve un mapa de disparidad en píxeles correspondiente a la vista izquierda, del que se deriva profundidad por triangulación. La tarea, etiquetada como `depth-estimation`, lo sitúa en el ámbito de percepción 3D para robótica, conducción autónoma y reconstrucción de escena.

La arquitectura parte de IGEV-Stereo y le añade mecanismos de atención global: atención espacial, emparejamiento por fila epipolar y atención sobre el volumen de coste, con un volumen de coste ponderado por excitación que después refinan las actualizaciones ConvGRU de IGEV durante 32 iteraciones. El modelo se distribuye en cuatro variantes especializadas por dominio de entrenamiento (ETH3D, KITTI, Middlebury y SceneFlow), todas entrenadas sobre Freiburg SceneFlow (FlyingThings3D, Driving y Monkaa).

El repositorio de Hugging Face es únicamente una model card: no aloja pesos. La herramienta `fastforks` descarga los ficheros de los autores y los verifica contra hashes SHA-256. Su interés actual reside en que ofrece backends optimizados (`portable` y `kernels` con CUDA) que reducen entre 2,8 y 3,9 veces el tiempo de inferencia respecto a la implementación original, además de soportar `torch.compile` y TensorRT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IGEV-Stereo con atencion global (espacial, emparejamiento por fila epipolar y atencion sobre el volumen de coste) + ConvGRU de refinamiento (32 iteraciones) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada de cualquier H x W >= 32, rellenada a multiplo de 32 |
| Tipos de cuantizacion | fp16, fp32 (TensorRT en fp16 salvo indicacion); no se documentan cuantizaciones enteras |
| Idiomas soportados | no disponible (no aplica, modelo de vision) |
| Licencia | Codigo: Apache-2.0; pesos: sin licencia separada declarada por los autores, "see-model-card" (paquete de uso investigador; revisar antes de otros usos) |
| Formato de pesos | `.pth` (PyTorch), descargados desde enlaces de los autores; ONNX y motor TensorRT como artefactos derivados |

## Arquitectura y entrenamiento

GREAT-IGEV extiende IGEV-Stereo incorporando atención global en tres frentes: atención espacial sobre los mapas de características, emparejamiento a nivel de fila epipolar (aprovechando que en un par rectificado el punto correspondiente está en la misma fila) y atención sobre el volumen de coste. Con ello construye un volumen de coste ponderado por excitación que alimenta las actualizaciones iterativas del ConvGRU característico de IGEV, configurado a 32 iteraciones. El resultado es un mapa de disparidad de la vista izquierda con precisión subpíxel.

El entrenamiento utiliza el dataset Freiburg SceneFlow, compuesto por FlyingThings3D, Driving y Monkaa. No se documentan en la información disponible detalles sobre número de tokens o muestras, técnicas de RLHF/DPO —no aplicables a un modelo de visión— ni esquemas de aumentación o pérdidas concretas. Las cuatro variantes publicadas (`eth3d`, `kitti`, `middlebury`, `sceneflow`) corresponden a ajustes orientados a cada benchmark o dominio, lo que sugiere un procedimiento de entrenamiento base seguido de especialización por conjunto de datos, aunque el detalle no está disponible.

## Capacidades

- Estimación de disparidad estéreo densa a partir de pares de imágenes rectificadas izquierda/derecha.
- Generación de mapas de profundidad derivados del mapa de disparidad (pipeline `depth-estimation`).
- Procesamiento de entradas de resolución arbitraria H x W >= 32, rellenadas automáticamente a múltiplos de 32; se han probado hasta 3000x4000 en GPU de 16 GB con fp16.
- Cuatro variantes especializadas por dominio: ETH3D, KITTI, Middlebury y SceneFlow.
- Backends de ejecución `portable` (PyTorch) y `kernels` (CUDA optimizado), con soporte de `torch.compile` y exportación a ONNX/TensorRT.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.
- No se documentan modos especiales como thinking, visión multimodal, audio o generación de texto.

## Casos de uso

- Conducción autónoma y ADAS: cálculo de profundidad por par estéreo en tiempo real para detección de obstáculos y medición de distancias. La variante `great-igev-kitti` está especializada en el dominio de conducción, y el backend `kernels` ejecuta una entrada de 994x1482 en 332 ms, adecuado para planificación de trayectorias con margen de reacción.
- Robótica móvil y manipulación: estimación de disparidad en cámaras estéreo embarcadas para evitar colisiones y localizar objetos. El modelo acepta resoluciones arbitrarias a partir de 32 píxeles y consume 1129 MiB en pico en el backend `kernels`, lo que encaja en GPUs de borde de 8-16 GB.
- Reconstrucción 3D y fotogrametría: generación de nubes de puntos a partir de pares estéreo calibrados en pipelines de escaneado de interiores o exteriores. La variante `great-igev-eth3d` está orientada a escenas de interior y arquitectura.
- Inspección industrial y metrología óptica: medición de profundidad y relieve en línea de producción usando cámaras estéreo; la variante `great-igev-middlebury` (con `max_disp 768`) ofrece un rango de disparidad amplio adecuado para objetos cercanos con gran paralaje.
- Investigación en visión por computador: punto de partida y línea base para nuevos métodos de stereo matching, con evaluación directa sobre Middlebury 2014, KITTI, ETH3D y SceneFlow. Los pesos verificados por SHA-256 y las variantes por benchmark facilitan la reproducibilidad.
- Integración en pipelines de percepción existentes: exportación a ONNX y construcción de motor TensorRT permiten desplegar el modelo en entornos de producción con inferencia en fp16, aunque con coste de preparación elevado (685 s de build del motor).
- Simulación y robótica de investigación: la variante `great-igev-sceneflow`, entrenada en datos sintéticos, se adapta a escenas generadas por simulador donde la disparidad ground truth es exacta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (EPE, D1, bad-x) en la información disponible. Sí se documentan métricas de velocidad y memoria en Middlebury 2014 half (994x1482):

| Modelo | Original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleracion kernels vs portable | Memoria pico portable (MiB alloc/reserved) | Memoria pico kernels (MiB alloc/reserved) |
|---|---|---|---|---|---|---|---|
| `great-igev-eth3d` | 2252 | 1458 | 1086 | 393 | 2,8x | 1399 / 1598 | 1192 / 1564 |
| `great-igev-middlebury` (max_disp 768) | OOM | OOM | 1785 | 456 | 3,9x | 1875 / 2078 | 1475 / 1636 |

En entrada sintética de 994x1482:

| Modelo | Kernels (ms) | Memoria pico kernels (MiB alloc/reserved) |
|---|---|---|
| `great-igev-eth3d` | 332 | 1129 / 1296 |
| `great-igev-middlebury` (max_disp 768) | 580 | 1472 / 1642 |
| `great-igev-sceneflow` | 333 | 1129 / 1296 |

Comparativa de backends con `torch.compile` y TensorRT (entrada 994x1482, `great-igev-eth3d`): portable 1086 ms, compile 829 ms, TensorRT fp16 940 ms, kernels 332 ms. El coste de preparación es de 224 s para `torch.compile` en frío y 685 s para ONNX + motor TensorRT. Con `great-igev-middlebury`, TensorRT falla por requerir 16,4 GB de memoria de activación a 994x1482, por encima de la GPU de 16 GB empleada en las pruebas.

## Requisitos de hardware

- VRAM estimada: entre 1129 y 1475 MiB en pico con el backend `kernels` a 994x1482 según variante; hasta 11,1 GiB asignados (14,8 GiB reservados) en entradas de 3000x4000 en fp16.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; las pruebas se realizaron en una RTX 5060 Ti de 16 GB. Para TensorRT con `great-igev-middlebury` a 994x1482 se necesita más de 16,4 GB de memoria de activación, por lo que se requiere una GPU de 24 GB o superior (A10G, L4 24 GB, A100, H100).
- Cabe en GPU de consumo: sí, en RTX 5060 Ti 16 GB y tarjetas similares de 12-16 GB para resoluciones medias; en 8 GB solo con resoluciones reducidas o la variante `middlebury` a tamaño moderado.
- Opciones de despliegue: backend `portable` (PyTorch eager), backend `kernels` (CUDA optimizado), `torch.compile`, exportación ONNX y motor TensorRT. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión estéreo.
- Latencia y throughput: 393 ms por par a 994x1482 con `great-igev-eth3d` en backend `kernels` (332 ms en entrada sintética); 456 ms con `great-igev-middlebury` y `max_disp` 768. Primera llamada de 0,30-0,33 s con `kernels`, frente a 4,60 s de la implementación original.
- Tamaño de entrada: cualquier H x W >= 32, rellenado a múltiplo de 32. Probado hasta 3000x4000 con `eth3d`, `kitti` y `sceneflow`; hasta 1988x2880 con `middlebury`.

## Comparativa con modelos similares

| Modelo | Arquitectura | Resolucion de prueba | Latencia (ms) | Memoria pico | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GREAT-IGEV (fastforks, kernels) | IGEV-Stereo + atencion global + ConvGRU | 994x1482 | 393 (eth3d) / 456 (middlebury) | 1129-1475 MiB | Apache-2.0 (codigo); pesos sin licencia declarada | Repo fastforks + enlaces a pesos de autores |
| Implementacion original GREAT-IGEV | IGEV-Stereo + atencion global + ConvGRU | 994x1482 | 1458-2252 (fp32: 2252) | 8861 MiB | Apache-2.0 (codigo) | GitHub de los autores |
| GREAT-IGEV portable (fastforks) | IGEV-Stereo + atencion global + ConvGRU | 994x1482 | 1086-1785 | 1399-1875 MiB | Apache-2.0 (codigo) | Repo fastforks |
| Otras variantes de IGEV-Stereo | IGEV-Stereo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de precisión ni de latencias de modelos competidores (RAFTStereo, CREStereo, FoundationStereo u otros), por lo que la comparativa se limita a las variantes del propio modelo.

## Limitaciones y advertencias

- Los pesos no están alojados en Hugging Face; el repositorio solo contiene la model card. La descarga depende de enlaces de Google Drive de los autores y de la verificación SHA-256 contra `card.toml` de fastforks.
- Los autores no declaran una licencia separada para los pesos. El código es Apache-2.0, pero la model card califica el paquete como "research-use" y califica la licencia de pesos Apache-2.0 como "assumed from code". Antes de uso comercial hay que verificar la licencia en el README original (línea 558).
- Requiere pares de imágenes rectificadas y calibración previa; no realiza rectificación ni estimación de pose.
- La variante `middlebury` con `max_disp 768` agota memoria en la implementación original a 994x1482 y falla en TensorRT por necesitar 16,4 GB de activación, lo que limita su despliegue en GPU de 16 GB.
- El backend `torch.compile` tiene un coste de compilación en frío de unos 224 s y TensorRT de 685 s, lo que penaliza iteraciones de desarrollo con cambios frecuentes de resolución.
- El modelo está entrenado exclusivamente en datos sintéticos Freiburg SceneFlow y ajustado por benchmark; el rendimiento fuera de los dominios ETH3D, KITTI, Middlebury y SceneFlow no está documentado.
- No se han publicado métricas de precisión (EPE, bad-x) en la model card, por lo que no se puede evaluar su calidad relativa sin reproducir benchmarks propios.
- No dispone de capacidades de texto, tool calling, agentes ni multilingüismo; no es sustituible por un modelo de lenguaje en tareas mixtas.
- 28 descargas y 0 likes en el repositorio indican una adopción mínima; conviene auditar el mantenimiento del backend `fastforks` antes de integrarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/great-igev
- Codigo fastforks: https://github.com/kleinicke/fastforks
- Kernels fastforks: https://huggingface.co/fastforks/kernel-libs
- Codigo original GREAT-Stereo: https://github.com/JarvisLee0423/GREAT-Stereo (commit 2a6b1efede8c)
- Evidencia de licencia (README original, linea 558): https://github.com/JarvisLee0423/GREAT-Stereo/blob/2a6b1efede8c3a9eec9540790c2700ea2f3dee7d/README.md#L558
- Fichero card.toml con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/stereo/models/great_igev/card.toml
- Pesos great-igev-eth3d: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1wvR4a07-cQOXNaNa2Y1XxUVZIKqUyT9H
- Pesos great-igev-kitti: https://drive.usercontent.google.com/download?export=download&confirm=t&id=10XYu8RWa-HpUbiGwDp3AvyRzJvYNEbMb
- Pesos great-igev-middlebury: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1OPRHwfLid56J4Bvo7Lzx_7wkJujGD40f
- Pesos great-igev-sceneflow: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1G2y1ClXWlHf8YuP19E1HFNzyZ5D6T73f
