# Dineshsoudagar/freepik-nsfw-detector-litert

## Resumen

El Freepik NSFW image detector en formato LiteRT es una conversión a 8 bits del clasificador de imágenes `Freepik/nsfw_image_detector`, publicada por el usuario Dineshsoudagar. No se trata de un modelo entrenado desde cero, sino de una reexportación del checkpoint original de Freepik a un único fichero `.tflite` con cuantización dinámica de rango, pensado para inferencia en dispositivo (móvil, edge, navegador). El modelo base es un clasificador de imágenes que devuelve probabilidades sobre cuatro clases: neutral, low, medium y high.

La relevancia de esta conversión es práctica: reduce el peso a unos 91 MB en un único fichero y elimina la dependencia de PyTorch o de las librerías de Hugging Face en tiempo de ejecución, lo que permite integrar el filtrado de contenido en aplicaciones cliente sin enviar imágenes a un servidor. La entrada es un tensor float32 de 1x3x448x448 en RGB, escalado a 0..1 y normalizado con la media y desviación típica de CLIP.

Conviene subrayar que la model card es muy escueta: no documenta el conjunto de entrenamiento, el número de parámetros, el contexto (no aplica, es visión) ni resultados de evaluación. La información disponible se limita a la procedencia de los pesos, el formato de entrada/salida y la licencia MIT heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de imágenes basado en el modelo Freepik/nsfw_image_detector (detalles de la arquitectura no disponibles en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | int8 con cuantización de rango dinámico (LiteRT) |
| Idiomas soportados | no disponible (la salida son etiquetas de clase, no texto) |
| Licencia | MIT (Copyright 2025 Freepik Company S.L.) |
| Formato de pesos | TFLite (`nsfw_image_detector_int8.tflite`, 90.971.632 bytes) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base `Freepik/nsfw_image_detector` en la documentación proporcionada. La model card de esta conversión solo indica que se trata de una conversión a LiteRT de 8 bits con cuantización de rango dinámico y que los pesos provienen íntegramente de Freepik; el autor declara explícitamente que solo se han modificado el formato de fichero y la precisión de los pesos.

Tampoco se documentan el volumen de datos de entrenamiento, la composición del dataset, ni si hubo ajuste fino con RLHF o técnicas similares (poco habituales en clasificación de imágenes). La entrada esperada es un tensor float32 de dimensiones 1x3x448x448, en RGB, escalado a 0..1 y normalizado con la media y desviación típica de CLIP, lo que sugiere que el modelo base se apoya en un backbone tipo CLIP, aunque esto no se confirma en la información disponible. La salida son cuatro probabilidades correspondientes a las clases neutral, low, medium y high.

## Capacidades

- Clasificación de imágenes en cuatro categorías de contenido: neutral, low, medium y high.
- Salida de probabilidades por clase, apta para umbralización configurable en producción.
- Inferencia en dispositivo mediante LiteRT/TFLite, sin necesidad de GPU dedicada ni de frameworks de deep learning pesados.
- Entrada de imagen RGB de 448x448 píxeles con normalización CLIP.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Moderación de contenido en aplicaciones móviles: el fichero TFLite de ~91 MB puede empaquetarse dentro de una app Android o iOS y clasificar imágenes localmente antes de subirlas, reduciendo coste de servidor y latencia.
- Filtrado en el cliente de subidas a plataformas sociales: interceptar imágenes con probabilidad alta en la categoría high antes de que lleguen al backend, con umbral ajustable según la política de la plataforma.
- Preprocesado en pipelines de ingesta de datos: descartar automáticamente imágenes no aptas en un corpus antes de pasarlas a modelos de visión o de generación, ahorrando cómputo aguas abajo.
- Cumplimiento y privacidad: al ejecutarse en dispositivo, las imágenes no abandonan el terminal, lo que encaja con requisitos de RGPD en aplicaciones que procesan contenido sensible del usuario.
- Moderación en navegador o web: al ser un modelo LiteRT, puede desplegarse con runtimes WASM/TFLite en el navegador para revisar contenido subido por el usuario sin backend dedicado.
- Control de calidad en herramientas de anotación: marcar automáticamente imágenes potencialmente NSFW para revisión humana prioritaria, reduciendo el tiempo de triaje en equipos de moderación.
- Filtrado en dispositivos de borde con recursos limitados (Raspberry Pi, cámaras IP con cómputo embebido) donde no es viable ejecutar un modelo PyTorch completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero pesa unos 91 MB; la inferencia en CPU requiere del orden de unos cientos de MB de RAM en total, aunque no se dispone de cifras oficiales.
- GPU recomendadas: no aplica; el modelo está pensado para CPU, GPU integrada o aceleradores móviles (NNAPI, Core ML, GPU delegate de LiteRT).
- Cabe en cualquier GPU de consumo, pero su despliegue natural es en CPU o acelerador embebido.
- Opciones de despliegue: intérprete LiteRT/TensorFlow Lite (Python, C++, Java/Kotlin, Swift), delegados NNAPI y GPU, y runtimes WASM para navegador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| Dineshsoudagar/freepik-nsfw-detector-litert | no disponible | TFLite int8 | MIT | Conversión on-device del modelo de Freepik |
| Freepik/nsfw_image_detector | no disponible | PyTorch (safetensors) | MIT | Modelo base original, requiere framework de deep learning |
| Otros clasificadores NSFW de la familia Freepik | no disponible | no disponible | MIT | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de rendimiento comparado con alternativas en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento ni la evaluación, por lo que se desconoce su comportamiento en dominios concretos (ilustración, anime, imágenes médicas, etc.).
- Riesgo de falsos positivos y falsos negativos inherente a cualquier clasificador NSFW; conviene calibrar el umbral con datos propios antes de usarlo en producción.
- La salida son cuatro clases con probabilidades; no se especifica el significado exacto de cada nivel (low, medium, high) ni los umbrales recomendados.
- El modelo no procesa texto ni tiene capacidades de razonamiento; cualquier expectativa en ese sentido es incorrecta.
- Al ser una conversión a int8, puede haber una degradación de precisión respecto al modelo original en PyTorch, no cuantificada en la documentación.
- La licencia MIT permite uso comercial, pero se recomienda revisar los términos del modelo base de Freepik por si imponen condiciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en diciembre de 2026; no hay evidencia de uso en producción ni de mantenimiento activo.
- El tag `not-for-all-audiences` indica que el modelo está pensado para detectar contenido para adultos; su uso debe enmarcarse en políticas de moderación claras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dineshsoudagar/freepik-nsfw-detector-litert
- Modelo base: https://huggingface.co/Freepik/nsfw_image_detector
- Documentación de LiteRT: https://ai.google.dev/edge/litert
- Documentación de TensorFlow Lite: https://www.tensorflow.org/lite
