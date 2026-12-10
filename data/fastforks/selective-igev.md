# fastforks/selective-igev

## Resumen

Selective-IGEV es un modelo de estimación de disparidad estéreo (stereo matching) basado en IGEV-Stereo, presentado por Wang et al. en el trabajo Selective-Stereo (2024). Su innovación principal reside en sustituir las unidades recurrentes ConvGRU estándar por unidades selectivas que combinan convoluciones 1x1 y 3x3 mediante atención, aplicadas sobre un contexto re-ponderado por canal y espacialmente. El modelo ejecuta 32 iteraciones de refinamiento recurrente para producir un mapa de disparidad de la vista izquierda a partir de un par de imágenes rectificadas.

El repositorio `fastforks/selective-igev` no aloja pesos propios: es una model card que documenta cómo el framework fastforks descarga los pesos originales de los autores y los verifica mediante SHA-256. Ofrece siete variantes de pesos entrenadas o afinadas sobre distintos conjuntos de datos (SceneFlow, KITTI 2012/2015, ETH3D, Middlebury) y dos backends de ejecución (`portable` y `kernels`), además de soporte para torch.compile y TensorRT.

Es relevante para pipelines de visión por computador que necesiten reconstrucción de profundidad densa a partir de pares estéreo, con la particularidad de que el backend `kernels` acelera la inferencia hasta 4,2x respecto a la implementación original en fp32, manteniendo un consumo de memoria contenido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | IGEV-Stereo con unidades recurrentes selectivas (ConvGRU 1x1 + 3x3 con atención) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada H x W >= 32, múltiplo de 32) |
| Tipos de cuantización | fp32, fp16 (soportados en los benchmarks; no se documentan otras) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Código MIT; pesos sin licencia explícita de los autores (marcados como "MIT asumido del código"); uso comercial indicado como "sí" en la card |
| Formato de pesos | `.pth` (PyTorch) descargados desde enlaces de Google Drive de los autores |
| Pipeline | depth-estimation / stereo-matching |
| Salida | mapa de disparidad (píxeles, vista izquierda) |
| Iteraciones recurrentes | 32 |
| Backends | `portable`, `kernels` |
| Variantes | 7 (sceneflow, kitti12, kitti15, eth3d-train, eth3d-finetune, middlebury-train, middlebury-finetune) |

## Arquitectura y entrenamiento

Selective-IGEV parte de la arquitectura IGEV-Stereo, que combina extracción de características, construcción de un volumen de coste y refinamiento iterativo mediante unidades recurrentes ConvGRU. La contribución de Selective-Stereo consiste en reemplazar esas unidades por unidades selectivas: se calcula un contexto re-ponderado por canal y espacialmente mediante atención, y se mezclan convoluciones 1x1 (receptividad pequeña) con 3x3 (receptividad grande) de forma ponderada. El proceso se repite durante 32 iteraciones para refinar progresivamente el mapa de disparidad.

Los datos de entrenamiento indicados corresponden a Freiburg SceneFlow (FlyingThings3D, Driving, Monkaa). Las variantes adicionales son afinamientos sobre KITTI 2012, KITTI 2015, ETH3D y Middlebury. No se documenta en la información disponible el número de tokens ni detalles de RLHF/DPO (no aplica a este tipo de modelo). La innovación técnica destacable es la aceleración mediante kernels CUDA propios del framework fastforks, que reducen el tiempo de inferencia de ~996 ms (portable) a ~351 ms (kernels) en resolución 994x1482.

## Capacidades

- Estimación de disparidad estéreo densa a partir de un par de imágenes rectificadas izquierda/derecha.
- Generación de mapas de profundidad derivados de la disparidad (pipeline depth-estimation).
- Siete variantes especializadas por dominio: escenas sintéticas (SceneFlow), conducción (KITTI 12/15), interiores/escenas controladas (ETH3D) y benchmarks de alta resolución (Middlebury).
- Entrada de tamaño arbitrario H x W >= 32, con padding a múltiplo de 32.
- Soporte de fp16 y fp32.
- Backend `kernels` con kernels CUDA optimizados y backend `portable` para mayor compatibilidad.
- Compatibilidad con torch.compile y exportación a TensorRT (con tiempos de compilación documentados).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no aplica).

## Casos de uso

- Reconstrucción 3D y nubes de puntos: a partir del mapa de disparidad y los parámetros de calibración de la cámara estéreo se obtiene profundidad densa, útil en fotogrametría y modelado de escenas.
- Vehículos autónomos y ADAS: la variante `kitti15` está afinada sobre el benchmark de conducción KITTI, adecuada para estimación de profundidad en carretera con cámaras estéreo.
- Robótica móvil: percepción de obstáculos y navegación en interiores con la variante `eth3d-finetune`, que cubre escenas controladas de alta resolución.
- Inspección industrial y metrología: la resolución de entrada probada hasta 3000x4000 permite medir objetos con detalle fino en pares estéreo de alta resolución.
- Realidad aumentada y captura volumétrica: generación de mapas de profundidad por fotograma para composición de objetos virtuales con oclusión correcta.
- Procesamiento por lotes en servidores: el backend `kernels` reduce el tiempo por par a ~350 ms a 994x1482, lo que permite throughput de varios pares por segundo en una GPU consumer.
- Investigación en stereo matching: las siete variantes y los hashes SHA-256 permiten reproducir experimentos y comparar contra la implementación original.

## Benchmarks y rendimiento

Datos de la model card (Middlebury 2014 half, 994x1482, fp16 en RTX 5060 Ti 16 GB):

| Modelo / backend | Tiempo (ms) | Aceleración vs original | Memoria pico (MiB, alloc/reserved) |
|---|---|---|---|
| `eth3d-finetune` original fp32 | 2201 | – | 2013 / 2152 |
| `eth3d-finetune` original | 1455 | – | 2013 / 2152 |
| `eth3d-train` original | 1455 | – | 2013 / 2152 |
| `eth3d-train` portable | 998 | – | 1238 / 1488 |
| `eth3d-train` kernels | 349 | 4,2x vs original / 2,9x vs portable | 1109 / 1390 |

Escena sintética 994x1482:

| Modelo / backend | Tiempo (ms) | Aceleración vs portable | Memoria pico (MiB) |
|---|---|---|---|
| `eth3d-finetune` portable | 996 | – | 1227 / 1448 |
| `eth3d-finetune` kernels | 351 | 2,8x | 1051 / 1190 |

torch.compile y TensorRT (994x1482):

| Modelo | portable | compile | TensorRT fp16 | kernels | Compilación (s) | Build ONNX+engine (s) |
|---|---|---|---|---|---|---|
| `eth3d-finetune` | 996 ms | 691 ms | 461 ms | 351 ms | 126 | 256 |
| `eth3d-train` | 998 ms | 691 ms | 462 ms | 349 ms | 127 | 260 |

No se han publicado resultados de benchmarks de precisión (EPE, D1, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~1,1-1,4 GiB en 994x1482 con backend `kernels`; hasta ~10,3 GiB de memoria pico asignada en 3000x4000 (fp16, RTX 5060 Ti 16 GB).
- GPU recomendadas: RTX 5060 Ti 16 GB (probada por el autor), RTX 4090, A100, H100 para resoluciones muy altas o lotes grandes.
- Cabe en GPU consumer: sí, incluso en 8-12 GB para resoluciones medias; para 3000x4000 se recomienda 16 GB o más.
- Opciones de despliegue: framework fastforks (backends `portable` y `kernels`), torch.compile, TensorRT (exportación ONNX + engine).
- Latencia: ~350 ms por par a 994x1482 con `kernels`; ~1 s con `portable`; ~0,46 s con TensorRT fp16.
- Throughput estimado: ~2,8 pares/s a 994x1482 con `kernels` en RTX 5060 Ti; escalable con lotes y GPUs de mayor capacidad.
- Tiempo de carga: 0,14-0,68 s según backend; primera llamada 0,35-2,25 s.

## Comparativa con modelos similares

| Modelo | Tipo | Iteraciones | Backend acelerado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Selective-IGEV (este) | IGEV + ConvGRU selectivo | 32 | kernels CUDA propios, TensorRT | MIT (código), pesos sin licencia explícita | Hugging Face (card) + enlaces autores |
| IGEV-Stereo (original) | IGEV + ConvGRU estándar | 32 | no documentado en esta card | MIT | GitHub autores |
| RAFT-Stereo | Recurrente con correlación | variable | no documentado | BSD-3 (habitual) | GitHub |
| CREStereo | Cascada con attention | variable | no documentado | Apache-2.0 (habitual) | GitHub |

No se dispone de datos comparativos de precisión en la información proporcionada; la comparación se limita a características arquitectónicas y de licencia.

## Limitaciones y advertencias

- Requiere pares de imágenes estéreo rectificadas; no funciona con imágenes monoscópicas ni con pares sin calibrar.
- El repositorio no aloja pesos: depende de enlaces de Google Drive de los autores, lo que puede afectar a la reproducibilidad a largo plazo.
- La licencia de los pesos no está declarada explícitamente por los autores; la card indica "MIT asumido del código" y uso comercial "sí", pero conviene verificar antes de producción.
- La licencia global figura como "other" / "see-model-card", lo que exige revisión manual.
- No se documentan sesgos específicos (no aplica a un modelo de visión), pero el rendimiento puede degradarse en dominios no cubiertos por los conjuntos de entrenamiento (SceneFlow, KITTI, ETH3D, Middlebury).
- Riesgo de artefactos en regiones ocluidas, texturas repetitivas o superficies sin textura, inherente al stereo matching.
- La resolución de entrada debe ser múltiplo de 32 tras el padding; resoluciones extremas incrementan el consumo de VRAM hasta ~10 GiB.
- La compilación con TensorRT requiere ~256 s y torch.compile ~126 s, lo que afecta al arranque en frío.
- No dispone de benchmarks de precisión publicados en la información disponible; la evaluación cualitativa queda a cargo del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/selective-igev
- Framework fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original Selective-Stereo: https://github.com/Windsrain/Selective-Stereo
- Evidencia de licencia (README autores): https://github.com/Windsrain/Selective-Stereo/blob/c39acbfef9fbe36fbc01efa4abeafc62bbe2da36/README.md#L25
- Card TOML con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/stereo/models/selective_igev/card.toml
