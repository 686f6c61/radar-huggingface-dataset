# iky1e/LibreYOLO26n-obb

## Resumen

LibreYOLO26n-obb en formato Core ML es la conversión a FP16 del detector de objetos orientados (oriented bounding boxes) `LibreYOLO/LibreYOLO26n-obb`, un modelo de la familia nano de LibreYOLO26 entrenado sobre el dataset aéreo DOTA con 15 categorías. El autor original del modelo es Xuban Ceccon y la conversión a Core ML la firma Kyle Howells (repositorio `iky1e`). El modelo resuelve la detección de objetos en imágenes aéreas y de satélite prediciendo cajas rotadas que siguen la orientación real de cada objeto, algo crítico en escenas vistas desde arriba donde las cajas alineadas a los ejes son insuficientes.

Su relevancia práctica es la posibilidad de ejecutar detección rotada de alta resolución (1024 x 1024 píxeles) directamente en dispositivos Apple mediante Core ML, con latencias de milisegundos en hardware consumer como el Apple M4. El paquete Core ML ocupa 7,37 MB, lo que lo hace viable para aplicaciones iOS 17+ y macOS 14+ sin infraestructura de servidor. La arquitectura subyacente es una red YOLO (familia LibreYOLO26) en su variante nano, optimizada para inferencia; el repositorio distribuido contiene únicamente pesos de inferencia en FP16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red de detección YOLO de la familia LibreYOLO26 (variante nano) con predicción de cajas orientadas (OBB) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no aplicable (modelo de visión, entrada fija de 1024 x 1024 píxeles) |
| Tipos de cuantización | FP16 (Core ML); el modelo origen PyTorch se distribuye en FP32 |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlpackage`, compilado a `.mlmodelc` por Xcode) y `.pt` PyTorch en el modelo base |

## Arquitectura y entrenamiento

El modelo es un detector de objetos orientados (oriented object detection) de la serie nano de LibreYOLO26. Procesa imágenes aéreas de 1024 x 1024 píxeles y predice cajas delimitadoras rotadas, con ángulo en sentido horario, cuatro esquinas y etiqueta de clase. El espacio de etiquetas corresponde al dataset DOTA con 15 categorías. Esta conversión Core ML utiliza dimensiones de imagen fijas (1024 x 1024) y metadatos de modelo específicos de Swift, y los pesos están en FP16.

No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición exacta del dataset, si hubo fases de ajuste fino con datos sintéticos o técnicas de aumento, ni sobre innovaciones de entrenamiento concretas. La model card indica explícitamente que los pesos convertidos son solo para inferencia y que el entrenamiento o ajuste fino debe hacerse con el repositorio upstream de LibreYOLO26. La conversión fue realizada por Kyle Howells a partir de `LibreYOLO26n-obb.pt` de Xuban Ceccon.

## Capacidades

- Detección de objetos orientados (oriented bounding boxes) en imágenes aéreas y de satélite.
- Clasificación en 15 categorías del dataset DOTA.
- Predicción de cajas rotadas con ángulo en sentido horario y cuatro esquinas, incluyendo mapeo de coordenadas a píxeles de origen medidos desde la esquina superior izquierda.
- Inferencia sobre imagen de tamaño fijo 1024 x 1024 píxeles.
- Integración nativa con iOS 17+ y macOS 14+ mediante Swift (paquete `LibreYOLO26-Swift`, versión 0.1.0).
- Preprocesado y postprocesado gestionados por la API Swift (`YOLO26OrientedDetection.predict`).
- Ejecución en dispositivo sin servidor (on-device) con Core ML.
- No dispone de capacidades de texto, tool calling, agentes ni multilingüismo (es un modelo puramente de visión).

## Casos de uso

- Análisis de imágenes de satélite para inventario de infraestructuras: el modelo detecta objetos orientados (barcos, aviones, tanques, puentes) en imágenes de 1024 x 1024, y la predicción de cajas rotadas permite calcular orientación y dimensiones reales de cada elemento.
- Aplicaciones móviles de reconocimiento aéreo on-device: gracias al formato Core ML y sus 7,37 MB, se puede embarcar en apps iOS 17+ para procesar capturas aéreas en local con latencias de ~9 ms en Apple M4.
- Procesamiento de dron embarcado en macOS: al ejecutarse en MPS/Core ML sin GPU de servidor, permite pipelines de detección en tiempo real sobre flujos de vídeo con preprocesado y postprocesado incluidos en la API.
- Etiquetado asistido de dataset: el detector preetiqueta imágenes aéreas con cajas orientadas, reduciendo el trabajo manual en anotación de DOTA o datasets propios.
- Monitorización de flotas marítimas y puertos: la categoría de detección rotada encaja con barcos en puertos, donde la orientación importa para estimar rumbo y ocupación de amarres.
- Auditoría de cubiertas y paneles solares: la detección orientada permite bounding boxes alineadas con techos y estructuras en ortofotos, útil para inspección de instalaciones fotovoltaicas.
- Control de calidad en mapas y SIG: integración con herramientas de escritorio macOS para marcar objetos georreferenciados orientados a partir de ortoimágenes.

## Benchmarks y rendimiento

La model card proporciona mediciones propias sobre 24 imágenes de validación de DOTA etiquetadas. La latencia es la mediana de 30 llamadas en caliente a una sola imagen en un Apple M4 con 16 GB de memoria unificada, incluyendo preprocesado y postprocesado, sin decodificación ni carga de fichero.

| Pipeline | Latencia | rotated AP |
|---|---:|---:|
| Swift · Core ML FP16 | 9,32 ms | 33,33 |
| Python · PyTorch FP32 sobre MPS | 26,12 ms | 33,42 |

Estos valores corresponden a un subconjunto de 24 imágenes y pueden diferir de la validación completa. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar (no aplicables a un detector).

## Requisitos de hardware

- VRAM modelo: no disponible de forma explícita; el paquete Core ML ocupa 7,37 MB en disco y el modelo es de tipo nano con entrada fija 1024 x 1024 en FP16.
- GPU recomendadas: Apple Silicon (M4 medido en la model card) con 16 GB de memoria unificada. No se han publicado mediciones para otras GPU.
- Compatibilidad con GPU consumer: cabe en memoria en Apple Silicon; el modelo base en PyTorch FP32 fue medido en MPS. No hay datos para GPU NVIDIA.
- Sistemas operativos: iOS 17+ y macOS 14+ para el paquete Core ML.
- Opciones de despliegue: Core ML (`.mlpackage`/`.mlmodelc`) con Swift `LibreYOLO26-Swift` versión 0.1.0; el modelo base PyTorch puede ejecutarse en MPS. Para entrenamiento o ajuste fino, usar el repositorio upstream LibreYOLO26.
- Latencia medida: 9,32 ms por imagen en Apple M4 (Swift Core ML FP16, mediana de 30 llamadas) y 26,12 ms con Python/PyTorch FP32 en MPS.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño repo | Entrada | Licencia | Medición |
|---|---|---|---|---|---|
| LibreYOLO26n-obb (Core ML FP16) | Core ML | 7,37 MB | 1024 x 1024 | Apache 2.0 | 9,32 ms · rotated AP 33,33 (24 imágenes DOTA) |
| LibreYOLO/LibreYOLO26n-obb (PyTorch FP32) | `.pt` | no disponible | 1024 x 1024 | Apache 2.0 | 26,12 ms en MPS · rotated AP 33,42 (24 imágenes DOTA) |
| Otros detectores orientados OBB (p. ej. variantes YOLOv8-OBB, RTMDET-OBB) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de terceros en la información proporcionada; la comparación se limita a las dos pielinas del propio modelo reportadas en la model card.

## Limitaciones y advertencias

- Es un modelo solo de inferencia; no debe usarse para entrenar ni ajustar sin recurrir al repositorio upstream de LibreYOLO26.
- La evaluación se ha realizado sobre un subconjunto de 24 imágenes de validación de DOTA, no sobre el conjunto completo; los valores de rotated AP (33,33–33,42) pueden no reflejar el rendimiento global.
- El detector está entrenado para las 15 categorías de DOTA; fuera de ese dominio de imágenes aéreas y esas clases, la precisión no está garantizada.
- Riesgo de falsos positivos y negativos inherente a detectores de objetos en escenas aéreas con objetos pequeños, ocluidos o con baja resolución; probable degradación de la precisión en imágenes muy alejadas de la distribución de DOTA.
- Entrada fija de 1024 x 1024 píxeles en la conversión Core ML; imágenes de otras resoluciones requieren redimensionado previo.
- Las latencias medidas son específicas del hardware (Apple M4, 16 GB, 30 llamadas en caliente) y pueden variar en otros dispositivos.
- Requiere iOS 17+ o macOS 14+ y el paquete `LibreYOLO26-Swift` 0.1.0; hay que ajustar Core ML Model Class Generation Language a None en Xcode.
- Uso comercial permitido bajo Apache 2.0; se debe preservar la licencia y los créditos indicados en NOTICE.
- No se dispone de análisis de sesgos; en aplicaciones sensibles (vigilancia, imágenes de personas) se recomienda evaluación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/iky1e/LibreYOLO26n-obb
- Modelo base en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26n-obb
- Colección LibreYOLO26 (30 modelos): https://huggingface.co/collections/iky1e/libreyolo26-6b351f58cccaaff2a3aeb7e7
- Paquete Swift LibreYOLO26: https://github.com/kylehowells/LibreYOLO26-Swift
- Aplicaciones de ejemplo y benchmarks: https://github.com/kylehowells/LibreYOLO26-Swift-Examples
- Resultados de la comparativa: https://github.com/kylehowells/LibreYOLO26-Swift-Examples/blob/0.1.0/Benchmarks/Results/Comparison.md
- Repositorio upstream LibreYOLO26: https://github.com/LibreYOLO/libreyolo26/tree/47873d71d1b95d3c06532a5bb1ac725984bb1e7c
- Pesos originales `LibreYOLO26n-obb.pt`: https://huggingface.co/LibreYOLO/LibreYOLO26n-obb/blob/894b89cb810a70ed39d82a6c2259d9a1d4427779/LibreYOLO26n-obb.pt
