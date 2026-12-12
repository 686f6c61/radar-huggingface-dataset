# BitesBytesLab/AADD-UVDoc-CoreML

## Resumen

AADD-UVDoc-CoreML es una conversión precompilada a CoreML del modelo AADD (Axis-Aligned Document Dewarping, presentado en AAAI 2026 Oral), construido sobre la arquitectura de rejilla de retroproyección 2D de UVDoc. Lo desarrolla BitesBytesLab y resuelve el problema de rectificación de documentos fotografiados con curvatura, pliegues o distorsión de perspectiva, prediciendo una rejilla densa de muestreo 2D que se aplica después a la imagen a resolución completa.

El modelo no genera la imagen rectificada directamente: predice una rejilla de 45 × 31 coordenadas normalizadas en el rango [-1, 1] que el desarrollador debe interpolar bilinealmente y aplicar sobre la imagen original mediante shaders Metal o `grid_sample`. Esto permite un desenwarping sin pérdida de resolución, ya que el remuestreo final se hace sobre los píxeles originales.

Es relevante para el ecosistema Apple porque se distribuye como `MLProgram` compilado (spec v7) de apenas ~7,6 MB, con cuantización selectiva INT8 por canal (W8A16) en 43 capas convolucionales, y ejecuta en unos 10 ms en CPU de Apple Silicon, lo que lo hace viable para captura interactiva en iOS y macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AADD / UVDoc Grid Predictor (AADD_SelectiveINT8), red convolucional de predicción de rejilla |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión image-to-image) |
| Tipos de cuantizacion | INT8 por canal selectivo (W8A16) en 43 capas convolucionales; resto FP16; E/S FP16 |
| Idiomas soportados | no disponible (no es modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | CoreML `MLProgram` compilado (`.mlmodelc`, spec v7); `weights/weight.bin` de 7,92 MB |

## Arquitectura y entrenamiento

El modelo sigue la formulación de UVDoc: en lugar de predecir directamente una imagen rectificada, estima un campo de retroproyección (backward-mapping) representado como una rejilla 2D normalizada de 45 × 31 posiciones. La entrada es una imagen RGB de 488 × 712 píxeles (ancho × alto) en orientación vertical, con la normalización (escalado 1/255 a [0, 1]) fusionada dentro del grafo MIL, por lo que se le pueden pasar `CVPixelBuffer` de 8 bits directamente. La salida es un `MLMultiArray` Float32 de forma [1, 2, 45, 31], donde el canal 0 es la coordenada horizontal x y el canal 1 la vertical y, ambas en [-1, 1].

La innovación de AADD respecto a UVDoc es el preprocesamiento de alineación de ejes (Axis-Alignment Preprocessing, AP): tras una pasada gruesa, se extrae el contorno del documento del anillo exterior de la rejilla, se calcula su caja envolvente rotada de área mínima, se endereza y recorta con márgenes pequeños (1 % y luego 3 %) y se vuelve a ejecutar el modelo, mapeando analíticamente las coordenadas refinadas de vuelta al marco original antes de un único remuestreo a resolución completa. La conversión se realizó con coremltools 9.0 desde torch 2.7.0 vía TorchScript. No se dispone de información sobre el dataset de entrenamiento, número de tokens ni si hubo etapas de RLHF/DPO (no aplicable en este dominio).

## Capacidades

- Predicción de rejilla de desenwarping de documentos: estima un campo de muestreo denso 45 × 31 para rectificar páginas curvadas, dobladas o con perspectiva.
- Rectificación a resolución completa sin pérdida: la rejilla se interpola bilinealmente y se aplica sobre la imagen original, preservando la nitidez.
- Refinamiento iterativo AADD: soporta 1 pasada gruesa más 1-2 pasadas de refinamiento por alineación de ejes (AP) en menos de 100 ms totales.
- Ejecución nativa en Apple Silicon: formato CoreML `MLProgram` compilado, sin necesidad de compilación en tiempo de ejecución.
- Compatibilidad multiplataforma Apple: iOS 16.0+, macOS 13.0+, macCatalyst 16.0+, tvOS 16.0+, visionOS 1.0+ y watchOS 9.0+.
- Inferencia en CPU a ~10 ms en caliente (iPhone 17 Pro), con carga en frío de ~46 ms en `.cpuOnly`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión image-to-image.

## Casos de uso

- Digitalización de documentos con el móvil: el modelo permite capturar una página curvada o doblada y rectificarla en el dispositivo en menos de 100 ms, integrándose en apps de escaneo para iOS que necesitan procesamiento local sin subir imágenes a la nube.
- Escaneo de libros y revistas: al predecir una rejilla de retroproyección sobre la imagen original, se evita el remuestreo destructivo y se conserva la legibilidad del texto en páginas con curvatura de encuadernación.
- Extracción de OCR previa: la imagen rectificada a resolución completa mejora la tasa de acierto de motores OCR como Vision de Apple o Tesseract, ya que elimina la distorsión geométrica antes del reconocimiento.
- Digitalización de facturas y recibos: un pipeline de captura puede aplicar el modelo en el momento de la foto para normalizar el documento y alimentar después un sistema de extracción de campos estructurados.
- Archivado y preservación documental: digitalización masiva de fondos con pliegues o deformaciones, donde el refinamiento iterativo de AADD mejora la calidad de la rectificación en documentos con curvaturas complejas.
- Procesamiento en macOS para escaneo de escritorio: integración en apps de macOS 13+ que usan la CPU de Apple Silicon para rectificar lotes de imágenes sin depender de GPU dedicada.
- Preprocesamiento en pipelines de visión por computador: la rejilla de 45 × 31 puede alimentar etapas posteriores de detección de layout o segmentación, ya que el remuestreo se controla desde el código del desarrollador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de rectificación (por ejemplo, métricas MS-SSIM o ED en datasets como DocUNet o DIR300) en la información disponible. Los únicos datos de rendimiento publicados son de latencia en dispositivo:

| Configuración | Carga en frío | Inferencia en caliente | Recomendación |
|---|---:|---:|---|
| `.cpuOnly` (iPhone 17 Pro, iOS 26.2) | ~46 ms | ~10 ms | Recomendado |
| `.all` (iPhone 17 Pro, iOS 26.2) | ~3.590 ms | no disponible | Evitar en captura interactiva por la latencia de compilación ANE |

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el bundle pesa ~7,6 MB y el modelo está pensado para ejecutarse en CPU de Apple Silicon con huella de memoria mínima.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU de iPhone y Mac con chip Apple Silicon. La configuración `.all` (que incluye ANE y GPU) incurre en una compilación ANE de ~3,6 s en la primera carga.
- Cabe en cualquier dispositivo Apple compatible con iOS 16.0+, macOS 13.0+, tvOS 16.0+, visionOS 1.0+ o watchOS 9.0+.
- Opciones de despliegue: CoreML nativo en Xcode (añadir `uvdoc_grid.mlmodelc` al bundle como referencia de carpeta o grupo de recursos sincronizado); no requiere `MLModel.compileModel(at:)` en tiempo de ejecución. Para el remuestreo final se recomienda un kernel Metal o `CIImageProcessorKernel`.
- Latencia y throughput: ~10 ms por pasada en caliente en CPU de iPhone 17 Pro; un pipeline de 1 pasada gruesa más 1-2 de refinamiento completa en menos de 100 ms.

## Comparativa con modelos similares

| Modelo | Arquitectura | Salida | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AADD-UVDoc-CoreML | AADD / UVDoc grid predictor, INT8 selectivo | Rejilla 45 × 31 | CoreML `.mlmodelc` | MIT | Hugging Face (BitesBytesLab) |
| UVDoc original | UVDoc grid predictor | Rejilla 2D | PyTorch | MIT | Repositorio académico |
| DocTr / DocTr++ | Transformer de rectificación | Imagen rectificada | PyTorch | no disponible | Repositorio académico |
| DocUNet | CNN de desenwarping | Campo de flujo | PyTorch | no disponible | Repositorio académico |

No se dispone de datos de benchmarks comparativos en la información proporcionada, por lo que la comparación se limita a arquitectura, formato y licencia.

## Limitaciones y advertencias

- Solo procesa documentos en orientación vertical de 488 × 712 píxeles; las páginas apaisadas deben rotarse 90° en sentido horario antes de la inferencia y rotarse de vuelta tras el remuestreo.
- No genera la imagen rectificada: el desarrollador debe implementar la interpolación bilineal de la rejilla y el remuestreo con shaders Metal o `grid_sample`, lo que añade complejidad de integración.
- La configuración `.all` provoca una compilación ANE de ~3,6 s en la primera carga, inaceptable para captura interactiva; se recomienda `.cpuOnly`.
- No hay información publicada sobre sesgos, tasas de alucinación (no aplica en el sentido de generación de texto) ni robustez ante tipos de documento no representados en el entrenamiento (manuscritos, documentos muy deteriorados, iluminación extrema).
- El modelo está orientado exclusivamente a Apple Silicon y sistemas Apple; no es portable a otras plataformas sin reconversión.
- Licencia MIT: permite uso comercial, pero se recomienda verificar la procedencia y los términos del modelo AADD/UVDoc original en el que se basa.
- No se dispone de información sobre el dataset de entrenamiento ni sobre el rendimiento en documentos con distorsiones severas o fuera de distribución.

## Enlaces

- Hugging Face: https://huggingface.co/BitesBytesLab/AADD-UVDoc-CoreML
- Repositorio de descarga alternativo indicado en la model card: `hf download twn39/AADD-UVDoc-CoreML --local-dir ./AADD-UVDoc-CoreML`
- Paper de AADD (Axis-Aligned Document Dewarping, AAAI 2026 Oral): no disponible en la información proporcionada
- Paper de UVDoc: no disponible en la información proporcionada
- Documentación de CoreML: no disponible en la información proporcionada
