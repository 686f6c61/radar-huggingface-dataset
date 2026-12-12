# fastforks/depth-pro

## Resumen

Depth Pro es un modelo de estimación de profundidad monocular desarrollado por Apple (Bochkovskii et al., 2024). A diferencia de los modelos de profundidad relativa, Depth Pro produce mapas de profundidad métrica (en metros) a partir de una única imagen RGB, sin necesidad de metadatos de cámara, y además estima la longitud focal de la imagen de entrada. Esto lo hace especialmente útil para aplicaciones de reconstrucción 3D, robótica y realidad aumentada donde la escala absoluta es importante.

La arquitectura combina tres codificadores DINOv2 ViT-L/16 que procesan 35 ventanas solapadas de una pirámide de imagen de tres niveles (imagen completa, campo de visión y ventanas locales), junto con un decodificador convolucional multi-resolución que opera a 1536x1536 píxeles. Esta combinación de contexto global y detalle local permite obtener bordes nítidos en las transiciones de profundidad.

El repositorio `fastforks/depth-pro` es una ficha de modelo gestionada por el proyecto fastforks: no aloja pesos, sino que descarga los pesos originales de Apple y los verifica mediante SHA-256. La licencia es exclusivamente de investigación (research-only), lo que limita su uso comercial. El modelo acepta imágenes de cualquier tamaño H x W >= 8 píxeles y devuelve mapas de profundidad e intrínsecos de cámara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 3x DINOv2 ViT-L/16 (codificadores) + decodificador convolucional multi-resolución |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | fp16, fp32 (soporte de TensorRT fp16); no se documentan cuantizaciones de 4/8 bits |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | research-only (LicenseRef-Apple-Sample-Code; apple-amlr) |
| Formato de pesos | `depth_pro.pt` (PyTorch); exportable a ONNX y TensorRT |
| Resolucion de entrada | cualquier H x W >= 8; probado hasta 3000x4000 |
| Salidas | `depth` (mapa de profundidad métrica en metros) e `intrinsics` (intrínsecos de cámara) |
| Backends | `portable`, `kernels` |
| SHA-256 (pesos) | `3eb35ca68168...` (12 primeros dígitos) |

## Arquitectura y entrenamiento

Depth Pro emplea tres codificadores DINOv2 ViT-L/16 que procesan en paralelo 35 ventanas solapadas extraídas de una pirámide de imagen de tres niveles: la imagen completa, el campo de visión y ventanas locales de alta resolución. Las características de estos codificadores se fusionan mediante un decodificador convolucional multi-resolución que produce el mapa de profundidad final a una resolución de 1536x1536. El modelo también estima la longitud focal de la cámara de forma implícita, lo que elimina la dependencia de metadatos EXIF o calibración previa.

Según la model card, el entrenamiento utiliza una mezcla de conjuntos de datos de profundidad métrica reales y sintéticos descritos en la Tabla 15 del paper de Depth Pro; la lista completa no está disponible en la ficha. No se documentan en la información proporcionada detalles sobre el número de tokens de entrenamiento, el uso de RLHF/DPO ni innovaciones como decodificación especulativa. La innovación principal es la combinación de contexto global y local mediante ventanas solapadas para obtener profundidad métrica nítida sin post-procesado.

## Capacidades

- Estimación de profundidad monocular métrica (en metros) a partir de una única imagen RGB.
- Estimación de la longitud focal e intrínsecos de cámara (`intrinsics`).
- Generación de mapas de profundidad nítidos con bordes bien definidos gracias al decodificador a 1536x1536.
- Procesamiento de imágenes de cualquier resolución H x W >= 8, con padding/redimensionado interno (parche ViT de 16).
- Salida de profundidad métrica o inversa según el campo `kind` del resultado.
- Soporte de dos backends: `portable` (PyTorch) y `kernels` (kernels optimizados de fastforks).
- Exportación a ONNX y TensorRT para despliegue acelerado.
- No soporta tool calling, agentes, texto ni capacidades multilingües (es un modelo exclusivamente de visión).

## Casos de uso

- Reconstrucción 3D de escenas: el modelo proporciona profundidad métrica en metros directamente, lo que permite generar nubes de puntos a escala real sin calibración manual de la cámara, adecuado para fotogrametría y modelado arquitectónico.
- Realidad aumentada: la estimación de profundidad métrica y de intrínsecos permite colocar objetos virtuales en una escena real con oclusión correcta y escala coherente, usando una sola imagen de cámara.
- Robótica y navegación: un robot equipado con una cámara monocular puede obtener mapas de profundidad métrica para evitar obstáculos y planificar trayectorias, con latencias de ~270-560 ms por imagen en una RTX 5060 Ti.
- Segmentación y matting basados en profundidad: los mapas nítidos permiten separar primer plano y fondo con bordes precisos, útil en edición de vídeo e imagen.
- Generación de efectos de desenfoque (bokeh) sintético: la profundidad métrica permite aplicar un desenfoque físicamente plausible en función de la distancia, simulando una lente real.
- Escaneo y digitalización de documentos u objetos: la profundidad métrica facilita la corrección de perspectiva y la extracción de geometría en aplicaciones de digitalización.
- Investigación en visión por computador: sirve como baseline para tareas de profundidad monocular y evaluación de modelos de depth estimation en entornos académicos (licencia research-only).

## Benchmarks y rendimiento

La información proporcionada incluye datos de velocidad y memoria, pero no resultados de precisión (MMLU, HumanEval, etc. no aplican; no se aportan métricas como AbsRel o RMSE en la ficha). Se presentan los datos de rendimiento disponibles:

| Modelo | Entrada | Tiempo portable (ms) | Tiempo kernels (ms) | Aceleración kernels vs portable | Memoria pico portable (MiB alloc/reserved) | Memoria pico kernels (MiB alloc/reserved) |
|---|---|---|---|---|---|---|
| depth-pro | 994x1482 (sintético) | 521 | 277 | 1.9x | 3036 / 3298 | 3050 / 3198 |
| depth-pro | 994x1482 (Middlebury 2014 half) | 569 | no disponible | no disponible | 3828 / 4294 (original fp32) | no disponible |

| Modelo | Modo | 480x640 | 720x1280 | 1080x1920 | 12 MP 3000x4000 |
|---|---|---|---|---|---|
| depth-pro | portable | 558.6 ms / 3317 / 4044 MiB | 558.7 ms / 3323 / 4080 MiB | 559.0 ms / 3337 / 4084 MiB | 562.3 ms / 3451 / 4120 MiB |
| depth-pro | kernels | 272.9 ms / 3621 / 4372 MiB | 272.1 ms / 3628 / 4388 MiB | 271.8 ms / 3641 / 4386 MiB | 274.9 ms / 3754 / 4500 MiB |

| Modelo | Carga (s) original | Carga (s) portable | Carga (s) kernels | Primera llamada (s) original | Primera llamada (s) portable | Primera llamada (s) kernels |
|---|---|---|---|---|---|---|
| depth-pro | 17.34 | 6.20 (518x770) | 4.11 (518x770) | 0.74 | 0.70 (518x770) | 0.38 (518x770) |

| Modelo | Entrada | Portable | torch.compile | TensorRT fp16 | Kernels | Compilación (s) | ONNX + engine (s) | Memoria pico TensorRT (MiB) |
|---|---|---|---|---|---|---|---|---|
| depth-pro | 994x1482 | 521 ms | 488 ms | 299 ms | 277 ms | 39.2 | 163 | 4816 / 4882 |

No se han publicado resultados de benchmarks de precisión (AbsRel, RMSE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~3.0-3.8 GiB de memoria pico asignada para inferencia en fp16 según resolución (hasta ~4.5 GiB reservada con el backend `kernels` a 12 MP).
- GPU recomendadas: RTX 5060 Ti 16 GB (hardware de referencia de los benchmarks), A100, H100 para mayor throughput; cualquier GPU con >= 6 GB de VRAM puede ejecutar el modelo en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más (RTX 3060, RTX 4060, RTX 5060 Ti, etc.).
- Opciones de despliegue: PyTorch nativo (backend `portable`), kernels optimizados de fastforks (backend `kernels`), exportación a ONNX y TensorRT, torch.compile.
- Latencia: ~272 ms con kernels y ~521-559 ms con portable para resoluciones de 994x1482 a 12 MP; TensorRT fp16 alcanza ~299 ms. La primera llamada tarda ~0.38-0.74 s y la carga del modelo entre 4.1 y 17.3 s según backend.
- Throughput: no disponible de forma explícita; se puede inferir de los tiempos por imagen (~1.8-3.7 imágenes/s con kernels a resoluciones medias).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Profundidad métrica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Depth Pro (fastforks) | no disponible (3x ViT-L/16) | cualquier H x W >= 8; probado hasta 3000x4000 | Sí (metros) + intrínsecos | research-only | Pesos en CDN de Apple, ficha en HF |
| Metric3D ViT-Large | no disponible | requiere intrínsecos para metros | Sí (metros) | no disponible | no disponible |
| DA3Metric-Large | no disponible | requiere intrínsecos (metros = salida x focal / 300) | Sí (metros) | no disponible | no disponible |
| UniDepth v2 ViT-L/14 | no disponible | estima cámara propia | Sí (metros) | no disponible | no disponible |
| MoGe | no disponible | estima cámara propia | Sí (metros) | no disponible | no disponible |
| ZoeDepth NK | no disponible | no requiere intrínsecos | Sí (metros) | no disponible | no disponible |

La información proporcionada no incluye datos de precisión comparativos entre estos modelos, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Licencia research-only: tanto el código como los pesos están bajo la licencia Apple Sample Code y apple-amlr, que permiten únicamente uso de investigación. No se permite uso comercial sin autorización expresa.
- El repositorio `fastforks/depth-pro` no aloja pesos; depende de la disponibilidad de los enlaces CDN de Apple y de la verificación SHA-256.
- Riesgo de alucinación en regiones con texturas repetitivas, superficies reflectantes o transparentes, y escenas con iluminación muy baja; la profundidad monocular es intrínsecamente ambigua en esos casos.
- Aunque el modelo estima intrínsecos, la precisión de la longitud focal puede degradarse en imágenes con distorsión de lente no modelada o recortes extremos.
- El modelo está entrenado con conjuntos de datos de profundidad métrica reales y sintéticos; puede presentar sesgos hacia las distribuciones de escenas de esos datasets (interiores, escenas urbanas, etc.).
- No soporta texto, audio ni capacidades multimodales más allá de la imagen RGB de entrada.
- La resolución de salida está fijada a 1536x1536 internamente; imágenes de entrada muy grandes se redimensionan/padean, lo que puede perder detalle fino en objetos pequeños.
- El rendimiento en fp16 puede no ser numéricamente estable en todos los casos; la model card indica que el modo original fp32 se usa donde fp16 no es soportado o no es finito.
- No se documentan en la información disponible los sesgos específicos de género, raza o geografía del dataset de entrenamiento.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/fastforks/depth-pro
- Repositorio fastforks (código): https://github.com/kleinicke/fastforks
- Kernels para backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original de Apple: https://github.com/apple/ml-depth-pro (commit `9e65e4d`)
- Pesos originales: https://ml-site.cdn-apple.com/models/depth-pro/depth_pro.pt
- Licencia original: https://github.com/apple/ml-depth-pro/blob/9e65e4d/README.md
- Ficha original en HF: https://huggingface.co/apple/DepthPro
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Hashes completos (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/depth/models/depth_pro/card.toml
