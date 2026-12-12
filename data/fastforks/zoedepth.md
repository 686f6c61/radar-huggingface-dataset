# fastforks/zoedepth

## Resumen

ZoeDepth es un modelo de estimación de profundidad monocular (mono-depth) presentado por Bhat et al. en 2023 (arXiv 2302.12288). Su objetivo es obtener mapas de profundidad métrica —es decir, en metros— a partir de una única imagen RGB, resolviendo el problema clásico de la ambigüedad de escala que afecta a los modelos de profundidad relativa. La propuesta combina un backbone MiDaS v3.1 BEiT-L/16, preentrenado para profundidad relativa sobre 12 conjuntos de datos, con cabeceras de "metric bins" específicas por dominio (interiores NYU, exteriores KITTI) y un enrutador de dominio aprendido (variante ZoeD_M12_NK).

Este repositorio concreto, `fastforks/zoedepth`, no aloja pesos: es una model card de integración para la librería fastforks, que descarga los pesos originales de los autores y los verifica mediante SHA-256. La relevancia actual reside en que fastforks ofrece backends `portable` y `kernels` con aceleración CUDA, además de soporte para `torch.compile` y TensorRT, lo que reduce la latencia de inferencia de forma notable frente al código original en fp32.

El modelo está pensado para tareas de visión por computador que requieren profundidad métrica densa por píxel: reconstrucción 3D, robótica, realidad aumentada o análisis de escenas. Su licencia es MIT para el código, con una licencia de pesos no declarada explícitamente por los autores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (BEiT-L/16 como backbone MiDaS v3.1) con cabeceras de metric bins y enrutador de dominio |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, una imagen por inferencia) |
| Tipos de cuantizacion | fp32 (original), fp16 (portable y kernels); no se documentan otras |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Código MIT; pesos sin licencia separada declarada por los autores (`see-model-card`) |
| Formato de pesos | `.pt` (PyTorch); descarga desde los releases del repositorio original |

## Arquitectura y entrenamiento

ZoeDepth emplea un backbone BEiT-L/16 heredado de MiDaS v3.1, preentrenado para estimación de profundidad relativa sobre 12 conjuntos de datos. Sobre ese backbone se añaden cabeceras de "metric bins" que discretizan la profundidad en intervalos y permiten producir salidas métricas. La variante ZoeD_M12_NK incorpora un enrutador de dominio aprendido que selecciona dinámicamente la cabecera adecuada (interiores tipo NYU o exteriores tipo KITTI) según la imagen de entrada, sin necesidad de indicar el dominio de forma explícita.

El entrenamiento combina una fase de preentrenamiento relativo (MiDaS v3.1) con un ajuste fino métrico sobre NYU Depth V2 y KITTI. Los datos de entrenamiento documentados incluyen NYU Depth V2, KITTI stereo/optical flow 2012 y 2015, MegaDepth (colecciones fotográficas de Internet con profundidad SfM/MVS) y TartanAir. No se documenta el uso de RLHF ni DPO, algo esperable en un modelo de visión. La innovación principal es el enrutamiento de dominio y la formulación de metric bins, que evitan la ambigüedad de escala de los modelos relativos.

## Capacidades

- Estimación de profundidad métrica monocular a partir de una sola imagen RGB, con salida en metros.
- Enrutamiento automático de dominio (interior/exterior) mediante un router aprendido.
- Salida de mapa de profundidad o profundidad inversa, con campo `kind` que indica si la escala es métrica o relativa.
- Entrada de cualquier resolución H x W >= 8, con redimensionado o padding interno.
- Backends `portable` (fp16) y `kernels` (CUDA optimizado), con soporte de `torch.compile` y TensorRT.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Reconstrucción 3D de escenas: a partir de una imagen y su mapa de profundidad métrica se pueden generar nubes de puntos o mallas para modelado arquitectónico o gemelos digitales.
- Robótica móvil y navegación: la profundidad métrica permite estimar distancias reales a obstáculos con una sola cámara RGB, reduciendo coste frente a soluciones estéreo o LiDAR.
- Realidad aumentada: inserción de objetos virtuales con oclusión coherente gracias a la profundidad por píxel en metros.
- Análisis de imágenes médicas o industriales: medición de distancias en escenas controladas donde se conoce el dominio (interior/exterior) y el router selecciona la cabecera adecuada.
- Automoción y ADAS: estimación de profundidad en imágenes de carretera (dominio KITTI) para detección de distancias a vehículos y peatones.
- Procesamiento por lotes de imágenes de alta resolución: el modelo acepta hasta 3000x4000 píxeles (probado en RTX 5060 Ti 16 GB con 2,4 GiB de pico), adecuado para pipelines de fotogrametría.
- Integración en producción con TensorRT: latencias de ~73 ms a 994x1482 permiten despliegues en tiempo casi real en GPUs consumer.

## Benchmarks y rendimiento

La model card proporciona datos de velocidad y memoria, no de precisión numérica comparativa. Se reproducen a continuación las métricas de rendimiento disponibles (RTX 5060 Ti 16 GB, sm_120):

| Modelo | Entrada | Tiempo original fp32 | Portable | Kernels | Aceleración kernels vs original |
|---|---|---|---|---|---|
| `zoedepth-nk` | 994x1482 (Middlebury 2014 half) | 408 ms | 271 ms | 124 ms | 3,1x |
| `zoedepth-nk` | 994x1482 (sintética) | – | 124 ms | – | – |

| Modelo | Modo | 480x640 | 720x1280 | 1080x1920 | 12 MP 3000x4000 |
|---|---|---|---|---|---|
| `zoedepth-nk` | portable | 107,5 ms / 1857 / 1966 MiB | 147,2 ms / 2046 / 2184 MiB | 147,6 ms / 2107 / 2220 MiB | 113,0 ms / 2451 / 2658 MiB |
| `zoedepth-nk` | kernels | 74,9 ms / 1548 / 1802 MiB | 105,6 ms / 1847 / 2138 MiB | 106,2 ms / 1907 / 2230 MiB | 80,3 ms / 2142 / 2486 MiB |

Celdas fijas: tiempo (ms) / memoria pico asignada / reservada (MiB). No se han publicado resultados de benchmarks de precisión (AbsRel, RMSE, delta) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~1,5-2,5 GiB de memoria pico según resolución y backend (fp16). En 12 MP con kernels: 2142 MiB asignados / 2486 MiB reservados.
- GPU recomendadas: RTX 5060 Ti 16 GB (probada), A100, H100, RTX 4090; cualquier GPU con soporte CUDA y al menos 4 GB de VRAM.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, etc.
- Opciones de despliegue: fastforks (backends `portable` y `kernels`), PyTorch nativo, `torch.compile`, TensorRT (fp16).
- Latencia: 74,9 ms a 480x640 con kernels; 124 ms a 994x1482; 80,3 ms a 12 MP con kernels. Carga del modelo: 0,33 s (kernels), 0,46 s (portable), 8,35 s (original).
- Throughput: no disponible de forma explícita; se puede estimar a partir de las latencias por imagen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Profundidad métrica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZoeDepth (ZoeD_M12_NK) | no disponible (BEiT-L/16) | Cualquier H x W >= 8 | Sí, con router de dominio | Código MIT; pesos sin licencia declarada | Pesos en releases de GitHub |
| MiDaS v3.1 | no disponible | Cualquier resolución | No (relativa) | MIT | Pesos públicos |
| Depth Anything (mencionado en la card) | no disponible | Cualquier resolución | Depende de variante | no disponible | Hugging Face |
| Metric3D (mencionado en la card) | no disponible | Requiere intrínsecos | Sí (requiere K) | no disponible | Hugging Face |

La información proporcionada no incluye datos cuantitativos de precisión para establecer una comparación de rendimiento frente a estos modelos.

## Limitaciones y advertencias

- El repositorio no aloja pesos: depende de la descarga desde los releases de GitHub de los autores y de la verificación SHA-256; si esos enlaces cambian, la integración puede romperse.
- La licencia de los pesos no está declarada explícitamente por los autores; la card asume MIT a partir del código, lo que supone un riesgo legal para uso comercial.
- Es un modelo de visión: no procesa texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- La precisión métrica depende del dominio: el router selecciona entre cabeceras NYU (interior) y KITTI (exterior); dominios no representados pueden degradar la escala.
- Riesgo de alucinación de profundidad en regiones con poca textura, superficies reflectantes o transparentes, habitual en modelos monoculares.
- Sesgos potenciales derivados de los datasets de entrenamiento (NYU, KITTI, MegaDepth, TartanAir), con sobrerrepresentación de escenas urbanas y de interiores.
- El tiempo de inferencia depende de la relación de aspecto, no solo del número de píxeles, por el redimensionado interno a su resolución de trabajo.
- TensorRT requiere un proceso de preparación de ~138 s (ONNX + engine) y aumenta el pico de memoria a ~2246 MiB.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/zoedepth
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels fastforks: https://huggingface.co/fastforks/kernels
- Código original ZoeDepth: https://github.com/isl-org/ZoeDepth (commit d87f17b)
- Licencia original: https://github.com/isl-org/ZoeDepth/blob/d87f17b2f5fdcb174cf4fb115491f4a6c60de152/LICENSE
- Pesos ZoeD_M12_NK.pt: https://github.com/isl-org/ZoeDepth/releases/download/v1.0/ZoeD_M12_NK.pt
- Paper ZoeDepth: arXiv 2302.12288
- Benchmarks fastforks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- card.toml con hashes: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/depth/models/zoedepth/card.toml
