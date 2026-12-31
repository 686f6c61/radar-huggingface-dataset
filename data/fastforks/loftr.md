# fastforks/loftr

## Resumen

LoFTR (fastforks) es un paquete de integración para la librería `fastforks` que distribuye el modelo LoFTR (*Detector-Free Local Feature Matching with Transformers*, Sun et al., CVPR 2021) para emparejamiento denso de imágenes sin detección previa de keypoints. El repositorio actúa únicamente como model card: no aloja pesos propios, sino que descarga los checkpoints originales publicados por el equipo de ZJU3DV en el repositorio de Kornia y los valida mediante SHA-256 contra los hashes declarados en `card.toml`.

El modelo resuelve el problema del *matching* denso entre dos imágenes de una misma escena: dada una pareja de imágenes RGB, devuelve para cada píxel de la primera su posición correspondiente en la segunda junto con una puntuación de confianza. Incluye dos variantes (`loftr-indoor` y `loftr-outdoor`) entrenadas en dominios distintos (ScanNet y MegaDepth, respectivamente) y dos backends de ejecución (`portable` y `kernels`), con aceleraciones declaradas de hasta 5,7x frente al código original.

Su relevancia ahora radica en el rendimiento en GPU de consumo: la variante con `kernels` procesa una pareja de 768x1024 en ~43 ms con 561 MiB de memoria pico asignada en una RTX 5060 Ti de 16 GB, lo que habilita pipelines de reconstrucción 3D, SLAM visual y *structure from motion* en hardware asequible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Emparejamiento denso detector-free: ResNet-FPN (features a 1/8 y 1/2 de resolución) + transformer de atención lineal para matching grueso a 1/8 + segundo transformer de refinamiento a 1/2 en ventana 5x5 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen cualquier H x W >= 32, rellenada a múltiplo de 32 (probado hasta 3000x4000) |
| Tipos de cuantizacion | fp16 (backend portable); fp32 soportado; sin cuantizaciones de menor precisión documentadas |
| Idiomas soportados | no aplica (modelo de visión por computador, sin entrada de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | checkpoints PyTorch (`.ckpt`), descargados desde `kornia/loftr` y verificados por SHA-256 |

## Arquitectura y entrenamiento

LoFTR es un emparejador denso *detector-free*: no extrae keypoints en una etapa previa, sino que una ResNet-FPN produce mapas de características a resolución 1/8 y 1/2 para ambas imágenes. Un transformer con atención lineal empareja las celdas de 1/8 de ambas imágenes mediante *dual-softmax* y selección de vecinos más próximos mutuos por encima de un umbral de confianza; un segundo transformer refina cada correspondencia a precisión subpíxel dentro de una ventana de 5x5 a resolución 1/2. La salida son los puntos emparejados de ambas imágenes, sus pares de índices y la confianza gruesa (`keypoints1`, `keypoints2`, `pairs`, `scores`).

Los pesos son los publicados por los autores originales: `loftr-outdoor` se entrenó con MegaDepth (colecciones de fotos de Internet con profundidad SfM/MVS) y `loftr-indoor` con ScanNet (términos de uso no comerciales para investigación). No hay datos disponibles sobre número de tokens, composición detallada del dataset ni uso de RLHF/DPO, por ser un modelo de visión. La integración de fastforks añade dos backends: `portable` (PyTorch estándar) y `kernels` (kernels CUDA propios publicados en `fastforks/kernel-libs`), con validación de integridad mediante SHA-256 sobre los checkpoints originales.

## Capacidades

- Emparejamiento denso píxel a píxel entre dos imágenes RGB de una misma escena, con coordenadas (x, y) y certeza de visibilidad.
- Variantes especializadas por dominio: `loftr-indoor` (interiores, ScanNet) y `loftr-outdoor` (exteriores, MegaDepth).
- Entrada de tamaño arbitrario H x W >= 32 (padded a múltiplo de 32), probado hasta 3000x4000 en fp16.
- Dos backends seleccionables: `portable` y `kernels` (aceleración CUDA 2,6x sobre portable en 768x1024).
- Compatible con `torch.compile` (71,0 ms en 768x1024 para `loftr-indoor`) y exportación a ONNX + TensorRT.
- Integración con el ecosistema fastforks para reconstrucción de poses de cámara mediante *structure from motion*.
- Sin capacidades de texto, tool calling, agentes ni multilingüismo: es exclusivamente un modelo de visión.

## Casos de uso

- Reconstrucción 3D densa y *structure from motion*: las correspondencias densas con confianza permiten estimar poses de cámara a partir de carpetas de imágenes combinando LoFTR con el módulo SfM de fastforks.
- SLAM visual y odometría entre fotogramas: el emparejamiento a ~43 ms por pareja en 768x1024 (backend `kernels`) es adecuado para seguimiento visual en tiempo real sobre escenas exteriores con la variante `loftr-outdoor`.
- Realidad aumentada y superposición de contenido: la precisión subpíxel del refinamiento 5x5 a resolución 1/2 permite alinear elementos virtuales con features de la escena sin depender de detectores de keypoints propensos a fallos en texturas repetitivas.
- Fotogrametría y cartografía con pares de alta resolución: soporta entradas de hasta 3000x4000 con 1,9–2,0 GiB de memoria pico asignada, útil para procesar imágenes de dron en pipelines por lotes.
- Registro de imágenes médicas o industriales en interiores: la variante `loftr-indoor` (entrenada en ScanNet) está orientada a escenas interiores con cambios de punto de vista amplios.
- Automatización de panorámicas y *stitching*: las correspondencias densas más un RANSAC de matriz esencial (protocolo de evaluación del repo, umbral 0,5 px) sirven como base para estimar homografías o geometría epipolar en pipelines de composición.
- Validación en I+D con benchmarking reproducible: el repo documenta tiempos de carga, primera llamada, memoria y precisión comparada entre backends y frente al código original, lo que facilita auditorías de rendimiento en entornos de investigación.

## Benchmarks y rendimiento

Rendimiento medido en RTX 5060 Ti 16 GB (sm_120), pareja sintética de 768x1024, backend `kernels` frente a `portable` y al código original (fp16):

| Modelo | Backend | Tiempo (ms) | Pico asignado / reservado (MiB) | Aceleración vs original | Aceleración vs portable |
|---|---|---|---|---|---|
| `loftr-indoor` | original | 242 | 1751 / 1910 | 1x | - |
| `loftr-indoor` | portable | 110 | 740 / 944 | 2,2x | 1x |
| `loftr-indoor` | kernels | 42,9 | 561 / 786 | 5,6x | 2,6x |
| `loftr-outdoor` | original | 241 | 1739 / 1870 | 1x | - |
| `loftr-outdoor` | portable | 110 | 733 / 944 | 2,2x | 1x |
| `loftr-outdoor` | kernels | 42,6 | 557 / 706 | 5,7x | 2,6x |

Tiempos de carga y primera llamada (s): `loftr-indoor` carga 1,49 (original) / 0,16 (portable) / 0,34 (kernels); primera llamada 0,69 / 0,71 / 0,39. `loftr-outdoor` carga 0,35 / 0,16 / 0,33; primera llamada 0,24 / 0,73 / 0,38.

Con `torch.compile` y TensorRT (768x1024, `loftr-indoor`): portable 110 ms, compile 71,0 ms, TensorRT 199 ms (engine fp32), kernels 42,9 ms. La preparación de compile tarda 30,2 s en frío; la construcción de ONNX + engine, 26,4 s. `loftr-outdoor` con compile sube a 176 ms (1149 MiB asignados), por lo que conviene medir por variante.

Rendimiento a tamaños fijos (tiempo ms / pico asignado / reservado MiB):

| Modelo | Modo | 480x640 | 1080x1920 |
|---|---|---|---|
| `loftr-indoor` | portable | 84,3 / 656 / 1374 | 79,7 / 600 / 892 |
| `loftr-indoor` | kernels | 60,3 / 523 / 954 | 63,0 / 600 / 770 |
| `loftr-outdoor` | portable | 109,7 / 723 / 1376 | 79,2 / 591 / 892 |
| `loftr-outdoor` | kernels | 85,8 / 723 / 956 | 62,5 / 591 / 770 |

No se han publicado resultados de benchmarks de precisión numéricos en la información disponible: la sección de accuracy del repositorio describe el protocolo (5000 matches por pareja muestreados por certeza con KDE balanceado, RANSAC de matriz esencial de OpenCV con umbral 0,5 px, AUC normalizado por distancia focal media) y se trunca antes de mostrar valores.

## Requisitos de hardware

- VRAM estimada: 557–561 MiB asignados / 706–786 MiB reservados por pareja a 768x1024 con backend `kernels`; 1,9–2,0 GiB asignados / 2,8 GiB reservados con entradas de 3000x4000 en fp16.
- GPU recomendadas: probado en RTX 5060 Ti 16 GB (sm_120); cualquier GPU CUDA con >= 3 GiB de VRAM libre debería ejecutar el backend `kernels` a 768x1024; el backend `portable` requiere ~1 GiB a esa resolución y ~2,8 GiB reservados a 12 MP.
- Cabe en GPU de consumo: sí, en gamas medias y altas con al menos 4 GB (RTX 3060, RTX 4070, RTX 4090, RTX 5060 Ti); los kernels requieren GPU NVIDIA con CUDA.
- Opciones de despliegue: backend `portable` (PyTorch), backend `kernels` (fastforks/kernel-libs), `torch.compile`, exportación ONNX + TensorRT. No hay soporte documentado para llama.cpp, vLLM, Ollama ni TGI (son herramientas de modelos de lenguaje, no aplicables).
- Latencia y throughput: ~43 ms por pareja de 768x1024 con backend `kernels` en RTX 5060 Ti; 71,0 ms con `torch.compile` (indoor); 62,5–85,8 ms en 1080x1920 según variante y backend. La primera llamada supone ~0,4 s adicionales.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Rendimiento en el repo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LoFTR (fastforks, este) | Denso, detector-free | no disponible | Cualquier H x W >= 32 | 42,6–42,9 ms en 768x1024 (kernels) | Apache-2.0 | HF `fastforks/loftr` (card), pesos en `kornia/loftr` |
| LightGlue | Matcher disperso con keypoints | no disponible | No especificado; keypoints de ambas imágenes | Mencionado como *sparse matcher* en el repo, sin números | Apache-2.0 (según repo original; no disponible en esta info) | No disponible en esta fuente |
| XFeat + LightGlue | Matcher disperso (setting MegaDepth-1500) | no disponible | No especificado | Mencionado en protocolo de evaluación, sin números | No disponible | No disponible en esta fuente |
| DeDoDe | Matcher denso | no disponible | No especificado | Mencionado en protocolo de evaluación, sin números | No disponible | No disponible en esta fuente |

La única ventaja cuantificada en la información disponible es la de LoFTR fastforks frente a su propio código original (hasta 5,7x en rendimiento y ~3x menos memoria pico asignada en 768x1024). No hay datos comparativos de precisión frente a LightGlue, XFeat ni DeDoDe en el material proporcionado.

## Limitaciones y advertencias

- El repositorio es solo una model card: no contiene pesos; su funcionamiento depende de descargar los checkpoints desde `kornia/loftr` y de verificar los SHA-256 documentados.
- Licencia: el código es Apache-2.0 y los pesos originales se declaran Apache-2.0, pero el paquete original de código es un *research-use package* y la card invita a revisar esas cadenas antes de cualquier otro uso.
- `loftr-indoor` se entrenó con ScanNet, cuyos términos de uso son no comerciales para investigación: conviene auditar el uso comercial de esa variante aunque los pesos figuren como Apache-2.0.
- Riesgo de alucinación en el sentido de correspondencias falsas: el matcher puede emparejar texturas repetitivas o zonas no visibles; se recomienda filtrar por la confianza (`scores`) y aplicar RANSAC geométrico en producción.
- Sin datos de precisión numéricos publicados en la información disponible: no es posible comparar AUC cuantitativamente con otros matchers.
- La entrada debe rellenarse a múltiplos de 32; imágenes de muy alta resolución (12 MP) aumentan la memoria reservada a ~2,8 GiB.
- El backend `kernels` requiere CUDA; sin GPU NVIDIA se depende de `portable`, que en el benchmark es ~2,6x más lento que `kernels`.
- `torch.compile` mejora a `loftr-indoor` (71 ms) pero empeora a `loftr-outdoor` (176 ms) y añade ~30 s de compilación en frío; hay que medir por variante antes de desplegar.
- TensorRT con el engine fp32 resultó más lento (199 ms) que `kernels` en el protocolo probado y consume ~2,2 GiB adicionales entre engine y PyTorch.
- No apto para modelos de lenguaje, texto, audio ni tool calling: las etiquetas de contexto, idiomas y agentes no aplican.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/loftr
- Repositorio fastforks (código): https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- `card.toml` con hashes SHA-256 completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/matching/models/loftr/card.toml
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Pesos originales: https://huggingface.co/kornia/loftr
- Checkpoint indoor: https://huggingface.co/kornia/loftr/resolve/0fb3b456cf176746709c38fa9cf80695a1c82dac/loftr_indoor_ds_new.ckpt
- Checkpoint outdoor: https://huggingface.co/kornia/loftr/resolve/0fb3b456cf176746709c38fa9cf80695a1c82dac/loftr_outdoor.ckpt
- Código original (ZJU3DV): https://github.com/zju3dv/LoFTR
- Licencia del código original: https://github.com/zju3dv/LoFTR/blob/df7ca80f917334b94cfbe32cc2901e09a80e70a8/LICENSE
- Directorio de pesos en Kornia: https://huggingface.co/kornia/loftr/tree/0fb3b456cf176746709c38fa9cf80695a1c82dac
