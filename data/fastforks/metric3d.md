# fastforks/metric3d

## Resumen

Metric3D v2 es un modelo de estimación de profundidad monocular y normales de superficie desarrollado por investigadores de la Universidad de Adelaida y el grupo de investigación de Yvan Yin (Hu et al. 2024). Resuelve el problema de recuperar profundidad métrica (en metros) y normales de superficie a partir de una única imagen RGB, un problema clásico de visión por computador con aplicaciones directas en robótica, conducción autónoma, realidad aumentada y reconstrucción 3D.

La arquitectura combina un codificador ViT-L de DINOv2-reg con un decodificador iterativo de profundidad y normales de estilo RAFT, operando en un espacio de cámara canónico con distancia focal fija de 1000 píxeles que después se reescala según la focal real proporcionada. El modelo se entrenó con 16 millones de imágenes procedentes de 18 conjuntos de datos públicos de profundidad métrica (interiores, exteriores y conducción).

El repositorio `fastforks/metric3d` es una model card sin pesos: actúa como envoltorio de distribución que descarga los pesos originales del autor (`JUGGHM/Metric3D`), los verifica mediante SHA-256 y ofrece backends de inferencia (`portable`, `kernels`) con optimizaciones para CUDA. Es relevante porque estandariza el acceso al modelo con verificación de integridad y benchmarks reproducibles de latencia y memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L (DINOv2-reg) como codificador + decodificador iterativo de profundidad/normales estilo RAFT en espacio de cámara canónico |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de cualquier H x W >= 8, redimensionada o con padding interno) |
| Tipos de cuantizacion | fp16 (portable), fp32 (original); TensorRT fp16; no se documentan GGUF ni INT8 |
| Idiomas soportados | no aplica (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | `other` / `LicenseRef-none` para los pesos; código BSD-2-Clause; uso comercial no permitido sin contacto con los autores |
| Formato de pesos | `.pth` (PyTorch); exportación a ONNX y TensorRT documentada |

## Arquitectura y entrenamiento

El modelo sigue un diseño de dos etapas: un codificador ViT-L preentrenado con DINOv2-reg extrae características densas de la imagen, y un decodificador iterativo inspirado en RAFT refina progresivamente mapas de profundidad y normales de superficie. La innovación clave es el entrenamiento en un espacio de cámara canónico con focal normalizada a 1000 píxeles, lo que permite mezclar datasets capturados con cámaras e intrínsecos distintos y recuperar después la escala métrica real reescalando por la focal proporcionada en `intrinsics=K` (matriz `[3, 3]` en píxeles de la entrada).

El entrenamiento utilizó 16 millones de imágenes de 18 datasets públicos de profundidad métrica (interiores, exteriores y conducción), según el paper arXiv 2404.15506. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación, algo esperable al tratarse de un modelo de regresión densa y no generativo. El repositorio `fastforks` añade kernels CUDA optimizados para el backend `kernels`, con una mejora de velocidad de aproximadamente 1,2x frente al backend `portable` y de 4,3x frente a la implementación original en fp32 (629 ms a 146 ms sobre 994x1482).

## Capacidades

- Estimación de profundidad métrica (en metros) a partir de una imagen RGB con intrínsecos conocidos.
- Estimación de profundidad relativa en variantes de escala invariante, afin invariante, logarítmica y afin invariante inversa.
- Predicción de normales de superficie como vectores unitarios `[B, H, W, 3]` en marco de cámara (x derecha, y abajo, z adelante).
- Salida de mapas de confianza junto con profundidad y normales.
- Acepta entradas de cualquier resolución H x W >= 8, con redimensionado o padding interno.
- Soporte de dos backends de inferencia: `portable` (PyTorch) y `kernels` (kernels CUDA optimizados).
- Exportación a ONNX y TensorRT para despliegue de baja latencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Robótica móvil y navegación: el modelo proporciona profundidad métrica en metros a partir de una sola cámara monocular, lo que permite a robots ligeros prescindir de LiDAR o cámaras estéreo para evitar obstáculos y mapear entornos.
- Conducción autónoma y ADAS: con 16 millones de imágenes de entrenamiento que incluyen escenas de conducción, el modelo estima distancias a vehículos y peatones en tiempo real (91,4 ms por frame a 994x1482 con TensorRT fp16), adecuado para percepción de bajo coste.
- Reconstrucción 3D y fotogrametría: combinando profundidad métrica y normales de superficie se pueden generar mallas densas de escenas a partir de una sola fotografía, útil en arquitectura, patrimonio y videojuegos.
- Realidad aumentada: la profundidad métrica permite anclar objetos virtuales con escala correcta sobre el mundo real usando la cámara del dispositivo y su focal calibrada.
- Inspección industrial y medición: al devolver metros reales (con `intrinsics=K`), el modelo sirve para medir dimensiones de objetos en imágenes de cámaras calibradas en líneas de producción.
- Procesamiento de imágenes aéreas y satelitales: el modelo escala a entradas de hasta 12 MP (3000x4000) con un pico de 1,6 GiB en el backend `kernels`, adecuado para ortomosaicos y mapas de elevación.
- Preprocesado para pipelines de visión: los mapas de normales y profundidad sirven como entrada a modelos de segmentación, detección o síntesis novel-view.

## Benchmarks y rendimiento

Datos de latencia y memoria publicados en la model card (RTX 5060 Ti 16 GB, sm_120):

| Entrada | Backend | Tiempo (ms) | Memoria pico asignada / reservada (MiB) |
|---|---|---|---|
| 994x1482 | portable (fp16) | 181 | 1188 / 1256 |
| 994x1482 | kernels | 146 | 1412 / 1486 |
| 994x1482 | torch.compile | 149 | 1126 / 1148 |
| 994x1482 | TensorRT fp16 | 91,4 | 1867 / 1952 (motor + torch) |
| 480x640 | portable | 207,0 | 2219 / 2422 |
| 480x640 | kernels | 158,4 | 1471 / 1796 |
| 1080x1920 | portable | 207,3 | 2242 / 2428 |
| 1080x1920 | kernels | 158,8 | 1492 / 1822 |
| 12 MP (3000x4000) | portable | 211,9 | 2401 / 2926 |
| 12 MP (3000x4000) | kernels | 162,9 | 1616 / 2022 |

Tiempos de arranque y primera llamada: carga de 9,96 s (original), 2,39 s (portable) y 0,71 s (kernels); primera llamada de 0,88 s (original), 0,42 s (portable) y 0,50 s (kernels) a 518x770.

En Middlebury 2014 half a 994x1482, la implementación original en fp32 tarda 629 ms con 3275/3350 MiB de pico. La model card menciona una sección de precisión en datasets públicos ("Aligned depth sco..."), pero el contenido está truncado y no se dispone de las cifras. No se han publicado resultados completos de benchmarks de precisión (AbsRel, RMSE, delta) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2-1,5 GiB en fp16 para resoluciones medias (994x1482) con el backend `portable` o `kernels`; hasta unos 2,4-2,9 GiB para entradas de 12 MP.
- GPU recomendadas: cualquier GPU con al menos 4 GiB de VRAM para resoluciones estándar; RTX 3060/4060/5060 Ti, RTX 4090, A100 y H100 son suficientes. Los benchmarks se realizaron en una RTX 5060 Ti de 16 GB (sm_120).
- Cabe holgadamente en GPU de consumo: una GTX 1650 de 4 GiB o superior puede ejecutar el modelo a resoluciones moderadas.
- Opciones de despliegue: PyTorch nativo (backend `portable`), kernels CUDA propios (`kernels`), `torch.compile`, ONNX Runtime y TensorRT. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de visión).
- Latencia: 146-181 ms por imagen a 994x1482 en fp16; 91,4 ms con TensorRT fp16; 158-162 ms para entradas de hasta 12 MP con `kernels`. Throughput aproximado de 5,5-11 imágenes por segundo en una sola GPU de consumo.
- Preparación: compilación con `torch.compile` de 54,7 s en frío; construcción de ONNX + motor TensorRT de 96,6 s.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Metric3D v2 (este) | ViT-L (no disponible) | Cualquier H x W >= 8 | Profundidad métrica + normales + confianza | `LicenseRef-none`, uso comercial restringido | Hugging Face (`JUGGHM/Metric3D`), código en GitHub |
| Depth Pro (Apple) | no disponible | Imagen RGB | Profundidad métrica | no disponible en la información | Hugging Face |
| UniDepth v2 ViT-L/14 | ViT-L/14 | Imagen RGB | Profundidad métrica con intrínsecos estimados | no disponible en la información | Hugging Face |
| Depth Anything v2 (da3metric-large, da3mono-large) | no disponible | Imagen RGB | Profundidad métrica o relativa | no disponible en la información | Hugging Face |

La model card de `fastforks` menciona estos modelos como alternativas dentro de su propio ecosistema (`unidepth-v2-vitl14`, `unik3d-vitl`, `depth-pro`, `zoedepth-nk`, `da3metric-large`, `da3mono-large`), pero no proporciona tablas comparativas de precisión entre ellos. No se dispone de datos de benchmarks cruzados en la información disponible.

## Limitaciones y advertencias

- Licencia de pesos no declarada (`LicenseRef-none`): el README original pide contactar con los autores para uso comercial, por lo que no se puede asumir uso comercial libre.
- El modelo requiere intrínsecos de cámara (`intrinsics=K`) para devolver metros correctos; sin ellos se asume una focal de 300 píxeles, lo que produce escalas erróneas en cámaras reales.
- Riesgo de sesgo en la estimación de profundidad en escenas o dominios poco representados en los 18 datasets de entrenamiento (por ejemplo, escenas submarinas, microscopía o interiores no convencionales).
- Al ser un modelo de regresión densa, puede producir artefactos en bordes de objetos, superficies reflectantes, transparentes o con texturas repetitivas.
- El contenido de la sección de precisión de la model card está truncado, por lo que no se pueden verificar los errores métricos publicados (AbsRel, RMSE).
- El repositorio `fastforks/metric3d` no aloja pesos: depende de la disponibilidad de los enlaces del autor original y de la verificación SHA-256 (`15328ffc42b5` para `metric_depth_vit_large_800k.pth`).
- No es un modelo de lenguaje: no soporta instrucciones en lenguaje natural, tool calling ni agentes.
- La latencia depende fuertemente del backend y del hardware; el backend `kernels` requiere compilación específica para la arquitectura GPU (sm_120 en los benchmarks).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/metric3d
- Pesos del autor original: https://huggingface.co/JUGGHM/Metric3D
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original de Metric3D: https://github.com/YvanYin/Metric3D
- Paper Metric3D v2: https://arxiv.org/abs/2404.15506
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Licencia y contacto (original): https://github.com/YvanYin/Metric3D/blob/eb5b6fac0dc155e4e52f576e304fbf11655ff339/README.md#license-and-contact
