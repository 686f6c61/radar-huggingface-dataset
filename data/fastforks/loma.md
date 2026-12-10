# fastforks/loma

## Resumen

LoMa es un modelo de emparejamiento denso de características de imagen (*dense feature matching*) desarrollado por Nordström, Edstedt y colaboradores, empaquetado y distribuido por fastforks. Resuelve el problema de encontrar correspondencias pixel a pixel entre dos imágenes de una misma escena, devolviendo para cada píxel de la primera imagen su posición en la segunda junto con una medida de certeza de visibilidad. Es la base de tareas como estructura desde movimiento (SfM), reconstrucción 3D, SLAM visual o registro de imágenes.

Técnicamente combina tres piezas: un detector DaD (VGG11 entrenado por destilación) que extrae 2048 puntos clave por imagen, un descriptor DeDoDe (VGG para las variantes B64/B128; VGG más DINOv2 congelado para B/L/G/R) y nueve capas transformer estilo LightGlue con self-attention rotatoria y cross-attention que refinan las descripciones antes de una asignación dual-softmax. El resultado es un emparejador disperso que devuelve los conjuntos de puntos clave de ambas imágenes, los pares de índices emparejados y sus puntuaciones.

El repositorio de Hugging Face es únicamente una *model card*: no aloja pesos. fastforks descarga los pesos originales de los enlaces del autor y los verifica contra el SHA-256 declarado. El modelo se ofrece en seis variantes (b, b128, b64, g, l, r) con licencia de código MIT AND Apache-2.0 y uso comercial asumido. Es relevante ahora porque ofrece un emparejador de alta resolución (probado hasta 3000x4000) con backend de kernels optimizados y consumo moderado de VRAM, lo que lo hace viable en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: detector VGG11 (DaD) + descriptor DeDoDe (VGG / VGG+DINOv2) + 9 capas transformer LightGlue (self-attention rotatoria y cross-attention) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de cualquier H x W >= 32, con padding a multiplo de 32) |
| Tipos de cuantizacion | fp32 (original), fp16 (portable y kernels); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Codigo: MIT AND Apache-2.0. Pesos: no declarada explicitamente; uso comercial asumido (MIT AND Apache-2.0) |
| Formato de pesos | .pt y .pth (PyTorch); no se distribuyen en safetensors ni GGUF |

## Arquitectura y entrenamiento

LoMa es un emparejador de características disperso construido sobre tres componentes encadenados. Primero, el detector DaD (VGG11 entrenado mediante destilación, Edstedt et al. 2025) localiza 2048 puntos clave por imagen. Segundo, un descriptor DeDoDe describe cada punto clave: las variantes B64 y B128 usan un VGG, mientras que B, L, G y R incorporan un DINOv2 congelado. Tercero, nueve capas transformer estilo LightGlue, con self-attention rotatoria y cross-attention, refinan las descripciones antes de una asignación dual-softmax que produce los pares de correspondencias y sus puntuaciones.

El entrenamiento se realiza sobre MegaDepth (colecciones de fotos de Internet con profundidad SfM/MVS). DaD se entrena por destilación sobre datos derivados de MegaDepth; el descriptor DeDoDe-G usa MegaDepth, y las variantes B, L, G y R incorporan DINOv2 congelado preentrenado en LVD-142M. La innovación destacable es la combinación de un detector ligero con un descriptor potente y un refinador transformer de solo nueve capas, que mantiene coste computacional bajo frente a arquitecturas de matching más profundas. El paquete de fastforks añade backends `portable` y `kernels` con kernels CUDA optimizados, además de soporte para `torch.compile`, TensorRT y exportación ONNX.

## Capacidades

- Emparejamiento denso de imágenes: para cada píxel de la primera imagen devuelve su posición (x, y en píxeles) en la segunda y una certeza de visibilidad.
- Emparejamiento disperso: devuelve los puntos clave de ambas imágenes, los pares de índices emparejados y sus puntuaciones.
- Detección de puntos clave: 2048 keypoints por imagen mediante DaD.
- Descripción de características: descriptores DeDoDe (VGG o VGG+DINOv2 según variante).
- Refinamiento por atención: nueve capas LightGlue con self-attention rotatoria y cross-attention.
- Entrada de alta resolución: cualquier H x W >= 32 con padding a múltiplo de 32; probado hasta 3000x4000.
- Backends de ejecución: `portable` y `kernels`, con aceleración vía `torch.compile` y TensorRT.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Estructura desde movimiento (SfM): el modelo proporciona correspondencias entre pares de imágenes de una carpeta, que alimentan el pipeline de reconstrucción de poses de cámara y nube de puntos 3D. Su salida de puntos clave, pares e índices encaja directamente con herramientas SfM.
- Reconstrucción 3D y fotogrametría: el emparejamiento denso con certeza de visibilidad permite generar mapas de profundidad y mallas a partir de conjuntos de fotos, con resolución de entrada hasta 3000x4000.
- SLAM visual: el emparejamiento en tiempo real (103-305 ms en 768x1024 según variante y backend) permite estimar el movimiento de cámara entre fotogramas consecutivos.
- Registro de imágenes médicas o satelitales: la capacidad de emparejar escenas con cambios de punto de vista y la salida de certeza de visibilidad facilitan alinear imágenes de distintas modalidades o fechas.
- Aumento de datos y verificación de duplicados: el emparejamiento entre imágenes permite detectar copias, near-duplicates o variaciones de una misma escena en grandes colecciones.
- Realidad aumentada: el emparejamiento entre el fotograma de cámara y una imagen de referencia permite anclar contenido virtual a puntos concretos de la escena.
- Indexación y búsqueda visual: los descriptores y puntos clave sirven para construir índices de recuperación de imágenes por similitud geométrica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (por ejemplo, en MegaDepth o ScanNet) en la informacion disponible. Los únicos datos numéricos publicados son de velocidad y memoria, medidos en una RTX 5060 Ti de 16 GB con entrada sintética de 768x1024:

| Variante | Tiempo original fp32 (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico kernels (MiB asignada / reservada) |
|---|---|---|---|---|---|
| loma-b | 1039 | 383 | 261 | 1.5x | 1177 / 1676 |
| loma-b128 | 369 | 222 | 113 | 2.0x | 543 / 860 |
| loma-b64 | 316 | 196 | 103 | 1.9x | 511 / 748 |
| loma-g | 1238 | 433 | 305 | 1.4x | 1518 / 1930 |
| loma-l | 1088 | 393 | 270 | 1.5x | 1249 / 1732 |
| loma-r | 1036 | 383 | 260 | 1.5x | 1177 / 1676 |

En entrada de alta resolución (3000x4000, portable fp16) el pico de memoria asignada va de 1.1 GiB (b128, b64) a 2.6 GiB (g). Los tiempos de carga y primera llamada oscilan entre 0.28 s y 3.06 s según variante y backend.

## Requisitos de hardware

- VRAM estimada para inferencia a 768x1024: entre 511 MiB y 1518 MiB asignados según variante y backend (kernels el más eficiente).
- VRAM estimada para 3000x4000 en fp16 portable: entre 1.1 GiB (b128, b64) y 2.6 GiB (g).
- GPU recomendadas: RTX 5060 Ti 16 GB (probada por el autor), RTX 4090, A100, H100. Cualquier GPU con al menos 4 GB de VRAM debería cubrir las variantes pequeñas a resolución moderada.
- Cabe en GPU de consumo: sí, todas las variantes caben en tarjetas de 8 GB o menos a resoluciones habituales; la variante g a 3000x4000 requiere unos 3.3 GiB reservados.
- Opciones de despliegue: backends `portable` y `kernels` del paquete fastforks, `torch.compile`, TensorRT (fp16) y exportación ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son para modelos de lenguaje).
- Latencia y throughput: 103-305 ms por par de imágenes a 768x1024 con backend kernels; 260-433 ms con portable; 316-1238 ms con el código original fp32.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Licencia | Uso comercial |
|---|---|---|---|---|---|
| LoMa | Detector + descriptor + transformer LightGlue | no disponible | cualquier H x W >= 32, probado hasta 3000x4000 | MIT AND Apache-2.0 (codigo) | asumido |
| LightGlue | Transformer de emparejamiento sobre SuperPoint/DISK | no disponible | resolucion fija tipica | Apache-2.0 (codigo) | si |
| DeDoDe | Detector + descriptor denso | no disponible | resolucion variable | MIT (codigo) | si |
| DaD | Detector VGG11 por destilacion | no disponible | resolucion variable | MIT (codigo) | si |

LoMa se distingue de LightGlue por integrar deteccion (DaD), descripcion (DeDoDe) y refinamiento (LightGlue) en un solo pipeline, y por admitir entradas de hasta 3000x4000 con memoria moderada. No se dispone de datos de precisión comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene pesos: solo la model card. La descarga y verificación SHA-256 la realiza el paquete fastforks.
- La licencia de los pesos no está declarada explícitamente por los autores; el uso comercial se asume a partir de la licencia del código (MIT AND Apache-2.0). Conviene verificar los ficheros LICENSE, LICENSE-DAD, LICENSE-DEDODE y LICENSE-DINOv2 antes de usos distintos de la investigación.
- Modelo puramente visual: no procesa texto, no soporta tool calling, agentes ni razonamiento multi-paso.
- No se han publicado métricas de precisión (accuracy, recall, error de pose) en la informacion disponible, por lo que no es posible evaluar su calidad frente a alternativas sin pruebas propias.
- El emparejamiento depende de la calidad de los puntos clave detectados; escenas con texturas repetitivas, cambios de iluminación extremos o oclusiones severas pueden degradar los resultados.
- La certeza de visibilidad es una estimación del modelo, no una garantía; en producción conviene filtrar por umbral y validar con datos propios.
- El estado del paquete es "experimental" según la model card; no se recomienda para producción crítica sin validación adicional.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/loma
- Codigo del paquete fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Codigo original de LoMa: https://github.com/davnords/loma (commit ecc947d44ddc)
- Licencia original: https://github.com/davnords/loma/blob/ecc947d44ddc9d50387e887bbedc743d65ffac00/README.md#license
- Pesos loma_B.pt: https://github.com/davnords/storage/releases/download/loma/loma_B.pt
- Pesos loma_B128.pth: https://github.com/davnords/storage/releases/download/loma/loma_B128.pth
- Pesos loma_B64.pth: https://github.com/davnords/storage/releases/download/loma/loma_B64.pth
- Pesos loma_G.pth: https://github.com/davnords/storage/releases/download/loma/loma_G.pth
- Pesos loma_L.pth: https://github.com/davnords/storage/releases/download/loma/loma_L.pth
- Pesos loma_R.pth: https://github.com/davnords/storage/releases/download/loma/loma_R.pth
- Licencia DaD: https://github.com/Parskatt/dad/blob/41b9e86a1a3ae52128485cc1094aa4952ef489ba/LICENSE
- Licencia DeDoDe: https://github.com/Parskatt/DeDoDe/blob/6d156183f4dc84cd704ae779eebc8350995c5b06/README.md#license
