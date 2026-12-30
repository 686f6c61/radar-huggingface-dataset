# iky1e/LibreYOLO26xl

## Resumen

LibreYOLO26xl es un detector de objetos de la familia LibreYOLO26, en su variante extra large (xl), convertido a Core ML en precisión FP16 para su ejecución en dispositivos Apple. El modelo original en PyTorch fue desarrollado por Xuban Ceccon dentro del proyecto LibreYOLO, y esta conversión la firma Kyle Howells (usuario iky1e en Hugging Face). Detecta objetos de 80 categorías del conjunto COCO y devuelve, para cada detección, una caja delimitadora alineada con los ejes, la etiqueta de clase y una puntuación de confianza.

El paquete está pensado para inferencia en iOS 17 o superior y macOS 14 o superior mediante la librería LibreYOLO26 for Swift, que gestiona el preprocesado y devuelve coordenadas en píxeles de la imagen original medidas desde la esquina superior izquierda. La entrada es una imagen de 640 × 640 píxeles. Su relevancia radica en que ofrece una alternativa de detección de objetos de alto rendimiento (box AP de 61,80 en un subconjunto de validación COCO) ejecutable de forma nativa y con baja latencia (21,31 ms de mediana en un Apple M4) sin depender de frameworks de servidor.

El repositorio ocupa 0,1 GB y los paquetes Core ML suman 110,83 MB. La licencia es Apache 2.0, lo que permite uso comercial. No se dispone de información sobre el número de parámetros ni sobre la arquitectura interna detallada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (detector de objetos de la familia LibreYOLO26; modelo original en PyTorch) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 640 × 640 píxeles) |
| Tipos de cuantizacion | FP16 (Core ML); el modelo original en PyTorch se distribuye en FP32 |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage, compilado a .mlmodelc en Xcode); el modelo base en PyTorch (.pt) |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de la familia LibreYOLO26, en su variante extra large, entrenado sobre el conjunto COCO con 80 clases. La model card no detalla la arquitectura interna (backbone, neck ni cabeza de detección), ni el número de parámetros, ni los datos de entrenamiento más allá de la referencia a COCO. Tampoco se indica si hubo etapas de ajuste fino, destilación o entrenamiento con técnicas específicas.

La innovación destacable de esta versión es la conversión a Core ML FP16 con dimensiones de imagen fijas y metadatos de modelo para Swift, realizada por Kyle Howells a partir del archivo `LibreYOLO26xl.pt` de Xuban Ceccon. El resultado es un paquete de inferencia optimizado para el ecosistema Apple (Neural Engine y GPU unificada), con un pipeline que incluye preprocesado y postprocesado dentro de la medición de latencia. Los pesos convertidos son solo para inferencia; para entrenamiento o ajuste fino debe usarse el proyecto upstream LibreYOLO26.

## Capacidades

- Detección de objetos en imágenes para 80 categorías del conjunto COCO.
- Salida por detección: caja delimitadora alineada con los ejes, etiqueta de clase y puntuación de confianza.
- Preprocesado y postprocesado integrados en la librería Swift, con mapeo de resultados a píxeles de la imagen original desde la esquina superior izquierda.
- Entrada de imagen fija de 640 × 640 píxeles.
- Ejecución nativa en iOS 17+ y macOS 14+ mediante Core ML.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es exclusivamente un modelo de visión para detección.

## Casos de uso

- Detección de objetos en apps iOS: integrar el paquete `.mlpackage` en un target de Xcode y ejecutar inferencia sobre fotogramas de cámara o imágenes del carrete con la librería Swift, aprovechando la latencia de 21,31 ms en Apple M4 para procesamiento casi en tiempo real.
- Análisis de imágenes en macOS: procesar lotes de imágenes en una aplicación de escritorio para etiquetar contenido, inventariar objetos o generar metadatos automáticos, con la ventaja de ejecutarse localmente sin enviar datos a la nube.
- Automatización de inventario y control de stock: detectar productos o elementos en fotografías tomadas con el móvil y contar detecciones por clase, usando las 80 categorías COCO como base para clases genéricas.
- Accesibilidad: describir la presencia de objetos en la escena captada por la cámara para aplicaciones de asistencia a personas con discapacidad visual, con la baja latencia como requisito para la respuesta en tiempo real.
- Moderación y clasificación de contenido visual: filtrar imágenes que contengan determinadas categorías de objetos antes de su publicación o almacenamiento, ejecutando el modelo en el propio dispositivo.
- Robótica y vehículos no tripulados con hardware Apple: integrar la detección en pipelines de percepción sobre dispositivos con chip Apple (Mac mini, Mac Studio) para tareas de navegación o evitación de obstáculos en prototipos.
- Análisis de vídeo offline: extraer fotogramas y ejecutar detección por lote para generar índices de objetos presentes a lo largo de un vídeo, reutilizando el modelo cargado entre fotogramas.

## Benchmarks y rendimiento

La model card proporciona mediciones sobre 100 imágenes etiquetadas del conjunto de validación COCO. La latencia es la mediana de 30 llamadas en caliente con una sola imagen en un Apple M4 con 16 GB de memoria unificada, incluyendo preprocesado y postprocesado, y excluyendo la decodificación y carga de archivos.

| Pipeline | Latencia | box AP |
|---|---:|---:|
| Swift · Core ML FP16 | 21,31 ms | 61,80 |
| Python · PyTorch FP32 en MPS | 90,45 ms | 61,74 |

El autor advierte de que estas puntuaciones sobre subconjunto y los tiempos dependientes del hardware pueden diferir de los resultados de validación completa y del rendimiento en otros dispositivos.

## Requisitos de hardware

- El paquete Core ML ocupa 110,83 MB en disco; la memoria en ejecución no se especifica, pero al ser un modelo FP16 de ese tamaño cabe holgadamente en la memoria unificada de cualquier dispositivo Apple moderno.
- Hardware de referencia medido: Apple M4 con 16 GB de memoria unificada (21,31 ms de mediana por imagen).
- Requisitos de sistema: iOS 17 o superior y macOS 14 o superior.
- No está pensado para GPU NVIDIA ni para despliegue en servidores x86; el formato Core ML es específico del ecosistema Apple.
- Opciones de despliegue: Core ML a través de Xcode (compilación de `.mlpackage` a `.mlmodelc`) y la librería LibreYOLO26 for Swift versión 0.1.0. Para otros entornos debe usarse el modelo original en PyTorch (LibreYOLO/LibreYOLO26xl).
- Throughput estimado: aproximadamente 47 imágenes por segundo en un Apple M4 según la latencia mediana de 21,31 ms, en condiciones de llamada individual en caliente.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Box AP (subconjunto COCO) | Latencia (M4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LibreYOLO26xl Core ML FP16 (este) | no disponible | 640 × 640 | 61,80 | 21,31 ms | Apache 2.0 | Hugging Face (Core ML) |
| LibreYOLO26xl PyTorch FP32 (MPS) | no disponible | 640 × 640 | 61,74 | 90,45 ms | Apache 2.0 | Hugging Face (PyTorch) |
| Otros modelos de la colección LibreYOLO26 (30 modelos) | no disponible | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (colección iky1e) |

No se dispone de datos de benchmarks de otros detectores comparables (por ejemplo, familias YOLO de terceros) en la información proporcionada, por lo que no se incluyen cifras de esos modelos.

## Limitaciones y advertencias

- Solo detecta las 80 clases del conjunto COCO; no reconoce categorías fuera de ese conjunto sin reentrenamiento.
- La entrada está fijada a 640 × 640 píxeles; imágenes de otras resoluciones requieren redimensionado previo, lo que puede afectar a objetos pequeños.
- Los pesos están convertidos únicamente para inferencia; no sirven para entrenamiento ni ajuste fino. Para ello debe usarse el proyecto upstream LibreYOLO26.
- Las métricas de box AP proceden de un subconjunto de 100 imágenes de validación COCO y no de la validación completa, por lo que pueden no ser representativas.
- Las latencias medidas corresponden a un Apple M4 con 16 GB; el rendimiento en otros dispositivos Apple (iPhone, iPad, chips anteriores) puede variar.
- El modelo es específico de Core ML y del ecosistema Apple; no es desplegable directamente en servidores Linux con GPU NVIDIA.
- No se dispone de información sobre sesgos del modelo, riesgo de falsos positivos o negativos por clase, ni sobre el proceso de entrenamiento que permita evaluar su robustez.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio para créditos y atribuciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iky1e/LibreYOLO26xl
- Modelo base en PyTorch: https://huggingface.co/LibreYOLO/LibreYOLO26xl
- Librería LibreYOLO26 for Swift: https://github.com/kylehowells/LibreYOLO26-Swift
- Aplicaciones de ejemplo: https://github.com/kylehowells/LibreYOLO26-Swift-Examples
- Protocolo y resultados completos de benchmarks: https://github.com/kylehowells/LibreYOLO26-Swift-Examples/blob/0.1.0/Benchmarks/Results/Comparison.md
- Proyecto upstream LibreYOLO26: https://github.com/LibreYOLO/libreyolo26/tree/47873d71d1b95d3c06532a5bb1ac725984bb1e7c
- Colección de 30 modelos LibreYOLO26: https://huggingface.co/collections/iky1e/libreyolo26-6b351f58cccaaff2a3aeb7e7
