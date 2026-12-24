# litert-community/Places365-ResNet18-LiteRT

## Resumen

Places365-ResNet18-LiteRT es una conversión a LiteRT (el formato de ejecución on-device de Google, sucesor de TFLite) de la red ResNet18 entrenada por CSAILVision sobre el dataset Places365, orientada a clasificación de escenas y lugares en 365 categorías (playa, cocina, bosque, oficina, restaurante, etc.). A diferencia de los modelos de clasificación de objetos, su tarea es reconocer el entorno completo de una imagen, lo que lo hace útil en aplicaciones de contexto ambiental en dispositivos móviles y embebidos.

El modelo lo publica la organización comunitaria litert-community y deriva del checkpoint CSAILVision/places365 con licencia MIT. Está cuantizado a fp16 y pesa 22,8 MB, con una entrada fija de 224x224 píxeles en formato NCHW normalizado con media y desviación estándar de ImageNet. Su relevancia actual radica en que se ejecuta íntegramente en aceleradores móviles (GPU ML Drift, NPU Hexagon, WebGPU en navegador y CPU XNNPACK en Raspberry Pi 5) con latencias de milisegundos, y con una correlación de 1.0 frente a la implementación original en PyTorch.

La conversión se hizo con litert-torch mediante dos reescrituras numéricamente exactas del grafo para evitar operaciones no delegables en GPU Mali/Adreno, lo que permite que los 61 nodos del modelo residan al completo en el acelerador GPU en Android.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet18 (CNN residual), convertida a LiteRT |
| Parametros totales | no disponible (el repositorio ocupa 0.0 GB; el fichero fp16 pesa 22,8 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 1x3x224x224) |
| Tipos de cuantizacion | fp16 (fichero places_fp16.tflite) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | LiteRT / TFLite (tflite), entrada NCHW normalizada con estadísticos de ImageNet |

## Arquitectura y entrenamiento

El modelo es una ResNet18 clásica con 18 capas y conexiones residuales, entrenada por CSAILVision sobre Places365, un dataset de escenas con 365 clases. La salida son 365 logits de escena que se convierten en probabilidades mediante softmax. No se dispone en la información proporcionada de detalles sobre el número de tokens o imágenes de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de refuerzo o preferencia; el modelo base es el checkpoint público CSAILVision/places365.

La conversión a LiteRT introduce dos cambios técnicos relevantes para la delegación en GPU: la capa global `AdaptiveAvgPool2d(1)` se sustituye por `mean(3).mean(2)` mediante una corrección de pooling multi-eje, y el `MaxPool2d(3,s2,p1)` del stem de ResNet se reescribe como zero-pad más max-pool válido, ya que el padding con `-inf` de PyTorch generaba una operación `PADV2` no delegable que partía el grafo. Como el pooling sigue a una ReLU (entradas no negativas), el zero-pad es exactamente equivalente. El resultado es un grafo sin operaciones prohibidas, tensores de dimensión menor o igual a 4 y una correlación de 1.0 frente a PyTorch tanto en tflite como en dispositivo.

## Capacidades

- Clasificación de escenas en 365 categorías (playa, cocina, bosque, oficina, restaurante, etc.).
- Inferencia íntegra en GPU móvil mediante el acelerador CompiledModel (ML Drift) de LiteRT, con 61/61 nodos residentes en GPU.
- Aceleración en NPU Snapdragon Hexagon v81 (compilación JIT en dispositivo en 508 ms en el primer arranque; carga cacheada de 104 ms).
- Ejecución en CPU con XNNPACK (4 hilos) en Raspberry Pi 5 y en navegador con LiteRT.js sobre WebGPU.
- Entrada de imagen fija 224x224 RGB, normalizada con media y desviación estándar de ImageNet y en formato NCHW.
- No dispone de tool calling, generación de texto, capacidades de agentes ni multilingües por ser un modelo exclusivamente de visión.

## Casos de uso

- Reconocimiento de contexto en aplicaciones de cámara en Android: clasificar la escena capturada (interior, exterior, parque, estadio) para ajustar automáticamente la exposición, el modo HDR o los filtros de la cámara.
- Indexado y búsqueda de fotografías personales: etiquetar automáticamente miles de imágenes del carrete en el propio dispositivo con 365 categorías de escena, sin enviar datos a la nube.
- Asistentes de accesibilidad: describir el entorno de una persona con discapacidad visual mediante una etiqueta de escena rápida (menos de 1 ms en NPU) complementaria a modelos de descripción en lenguaje natural.
- Automatización de hogar y domótica: detectar si una cámara ve una cocina, un garaje o un jardín para activar reglas de automatización, aprovechando la inferencia en Raspberry Pi 5 a 34 ms por imagen.
- Gestión inteligente de contenido: filtrar y clasificar lotes de fotos en servidores de galerías o plataformas inmobiliarias para agrupar inmuebles por tipo de habitación o exterior/interior.
- Clasificación de escenas en aplicaciones web sin backend: usar LiteRT.js con WebGPU en un navegador Chromium para procesar imágenes localmente (2,72 ms en M4 Max) y reducir costes de servidor y latencia.
- Selección de modelos de visión más pesados: usar la clasificación de escena como filtro previo para decidir si una imagen requiere análisis adicional de objetos o OCR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1, top-5) en la información disponible para este artefacto LiteRT; la model card solo reporta latencias y correlaciones. Los datos de rendimiento medidos son:

| Plataforma | Runtime / backend | Latencia p50 | Notas |
|---|---|---|---|
| Samsung Galaxy S26 (Snapdragon 8 Elite Gen 5, Hexagon v81) | LiteRT 2.2.0, NPU (QNN/HTP) | 0,92 ms (min 0,900 ms) | Carga 104 ms en caché; primer JIT 508 ms |
| Samsung Galaxy S26 (Adreno) | LiteRT 2.2.0, GPU | 3,49 ms (min 3,16 ms) | Carga 507 ms; NPU 3,80x más rápida |
| Raspberry Pi 5 (8 GB, 4 hilos) | LiteRT nightly, CPU XNNPACK | 34,0 ms | Medido con benchmark_model |
| Navegador Chromium 151 sobre M4 Max | LiteRT.js 2.5.3, WebGPU | 2,72 ms | Salida idéntica a CPU |
| Pixel 8a (Tensor G3, Android 16) | CompiledModel GPU (LITERT_CL) | no disponible | 61/61 nodos en GPU; correlación 1.0 con PyTorch |

## Requisitos de hardware

- El fichero fp16 ocupa 22,8 MB, por lo que cabe holgadamente en cualquier GPU móvil, NPU o microordenador actual.
- GPU móviles: Adreno y Mali con delegación LiteRT; en Mali es necesaria la reescritura del MaxPool para mantener la residencia completa en GPU.
- NPU: Snapdragon Hexagon v81 (SM8850) con compilación JIT en dispositivo; también se ha verificado en Tensor G3.
- CPU: funciona en Raspberry Pi 5 con XNNPACK a 4 hilos (34 ms por inferencia).
- Navegador: Chrome/Chromium con WebGPU, mediante LiteRT.js.
- No requiere GPU de escritorio (A100, H100, RTX 4090) para su despliegue objetivo, aunque puede ejecutarse con el intérprete de LiteRT en Python para validación en escritorio.
- Aceleradores soportados: CompiledModel GPU (ML Drift), delegado GPU OpenCL clásico de TFLite (más lento), NPU Hexagon/QNN y CPU XNNPACK.
- Throughput orientativo: en NPU Hexagon v81, alrededor de 1.000 inferencias por segundo en condiciones térmicas sin throttling (headroom 0.80).

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Places365-ResNet18-LiteRT (este modelo) | 365 escenas | no disponible (22,8 MB fp16) | 224x224 NCHW | LiteRT | MIT | Hugging Face, litert-community |
| CSAILVision/places365 (modelo base) | 365 escenas | ResNet18 | 224x224 | PyTorch | MIT (según el repositorio base) | Hugging Face / web CSAIL |
| Clasificadores ImageNet ResNet18 LiteRT | 1.000 objetos | ResNet18 | 224x224 | LiteRT | MIT | Múltiples repositorios LiteRT |
| Modelos de escenas basados en MobileNet / EfficientNet | 365 escenas | variable | 224x224 | tflite | variable | Hugging Face / TF Hub |

No se dispone en la información proporcionada de comparativas de precisión top-1/top-5 entre este artefacto LiteRT y el checkpoint original CSAILVision/places365 ni con alternativas de escenas; la model card solo verifica que la salida coincide con PyTorch (correlación 1.0).

## Limitaciones y advertencias

- Modelo exclusivamente de visión: no procesa texto, no tiene capacidades conversacionales ni de tool calling.
- Entrada rígida de 224x224 en NCHW normalizada con estadísticos de ImageNet; cualquier uso fuera de ese preprocesamiento degrada la precisión.
- Solo 365 categorías de escena, sin detección de objetos ni localización de instancias; imágenes con múltiples objetos o escenas ambiguas pueden clasificarse de forma errónea.
- No se han publicado métricas de precisión top-1/top-5 en la información disponible, por lo que conviene validar en datos propios antes de usarlo en producción.
- La licencia MIT del artefacto no exime de revisar las condiciones del dataset Places365 (uso académico/investigación según CSAILVision), que puede restringir el uso comercial.
- Las latencias medidas dependen del dispositivo, del runtime LiteRT y del estado térmico; el primer arranque en NPU implica una compilación JIT de 508 ms.
- Se trata de una conversión cuantizada a fp16: puede existir una leve pérdida de precisión frente al modelo en fp32, aunque la correlación reportada con PyTorch es 1.0.
- El repositorio ocupa 0.0 GB según Hugging Face, pero el fichero fp16 tiene 22,8 MB; conviene verificar la integridad de los pesos al descargar.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Places365-ResNet18-LiteRT
- Modelo base CSAILVision/places365: https://huggingface.co/CSAILVision/places365
- Places365 (dataset y web): http://places2.csail.mit.edu/
- Etiquetas de categorías: https://raw.githubusercontent.com/CSAILVision/places365/master/categories_places365.txt
- Tarjeta edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/places365-resnet18/CARD.md
- Guía de NPU en Android: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-npu.md
- Guía de GPU en Android: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-gpu.md
- Herramienta benchmark_model de LiteRT: https://ai.google.dev/edge/litert/models/measurement
