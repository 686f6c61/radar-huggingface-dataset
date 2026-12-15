# desert-ant-labs/face

## Resumen

Face es un modelo de extracción de características de imagen (image-feature-extraction) desarrollado por Desert-Ant-Labs, diseñado específicamente para reconocimiento y emparejamiento de rostros en dispositivo (on-device). Su función principal es detectar los rostros presentes en una fotografía y generar para cada uno un "faceprint": un vector de 128 números (512 bytes) que apunta en la misma dirección para la misma persona, permitiendo comparar rostros, buscar a una persona en una biblioteca fotográfica a partir de una selfie o agrupar automáticamente una colección de fotos por personas.

El modelo se distribuye como parte del SDK multiplataforma desert-ant-core (versión 7.0.0 o superior) y está disponible para iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node. La propuesta de valor es la privacidad: todo el procesamiento, incluida la comparación de faceprints, ocurre localmente sin enviar imágenes a servidores externos. El repositorio de Hugging Face ocupa 0,1 GB y los artefactos descargables son pequeños: el detector de rostros pesa 7,6 MB y el embedder 9,6 MB.

La relevancia actual radica en su enfoque de inferencia local con modelos ligeros (aptos para Core ML y WebAssembly) y su licencia source-available, que permite inspeccionar el código pero impone restricciones específicas para uso comercial. El modelo se publicó en noviembre de 2026 y se actualizó en diciembre del mismo año.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de extracción de características de imagen; detector de rostros + embedder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | desert-ant-labs-source-available (licencia "other" con enlace a https://license.desertant.com/) |
| Formato de pesos | no disponible (artefactos del SDK: detector de 7,6 MB y embedder de 9,6 MB; Core ML en Apple, Ant Kernels en WebAssembly para navegador, binarios nativos para Node) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de red neuronal, capas, función de pérdida ni datos de entrenamiento). Lo que sí se documenta es su descomposición en dos componentes: un detector de rostros (`FaceDetector`) que localiza los rostros y cinco puntos de referencia faciales (landmarks), y un embedder que produce el faceprint de 128 dimensiones. El detector puede usarse de forma independiente (7,6 MB) para tareas de recorte, desenfoque o conteo de rostros, mientras que el embedder (9,6 MB) añade la capacidad de generar faceprints para comparación.

El SDK aplica un preprocesado consistente entre plataformas: decodifica las imágenes respetando la orientación EXIF, ignora el canal alfa (un píxel transparente cuenta como el color subyacente, siguiendo la convención de Pillow), reduce imágenes de más de 2^25 píxeles (33,5 millones) manteniendo la relación de aspecto y detecta rostros girados lateralmente o invertidos, cuyos faceprints coinciden con los de los mismos rostros en posición vertical. No se han publicado datos sobre el conjunto de entrenamiento, el número de tokens o imágenes procesadas, ni sobre técnicas de ajuste como RLHF o DPO (no aplicables a un modelo de visión de este tipo).

## Capacidades

- Detección de rostros en imágenes, con caja delimitadora normalizada (0 a 1, origen arriba a la izquierda) y cinco landmarks faciales.
- Generación de faceprints de 128 dimensiones (512 bytes) para cada rostro detectado.
- Emparejamiento de rostros: determinar si dos rostros pertenecen a la misma persona comparando faceprints.
- Búsqueda de una persona en una biblioteca fotográfica a partir de una selfie.
- Agrupación automática de una biblioteca de fotos por personas (`FaceLibrary`), con gestión de nombres, confirmaciones, rechazos, fusiones y sugerencias.
- Detección robusta a rotaciones: reconoce rostros girados lateralmente o invertidos y produce faceprints compatibles con los de la misma cara en vertical.
- Procesamiento on-device sin envío de datos a la nube.
- Cancelación de tareas en curso mediante `CancellationError`.
- Soporte multiplataforma: iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador (WebAssembly) y Node (binarios nativos para linux-x64, linux-arm64 y darwin-arm64).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Organización automática de bibliotecas fotográficas personales: `FaceLibrary` agrupa los faceprints en personas y permite nombrarlas, fusionar grupos duplicados y sugerir coincidencias, todo sin conexión y sin subir fotos a servidores.
- Búsqueda de una persona concreta en un archivo fotográfico: a partir de una selfie se genera su faceprint y se compara contra los faceprints almacenados para localizar todas las fotos en las que aparece.
- Aplicaciones de galería con privacidad reforzada: al ejecutarse en dispositivo (Core ML en Apple, WebAssembly en navegador), ninguna imagen abandona el terminal, lo que facilita el cumplimiento de normativas de protección de datos.
- Recorte, desenfoque o conteo de rostros: usando solo `FaceDetector` (7,6 MB) se pueden localizar caras para anonimizar fotos antes de compartirlas o contar personas en una escena.
- Verificación de identidad en flujos de incorporación (onboarding): comparar el faceprint de una foto de documento con el de una selfie para confirmar que corresponden a la misma persona, con procesamiento local.
- Moderación de contenido en plataformas: detectar y agrupar rostros en imágenes subidas por usuarios para aplicar políticas de privacidad o detectar reincidencias, sin coste de infraestructura en la nube.
- Aplicaciones de álbumes familiares en Android, iOS o web: integración mediante los SDK de Kotlin, Swift o JavaScript, con almacenamiento de faceprints en formato JSON o binario (512 bytes por rostro) para reconstruir la biblioteca sin volver a ejecutar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Los artefactos son muy ligeros (detector de 7,6 MB y embedder de 9,6 MB), por lo que la inferencia puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; el modelo está orientado a ejecución on-device (CPU, Neural Engine en Apple, WebAssembly en navegador) y no requiere GPU de datacenter.
- Cabe en cualquier dispositivo consumer: móviles iOS y Android, ordenadores de sobremesa y portátiles, navegadores y entornos Node.
- Opciones de despliegue: SDK desert-ant-core 7.0.0+ con paquetes para Swift (Swift Package Manager), Kotlin (Maven/BOM `ai.desertant:bom:7.0.0`), JavaScript (`@desert-ant-labs/face` para navegador y `/native` para Node en linux-x64, linux-arm64 y darwin-arm64). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia de categoría, existirían soluciones de reconocimiento facial on-device de otros proveedores, pero no se dispone de especificaciones verificables para establecer una comparativa rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| desert-ant-labs/face | no disponible | no aplica | source-available | Hugging Face + SDK multiplataforma |
| Alternativas de reconocimiento facial on-device | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia source-available: el uso comercial está sujeto a los términos de https://license.desertant.com/, que deben revisarse antes de integrar el modelo en productos comerciales.
- No se documentan sesgos conocidos del modelo (por ejemplo, precisión diferencial según etnia, edad o género), pero al tratarse de un sistema biométrico de reconocimiento facial estos riesgos deben evaluarse en producción.
- Riesgo de falsos positivos y falsos negativos en el emparejamiento de rostros: el SDK ofrece mecanismos de confirmación y rechazo manual (`confirm`, `reject`, `merge`), lo que sugiere que la agrupación automática no es perfecta y requiere supervisión del usuario.
- Limitaciones de contexto: no aplica en el sentido de ventana de texto, pero las imágenes de más de 2^25 píxeles se reducen durante la decodificación, lo que puede afectar a la detección de rostros muy pequeños en imágenes de alta resolución.
- El canal alfa se ignora en el preprocesado; en Android, un `Bitmap` premultiplicado pierde el color subyacente a los píxeles transparentes, lo que puede alterar el resultado si no se decodifica con `inPremultiplied = false`.
- Restricciones de privacidad y cumplimiento: aunque el procesamiento es local, el uso de reconocimiento facial biométrico puede estar regulado (RGPD, normativas locales sobre biometría) y requiere base legal y consentimiento.
- La model card indica que el contenido del README se genera desde el repositorio `Desert-Ant-Labs/desert-ant-core`; los cambios en la documentación de Hugging Face se sobrescriben, por lo que conviene consultar la fuente original.
- No se dispone de información sobre el rendimiento en condiciones de iluminación adversa, oclusiones parciales o rostros de perfil extremo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/face
- Pesos v1.1.0: https://huggingface.co/desert-ant-labs/face/tree/v1.1.0
- Demo: https://desertant.com/models/face/
- Licencia: https://license.desertant.com/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Documentación fuente de la model card: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/face.md
