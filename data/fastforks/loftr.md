# fastforks/loftr

## Resumen

LoFTR (Local Feature TRansformer) es un modelo de matching denso de imágenes presentado por Sun et al. en CVPR 2021. A diferencia de los pipelines clásicos basados en detectores de keypoints, LoFTR es "detector-free": establece correspondencias densas directamente entre dos imágenes de la misma escena, lo que le permite funcionar en regiones de bajo contraste o sin textura donde los detectores tradicionales fallan. El repositorio `fastforks/loftr` es una model card de integración, no un repositorio de pesos: el paquete fastforks descarga los pesos originales de los autores desde Hugging Face y los verifica mediante SHA-256.

La arquitectura combina un backbone ResNet-FPN que extrae características a resoluciones 1/8 y 1/2, un transformer de atención lineal que empareja las celdas de 1/8 de ambas imágenes mediante dual-softmax y vecinos mutuos más cercanos con umbral de confianza, y un segundo transformer que refina cada correspondencia a precisión subpíxel en una ventana de 5x5 a resolución 1/2. La salida son los puntos emparejados de ambas imágenes, sus índices y la confianza gruesa.

El modelo es relevante para tareas de reconstrucción 3D, estructura desde movimiento (SfM), odometría visual y registro de imágenes. Se distribuye en dos variantes: `loftr-indoor` (entrenada en ScanNet) y `loftr-outdoor` (entrenada en MegaDepth), ambas bajo licencia Apache-2.0. El repositorio tiene un uso muy limitado (11 descargas, 0 likes) y está marcado como tier experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-FPN + transformer de atención lineal (coarse) + transformer de refinamiento (fine) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | fp16, fp32 (según benchmarks); no se documentan cuantizaciones enteras |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | Apache-2.0 (código y pesos de las variantes) |
| Formato de pesos | checkpoints `.ckpt` (PyTorch); los pesos no se alojan en este repo, se descargan de `kornia/loftr` |
| Resolución de entrada | cualquier H x W >= 32, con padding a múltiplo de 32 |
| Variantes | `loftr-indoor@1` (ScanNet), `loftr-outdoor@1` (MegaDepth) |
| Backends | `portable`, `kernels` |
| Salidas | `keypoints1`, `keypoints2`, `pairs`, `scores` |
| Pipeline | image-to-image |

## Arquitectura y entrenamiento

LoFTR es un matcher denso detector-free. Un backbone ResNet-FPN produce mapas de características a resolución 1/8 y 1/2. Sobre las características de 1/8 se aplica un transformer de atención lineal que cruza ambas imágenes y produce una matriz de coincidencia mediante dual-softmax; se seleccionan los vecinos mutuos más cercanos por encima de un umbral de confianza. Después, un segundo transformer refina cada correspondencia gruesa a precisión subpíxel en una ventana local de 5x5 sobre las características de 1/2. Este diseño evita la etapa de detección de keypoints y permite matching en zonas de baja textura.

En cuanto a datos de entrenamiento, `loftr-outdoor` se entrena con MegaDepth (colecciones de fotos de Internet con profundidad SfM/MVS) y `loftr-indoor` con ScanNet (cuyos términos de uso restringen el uso a investigación no comercial según la model card). No se documenta en la información disponible el número de tokens ni detalles de RLHF/DPO, que no aplican a este tipo de modelo. La innovación técnica principal es el matching denso con atención lineal a dos escalas, que reduce el coste cuadrático del attention estándar y permite procesar pares de imágenes de alta resolución.

## Capacidades

- Matching denso de imágenes: para cada píxel de la primera imagen devuelve su posición en la segunda y una certeza de visibilidad.
- Matching detector-free: funciona en regiones sin textura o de bajo contraste donde fallan los detectores de keypoints.
- Refinamiento subpíxel de correspondencias en ventana 5x5.
- Salida de puntos emparejados, índices de pares y puntuaciones de confianza.
- Procesamiento de imágenes de alta resolución: probado hasta 3000x4000 en fp16.
- Dos variantes especializadas: interior (ScanNet) y exterior (MegaDepth).
- Backends `portable` y `kernels` con aceleración por kernels CUDA.
- Compatibilidad con `torch.compile` y exportación a ONNX/TensorRT.
- No soporta tool calling, agentes, texto ni multimodalidad de lenguaje; es exclusivamente un modelo de visión para matching.

## Casos de uso

- Reconstrucción 3D y estructura desde movimiento (SfM): el modelo proporciona correspondencias densas entre pares de imágenes de una carpeta, que se usan para estimar poses de cámara y reconstruir la escena. Es adecuado por su matching en zonas de baja textura y su precisión subpíxel.
- Odometría visual y SLAM: en robótica o vehículos autónomos, LoFTR puede emparejar fotogramas consecutivos o con baseline amplio para estimar movimiento, gracias a su robustez en escenas interiores y exteriores con las variantes correspondientes.
- Registro de imágenes médicas o satelitales: el matching denso permite alinear pares de imágenes de la misma zona captadas en momentos o modalidades distintas, usando la confianza para filtrar correspondencias.
- Reconstrucción de patrimonio y fotogrametría: a partir de colecciones de fotos, el modelo genera correspondencias que alimentan pipelines de reconstrucción densa, con buen rendimiento en imágenes de alta resolución (hasta 3000x4000).
- Aumento de realidad y visión por computador en producción: integración en pipelines de image-to-image para estimar homografías o flujos de correspondencia en tiempo casi real (86 ms por par a 768x1024 con backend `kernels`).
- Evaluación comparativa de matchers: como referencia detector-free frente a matchers dispersos como LightGlue o XFeat en benchmarks de pose relativa, usando las métricas AUC documentadas.
- Preprocesado para modelos de profundidad o segmentación: las correspondencias densas permiten propagar etiquetas o profundidad entre vistas de una misma escena.

## Benchmarks y rendimiento

Rendimiento de matching en sintético a 768x1024 (RTX 5060 Ti 16 GB, sm_120):

| Modelo | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB alloc/reserved) |
|---|---|---|---|---|---|
| `loftr-indoor` | 242 | 110 | 86,0 | 2,8x | 740 / 944 |
| `loftr-outdoor` | 241 | 110 | 85,8 | 2,8x | 733 / 944 |

Arranque y primera llamada:

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| `loftr-indoor` | 1,49 | 0,32 | 0,54 | 0,69 | 0,53 | 0,43 |
| `loftr-outdoor` | 0,35 | 0,24 | 0,67 | 0,24 | 0,58 | 0,37 |

`torch.compile` y TensorRT a 768x1024:

| Modelo | Portable (ms) | Compile (ms) | TensorRT fp32 (ms) | Kernels (ms) | Compile en frío (s) | Build ONNX+engine (s) |
|---|---|---|---|---|---|---|
| `loftr-indoor` | 110 | 71,0 | 199 | 86,0 | 30,2 | 26,4 |
| `loftr-outdoor` | 110 | 176 | 199 | 85,8 | 33,3 | 26,2 |

Precisión en datasets públicos: la model card describe la metodología (5000 matches por par muestreados por certeza, RANSAC de matriz esencial OpenCV con umbral 0,5 px, AUC del mayor error de rotación y dirección de traslación, 12 pares de comparación LoFTR, split ScanNet de 1500 pares en gris a 480x640) pero no incluye los valores numéricos de AUC en la información proporcionada. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~740 MiB de memoria pico asignada por el allocator de PyTorch a 768x1024 en fp16 (portable); ~2,0 GiB de pico a 3000x4000 en `loftr-indoor` y ~1,9 GiB en `loftr-outdoor`.
- GPU probada en los benchmarks: RTX 5060 Ti 16 GB (sm_120); no se documentan otras GPU en la información disponible.
- Cabe en GPU de consumo: sí, con 16 GB o menos para resoluciones típicas; a 768x1024 el consumo es inferior a 1 GiB.
- Opciones de despliegue: paquete fastforks con backends `portable` y `kernels`; compatible con `torch.compile` y exportación a ONNX/TensorRT (aunque TensorRT fp32 resultó más lento, 199 ms, y con mayor memoria, ~2,2 GiB).
- Latencia: 86 ms por par a 768x1024 con backend `kernels`; 110 ms con `portable`; 71 ms con `torch.compile` en `loftr-indoor`.
- Throughput: no disponible de forma explícita; se puede derivar de la latencia por par.

## Comparativa con modelos similares

| Modelo | Tipo | Detección de keypoints | Entrenamiento | Licencia | Contexto de uso |
|---|---|---|---|---|---|
| LoFTR (este) | Matching denso detector-free | No | MegaDepth / ScanNet | Apache-2.0 | SfM, SLAM, registro |
| LightGlue | Matching disperso | Sí (con SuperPoint u otros) | MegaDepth-1500 (configuración) | no disponible | Matching de keypoints |
| XFeat | Matching disperso | Sí | no disponible | no disponible | Matching ligero |
| DeDoDe | Matching denso/disperso | Sí | no disponible | no disponible | Matching y pose |

La model card menciona comparaciones con LightGlue, XFeat y DeDoDe en la sección de precisión, pero no incluye los valores numéricos de AUC en la información proporcionada, por lo que no se puede establecer una comparativa cuantitativa. La principal diferencia cualitativa es que LoFTR es detector-free y denso, mientras que LightGlue y XFeat son dispersos y DeDoDe es denso con detección.

## Limitaciones y advertencias

- El repositorio es solo una model card: no contiene pesos; el paquete fastforks los descarga de `kornia/loftr` y verifica SHA-256.
- Tier experimental: uso limitado (11 descargas) y sin validación comunitaria amplia.
- `loftr-indoor` se entrena con ScanNet, cuyos términos de uso restringen el uso a investigación no comercial según la model card; verificar antes de uso comercial aunque la licencia del código y pesos sea Apache-2.0.
- La model card advierte que el paquete original es de uso de investigación y que deben revisarse las cadenas de licencia antes de cualquier otro uso.
- Riesgo de correspondencias erróneas en escenas con oclusiones, cambios de iluminación extremos o movimiento de objetos; el umbral de confianza y RANSAC mitigan pero no eliminan el problema.
- La salida es densa pero con confianza gruesa; el refinamiento es local (ventana 5x5) y puede fallar en correspondencias con gran disparidad.
- No es un modelo de lenguaje: no soporta texto, tool calling ni agentes.
- Resolución de entrada limitada a múltiplos de 32; imágenes muy grandes aumentan la memoria (~2 GiB a 3000x4000).
- TensorRT fp32 resultó más lento y con más memoria que el backend `kernels` en los benchmarks; no asumir que la exportación a TensorRT mejora el rendimiento.
- No se documentan sesgos específicos ni datos de evaluación multilingüe (no aplica).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/loftr
- Código del paquete fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original de LoFTR: https://github.com/zju3dv/LoFTR (commit `df7ca80f9173`)
- Pesos de los autores: https://huggingface.co/kornia/loftr
- Licencia del código original: https://github.com/zju3dv/LoFTR/blob/df7ca80f917334b94cfbe32cc2901e09a80e70a8/LICENSE
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Hashes completos (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/matching/models/loftr/card.toml
- Paper original: Sun et al., CVPR 2021 (no se proporciona URL en la información disponible)
