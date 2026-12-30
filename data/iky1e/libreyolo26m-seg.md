# iky1e/LibreYOLO26m-seg

## Resumen
LibreYOLO26m-seg es un modelo de segmentación de instancias basado en la arquitectura YOLO26 en su variante media, orientado a la detección y segmentación de 80 clases del conjunto COCO. El modelo original en PyTorch fue desarrollado por Xuban Ceccon dentro del proyecto LibreYOLO, y esta ficha corresponde a la conversión a Core ML en precisión FP16 realizada por Kyle Howells (usuario iky1e) para su ejecución nativa en dispositivos Apple.

La relevancia de esta conversión radica en que permite ejecutar segmentación de instancias en iOS 17+ y macOS 14+ con latencias muy bajas (9,57 ms medianos en un Apple M4) mediante el paquete Swift LibreYOLO26. El modelo procesa imágenes de 640 × 640 píxeles y devuelve, por cada objeto detectado, una caja delimitadora, una etiqueta de clase y una máscara binaria recortada.

El repositorio contiene únicamente los pesos convertidos para inferencia (27,18 MB en total); para entrenamiento o ajuste fino debe utilizarse el modelo original en PyTorch. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (variante media, segmentación de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija de 640 × 640 píxeles) |
| Tipos de cuantizacion | FP16 (Core ML) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage, compilado a .mlmodelc) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura YOLO26 en su variante media para segmentación de instancias, una red de detección y segmentación de un solo paso que predice cajas, clases y máscaras por instancia sobre las 80 categorías de COCO. La conversión a Core ML fija las dimensiones de entrada en 640 × 640 píxeles y añade metadatos específicos para Swift, lo que permite que la API de LibreYOLO26 gestione el preprocesado y devuelva resultados mapeados a los píxeles de la imagen original.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni sobre técnicas de ajuste como RLHF o DPO, ya que se trata de un modelo de visión. Los pesos originales en PyTorch fueron entrenados por Xuban Ceccon; esta versión es únicamente una conversión para inferencia en dispositivos Apple.

## Capacidades
- Segmentación de instancias sobre 80 clases de COCO, con máscara binaria independiente por cada objeto aunque compartan etiqueta.
- Detección de cajas delimitadoras y clasificación por objeto.
- Procesamiento de imágenes de 640 × 640 píxeles con preprocesado y postprocesado gestionados por la librería Swift.
- Ejecución nativa en iOS 17+ y macOS 14+ mediante Core ML.
- Inferencia en FP16 con latencia reducida en hardware Apple (Apple Silicon).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo puramente visual.

## Casos de uso
- Segmentación de objetos en apps iOS: integrar el `.mlpackage` en un target de Xcode y usar la API Swift para obtener cajas, etiquetas y máscaras por instancia en tiempo real sobre fotogramas de cámara.
- Análisis de imágenes médicas o industriales en macOS: aprovechar la máscara binaria por instancia para medir áreas o contar objetos en imágenes de 640 × 640.
- Procesamiento por lotes en dispositivos Apple: cargar el modelo una vez fuera del hilo principal y reutilizarlo entre fotogramas para mantener latencias de ~9,57 ms en M4.
- Aplicaciones de realidad aumentada: usar `mask.rect` para colocar recortes de cada objeto detectado sobre la imagen fuente y superponer elementos gráficos.
- Automatización de control de calidad visual: segmentar piezas o defectos en cadenas de producción con un modelo ligero (27,18 MB) que cabe en memoria unificada de 16 GB.
- Prototipado rápido en Swift: emplear los ejemplos oficiales de LibreYOLO26-Swift-Examples para validar el pipeline antes de pasar a producción.

## Benchmarks y rendimiento
Los datos publicados en la model card corresponden a 100 imágenes etiquetadas del conjunto de validación COCO; la latencia es la mediana de 30 llamadas en caliente sobre un Apple M4 con 16 GB de memoria unificada, incluyendo preprocesado y postprocesado pero excluyendo la decodificación y carga de ficheros.

| Pipeline | Latencia | mask AP |
|---|---:|---:|
| Swift · Core ML FP16 | 9,57 ms | 51,17 |
| Python · PyTorch FP32 en MPS | 41,49 ms | 51,15 |

Estos valores corresponden a un subconjunto de validación y a hardware concreto; pueden diferir de los resultados completos de validación y del rendimiento en otros dispositivos.

## Requisitos de hardware
- Tamaño del paquete Core ML: 27,18 MB en FP16.
- Ejecución nativa en iOS 17+ y macOS 14+ con Core ML.
- Hardware de referencia en las mediciones: Apple M4 con 16 GB de memoria unificada.
- No se dispone de datos de VRAM para GPU NVIDIA ni de compatibilidad con CUDA, ya que la conversión está orientada a Core ML.
- Opciones de despliegue: Core ML en Apple (paquete Swift LibreYOLO26); para el modelo original en PyTorch puede usarse el repositorio upstream LibreYOLO26.
- Latencia estimada: 9,57 ms medianos en M4 con Swift/Core ML FP16; 41,49 ms en Python/PyTorch FP32 sobre MPS.
- Throughput no disponible.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables en la documentación proporcionada. La comparación más directa disponible es entre el propio modelo convertido (Swift · Core ML FP16, 9,57 ms, mask AP 51,17) y el original en PyTorch FP32 sobre MPS (41,49 ms, mask AP 51,15), ambos sobre el mismo subconjunto de 100 imágenes COCO.

## Limitaciones y advertencias
- Los pesos están convertidos únicamente para inferencia; para entrenamiento o ajuste fino debe usarse el modelo original en PyTorch.
- La entrada está fijada a 640 × 640 píxeles en la conversión Core ML.
- Los resultados de mask AP (51,17) y las latencias proceden de un subconjunto de 100 imágenes de validación COCO y de un Apple M4 concreto; pueden no reflejar el rendimiento completo ni el de otros dispositivos.
- No se dispone de información sobre sesgos del modelo ni sobre riesgos de alucinación específicos, aunque al ser un modelo de visión las limitaciones se centran en la precisión de detección y segmentación.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución correspondientes; debe consultarse el fichero NOTICE para los créditos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una disponibilidad muy reciente y poca validación comunitaria.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/iky1e/LibreYOLO26m-seg
- Modelo base en PyTorch: https://huggingface.co/LibreYOLO/LibreYOLO26m-seg
- Repositorio Swift: https://github.com/kylehowells/LibreYOLO26-Swift
- Ejemplos Swift: https://github.com/kylehowells/LibreYOLO26-Swift-Examples
- Protocolo y resultados completos: https://github.com/kylehowells/LibreYOLO26-Swift-Examples/blob/0.1.0/Benchmarks/Results/Comparison.md
- Repositorio upstream LibreYOLO26: https://github.com/LibreYOLO/libreyolo26/tree/47873d71d1b95d3c06532a5bb1ac725984bb1e7c
- Colección de los 30 modelos: https://huggingface.co/collections/iky1e/libreyolo26-6b351f58cccaaff2a3aeb7e7
