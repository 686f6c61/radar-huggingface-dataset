# fastforks/video-depth-anything

## Resumen

Video Depth Anything es un modelo de estimación de profundidad monocular para vídeo desarrollado por el equipo de Depth Anything (Chen et al., CVPR 2025, arXiv 2501.12375). Resuelve el problema de la profundidad temporalmente consistente en vídeos largos: procesa secuencias en ventanas solapadas de 32 fotogramas y produce mapas de profundidad coherentes entre fotogramas consecutivos, algo que los modelos de profundidad por imagen suelen romper.

La arquitectura combina el codificador de Depth Anything V2 con una cabeza DPT dotada de atención temporal. Existen dos variantes en tamaño Small: una relativa (escala invariante) y otra métrica (profundidad en metros). La relevancia actual radica en que ofrece profundidad de vídeo consistente con requisitos de memoria muy bajos cuando se ejecuta con los kernels optimizados (menos de 1 GiB de pico en clips de 32 fotogramas a 994x1482).

El repositorio `fastforks/video-depth-anything` es únicamente una model card de integración: no aloja pesos, sino que descarga los checkpoints originales de `depth-anything` y los verifica contra hashes SHA-256. El código de integración pertenece al proyecto fastforks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador Depth Anything V2 (ViT-Small) + cabeza DPT con atención temporal |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventanas de 32 fotogramas solapadas para vídeo |
| Tipos de cuantizacion | fp32 (original), fp16 (portable y kernels) |
| Idiomas soportados | no disponible (modelo de visión, no de texto) |
| Licencia | Apache-2.0 (solo checkpoints Small, relativo y métrico) |
| Formato de pesos | `.pth` (PyTorch); pesos alojados en los repos originales de `depth-anything` |

## Arquitectura y entrenamiento

El modelo reutiliza el codificador de Depth Anything V2 en tamaño Small y le añade una cabeza DPT con atención temporal. Para vídeo, la inferencia se realiza en ventanas solapadas de 32 fotogramas, lo que mantiene la consistencia temporal a lo largo de secuencias largas sin necesidad de procesar el vídeo completo en una sola pasada.

Según la model card, el entrenamiento de la cabeza temporal emplea vídeo sintético con profundidad conocida, vídeos reales con pseudo-etiquetas y también imágenes etiquetadas, conforme al artículo arXiv 2501.12375. La variante métrica se entrenó además con Virtual KITTI 2 (CC BY-NC-SA 3.0) e IRS según el README original. No se especifica el número de tokens ni el volumen exacto del dataset en la información disponible.

La integración fastforks añade dos backends de ejecución: `portable` (PyTorch estándar en fp16) y `kernels` (kernels optimizados publicados en `fastforks/kernel-libs`), con aceleraciones de hasta 8,9x frente a la implementación original en fp32.

## Capacidades

- Estimación de profundidad monocular por imagen y por vídeo con consistencia temporal entre fotogramas.
- Dos modos de salida: profundidad relativa (escala invariante, sin metros) y profundidad métrica (en metros) en la variante `metric-s`.
- Procesamiento de vídeo largo mediante ventanas solapadas de 32 fotogramas.
- Entrada de cualquier resolución H x W >= 1, con redimensionado o padding interno.
- Salida en mapas de profundidad o profundidad inversa (`inverse_depth`, `depth`).
- No dispone de tool calling, generación de texto, razonamiento, código ni capacidades multilingües: es un modelo puramente de visión.

## Casos de uso

- Reconstrucción 3D de escenas a partir de vídeo: la consistencia temporal permite generar nubes de puntos o mallas sin parpadeo entre fotogramas, adecuado para escaneo de interiores o exteriores con cámaras en movimiento.
- Navegación de robots y vehículos: la variante métrica entrega distancias en metros, útil para planificación de trayectorias y evitación de obstáculos en tiempo real gracias a los 160 ms por fotograma en el backend portable.
- Efectos de postproducción (desenfoque de fondo, profundidad de campo sintética): el modelo produce mapas de profundidad estables en el tiempo, evitando el flickering típico de modelos por imagen en vídeo editado.
- Estimación de profundidad en dispositivos de consumo: con menos de 1 GiB de pico en clips de 32 fotogramas a 994x1482 usando los kernels, cabe en GPUs consumer como la RTX 5060 Ti de 16 GB.
- Análisis de vídeo para investigación en visión por computador: generación de pseudo-etiquetas de profundidad para entrenar otros modelos o para evaluación de algoritmos de SLAM.
- Realidad aumentada y superposición de objetos virtuales: la profundidad métrica permite colocar elementos 3D a distancias correctas respecto a la escena real capturada por la cámara.
- Procesamiento de secuencias de dron o vigilancia: clips de 40 fotogramas a 480x640 se procesan en 220 ms con kernels, lo que permite análisis casi en tiempo real de flujos de vídeo de baja resolución.

## Benchmarks y rendimiento

La información disponible incluye mediciones de tiempo y memoria, no resultados de benchmarks académicos (MMLU, HumanEval, etc., no aplican a este modelo).

Rendimiento en imagen sintética 994x1482:

| Modelo | Original fp32 (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs portable | Memoria pico kernels (MiB) |
|---|---|---|---|---|
| video-depth-anything-metric-s | 1812 | 160 | 18,0 | 8,9x | 467 / 508 |
| video-depth-anything-s | 1814 | 160 | 17,9 | 8,9x | 467 / 508 |

Rendimiento en clip sintético de 32 fotogramas a 32x994x1482:

| Modelo | Original fp32 (ms) | Portable (ms) | Kernels (ms) | Aceleración vs portable | Memoria pico kernels (MiB) |
|---|---|---|---|---|
| video-depth-anything-metric-s | 3900 | 620 | 356 | 1,7x | 923 / 1316 |
| video-depth-anything-s | 4175 | 619 | 354 | 1,7x | 923 / 1316 |

Rendimiento en clip sintético de 40 fotogramas a 40x480x640:

| Modelo | Portable (ms) | Kernels (ms) | Aceleración | Memoria pico kernels (MiB) |
|---|---|---|---|---|
| video-depth-anything-metric-s | 449 | 220 | 2,0x | 992 / 1282 |
| video-depth-anything-s | 448 | 219 | 2,0x | 992 / 1282 |

No se han publicado resultados de benchmarks académicos en la información disponible.

## Requisitos de hardware

- VRAM estimada: menos de 1 GiB de pico asignado en inferencia con kernels para clips de 32 fotogramas a 994x1482 (467 MiB asignados, 508 MiB reservados en imagen individual; 923 / 1316 MiB en clip de 32 fotogramas). En el backend portable, entre 1,1 y 2,2 GiB según el caso.
- GPU probada: RTX 5060 Ti 16 GB (portable, fp16), con soporte de entrada hasta 3000x4000 (1,8 GiB de pico asignado, 3,5 GiB reservados).
- Cabe en GPUs consumer: sí, en cualquier GPU con al menos 2-4 GB de VRAM para los tamaños de entrada habituales.
- Opciones de despliegue: el proyecto fastforks con backends `portable` (PyTorch fp16) y `kernels` (kernels CUDA optimizados); el código original de DepthAnything/Video-Depth-Anything también está disponible. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: 18 ms por imagen 994x1482 con kernels; 356 ms por clip de 32 fotogramas a 994x1482; 220 ms por clip de 40 fotogramas a 480x640. La implementación original en fp32 tarda 1812 ms por imagen y 3900 ms por clip de 32 fotogramas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| Video Depth Anything Small (este) | no disponible (ViT-Small + DPT temporal) | 32 fotogramas solapados | Apache-2.0 | pesos en depth-anything; integración en fastforks |
| Depth Anything V2 Small (imagen) | no disponible (ViT-Small + DPT) | imagen única | Apache-2.0 | Hugging Face depth-anything |
| Video Depth Anything Base/Large | no disponible | 32 fotogramas solapados | CC-BY-NC-4.0 | Hugging Face depth-anything (no incluidos en fastforks) |

La ventaja diferencial frente a Depth Anything V2 es la consistencia temporal en vídeo; frente a las variantes Base y Large, la Small es la única con licencia Apache-2.0 que permite uso comercial. No se dispone de datos comparativos de precisión (métricas como AbsRel o delta) en la información proporcionada.

## Limitaciones y advertencias

- La variante métrica se entrenó con Virtual KITTI 2 (CC BY-NC-SA 3.0) e IRS según el README original, lo que puede condicionar el uso comercial de ese checkpoint aunque la licencia declarada sea Apache-2.0; conviene revisar las condiciones antes de producción.
- Solo los checkpoints Small (relativo y métrico) son Apache-2.0; los Base y Large son CC-BY-NC-4.0 y no están incluidos en esta integración.
- La variante relativa no entrega metros: su salida es escala invariante y requiere calibración externa si se necesitan distancias absolutas.
- La consistencia temporal se garantiza dentro de ventanas de 32 fotogramas solapadas; en secuencias muy largas puede haber deriva entre ventanas.
- El repositorio fastforks no aloja pesos: requiere descargar los checkpoints originales y verificar su SHA-256, lo que añade un paso de configuración.
- Riesgo de alucinación en el sentido de profundidades incorrectas en escenas con superficies reflectantes, transparentes o texturas repetitivas, habitual en modelos monoculares; no se documentan sesgos específicos en la información disponible.
- No hay soporte multilingüe ni de texto: es exclusivamente un modelo de visión.
- El estado del proyecto se etiqueta como "experimental" en la model card.

## Enlaces

- Repositorio fastforks: https://huggingface.co/fastforks/video-depth-anything
- Pesos métricos Small: https://huggingface.co/depth-anything/Metric-Video-Depth-Anything-Small
- Pesos relativos Small: https://huggingface.co/depth-anything/Video-Depth-Anything-Small
- Código fastforks: https://github.com/kleinicke/fastforks
- Kernels fastforks: https://huggingface.co/fastforks/kernel-libs
- Código original: https://github.com/DepthAnything/Video-Depth-Anything
- Artículo: arXiv 2501.12375
- Fichero de licencia original: https://github.com/DepthAnything/Video-Depth-Anything/blob/4f5ae23172ba60fd7bc11ef671cca678842c7072/LICENSE
