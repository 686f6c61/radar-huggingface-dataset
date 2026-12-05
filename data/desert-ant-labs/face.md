# desert-ant-labs/face

## Resumen

Face es un modelo de extracción de características de imagen especializado en reconocimiento facial, desarrollado por Desert Ant Labs. Su función es detectar rostros en fotografías y generar un "faceprint" (huella facial) de 128 dimensiones por cada rostro, de modo que dos imágenes del mismo individuo produzcan vectores próximos en el espacio de embeddings. El modelo está pensado para ejecutarse íntegramente en el dispositivo (on-device), sin enviar imágenes a servidores externos, y se distribuye con SDK para iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.

El modelo no es un LLM ni un transformer generativo: es un extractor de embeddings de rostro acompañado de un detector facial con cinco puntos de referencia (landmarks). El paquete incluye además una librería (`FaceLibrary`) que agrupa faceprints en personas, gestiona nombres y correcciones del usuario, y permite búsquedas y comparaciones sin volver a ejecutar el modelo. Los pesos se publican en formato TFLite y Core ML, con un tamaño de repositorio de 0,1 GB.

Es relevante para desarrolladores que necesiten reconocimiento facial local en aplicaciones móviles o de escritorio con requisitos de privacidad estrictos, ya que el procesamiento ocurre en el dispositivo y los datos biométricos no abandonan el terminal. La licencia es propietaria de tipo source-available, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (extractor de embeddings faciales; detector facial con 5 landmarks) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen; no procesa texto) |
| Licencia | desert-ant-labs-source-available (propietaria, source-available) |
| Formato de pesos | TFLite y Core ML |
| Dimension del embedding | 128 dimensiones (512 bytes por faceprint) |
| Tamano del paquete | 26 MB en Apple, 52 MB en otras plataformas (Face); detector solo: 7,6 MB Apple, 15 MB otras |
| Plataformas | iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador, Node |
| Pipeline | image-feature-extraction |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (tipo de backbone, número de capas o parámetros). Lo que sí se documenta es su comportamiento funcional: el modelo detecta rostros en una imagen, devuelve su caja delimitadora normalizada (0 a 1, origen arriba a la izquierda) y genera un faceprint de 128 números por rostro. La representación está diseñada para que el mismo individuo produzca vectores con orientación similar, lo que permite comparar identidades mediante similitud de coseno o distancia euclídea.

El modelo se distribuye como pesos TFLite y Core ML, lo que indica una optimización para inferencia en dispositivos de consumo y móviles. El SDK decodifica imágenes respetando la orientación EXIF y detecta rostros girados o invertidos, generando faceprints que coinciden con los de la misma cara en posición vertical. También se ofrece un componente separado, `FaceDetector`, que detecta rostros y sus cinco landmarks sin generar faceprints, con un tamaño de descarga menor (7,6 MB en Apple, 15 MB en otras plataformas). No se han publicado detalles sobre el conjunto de datos de entrenamiento, el número de imágenes utilizadas ni si se aplicaron técnicas de aumento de datos o funciones de pérdida específicas (triplet loss, ArcFace, etc.).

## Capacidades

- Detección de rostros en imágenes con caja delimitadora normalizada y cinco landmarks faciales.
- Generación de faceprints de 128 dimensiones para comparación de identidad entre rostros.
- Coincidencia de rostros (face matching): determinar si dos rostros pertenecen a la misma persona.
- Búsqueda de una persona en una fototeca a partir de un selfie o de un faceprint almacenado.
- Agrupación automática de una fototeca en personas (clustering de faceprints).
- Gestión de una librería de personas con nombres, confirmaciones, rechazos, fusiones y sugerencias.
- Detección de rostros girados o invertidos, con faceprints coherentes con la versión vertical.
- Procesamiento on-device: ninguna imagen ni faceprint abandona el dispositivo.
- Soporte de cancelación de tareas (CancellationError) para interrumpir análisis en curso.
- Modo detector sin faceprints (`FaceDetector`) para recortar, desenfocar o contar rostros.
- SDK multiplataforma con API en Swift, Kotlin y JavaScript/TypeScript.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo de visión puro.

## Casos de uso

- Organización automática de fototecas personales: la aplicación recorre la galería, genera faceprints por rostro y agrupa las fotos por persona, permitiendo al usuario poner nombres y corregir agrupaciones. La `FaceLibrary` mantiene el estado y evita reejecutar el modelo en cada consulta.
- Búsqueda de una persona por selfie: el usuario toma una foto y el sistema compara su faceprint con los almacenados en la librería local para localizar todas las imágenes donde aparece, sin conexión a red.
- Etiquetado de personas en aplicaciones de gestión de recuerdos o álbumes familiares: el modelo identifica rostros recurrentes y sugiere nombres basándose en las confirmaciones previas del usuario.
- Desenfoque o anonimización de rostros en fotos y vídeos: usando `FaceDetector` se localizan las caras y se aplica desenfoque o pixelado antes de compartir imágenes, con un paquete de solo 7,6-15 MB.
- Control de acceso o verificación local en aplicaciones de escritorio y móviles: comparación de un faceprint capturado con uno almacenado previamente en el dispositivo para autenticación sin servidor.
- Moderación de contenido en aplicaciones de mensajería: detección de rostros para recortar, contar o censurar caras en imágenes enviadas entre usuarios, todo en local.
- Análisis de vídeo en el dispositivo: el SDK puede procesar fotogramas sucesivos para seguir la presencia de una persona a lo largo de un vídeo, agrupando sus apariciones.
- Aplicaciones de accesibilidad: identificación de personas conocidas en tiempo real para usuarios con dificultades de reconocimiento visual, manteniendo los datos biométricos en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia on-device: no requiere GPU dedicada; está diseñado para CPU y aceleradores móviles (Core ML en Apple, TFLite en Android y otras plataformas).
- Tamaño de descarga: 26 MB (Face) y 7,6 MB (FaceDetector) en Apple; 52 MB y 15 MB respectivamente en el resto de plataformas.
- Memoria: no se especifica el consumo de RAM; el tamaño reducido de los pesos sugiere un consumo moderado, apto para dispositivos móviles de gama media.
- GPU recomendadas: no aplica; no se documenta uso de GPU de escritorio (A100, H100, RTX 4090). El modelo no está pensado para servidores de inferencia masiva.
- Cabe en cualquier dispositivo de consumo actual (móviles, tabletas, portátiles) por su tamaño de decenas de megabytes.
- Opciones de despliegue: SDK propio de Desert Ant Labs para Swift, Kotlin y JavaScript/TypeScript; pesos TFLite y Core ML para integración directa con LiteRT/TFLite y Core ML.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de parámetros que permitan una comparación cuantitativa rigurosa con alternativas como FaceNet, ArcFace o modelos de reconocimiento facial de código abierto. La información disponible no incluye resultados de precisión, tasas de falsos positivos ni métricas de verificación (por ejemplo, accuracy en LFW o similares), por lo que no es posible establecer una comparativa fundamentada.

| Modelo | Tipo | Licencia | Formato | On-device | Datos comparativos |
|---|---|---|---|---|---|
| Desert Ant Face | Extractor de embeddings faciales (128 d) | Source-available propietaria | TFLite, Core ML | Sí | No disponibles |
| FaceNet | Extractor de embeddings faciales | Código abierto (varía) | TensorFlow, etc. | Posible | No comparado en la información disponible |
| ArcFace | Extractor de embeddings faciales | Código abierto (varía) | PyTorch, etc. | Posible | No comparado en la información disponible |

## Limitaciones y advertencias

- Licencia propietaria source-available: el uso comercial está sujeto a los términos de Desert Ant Labs (https://license.desertant.com/); es necesario revisarlos antes de integrar el modelo en productos comerciales.
- No se documentan sesgos demográficos ni la composición del conjunto de entrenamiento, por lo que se desconoce su comportamiento diferencial por etnia, edad o género.
- No se publican métricas de precisión, tasas de falsos positivos/negativos ni umbrales recomendados para la comparación de faceprints; el desarrollador debe calibrar los umbrales empíricamente.
- El modelo genera embeddings de 128 dimensiones, una dimensionalidad relativamente baja frente a estándares modernos (512 dimensiones en ArcFace), lo que puede limitar la discriminación en fototecas muy grandes.
- No procesa texto ni audio; no es un modelo de lenguaje y no soporta tool calling ni razonamiento.
- El reconocimiento facial es una tecnología sujeta a regulación (RGPD, AI Act en la UE); su uso para identificación biométrica requiere base legal y evaluación de impacto.
- El procesamiento on-device mitiga riesgos de privacidad, pero los faceprints almacenados en el dispositivo siguen siendo datos biométricos y deben protegerse adecuadamente.
- No se especifican limitaciones de idioma porque el modelo no procesa lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/face
- Pesos v1.0.0: https://huggingface.co/desert-ant-labs/face/tree/v1.0.0
- Demo: https://desertant.com/models/face/
- Licencia: https://license.desertant.com/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentación de requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Documentación de requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Documentación de requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
