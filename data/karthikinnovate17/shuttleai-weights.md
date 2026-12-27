# Karthikinnovate17/shuttleai-weights

## Resumen

Karthikinnovate17/shuttleai-weights es un repositorio de espejo (mirror) de pesos de terceros para el proyecto shuttleAI, una herramienta de visión por computador orientada al seguimiento de volantes de bádminton y a la estimación de pose de los jugadores. No contiene un modelo entrenado por el autor: empaqueta sin modificaciones exportaciones ONNX de terceros con licencias abiertas para garantizar compilaciones reproducibles. El repositorio se distribuye en formato ONNX y se carga mediante la librería onnxruntime.

El contenido se divide en dos grupos: por un lado, exportaciones ONNX de YOLOX (detección de objetos) y RTMPose (estimación de pose) procedentes de OpenMMLab a través de rtmlib, con licencia Apache-2.0; por otro, los checkpoints de TrackNetV3 e InpaintNet (MIT), orientados a la detección y reconstrucción de la trayectoria de un objeto pequeño y rápido en vídeo, como es el caso de un volante. El tamaño total del repositorio es de 0,3 GB.

Su relevancia radica en que agrupa en un único paquete reproducible toda la cadena de inferencia necesaria para análisis de vídeo de bádminton, evitando depender de descargas dispersas de distintos repositorios. No se dispone de información sobre métricas de rendimiento, idiomas, ni resultados de benchmarks en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conjunto de modelos CNN: YOLOX (detección), RTMPose (estimación de pose), TrackNetV3 (detección de trayectoria de volante) e InpaintNet (reconstrucción de trayectoria) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: modelos de percepción visual, no de texto) |
| Tipos de cuantización | no disponible (solo pesos ONNX en el repositorio) |
| Idiomas soportados | no disponible |
| Licencia | MIT (repositorio); pesos internos: Apache-2.0 (rtmlib / OpenMMLab) y MIT (TrackNetV3 / InpaintNet) |
| Formato de pesos | ONNX (onnxruntime) |

## Arquitectura y entrenamiento

El repositorio agrupa dos familias distintas de modelos de visión. En la carpeta rtmlib/ se incluyen exportaciones ONNX de YOLOX, un detector de objetos basado en una arquitectura YOLO con decodificación "anchor-free", y de RTMPose, un estimador de esqueleto de cuerpo completo basado en redes convolucionales jerárquicas con coordenadas simuladas (simCC). Ambos provienen del ecosistema OpenMMLab y se obtienen a través de la librería rtmlib, según indica la model card.

En la carpeta tracknetv3/ se incluyen los checkpoints de TrackNetV3 e InpaintNet (procedentes de qaz812345/TrackNetV3, licencia MIT). TrackNetV3 es una red convolucional diseñada para detectar objetos de pequeño tamaño y alta velocidad en secuencias de vídeo mediante la agregación de múltiples fotogramas; InpaintNet se emplea para reconstruir fragmentos de trayectoria ausentes cuando el volante es ocluido o no se detecta. No se dispone de información sobre el número de tokens (no aplica), la composición de los datasets de entrenamiento, el uso de RLHF/DPO (no aplica), ni innovaciones técnicas adicionales más allá de las propias de cada arquitectura.

## Capacidades

- Detección de objetos en fotogramas de vídeo (YOLOX) para localizar jugadores y otros elementos en la escena.
- Estimación de pose de los jugadores (RTMPose), incluyendo puntos clave del esqueleto corporal.
- Detección de la posición del volante de bádminton en vídeo mediante TrackNetV3.
- Reconstrucción de trayectorias del volante cuando existen oclusiones o pérdidas de detección (InpaintNet).
- Inferencia mediante onnxruntime, lo que permite ejecución en CPU, GPU y otros entornos compatibles con ONNX.
- No disponible: generación de texto, razonamiento lingüístico, tool calling, capacidad de agentes, multilingüe ni modo de pensamiento. No es un modelo de lenguaje.

## Casos de uso

- Análisis táctico de partidos de bádminton: el sistema puede procesar un vídeo completo de un partido para localizar el volante en cada fotograma con TrackNetV3 y extraer la trayectoria de la interacción, lo que permite estudiar patrones de golpes y direcciones.
- Reconstrucción de jugadas con oclusiones: InpaintNet se emplea para rellenar los tramos de trayectoria del volante perdidos durante oclusiones (por red, por el cuerpo de los jugadores) y producir una trayectoria continua.
- Análisis biomecánico de jugadores: RTMPose estima los puntos clave del esqueleto de los jugadores, lo que permite calcular ángulos articulares, posturas y movimientos de pie y brazo en cada golpe.
- Detección y seguimiento de jugadores en pista: YOLOX se utiliza para localizar a los deportistas en cada fotograma, sirviendo como entrada a sistemas de seguimiento y conteo de ocupación.
- Generación de estadísticas automáticas de partido: combinando la trayectoria del volante y la pose de los jugadores se pueden calcular distancias recorridas, velocidad estimada del volante y tiempos de vuelo.
- Herramientas de entrenamiento asistido por vídeo: el conjunto permite procesar grabaciones de entrenamiento para retroalimentar al jugador o entrenador sobre posicionamiento, tiempos y golpes realizados.
- Integración en pipelines de análisis de vídeo: al estar los pesos en ONNX, pueden integrarse en aplicaciones Python, C#, Java u otras con onnxruntime, tanto en local como en servidores de análisis de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma concreta; el repositorio completo ocupa 0,3 GB en disco y el conjunto de pesos ONNX es de tamano modesto (modelos YOLOX, RTMPose, TrackNetV3 e InpaintNet). Se estima que la inferencia en GPU requiere menos de 2 GB de VRAM para los modelos individuales, aunque no hay datos oficiales que lo confirmen.
- GPU recomendadas: no disponible en la documentación; al ser modelos ONNX de tamano pequeño, son aptos para GPU de consumo como RTX 3060, RTX 4070 o RTX 4090, así como para GPU de servidor.
- Capacidad en GPU de consumo: sí, el tamano de los pesos (0,3 GB en el repositorio) indica que cabe en GPU de consumo, aunque no hay cifras oficiales.
- Opciones de despliegue: onnxruntime (declarado en la librería del repositorio), en sus variantes CPU, CUDA, DirectML, TensorRT (si se convierte) y otras plataformas soportadas por ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos suficientes en la información proporcionada para establecer una comparativa numérica con modelos de la misma categoría. A continuación se indica el estado de la información:

- YOLOX (OpenMMLab) frente a otros detectores YOLO (Ultralytics YOLOv8, YOLOv9): el repositorio incluye exportaciones ONNX de YOLOX; no se dispone de resultados de benchmarks propios para comparar.
- RTMPose (OpenMMLab) frente a otros estimadores de pose (MediaPipe Pose, ViTPose): no se dispone de benchmarks comparativos en esta ficha.
- TrackNetV3 frente a otros métodos de detección de volantes (TrackNet, TrackNetV2): no se ha incluido información comparativa en la documentación disponible.

No disponible.

## Limitaciones y advertencias

- Es un repositorio espejo de pesos de terceros, sin modificación: la responsabilidad y las condiciones de uso recaen tanto en el repositorio como en las licencias originales (Apache-2.0 para rtmlib/OpenMMLab y MIT para TrackNetV3/InpaintNet). El uso comercial está permitido en ambos casos, pero debe preservarse la atribución correspondiente.
- Sesgos conocidos: no disponibles en la documentación. Al ser modelos entrenados por terceros para bádminton y visión general, pueden presentar sesgos propios de sus datasets de entrenamiento (condiciones de iluminación, calidad de vídeo, ángulos de cámara).
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de falsos positivos y falsos negativos en la detección del volante o de las poses cuando las condiciones de vídeo son deficientes.
- Limitaciones de contexto o idioma: el modelo no procesa texto, por lo que no aplican restricciones de idioma.
- Caveats para producción: la detección de un objeto pequeño y rápido como un volante exige vídeos de resolución y tasa de fotogramas adecuadas; la calidad de la trayectoria y de la pose dependerá del hardware y del formato de entrada. No hay métricas de precisión publicadas en esta ficha.
- Formatos: el material es ONNX; si se necesita otro formato (por ejemplo, TensorRT o GGUF), habrá que convertirlo previamente.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/Karthikinnovate17/shuttleai-weights
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
