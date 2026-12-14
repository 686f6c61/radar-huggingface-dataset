# fastforks/video-depth-anything

## Resumen

Video Depth Anything es un modelo de estimación de profundidad monocular para vídeo desarrollado por el equipo de Depth Anything (Chen et al., CVPR 2025). Combina el codificador de Depth Anything V2 con una cabeza DPT que incorpora atención temporal, lo que permite generar mapas de profundidad temporalmente consistentes sobre secuencias largas procesadas en ventanas solapadas de 32 fotogramas. Esta ficha cubre la variante Small, distribuida en dos checkpoints: uno relativo (`Video-Depth-Anything-Small`) y otro métrico (`Metric-Video-Depth-Anything-Small`), ambos bajo licencia Apache-2.0.

El repositorio `fastforks/video-depth-anything` no aloja pesos: es una model card de integración que descarga los pesos de los repositorios originales de `depth-anything` y los verifica mediante SHA-256. Proporciona dos backends de ejecución (`portable` y `kernels`) con kernels CUDA optimizados que aceleran la inferencia hasta 23 veces respecto a la implementación original en fp32 para imagen individual, y entre 1,2 y 1,3 veces respecto al backend portable en secuencias de vídeo.

La relevancia actual del modelo reside en su equilibrio entre coste computacional y consistencia temporal: con solo la variante Small, es capaz de procesar clips de 32 fotogramas a 994x1482 en torno a 630 ms con el backend de kernels y un pico de memoria de aproximadamente 1,2 GiB, lo que lo hace viable en GPU de consumo como una RTX 5060 Ti de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con codificador Depth Anything V2 (ViT-Small) y cabeza DPT con atencion temporal |
| Parametros totales | no disponible (variante Small del codificador V2; cifra exacta no publicada en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de 32 fotogramas con solapamiento para video; resolucion de entrada arbitraria H x W >= 1 |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en .pth; el backend portable usa fp16 en las pruebas) |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | Apache-2.0 (solo checkpoints Small; Base y Large son CC-BY-NC-4.0 y no se incluyen) |
| Formato de pesos | .pth (PyTorch); verificado por SHA-256 en el repositorio de integracion |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder: un codificador ViT-Small procedente de Depth Anything V2 extrae características por fotograma y una cabeza DPT con atención temporal las fusiona a lo largo del tiempo. El procesamiento se realiza en ventanas solapadas de 32 fotogramas, lo que permite cubrir vídeos de longitud arbitraria manteniendo la coherencia temporal entre fotogramas consecutivos. La entrada admite cualquier resolución H x W mayor o igual a 1, redimensionada o rellenada internamente por el modelo.

Según la model card, el entrenamiento parte del codificador de Depth Anything V2 Small y entrena la cabeza temporal sobre vídeo sintético con profundidad conocida y sobre vídeos e imágenes reales pseudo-etiquetados, siguiendo el artículo arXiv 2501.12375. La variante métrica se entrena además con Virtual KITTI 2 (CC BY-NC-SA 3.0) e IRS según el README original. No se especifican en la información disponible el número de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO (no aplicables a una tarea de regresión densa como esta).

## Capacidades

- Estimación de profundidad monocular por fotograma con salida de mapa denso (`depth` o `inverse_depth`).
- Consistencia temporal en vídeo gracias a la atención temporal y al procesamiento en ventanas de 32 fotogramas.
- Dos modos de salida: relativo (`scale_invariant`, `affine_invariant`, `affine_invariant_log`, `affine_invariant_inverse`) y métrico en metros (`metric`).
- El checkpoint métrico acepta intrínsecos de cámara opcionales mediante `model(image, intrinsics=K)` con matriz K de 3x3 en píxeles de la entrada.
- Procesamiento de resoluciones muy altas: probado hasta 3000x4000 en fp16 con 1,8 GiB de pico asignado.
- Dos backends: `portable` (PyTorch) y `kernels` (kernels CUDA optimizados).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades lingüísticas: es un modelo puramente visual.

## Casos de uso

- Reconstrucción 3D y fotogrametría a partir de vídeo: el modelo genera mapas de profundidad métricos consistentes entre fotogramas, lo que permite alimentar pipelines de estructura-from-motion o SLAM con información de escala real cuando se usa el checkpoint métrico con intrínsecos.
- Robótica y navegación autónoma: la variante métrica produce profundidad en metros utilizable para planificación de trayectorias y evitación de obstáculos en tiempo casi real (unos 630 ms por clip de 32 fotogramas a 994x1482 con el backend de kernels).
- Posproducción de vídeo y efectos visuales: la consistencia temporal evita el parpadeo típico de los modelos por imagen, lo que facilita la generación de máscaras de profundidad para desenfoque selectivo, composición o rotoscopia.
- Vehículos autónomos y ADAS en entornos simulados: el modelo está entrenado con datos de Virtual KITTI 2, lo que lo hace adecuado para prototipado en datasets de conducción.
- Digitalización de escenas y gemelos digitales: procesamiento de secuencias largas de vídeo con ventanas solapadas para reconstruir entornos completos sin cortes de escala entre segmentos.
- Análisis de vídeo en dispositivos con GPU de consumo: con un pico de 1,2 GiB en el backend de kernels para clips de 32 fotogramas a 994x1482, cabe en tarjetas como la RTX 5060 Ti de 16 GB y permite procesamiento por lotes en estaciones de trabajo.
- Investigación en visión por computador: punto de partida Apache-2.0 para experimentos de profundidad temporal, con verificación de integridad de pesos por SHA-256.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K y similares no aplican a un modelo de profundidad). La model card sí incluye mediciones de latencia y memoria:

| Escenario | Modelo | Tiempo original fp32 (ms) | Portable (ms) | Kernels (ms) | Aceleracion kernels vs original | Memoria pico kernels (MiB asignada/reservada) |
|---|---|---|---|---|---|---|
| Imagen 994x1482 | metric-s | 1812 | 161 | 61,8 | 23,3x | 852 / 1146 |
| Imagen 994x1482 | s | 1814 | 161 | 62,2 | 23,2x | 852 / 1146 |
| Clip 32x994x1482 | metric-s | 3900 | 822 | 627 | 4,8x | 1259 / 1636 |
| Clip 32x994x1482 | s | 4175 | 824 | 629 | 4,9x | 1259 / 1636 |
| TUM RGB-D 88x1080x1920 | metric-s | 11337 | 1423 | 1232 | 8,7x | 6288 / 6466 |
| TUM RGB-D 88x1080x1920 | s | 12158 | 1423 | 1233 | 9,4x | 6288 / 6486 |

Mediciones realizadas en una RTX 5060 Ti de 16 GB con precisión fp16 en los backends portable y kernels.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2 GiB de pico para clips de 32 fotogramas a 994x1482 con el backend de kernels; unos 6,3 GiB para secuencias de 88 fotogramas a 1080x1920; 1,8 GiB de pico asignado para una imagen única a 3000x4000 en fp16.
- GPU recomendadas: RTX 5060 Ti 16 GB (probada por el autor), RTX 4090, A100, H100. Cualquier GPU con al menos 4-8 GB de VRAM puede ejecutar los casos de uso típicos.
- Cabe en GPU de consumo: sí, con holgura en tarjetas de 8 GB o más para resoluciones y clips habituales.
- Opciones de despliegue: el paquete `fastforks` (backends `portable` y `kernels`), o el código original de DepthAnything/Video-Depth-Anything con PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 61,8 ms por imagen 994x1482 y 627 ms por clip de 32 fotogramas a la misma resolución con kernels; 1232 ms para 88 fotogramas a 1080x1920.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto temporal | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Video Depth Anything Small (esta ficha) | ViT-Small + DPT temporal | ventanas de 32 fotogramas | profundidad relativa y métrica | Apache-2.0 | Hugging Face (pesos en depth-anything) |
| Video Depth Anything Base/Large | ViT-B / ViT-L + DPT temporal | ventanas de 32 fotogramas | profundidad relativa y métrica | CC-BY-NC-4.0 | Hugging Face (depth-anything) |
| Depth Anything V2 Small | ViT-Small + DPT | por imagen (sin atencion temporal) | profundidad relativa y métrica | Apache-2.0 | Hugging Face (depth-anything) |
| Metric3D v2 ViT-Large | ViT-Large | por imagen | profundidad métrica | no disponible en la informacion | Hugging Face |

La comparativa con modelos de otras familias (por ejemplo, UniDepth v2 o Depth Pro) no está disponible en la información proporcionada. Frente a Depth Anything V2, la ventaja de Video Depth Anything es la consistencia temporal; frente a las variantes Base y Large del mismo modelo, la Small es la única con licencia Apache-2.0.

## Limitaciones y advertencias

- Solo los checkpoints Small (relativo y métrico) son Apache-2.0; los checkpoints Base y Large son CC-BY-NC-4.0 y no están incluidos en este repositorio.
- El checkpoint métrico se entrenó con Virtual KITTI 2, cuya licencia es CC BY-NC-SA 3.0, lo que puede condicionar el uso comercial según la interpretación de la licencia de los datos de entrenamiento.
- El modelo métrico requiere intrínsecos de cámara para producir metros correctos cuando la focal real difiere de la asumida; sin `intrinsics=` se asume una focal de 300 píxeles, incorrecta para cámaras reales.
- La salida relativa no tiene escala ni desplazamiento conocidos; no debe interpretarse como metros.
- El procesamiento en ventanas de 32 fotogramas puede introducir discontinuidades en los bordes de ventana si el solapamiento no es suficiente en escenas con movimiento rápido.
- No es un modelo lingüístico: no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No se han publicado métricas de precisión (RMSE, delta1, etc.) en la información disponible, por lo que no es posible cuantificar la calidad de la profundidad frente a alternativas.
- El repositorio de integración es experimental (tier: experimental) y no aloja los pesos; depende de la disponibilidad de los repositorios originales de depth-anything.

## Enlaces

- Repositorio de integración en Hugging Face: https://huggingface.co/fastforks/video-depth-anything
- Pesos del checkpoint relativo Small: https://huggingface.co/depth-anything/Video-Depth-Anything-Small
- Pesos del checkpoint métrico Small: https://huggingface.co/depth-anything/Metric-Video-Depth-Anything-Small
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original de Video Depth Anything: https://github.com/DepthAnything/Video-Depth-Anything
- Artículo (arXiv 2501.12375): https://arxiv.org/abs/2501.12375
- Licencia del código original: https://github.com/DepthAnything/Video-Depth-Anything/blob/4f5ae23172ba60fd7bc11ef671cca678842c7072/LICENSE
