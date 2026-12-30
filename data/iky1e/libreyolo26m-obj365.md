# iky1e/LibreYOLO26m-obj365

## Resumen

LibreYOLO26m-obj365 es un detector de objetos de la familia LibreYOLO26 en su variante media (sufijo `m`), entrenado sobre el conjunto Objects365 y con capacidad para localizar 365 categorías. Esta ficha concreta corresponde a la conversión a Core ML en precisión FP16 realizada por Kyle Howells (usuario `iky1e`) a partir del modelo original en PyTorch de Xuban Ceccon, publicado en Hugging Face como `LibreYOLO/LibreYOLO26m-obj365`. El objetivo de la conversión es habilitar la inferencia nativa en dispositivos Apple (iOS 17+ y macOS 14+) mediante el paquete Swift `LibreYOLO26`.

El modelo resuelve detección de objetos con una vocabulario de clases mucho más amplio que los 80 de COCO, lo que resulta relevante para aplicaciones que necesitan reconocer categorías cotidianas fuera del conjunto estándar. La conversión mantiene la licencia Apache 2.0 del modelo original y se distribuye como paquetes Core ML con dimensiones de entrada fijas de 640 × 640 píxeles. El repositorio ocupa 0,0 GB según los metadatos de Hugging Face, con descargas y likes registrados en cero en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (variante media, sufijo `m`), conversión a Core ML con dimensiones fijas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 640 × 640) |
| Tipos de cuantizacion | FP16 (Core ML); el modelo original en PyTorch se distribuye en FP32 |
| Idiomas soportados | no disponible (etiquetas de clase en inglés según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlpackage`, compilado a `.mlmodelc` por Xcode); el modelo base está en PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLO26 en su variante media, un detector de objetos de una sola etapa. La model card no detalla la composición interna de la red, el número de parámetros ni el esquema de entrenamiento (función de pérdida, aumentos de datos, número de épocas o tokens). El modelo fue entrenado sobre Objects365, un conjunto con 365 categorías de objetos, lo que amplía el vocabulario respecto a los 80 de COCO. La conversión a Core ML fija las dimensiones de entrada a 640 × 640 y aplica cuantización FP16, con metadatos Swift para que la librería `LibreYOLO26` gestione el preprocesado y devuelva cajas alineadas a los ejes, etiquetas de clase y puntuaciones de confianza. El autor indica que los pesos convertidos son solo para inferencia y que el entrenamiento o ajuste fino deben hacerse con el repositorio upstream de LibreYOLO26.

## Capacidades

- Detección de objetos en imágenes con 365 categorías (Objects365).
- Salida de cajas delimitadoras alineadas a los ejes, etiqueta de clase y puntuación de confianza.
- Preprocesado y postprocesado integrados en la API Swift de `LibreYOLO26` (v0.1.0).
- Mapeo de resultados a píxeles de la imagen original medidos desde la esquina superior izquierda.
- Ejecución nativa en iOS 17+ y macOS 14+ mediante Core ML.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo puramente de visión por computador.

## Casos de uso

- **Aplicaciones iOS de reconocimiento de objetos en tiempo real**: el modelo se integra como `.mlpackage` en el target de Xcode y se ejecuta con la API Swift; con 8,92 ms de latencia mediana en Apple M4, es adecuado para procesar fotogramas de cámara en directo.
- **Catalogación de inventario en macOS**: al cubrir 365 categorías de Objects365, permite clasificar productos y objetos cotidianos sin reentrenar, usando la salida de etiqueta y confianza para alimentar un sistema de inventario.
- **Accesibilidad en dispositivos Apple**: describe objetos presentes en la escena para usuarios con discapacidad visual, aprovechando la inferencia local sin conexión y la latencia baja.
- **Análisis de imágenes en pipelines de visión por computador en el borde**: al ser Core ML FP16, se despliega en iPhone, iPad y Mac sin GPU dedicada, reduciendo la dependencia de servidores.
- **Moderación y filtrado de contenido visual**: la detección de clases Objects365 permite marcar objetos sensibles en flujos de subida de imágenes dentro de apps nativas.
- **Prototipado rápido de demos con Swift**: el repositorio de ejemplos (`LibreYOLO26-Swift-Examples`) permite validar el detector en Xcode en minutos, útil para pruebas de concepto antes de pasar a producción.
- **Automatización de tareas de inspección en macOS**: integrado en scripts o apps de escritorio, detecta objetos en capturas de pantalla o imágenes de archivo para disparar acciones posteriores.

## Benchmarks y rendimiento

Los datos publicados en la model card se obtuvieron sobre 100 imágenes etiquetadas del conjunto de validación de Objects365. La latencia es la mediana de 30 llamadas en caliente a una sola imagen en un Apple M4 con 16 GB de memoria unificada, incluyendo preprocesado y postprocesado pero excluyendo decodificación y carga de archivo.

| Pipeline | Latencia | box AP |
|---|---:|---:|
| Swift · Core ML FP16 | 8,92 ms | 35,88 |
| Python · PyTorch FP32 en MPS | 29,37 ms | 36,12 |

El autor advierte que estas puntuaciones sobre subconjunto y los tiempos dependientes del hardware pueden diferir de los resultados de validación completos y del rendimiento en otros dispositivos. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita; el paquete Core ML FP16 ocupa 25,37 MB en disco, lo que sugiere un consumo de memoria muy reducido en inferencia.
- **GPU recomendadas**: Apple Silicon con Neural Engine o GPU integrada (el benchmark se hizo en un Apple M4 con 16 GB de memoria unificada). No hay datos para GPU NVIDIA o AMD, ya que el formato Core ML está orientado a Apple.
- **¿Cabe en GPU de consumo?**: sí, en cualquier Mac o dispositivo iOS 17+ / macOS 14+ compatible con Core ML; el tamaño del paquete (25,37 MB) es compatible incluso con iPhone.
- **Opciones de despliegue**: Core ML en iOS/macOS mediante el paquete Swift `LibreYOLO26` (v0.1.0); para el modelo original en PyTorch se puede usar el repositorio upstream de LibreYOLO26.
- **Latencia y throughput**: 8,92 ms mediana por imagen en Apple M4 con Swift + Core ML FP16; 29,37 ms con PyTorch FP32 en MPS. No se proporciona throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreYOLO26m-obj365 (Core ML FP16) | no disponible | imagen 640 × 640 fija | box AP 35,88 (subconjunto 100 imágenes Objects365); 8,92 ms en M4 | Apache 2.0 | Hugging Face (`iky1e/LibreYOLO26m-obj365`) |
| LibreYOLO26m-obj365 (PyTorch FP32) | no disponible | imagen 640 × 640 | box AP 36,12 (mismo subconjunto); 29,37 ms en M4 MPS | Apache 2.0 | Hugging Face (`LibreYOLO/LibreYOLO26m-obj365`) |
| Detector COCO de 80 clases de la misma familia | no disponible | imagen 640 × 640 | no disponible | Apache 2.0 (según la colección) | Hugging Face (colección `iky1e/libreyolo26`) |

No se han publicado comparativas con otros detectores (por ejemplo, variantes de YOLO de terceros) en la información disponible. La diferencia principal frente al modelo base es el formato (Core ML frente a PyTorch) y una pérdida mínima de precisión (35,88 frente a 36,12 de box AP) a cambio de una latencia tres veces menor en Apple Silicon.

## Limitaciones y advertencias

- **Solo inferencia**: los pesos convertidos no son aptos para entrenamiento ni ajuste fino; hay que usar el repositorio upstream de LibreYOLO26 para esas tareas.
- **Entrada fija**: la conversión fija las dimensiones a 640 × 640, por lo que no admite resoluciones variables sin un nuevo proceso de conversión.
- **Dependencia de plataforma**: el formato Core ML solo se ejecuta en iOS 17+ y macOS 14+; no es portable a Linux, Windows ni servidores con GPU NVIDIA sin reconvertir.
- **Vocabulario limitado a Objects365**: 365 clases; objetos fuera de ese conjunto no se detectarán.
- **Riesgo de alucinación en detección**: como todo detector, puede producir falsos positivos con confianza alta en escenas ambiguas; conviene aplicar umbrales de confianza y validación posterior.
- **Sesgos del conjunto de entrenamiento**: no se documentan análisis de sesgo; Objects365 tiene una distribución de clases y contextos propia que puede no reflejar dominios específicos (por ejemplo, imágenes médicas o industriales).
- **Métricas sobre subconjunto**: el box AP publicado (35,88) se midió sobre 100 imágenes, no sobre la validación completa; puede no ser representativo.
- **Licencia**: Apache 2.0 permite uso comercial, pero debe conservarse el archivo `NOTICE` con las atribuciones.
- **Repositorio sin actividad**: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de mantenimiento continuo por parte del autor de la conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iky1e/LibreYOLO26m-obj365
- Modelo base en PyTorch: https://huggingface.co/LibreYOLO/LibreYOLO26m-obj365
- Pesos originales `.pt`: https://huggingface.co/LibreYOLO/LibreYOLO26m-obj365/blob/3161e2ef6e562837dd92077a4c67d94d38db0d6e/LibreYOLO26m-obj365.pt
- Repositorio upstream LibreYOLO26: https://github.com/LibreYOLO/libreyolo26/tree/47873d71d1b95d3c06532a5bb1ac725984bb1e7c
- Librería Swift LibreYOLO26: https://github.com/kylehowells/LibreYOLO26-Swift
- Ejemplos en Swift: https://github.com/kylehowells/LibreYOLO26-Swift-Examples
- Protocolo y resultados completos de benchmarks: https://github.com/kylehowells/LibreYOLO26-Swift-Examples/blob/0.1.0/Benchmarks/Results/Comparison.md
- Colección de los 30 modelos LibreYOLO26: https://huggingface.co/collections/iky1e/libreyolo26-6b351f58cccaaff2a3aeb7e7
- Licencia Apache 2.0: https://huggingface.co/iky1e/LibreYOLO26m-obj365/blob/main/LICENSE
- Archivo NOTICE: https://huggingface.co/iky1e/LibreYOLO26m-obj365/blob/main/NOTICE
