# fastforks/zoedepth

## Resumen

ZoeDepth (Bhat et al., 2023) es un modelo de estimacion de profundidad monocular metrica que combina un backbone MiDaS v3.1 BEiT-L/16, preentrenado para profundidad relativa, con cabeceras de "bins" metricos para dominios concretos (interior NYU y exterior KITTI) seleccionadas mediante un enrutador de dominio aprendido (variante ZoeD_M12_NK). El modelo recibe una unica imagen RGB y devuelve un mapa de profundidad o de profundidad inversa; en la variante NK, los valores de salida estan en metros.

La ficha corresponde al repositorio `fastforks/zoedepth`, que no aloja pesos: es una tarjeta de modelo que define como descargar los pesos originales de los autores (ZoeD_M12_NK.pt) y verificarlos con SHA-256. El repositorio documenta dos backends de ejecucion (`portable` y `kernels`) y mediciones de latencia y memoria en una RTX 5060 Ti de 16 GB, con aceleraciones de hasta 8,4x frente al codigo original en fp32.

Su relevancia actual radica en que permite estimar profundidad metrica con una sola camara RGB en interior y exterior, con un coste de computo moderado (32 ms por imagen a 994x1482 con el backend `kernels`), lo que lo hace util para pipelines de vision en robotica, conduccion o reconstruccion 3D donde no se dispone de sensores de profundidad dedicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (BEiT-L/16 de MiDaS v3.1) con cabeceras de bins metricos y enrutador de dominio aprendido |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada de cualquier H x W >= 8, redimensionada o con padding interno |
| Tipos de cuantizacion | fp16 (portable, kernels); fp32 en el codigo original; TensorRT fp16 documentado |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Codigo MIT; pesos sin licencia declarada por los autores ("see-model-card"); uso comercial indicado como permitido en la variante `zoedepth-nk@1` |
| Formato de pesos | `.pt` (PyTorch), descargado desde los releases del repositorio original; no alojado en este repositorio |

## Arquitectura y entrenamiento

ZoeDepth parte de un backbone MiDaS v3.1 BEiT-L/16 preentrenado para profundidad relativa sobre 12 conjuntos de datos, al que se anaden cabeceras de bins metricos especificas de dominio (NYU Depth V2 para interior y KITTI para exterior) y un enrutador de dominio aprendido que decide que cabecera aplicar a cada imagen. La variante documentada, ZoeD_M12_NK, es la que combina ambas cabeceras.

El ajuste fino metrico se realizo sobre NYU Depth V2 y KITTI. Los datos de entrenamiento citados incluyen NYU Depth V2, KITTI stereo / optical flow 2012 y 2015, MegaDepth (colecciones de fotos de Internet con profundidad SfM/MVS) y TartanAir. El modelo no tiene componentes linguisticos ni de generacion de texto; el proceso de entrenamiento es puramente supervisado sobre profundidad, sin RLHF ni DPO. No se ha detallado en la informacion disponible el numero de tokens ni de imagenes de entrenamiento.

## Capacidades

- Estimacion de profundidad monocular metrica en metros (variante NK, con enrutador interior/exterior).
- Salida de mapa de profundidad o de profundidad inversa a partir de una unica imagen RGB.
- Procesamiento de imagenes de resolucion arbitraria (H x W >= 8), con redimensionado interno; probado hasta 3000x4000.
- Ejecucion mediante dos backends: `portable` (PyTorch) y `kernels`, con kernels optimizados.
- Compatibilidad con `torch.compile` y TensorRT (fp16) para acelerar la inferencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision.
- No requiere parametros de intrinsicos (`intrinsics=K`): a diferencia de otros modelos metricos, `zoedepth-nk` no los toma.

## Casos de uso

- Robotica movil interior: el modelo estima distancias metricas en metros con su cabecera NYU, lo que permite a un robot evitar obstaculos y planificar trayectorias con una camara RGB de bajo coste.
- Conduccion y ADAS exterior: la cabecera KITTI produce profundidad metrica de escenas de carretera, util para deteccion de obstaculos o estimacion de distancias a vehiculos sin LiDAR.
- Reconstruccion 3D a partir de fotos: la salida de profundidad se puede integrar con nubes de puntos o mallas para generar modelos 3D de escenas con una sola imagen por vista.
- Realce de fotografia y video: la profundidad estimada permite aplicar desenfoque selectivo o efectos de bokeh post-proceso en tiempo casi real (32 ms por imagen a 994x1482 con `kernels`).
- Navegacion de drones y vehiculos no tripulados: al ser un modelo ligero y ejecutable en GPU de consumidor, encaja en plataformas con presupuesto energetico y de computo limitado.
- Inspeccion de interiores y arquitectura: la profundidad metrica en metros facilita mediciones aproximadas de estancias y objetos en inventarios o gemelos digitales de edificios.
- Preprocesado para otros modelos de vision: el mapa de profundidad generado puede alimentar tareas como segmentacion con conciencia de profundidad o generacion condicionada por geometria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (por ejemplo, RMSE o delta thresholds) en la informacion disponible; la model card menciona una seccion de "Accuracy" sobre conjuntos publicos, pero los valores no aparecen en los datos proporcionados.

Las mediciones disponibles son de latencia y memoria de inferencia en una RTX 5060 Ti 16 GB (sm_120):

| Entrada | Backend | Tiempo (ms) | Memoria pico asignada / reservada (MiB) |
|---|---|---|---|
| 994x1482 (Middlebury 2014 half) | original fp32 | 408 | 2040 / 2146 |
| 994x1482 | portable | 124 | 2037 / 2124 |
| 994x1482 | kernels | 32,2 | 1330 / 1502 |
| 994x1482 | torch.compile | 71,7 | 1813 / 1880 |
| 994x1482 | TensorRT fp16 | 73,3 | 2246 / 2306 (engine + torch) |
| 480x640 | portable | 107,5 | 1857 / 1966 |
| 720x1280 | portable | 147,2 | 2046 / 2184 |
| 1080x1920 | portable | 147,6 | 2107 / 2220 |
| 12 MP 3000x4000 | portable | 113,0 | 2451 / 2658 |
| 480x640 | kernels | 74,9 | 1548 / 1802 |
| 720x1280 | kernels | 105,6 | 1847 / 2138 |
| 1080x1920 | kernels | 106,2 | 1907 / 2230 |
| 12 MP 3000x4000 | kernels | 80,3 | 2142 / 2486 |

Tiempos de carga y primera llamada: carga de 8,35 s en el original, 0,40 s en portable y 0,65 s en kernels; primera llamada de 1,53 s en original, 0,52 s en portable y 0,18 s en kernels (entrada 518x770). El tiempo de compilacion de `torch.compile` es de 93,8 s y la construccion de ONNX + engine de TensorRT de 138 s.

## Requisitos de hardware

- VRAM estimada: entre 1,5 y 2,7 GiB de memoria asignada segun resolucion y backend; probado con un pico de 2,4 GiB asignados (2,6 GiB reservados) a 3000x4000 en fp16.
- GPU recomendadas: NVIDIA con soporte CUDA; las mediciones se realizaron en una RTX 5060 Ti de 16 GB (sm_120). El modelo cabe holgadamente en GPU de consumidor de 8 GB o superiores.
- Cabida en GPU de consumidor: si; con 2-3 GiB de pico de memoria cabe en tarjetas de 4-8 GB, como RTX 3050, RTX 4060 o RTX 3060.
- Opciones de despliegue: PyTorch (backend `portable`), backend `kernels` de fastforks, `torch.compile` y TensorRT fp16. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de vision de este tipo).
- Latencia y throughput estimados: 32,2 ms por imagen a 994x1482 con `kernels` en la RTX 5060 Ti, lo que equivale a mas de 30 imagenes por segundo; 124 ms con `portable`. El tiempo depende de la relacion de aspecto, no de los pixeles de entrada, por el redimensionado interno.

## Comparativa con modelos similares

| Modelo | Tipo de profundidad | Intrinsicos | Licencia | Disponibilidad | Rendimiento/latencia |
|---|---|---|---|---|---|
| ZoeDepth (zoedepth-nk) | Metrica (enrutador interior/exterior) | No requiere | Codigo MIT; pesos sin licencia declarada | Pesos en GitHub de los autores; tarjeta en Hugging Face (fastforks) | 32,2 ms a 994x1482 con kernels en RTX 5060 Ti |
| Metric3D v2 ViT-Large (metric3d-vit-large) | Metrica | Requiere `intrinsics=K` | no disponible | Referenciado en la misma tarjeta fastforks | no disponible |
| Depth Anything 3 metric-large (da3metric-large) | Metrica | Requiere `intrinsics=K` (sin el, asume focal de 300 px) | no disponible | Referenciado en la misma tarjeta fastforks | no disponible |
| UniDepth v2 ViT-L/14 (unidepth-v2-vitl14) | Metrica | Estima la camara sola | no disponible | Referenciado en la misma tarjeta fastforks | no disponible |

## Limitaciones y advertencias

- Este repositorio no contiene pesos: solo la tarjeta y el procedimiento de descarga y verificacion SHA-256. Es necesario descargar ZoeD_M12_NK.pt desde el repositorio GitHub de los autores.
- La licencia de los pesos no esta declarada explicitamente por los autores; la tarjeta asume MIT a partir de la licencia del codigo. Conviene revisar los terminos antes de cualquier uso comercial.
- El enrutador de dominio esta entrenado para interior (NYU) y exterior (KITTI); escenas fuera de esos dominios pueden degradar la precision metrica.
- El modelo no estima intrinsicos de camara; la escala metrica depende de la calibracion implicita en los datos de entrenamiento.
- No tiene capacidades de texto, razonamiento ni agentes; no es apto para tareas linguisticas.
- El tiempo de compilacion de `torch.compile` (93,8 s) y de TensorRT (138 s) es alto en la primera ejecucion, relevante en entornos con despliegue frecuente de contenedores.
- La memoria pico de TensorRT (2246 MiB engine + torch) es mayor que la de `kernels` (1330 MiB), a tener en cuenta en GPU con poca VRAM.
- No se han documentado sesgos ni tasas de alucinacion/error especificas; al ser un modelo de vision, el riesgo se traduce en errores de profundidad, no en texto inventado.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/zoedepth
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernel-libs
- Codigo original de ZoeDepth: https://github.com/isl-org/ZoeDepth (commit d87f17b)
- Pesos originales: https://github.com/isl-org/ZoeDepth/releases/download/v1.0/ZoeD_M12_NK.pt
- Licencia original: https://github.com/isl-org/ZoeDepth/blob/d87f17b2f5fdcb174cf4fb115491f4a6c60de152/LICENSE
- Definicion de variantes (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/depth/models/zoedepth/card.toml
- Benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Paper ZoeDepth: https://arxiv.org/abs/2302.12288
