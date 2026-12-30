# iky1e/LibreYOLO26l

## Resumen

LibreYOLO26l (Core ML) es una conversión a Core ML en precisión FP16 del detector de objetos LibreYOLO26l original, desarrollado por Xuban Ceccon y convertido por Kyle Howells (publicado bajo el usuario iky1e). El modelo realiza detección de objetos sobre imágenes de 640 × 640 píxeles e identifica 80 categorías del conjunto COCO, devolviendo cajas delimitadoras axis-aligned, etiquetas de clase y puntuaciones de confianza.

La relevancia de esta versión radica en su orientación a producción en el ecosistema Apple: se ejecuta en iOS 17 o superior y macOS 14 o superior mediante el paquete Swift LibreYOLO26, que gestiona el preprocesado y mapea los resultados a píxeles de la imagen original. Frente a la inferencia en PyTorch sobre MPS, la conversión FP16 reduce la latencia de 52,58 ms a 15,15 ms en un Apple M4 con 16 GB de memoria unificada, manteniendo un box AP prácticamente idéntico (60,83 frente a 60,66) sobre un subconjunto de 100 imágenes de validación COCO.

El repositorio ocupa 0,1 GB y contiene los paquetes Core ML (63,15 MB en total). Los pesos están pensados únicamente para inferencia; para entrenamiento o ajuste fino debe utilizarse el modelo original LibreYOLO26.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos tipo YOLO (LibreYOLO26, familia large); detalles internos de capas no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen fija de 640 × 640 píxeles |
| Tipos de cuantizacion | FP16 (Core ML); el modelo base está disponible en PyTorch FP32 |
| Idiomas soportados | No aplica (modelo de visión); etiquetas de clase en inglés (COCO, 80 clases) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage, compilado a .mlmodelc por Xcode) |
| Tarea (pipeline) | object-detection |
| Clases detectadas | 80 clases COCO |
| Tamano del repo | 0,1 GB (paquetes Core ML: 63,15 MB) |
| Requisitos de plataforma | iOS 17+ / macOS 14+ |

## Arquitectura y entrenamiento

El modelo es una conversión de `LibreYOLO26l.pt` (modelo PyTorch de Xuban Ceccon, familia LibreYOLO26 en variante large) a Core ML con precisión FP16, dimensiones de imagen fijas y metadatos de modelo Swift. La arquitectura subyacente es un detector de objetos de la familia YOLO entrenado sobre COCO para localizar 80 categorías y dibujar una caja delimitadora por detección. No se dispone de información sobre el número de capas, parámetros, datos de entrenamiento, número de tokens (no aplica) ni técnicas de optimización del entrenamiento en la documentación proporcionada.

La innovación destacable de esta versión es la propia conversión: el paquete Core ML integra el modelo con metadatos Swift que permiten a la librería LibreYOLO26-Swift (versión 0.1.0) gestionar el preprocesado de la imagen y devolver cajas axis-aligned, etiquetas y confidencias ya mapeadas a píxeles de la fuente medidas desde la esquina superior izquierda. Los pesos convertidos son solo para inferencia; el ajuste fino debe hacerse sobre el modelo original.

## Capacidades

- Detección de objetos en imágenes de 640 × 640 píxeles con 80 clases COCO.
- Salida de cajas delimitadoras axis-aligned, etiqueta de clase y puntuación de confianza por detección.
- Mapeo automático de coordenadas a píxeles de la imagen original (origen en la esquina superior izquierda) mediante la API Swift.
- Ejecución nativa en iOS 17+ y macOS 14+ a través de Core ML, con aceleración por hardware Apple (Neural Engine/GPU según disponibilidad).
- Carga única del modelo fuera del hilo principal y reutilización entre fotogramas, apta para procesamiento de vídeo.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües; es exclusivamente un modelo de visión para detección.

## Casos de uso

- Detección de objetos en apps iOS: integrar `LibreYOLO26l.mlpackage` en un target de Xcode y usar `YOLO26Detection.predict(image)` para localizar objetos en tiempo real en la cámara del dispositivo, con latencias del orden de 15 ms en Apple M4.
- Procesamiento de vídeo en macOS: cargar el modelo una vez fuera del hilo principal y reutilizarlo fotograma a fotograma para etiquetado o seguimiento de objetos en grabaciones.
- Análisis de imágenes en el dispositivo sin conexión: al ejecutarse localmente con Core ML, permite clasificar y localizar objetos sin enviar datos a la nube, útil en escenarios de privacidad.
- Automatización de inventario o control de stock: detectar productos o categorías COCO (personas, vehículos, animales, objetos cotidianos) en fotografías capturadas desde el móvil.
- Asistencia a personas con discapacidad visual: localizar obstáculos u objetos relevantes en la escena y comunicar su posición mediante la salida de cajas y etiquetas.
- Filtrado y moderación de contenido visual: identificar categorías sensibles (personas, armas, animales) en imágenes subidas por usuarios antes de su publicación.
- Prototipado rápido en Swift: usar los ejemplos de LibreYOLO26-Swift-Examples para validar pipelines de detección antes de escalar a un modelo mayor o a otro backend.

## Benchmarks y rendimiento

Datos publicados por el autor de la conversión, medidos sobre 100 imágenes etiquetadas de validación COCO y con latencia mediana de 30 llamadas en caliente a imagen única en un Apple M4 con 16 GB de memoria unificada (incluye preprocesado y postprocesado; excluye decodificación de fichero y carga):

| Pipeline | Latencia | box AP |
|---|---:|---:|
| Swift · Core ML FP16 | 15,15 ms | 60,83 |
| Python · PyTorch FP32 en MPS | 52,58 ms | 60,66 |

El autor advierte de que estas puntuaciones sobre subconjunto y los tiempos dependientes del hardware pueden diferir de los resultados de validación completa y del rendimiento en otros dispositivos. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) por tratarse de un modelo de detección de objetos.

## Requisitos de hardware

- Memoria: el paquete Core ML ocupa 63,15 MB; el modelo cabe holgadamente en memoria unificada de dispositivos Apple. No se especifica VRAM concreta.
- Plataformas objetivo: iOS 17+ y macOS 14+ con Core ML.
- GPU/dispositivos recomendados: hardware Apple con Neural Engine o GPU integrada; el benchmark de referencia se realizó en un Apple M4 con 16 GB de memoria unificada.
- Cabe en dispositivos de consumo Apple (iPhone y Mac con iOS 17+/macOS 14+); no está pensado para GPU NVIDIA ni para CUDA.
- Opciones de despliegue: Core ML mediante Xcode (`.mlpackage` compilado a `.mlmodelc`) y la librería Swift LibreYOLO26 (versión 0.1.0). Para otros backends debe usarse el modelo original LibreYOLO26l en PyTorch. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 15,15 ms por imagen en Apple M4 (mediana de 30 llamadas en caliente, Core ML FP16), frente a 52,58 ms en PyTorch FP32 sobre MPS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreYOLO26l Core ML FP16 (este) | no disponible | Imagen 640 × 640 | 60,83 box AP (subconjunto COCO), 15,15 ms en M4 | Apache 2.0 | Core ML, iOS 17+/macOS 14+ |
| LibreYOLO26l PyTorch FP32 (original) | no disponible | Imagen 640 × 640 | 60,66 box AP (subconjunto COCO), 52,58 ms en M4 vía MPS | Apache 2.0 | Hugging Face, PyTorch |
| Otros detectores YOLO de la familia COCO | no disponible | Imagen 640 × 640 | no disponible | variable | variable |

No se dispone de datos de otros modelos comparables en la información proporcionada; la única comparación directa documentada es entre la conversión Core ML FP16 y el modelo original en PyTorch sobre MPS.

## Limitaciones y advertencias

- Sesgos: hereda los sesgos del conjunto COCO y de las 80 clases predefinidas; las categorías fuera de COCO no se detectan.
- Alucinación: como detector, puede producir detecciones falsas positivas con confianza baja o moderada; se recomienda aplicar umbrales de confianza y NMS en producción.
- Limitaciones de contexto e idioma: la entrada está fijada a 640 × 640 píxeles; no hay soporte multilingüe ni procesamiento de texto.
- Licencia: Apache 2.0, permite uso comercial con atribución y conservación de avisos; los créditos están en el fichero NOTICE del repositorio.
- Solo inferencia: los pesos convertidos no sirven para entrenamiento ni ajuste fino; para ello debe usarse el modelo original LibreYOLO26l.
- Métricas parciales: los resultados de box AP se calcularon sobre 100 imágenes de validación COCO, no sobre el conjunto completo, por lo que pueden no reflejar el rendimiento real.
- Dependencia de plataforma: requiere iOS 17+ o macOS 14+ y la librería Swift LibreYOLO26 (versión 0.1.0); no es portable a otros entornos sin reconvertir el modelo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; conviene validar su mantenimiento antes de adoptarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iky1e/LibreYOLO26l
- Modelo base: https://huggingface.co/LibreYOLO/LibreYOLO26l
- Librería Swift: https://github.com/kylehowells/LibreYOLO26-Swift
- Aplicaciones de ejemplo: https://github.com/kylehowells/LibreYOLO26-Swift-Examples
- Protocolo y resultados completos de benchmarks: https://github.com/kylehowells/LibreYOLO26-Swift-Examples/blob/0.1.0/Benchmarks/Results/Comparison.md
- Repositorio upstream LibreYOLO26: https://github.com/LibreYOLO/libreyolo26/tree/47873d71d1b95d3c06532a5bb1ac725984bb1e7c
- Colección con los 30 modelos: https://huggingface.co/collections/iky1e/libreyolo26-6b351f58cccaaff2a3aeb7e7
