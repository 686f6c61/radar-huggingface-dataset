# CastlePeak/AnySpaceTime

## Resumen

AnySpaceTime es un modelo de síntesis de vistas novedosas en espacio-tiempo (spacetime novel view synthesis) desarrollado por CastlePeak, en colaboración con investigadores de varias instituciones (Qingshan Li, Wenbo Li, King Man Tam, Bohao Zhang, Mingde Yao, Wenge Rong, Si Liu y Linjiang Huang). A diferencia de los modelos de síntesis de vistas novedosas clásicos, que asumen escenas estáticas, AnySpaceTime genera una imagen objetivo en una pose de cámara y un instante temporal arbitrarios a partir de observaciones RGB calibradas y con marca temporal.

El modelo se construye sobre el codificador preentrenado LagerNVS (facebook/lagernvs_general_512), al que añade una rama de base de movimiento (Motion Basis) que adapta las características espaciales al instante temporal solicitado, y un renderizador con adaptadores LoRA que produce la vista pedida. Es un modelo feed-forward: no requiere optimización por escena en tiempo de inferencia, lo que lo hace adecuado para aplicaciones interactivas.

Su relevancia radica en que unifica la síntesis de vistas novedosas y la modelización temporal en un único pipeline, permitiendo secuencias de tipo "bullet-time" (cámara variable, tiempo fijo), vídeo con cámara fija y tiempo variable, o variaciones simultáneas de ambos. La versión publicada en Hugging Face ocupa 0,7 GB y se distribuye bajo licencia Apache-2.0, aunque depende de un checkpoint base con términos de acceso propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo feed-forward de síntesis de vistas novedosas en espacio-tiempo; codificador LagerNVS + rama Motion Basis + renderizador con adaptadores LoRA |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje); requiere 8 imágenes RGB calibradas de 512 × 512 como contexto |
| Tipos de cuantizacion | no disponible (inferencia en BF16) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Apache-2.0 para este release; el checkpoint base LagerNVS tiene licencia y términos de acceso propios |
| Formato de pesos | PyTorch (`model.pt`) |

## Arquitectura y entrenamiento

AnySpaceTime sigue un diseño feed-forward en tres etapas. Primero, un codificador preentrenado (LagerNVS General 512) extrae características espaciales de las 8 imágenes RGB de contexto calibradas a 512 × 512. Después, una rama denominada Motion Basis adapta esas características al instante temporal objetivo, modelando la evolución dinámica de la escena. Finalmente, un renderizador con adaptadores LoRA genera la imagen en la pose de cámara y el tiempo solicitados.

El modelo se publica como adaptador sobre el checkpoint base `facebook/lagernvs_general_512` (relación `adapter`), por lo que la inferencia requiere descargar ambos checkpoints. La entrada se especifica mediante un fichero `scene.json` con listas de `context` y `queries`; cada entrada incluye ruta de imagen, matriz de cámara a mundo 4 × 4 en convención OpenCV, intrínsecos `[fx, fy, cx, cy]` y un escalar de tiempo normalizado. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Síntesis de vistas novedosas en escenas dinámicas a partir de observaciones RGB calibradas y con marca temporal.
- Generación de secuencias "bullet-time": tiempo fijo y cámara variable.
- Generación de vídeo con cámara fija y tiempo variable (interpolación temporal dentro del rango de referencia).
- Variación simultánea de cámara y tiempo.
- Inferencia feed-forward sin optimización por escena.
- Exportación de resultados como PNG por consulta o como vídeo MP4 (con `--video-fps 24` y FFmpeg).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Reconstrucción de escenas dinámicas para robótica: a partir de 8 cámaras calibradas con marcas temporales, el modelo puede renderizar la vista que necesitaría un robot en una pose y un instante concretos, útil para planificación de movimiento en entornos con objetos en movimiento.
- Producción de vídeo "bullet-time" a partir de capturas multi-cámara: fijando el tiempo y variando la cámara se obtienen secuencias de cámara lenta alrededor de un instante concreto, un efecto habitualmente costoso que aquí se obtiene en una sola pasada feed-forward.
- Interpolación temporal de vídeo multi-vista: con la cámara fija y consultas de tiempo dentro del rango de referencia, el modelo genera fotogramas intermedios, útil para aumentar la tasa de fotogramas de capturas multi-cámara.
- Gemelos digitales y visualización de entornos: renderizado de vistas arbitrarias de una escena capturada con un rig de 8 cámaras, permitiendo navegar por el espacio y el tiempo de la escena sin reentrenar.
- Efectos visuales y previsualización: generación rápida de ángulos de cámara alternativos sobre una toma existente para previsualizar planos antes de rodar o de renderizar en 3D.
- Investigación en síntesis de vistas novedosas: el modelo sirve como línea base reproducible (checkpoint y código públicos) para comparar métodos feed-forward en escenas dinámicas.
- Simulación de percepción para conducción autónoma: renderizado de vistas sintéticas en instantes y poses arbitrarios a partir de grabaciones multi-cámara, para aumentar datos de entrenamiento de sistemas de percepción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- GPU NVIDIA con soporte BF16 (requisito explícito de la guía de inferencia).
- VRAM estimada: no disponible en la información proporcionada; el repo ocupa 0,7 GB y requiere además el checkpoint base LagerNVS, pero no se detalla el pico de memoria en inferencia.
- GPU recomendadas: no disponible; el único requisito indicado es una GPU NVIDIA compatible con BF16.
- Compatibilidad con GPU de consumo: no confirmada en la documentación; no se especifica.
- Entorno de despliegue: Linux con CUDA, siguiendo la guía de instalación del repositorio de código; la inferencia se ejecuta con `inference.py` y el comando `hf download` de Hugging Face CLI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| AnySpaceTime | Síntesis de vistas novedosas dinámica feed-forward | 8 imágenes RGB 512 × 512 calibradas con tiempo | Apache-2.0 (base con términos propios) | Hugging Face + código en GitHub |
| LagerNVS General 512 | Síntesis de vistas novedosas (base, estática) | Imágenes RGB calibradas | Términos de acceso propios (requiere solicitud) | Hugging Face con acceso restringido |
| Métodos de NVS por escena (p. ej. NeRF/3DGS) | Optimización por escena | Múltiples vistas de una escena | Varía | Implementaciones públicas diversas |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint publicado espera exactamente 8 imágenes RGB de contexto a 512 × 512; no se documenta soporte para otro número de vistas o resolución.
- Las consultas temporales están pensadas para interpolación dentro del rango temporal de referencia; la extrapolación fuera de ese rango no está garantizada.
- La inferencia requiere descargar el checkpoint base `facebook/lagernvs_general_512`, cuyo acceso debe solicitarse y cuyos términos de licencia son independientes de la licencia Apache-2.0 de este release.
- Requiere entorno Linux/CUDA y GPU NVIDIA con BF16; no se documenta soporte para CPU ni para GPUs sin BF16.
- No es un modelo de lenguaje: no tiene capacidades de texto, tool calling, agentes ni multilingüismo.
- Riesgo de artefactos en escenas con dinámicas complejas o no representadas en el entrenamiento; no se documentan sesgos específicos ni evaluaciones cuantitativas.
- La información sobre entrenamiento (datos, número de tokens, método de optimización) no está disponible en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/CastlePeak/AnySpaceTime
- Checkpoint base LagerNVS: https://huggingface.co/facebook/lagernvs_general_512
- Paper en arXiv: https://arxiv.org/abs/2612.04781
- Página del proyecto y demos: https://robotpeak.github.io/AnySpaceTime/
- Código e instrucciones de inferencia: https://github.com/RobotPeak/AnySpaceTime#inference
