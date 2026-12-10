# desert-ant-labs/face

## Resumen

Face es un modelo de extracción de características de imagen especializado en reconocimiento facial, desarrollado por Desert Ant Labs. Su función es detectar rostros en fotografías y generar para cada uno un "faceprint": un vector de 128 dimensiones (512 bytes) que apunta en la misma dirección para la misma persona. Con estos vectores almacenados se puede determinar si dos rostros pertenecen a la misma persona, buscar a alguien en una fototeca a partir de un selfie o agrupar una biblioteca de fotos por personas, todo ello sin necesidad de volver a invocar el modelo.

El modelo está diseñado para ejecutarse íntegramente en el dispositivo (on-device), con soporte para iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node. Se distribuye principalmente en formato TFLite y Core ML, con un tamaño de repositorio de 0,1 GB. La propuesta de valor es la privacidad: ningún rostro abandona el dispositivo, y las comparaciones y agrupaciones se realizan localmente sobre los faceprints almacenados.

La relevancia actual del modelo reside en su enfoque de privacidad por diseño y su despliegue multiplataforma mediante SDKs nativos (Swift, Kotlin, JavaScript/TypeScript), lo que lo hace adecuado para aplicaciones de gestión de fototecas personales, organización automática de imágenes y búsqueda visual de personas sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de extracción de características de imagen, probablemente red neuronal convolucional; no confirmado) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible (se distribuye en TFLite y Core ML; el detector ocupa 7,6 MB en Apple y 15 MB en el resto, y el modelo completo 26 MB y 52 MB respectivamente) |
| Idiomas soportados | No aplica (modelo de visión; no procesa texto) |
| Licencia | desert-ant-labs-source-available (licencia propia, enlace: https://license.desertant.com/) |
| Formato de pesos | TFLite, Core ML (según plataformas soportadas) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. Por la naturaleza de la tarea (extracción de embeddings faciales de 128 dimensiones) y los formatos de despliegue (TFLite y Core ML), se trata presumiblemente de una red neuronal convolucional optimizada para inferencia en dispositivo, aunque este extremo no se confirma en la model card.

Tampoco se especifican los datos de entrenamiento (número de tokens o imágenes, composición del dataset, uso de RLHF/DPO u otras técnicas). La model card menciona que el modelo incluye un componente separado, `FaceDetector`, que localiza rostros y cinco puntos de referencia (landmarks) con un nivel de confianza, y que `Face` y Eye comparten el mismo detector, de modo que una aplicación que use ambos descarga el detector una sola vez. El modelo gestiona la orientación EXIF de las imágenes y detecta rostros girados lateralmente o invertidos, generando faceprints que coinciden con los de esos mismos rostros en posición vertical.

## Capacidades

- Detección de rostros en imágenes, con caja delimitadora (coordenadas normalizadas 0 a 1, origen arriba a la izquierda) y cinco landmarks.
- Generación de faceprints: vectores de 128 números (512 bytes) que permiten comparar identidad facial.
- Comparación de identidad: determinar si dos rostros corresponden a la misma persona.
- Búsqueda de una persona en una fototeca a partir de un selfie.
- Agrupación de una fototeca en personas (clustering) mediante `FaceLibrary`.
- Gestión de nombres y correcciones del usuario: nombrar personas, confirmar o rechazar asignaciones, fusionar personas, crear personas nuevas y obtener sugerencias.
- Funcionamiento sin el modelo para comparaciones y agrupaciones una vez almacenados los faceprints.
- Procesamiento de imágenes con orientación EXIF correcta y detección de rostros girados o invertidos.
- Cancelación de tareas en curso mediante `CancellationError`.
- Detección de rostros sin faceprints mediante `FaceDetector` (para recortar, desenfocar o contar rostros).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Organización automática de fototecas personales: la aplicación recorre la biblioteca de fotos, genera faceprints con `Face` y agrupa las imágenes por personas mediante `FaceLibrary`, permitiendo al usuario poner nombre a cada grupo y corregir asignaciones.
- Búsqueda de una persona concreta a partir de un selfie: se genera el faceprint del selfie y se compara con los faceprints almacenados de la biblioteca para localizar todas las fotos en las que aparece esa persona, sin enviar imágenes a ningún servidor.
- Aplicaciones de privacidad en dispositivos móviles: al ejecutarse on-device en iOS, Android y navegador, el modelo permite ofrecer funciones de reconocimiento facial en apps de mensajería o galerías sin que los rostros salgan del dispositivo.
- Desenfoque o recorte de rostros en imágenes: usando `FaceDetector` (7,6 MB en Apple, 15 MB en otras plataformas) se localizan las caras y se aplican desenfoques o recortes, útil en herramientas de edición y en el cumplimiento de normativas de privacidad.
- Etiquetado asistido en aplicaciones de gestión de assets (DAM) o archivos familiares: el SDK permite añadir faceprints a un catálogo de fotos y ofrecer sugerencias de nombres al usuario, que confirma o rechaza cada asignación.
- Análisis de vídeo para localizar a una persona: la model card indica que el modelo permite la coincidencia facial "a través de un vídeo", de modo que se pueden procesar fotogramas y agrupar apariciones de la misma persona.
- Aplicaciones de escritorio multiplataforma (Linux, Windows, macOS) que necesiten funciones de reconocimiento facial sin conexión, pasando píxeles decodificados en formato RGBA al modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para ejecutarse en CPU/NPU de dispositivos, no en GPU de servidor.
- GPU recomendadas: no aplica; el despliegue es on-device (móvil, escritorio, navegador).
- Cabe en GPU de consumo: no aplica; el modelo (26 MB en Apple, 52 MB en el resto) está diseñado para ejecutarse en dispositivos de gama baja y navegadores.
- Opciones de despliegue: SDKs nativos de Desert Ant Labs para Swift (iOS, macOS, tvOS, visionOS), Kotlin (Android), JavaScript/TypeScript (navegador y Node), y soporte para Linux y Windows mediante píxeles decodificados. Formatos TFLite y Core ML.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (reconocimiento facial on-device con embeddings de 128 dimensiones) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La licencia es "desert-ant-labs-source-available", una licencia propia con condiciones específicas (enlace: https://license.desertant.com/); es necesario revisarla antes de cualquier uso comercial, ya que no es una licencia de código abierto estándar.
- No se dispone de información sobre sesgos demográficos del modelo (por ejemplo, precisión diferencial según etnia, edad o género), lo que supone un riesgo en aplicaciones de producción sensibles.
- Riesgo de falsos positivos y falsos negativos en la comparación de identidad: la model card no documenta tasas de error (FAR/FRR) ni umbrales recomendados.
- El modelo está orientado exclusivamente a visión; no procesa texto ni ofrece capacidades de lenguaje, tool calling o agentes.
- En Linux y Windows es necesario pasar píxeles ya decodificados y en posición vertical; el SDK no decodifica archivos en esas plataformas.
- El reconocimiento facial está sujeto a regulación (RGPD, AI Act) en función de la jurisdicción; el hecho de que el procesamiento sea on-device no exime de las obligaciones legales sobre datos biométricos.
- No se documentan limitaciones de resolución mínima, ángulo máximo de rostro ni condiciones de iluminación.
- El repositorio tiene un tamaño de 0,1 GB y 1397 descargas, lo que sugiere un ecosistema pequeño; la documentación y el soporte pueden ser limitados.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/face
- Pesos v1.0.0: https://huggingface.co/desert-ant-labs/face/tree/v1.0.0
- Demo: https://desertant.com/models/face/
- Licencia: https://license.desertant.com/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentación fuente de la model card: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/face.md
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
