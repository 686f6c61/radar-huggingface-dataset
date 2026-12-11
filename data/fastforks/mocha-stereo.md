# fastforks/mocha-stereo

## Resumen

MoCha-Stereo es un modelo de estimación de disparidad estéreo (stereo matching) que, a partir de un par de imágenes rectificadas izquierda/derecha, produce un mapa de disparidad en píxeles de la vista izquierda. El trabajo original es de Chen et al. (2024) y este repositorio de Hugging Face, publicado por el usuario `fastforks`, no aloja pesos: es únicamente una model card que documenta cómo descargar los pesos de los autores originales y verificarlos mediante SHA-256, además de ofrecer una implementación compatible con los backends `portable` y `kernels` del paquete `fastforks`.

La arquitectura combina características extraídas con EfficientNetV2-L, un volumen de correlación de canales tipo "motif" junto a un volumen geométrico al estilo IGEV, actualizaciones de un Mogrifier LSTM de 3 niveles y un paso de refinamiento, todo ello con 32 iteraciones. Se distribuyen dos variantes: `mocha-v1-sceneflow`, reconstrucción fiel del modelo V1 original, y `mocha-v2-sceneflow`, una reconstrucción no oficial de la V2 (los autores no publicaron código de la V2).

El modelo es relevante para tareas de visión por computador que requieren profundidad densa a partir de estéreo, como robótica, conducción autónoma o reconstrucción 3D, y destaca por el trabajo de optimización del repositorio `fastforks`, que consigue aceleraciones de hasta 3,2x frente al código original en fp32 manteniendo la precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNetV2-L + volumen de correlación de canales (motif) + volumen geométrico estilo IGEV + Mogrifier LSTM de 3 niveles + refinamiento, 32 iteraciones |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp32 y fp16 (soportados en los backends portable y kernels); no se documentan cuantizaciones enteras |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Código MIT; pesos sin licencia explícita de los autores (la model card asume MIT a partir del código); uso comercial permitido según la tabla de variantes |
| Formato de pesos | `.pth` (PyTorch) descargados de los releases de GitHub de los autores; no se alojan en Hugging Face |
| Entrada | Par de imágenes rectificadas izquierda/derecha, cualquier H x W >= 32, con padding a múltiplo de 32 |
| Salida | Mapa de disparidad (píxeles, vista izquierda) |
| Backends | `portable`, `kernels` |
| Datos de entrenamiento | Freiburg SceneFlow (FlyingThings3D, Driving, Monkaa) |

## Arquitectura y entrenamiento

MoCha-Stereo sigue el paradigma de los modelos de stereo matching iterativos: extrae características con una red troncal EfficientNetV2-L, construye dos volúmenes de coste complementarios (un volumen de correlación de canales "motif" y un volumen geométrico al estilo IGEV) y refina la disparidad mediante actualizaciones de un Mogrifier LSTM de 3 niveles durante 32 iteraciones, seguidas de un paso de refinamiento final. Esta combinación busca capturar tanto correspondencias locales de alta frecuencia (motif) como restricciones geométricas globales.

El entrenamiento se realizó sobre el dataset Freiburg SceneFlow, compuesto por las escenas sintéticas FlyingThings3D, Driving y Monkaa. No se documenta en la información disponible el número exacto de tokens o muestras, la composición detallada del dataset ni si hubo etapas de ajuste fino con RLHF o DPO (no aplicable en un modelo de visión). La innovación técnica destacable en este repositorio no es la arquitectura en sí, sino la implementación optimizada de `fastforks`, que incluye kernels personalizados para CUDA (sm_120) y consigue reducciones de tiempo y memoria significativas frente al código original.

## Capacidades

- Estimación de disparidad estéreo densa a partir de un par de imágenes rectificadas izquierda/derecha.
- Generación de mapas de profundidad (depth estimation) derivados de la disparidad.
- Procesamiento de imágenes de alta resolución: probado hasta 3000x4000 píxeles con 12,2 GiB de memoria pico asignada en una RTX 5060 Ti de 16 GB.
- Soporte de precisión fp16 y fp32, con resultados de precisión prácticamente idénticos entre ambas.
- Backend `kernels` con kernels CUDA optimizados que aceleran la inferencia hasta 3,2x frente al código original en fp32.
- Compatibilidad con `torch.compile` y exportación a ONNX/TensorRT (con tiempos de compilación documentados).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.

## Casos de uso

- Robótica móvil: el modelo genera mapas de disparidad densos a partir de cámaras estéreo para navegación y evitación de obstáculos; su capacidad de procesar imágenes de hasta 12 MP permite trabajar con cámaras de alta resolución en tiempo casi real con el backend `kernels` (4,4 s para 12 MP, 0,7 s para 1080x1920).
- Conducción autónoma y ADAS: estimación de profundidad para detección de obstáculos y planificación de trayectorias, aprovechando la precisión documentada en ETH3D (3,82% bad > 1 px en la variante V2).
- Reconstrucción 3D y fotogrametría: generación de nubes de puntos a partir de pares estéreo rectificados, adecuada para digitalización de escenas y modelado 3D.
- Inspección industrial: medición de profundidad y detección de defectos en líneas de producción mediante cámaras estéreo, con la ventaja de que el modelo funciona en fp16 con precisión equivalente a fp32.
- Realidad aumentada y virtual: estimación de profundidad para oclusión y colocación de objetos virtuales en escenas reales capturadas con cámaras estéreo.
- Investigación en visión por computador: reproducción de resultados de MoCha-Stereo con una implementación optimizada que acelera los experimentos (hasta 3,2x) y reduce el uso de memoria (de ~3,6 GiB a ~1,6 GiB en Middlebury 2014).
- Procesamiento por lotes de imágenes de alta resolución: el soporte de 3000x4000 píxeles con 12,2 GiB permite procesar imágenes de drones o satélite en una GPU de 16 GB.

## Benchmarks y rendimiento

Precisión en datasets públicos (bad > 1 px % / EPE):

| Variante | Dataset | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|---|
| `mocha-v1-sceneflow` | ETH3D two-view train | 4,35 / 1,087 | 4,35 / 1,084 | 4,35 / 1,085 | 4,35 / 1,087 | 4,35 / 1,088 |
| `mocha-v1-sceneflow` | Middlebury 2014 trainingH | 9,56 / 2,584 | 9,57 / 2,582 | 9,57 / 2,588 | 9,57 / 2,586 | 9,56 / 2,588 |
| `mocha-v2-sceneflow` | ETH3D two-view train | 3,84 / 0,892 | 3,83 / 0,885 | 3,83 / 0,887 | 3,82 / 0,886 | 3,82 / 0,886 |
| `mocha-v2-sceneflow` | Middlebury 2014 trainingH | no disponible | no disponible | no disponible | no disponible | no disponible |

Tiempo y memoria en Middlebury 2014 half (994x1482), RTX 5060 Ti 16 GB:

| Modelo | Original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico original (MiB) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|---|---|
| `mocha-v1-sceneflow` | 2148 | 1456 | 1057 | 455 | 3,2x | 3637 / 3982 | 1588 / 1730 |
| `mocha-v2-sceneflow` | 2054 | 1295 | 1033 | 448 | 2,9x | 3576 / 3982 | 1587 / 1790 |

Tiempo y memoria a tamaños fijos (tiempo ms / memoria asignada / reservada MiB):

| Modelo | Modo | 480x640 | 720x1280 | 1080x1920 | 12 MP (3000x4000) |
|---|---|---|---|---|---|
| `mocha-v1-sceneflow` | portable | 231,1 / 500 / 662 | 628,3 / 1078 / 1438 | 1484,8 / 2164 / 2688 | 10361,4 / 12466 / 15520 |
| `mocha-v1-sceneflow` | kernels | 135,4 / 495 / 694 | 317,0 / 1055 / 1338 | 718,5 / 2092 / 2484 | 4396,8 / 11664 / 14958 |
| `mocha-v2-sceneflow` | portable | 227,0 / 500 / 662 | 613,9 / 1078 / 1438 | 1451,9 / 2164 / 2688 | 10135,5 / 12464 / 15164 |
| `mocha-v2-sceneflow` | kernels | 133,6 / 494 / 654 | 312,9 / 1054 / 1456 | 709,3 / 2091 / 2482 | 4316,6 / 11664 / 14404 |

## Requisitos de hardware

- VRAM estimada: ~1,6 GiB pico para 994x1482 en el backend `kernels`; ~12,2 GiB pico para 12 MP (3000x4000); ~500 MiB para 480x640.
- GPU recomendadas: RTX 5060 Ti 16 GB (hardware de referencia de los benchmarks, sm_120); cualquier GPU NVIDIA con al menos 16 GB para imágenes de alta resolución; GPUs con 8 GB suficientes para resoluciones medias (hasta ~1080x1920).
- Cabe en GPU de consumo: sí, en RTX 5060 Ti 16 GB y tarjetas similares; para 12 MP se requiere al menos 16 GB.
- Opciones de despliegue: paquete `fastforks` (backends `portable` y `kernels`), exportación a ONNX y TensorRT, `torch.compile`.
- Latencia y throughput: 135 ms para 480x640, 718 ms para 1080x1920 y 4,4 s para 12 MP con el backend `kernels`; el backend `kernels` es entre 2,3x y 3,2x más rápido que el código original.
- Tiempo de carga: 0,45-0,48 s con `kernels`; primera llamada: 0,45 s con `kernels`.
- Compilación: `torch.compile` tarda ~150 s en frío; ONNX + TensorRT ~360-370 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Precisión ETH3D (bad > 1 px) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoCha-Stereo V1 (este repo) | no disponible | cualquier H x W >= 32 | 4,35% | MIT (código) / pesos sin licencia explícita | Pesos en GitHub de los autores |
| MoCha-Stereo V2 (este repo) | no disponible | cualquier H x W >= 32 | 3,82% | MIT (código) / pesos sin licencia explícita | Pesos en GitHub de los autores |
| IGEV-Stereo | no disponible | no disponible | no disponible | no disponible | no disponible |
| CREStereo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de otros modelos de stereo matching en la información proporcionada; la comparativa se limita a las dos variantes documentadas.

## Limitaciones y advertencias

- Requiere pares de imágenes estéreo rectificadas; no funciona con imágenes no rectificadas ni con una sola imagen.
- La variante `mocha-v2-sceneflow` es una reconstrucción no oficial: los autores no publicaron código de la V2, por lo que su fidelidad respecto al modelo original no está garantizada.
- Los pesos no se alojan en Hugging Face: deben descargarse de los releases de GitHub de los autores y verificarse con SHA-256; si los enlaces cambian, el modelo deja de ser reproducible.
- La licencia de los pesos no está declarada explícitamente por los autores; la model card asume MIT a partir del código, pero conviene verificar antes de un uso comercial.
- Riesgo de alucinación no aplica (modelo de visión), pero sí existe riesgo de disparidades erróneas en regiones oclusivas, texturas repetitivas o superficies sin textura.
- El rendimiento en fp16 es prácticamente idéntico a fp32, pero no se documentan cuantizaciones enteras (INT8/INT4) que podrían reducir aún más los requisitos de memoria.
- La memoria pico para 12 MP (~12,2 GiB) limita el despliegue en GPUs de menos de 16 GB.
- No se documentan sesgos demográficos ni de otro tipo, pero al ser un modelo entrenado en datos sintéticos (SceneFlow) puede generalizar peor en escenas reales fuera de distribución.
- El backend `kernels` está optimizado para sm_120 (RTX 5060 Ti); en otras arquitecturas puede no ofrecer las mismas aceleraciones.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/mocha-stereo
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original de MoCha-Stereo: https://github.com/ZYangChen/MoCha-Stereo
- Pesos V1: https://github.com/ZYangChen/MoCha-Stereo/releases/download/MoCha-Stereo-V1/mocha-stereo.pth
- Pesos V2: https://github.com/ZYangChen/MoCha-Stereo/releases/download/MoCha-V2/mocha-V2.pth
- Evidencia de licencia: https://github.com/ZYangChen/MoCha-Stereo/blob/78c5889c467fe31414c9425f1280afc0a8f6c1a0/README.md#L69
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Fichero card.toml con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/stereo/models/mocha_stereo/card.toml
