# desert-ant-labs/face

## Resumen

Face es un modelo de extraccion de caracteristicas faciales (face recognition y face matching) desarrollado por Desert Ant Labs, disenado para ejecutarse integramente en el dispositivo (on-device). Su funcion principal es localizar rostros en una imagen y generar para cada uno un "faceprint": un vector de 128 numeros (embedding de 512 bytes) que apunta en la misma direccion para la misma persona, permitiendo comparar identidades sin enviar datos biometricos a la nube.

El modelo se distribuye como parte del SDK desert-ant-core (version 7.0.1) con soporte para iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.js. La arquitectura combina un detector facial (`FaceDetector`, 7,6 MB) con cinco puntos de referencia y un embedder (`Face`, 9,6 MB) que produce los faceprints. El repositorio en Hugging Face ocupa 0,1 GB y la version de pesos disponible es v1.1.0.

Es relevante porque resuelve un problema concreto de privacidad: la agrupacion de bibliotecas fotograficas por persona, la busqueda de una persona a partir de una selfie y la verificacion de identidad se realizan localmente, sin salida de datos biometricos del dispositivo. La licencia es source-available bajo terminos propios de Desert Ant Labs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de extraccion de caracteristicas faciales con detector + embedder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, independiente del idioma) |
| Licencia | desert-ant-labs-source-available (licencia propia, enlace: https://license.desertant.com/) |
| Formato de pesos | no disponible (distribucion via SDK desert-ant-core; compilado para Core ML y Ant Kernels en WebAssembly) |

Datos adicionales: dimension del embedding = 128 numeros (512 bytes por faceprint); tamano del detector = 7,6 MB; tamano del embedder = 9,6 MB; tamano del repositorio = 0,1 GB; version de pesos = v1.1.0; pipeline en Hugging Face = image-feature-extraction.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna (tipo de red, capas, backbone) ni los datos de entrenamiento (numero de imagenes, composicion del dataset, tecnicas de aumento o funciones de perdida). Lo que si se documenta es la division funcional en dos componentes: `FaceDetector`, que localiza rostros y sus cinco landmarks sin generar faceprints, y el embedder `Face`, que anade la generacion del vector de 128 dimensiones. `Eye` comparte los mismos archivos, de modo que una aplicacion que use ambos descarga cada fichero una sola vez.

El pipeline de inferencia incluye detalles tecnicos relevantes: el SDK decodifica imagenes respetando la orientacion EXIF, detecta rostros girados lateralmente o invertidos y produce faceprints que coinciden con los de esos mismos rostros en posicion vertical. La transparencia (canal alfa) se ignora y se usa el color subyacente, con el mismo criterio que Pillow. Las imagenes de mas de 2^25 pixeles (33,5 millones, como 8192 x 4096) se reducen a ese limite manteniendo la relacion de aspecto. En Android se recomienda decodificar con `inPremultiplied = false`. La cancelacion de la tarea en curso detiene el analisis y lanza `CancellationError`. No se documenta si hubo RLHF/DPO ni innovaciones como decodificacion especulativa, al no tratarse de un modelo generativo de texto.

## Capacidades

- Deteccion de rostros en imagenes con caja delimitadora normalizada (0...1, origen arriba a la izquierda) y cinco landmarks.
- Generacion de faceprints: embeddings de 128 numeros (512 bytes) comparables entre si para determinar si dos rostros son la misma persona.
- Agrupacion de una biblioteca fotografica en personas (`FaceLibrary`), con nombres y correcciones del usuario.
- Busqueda de una persona en una biblioteca a partir de una selfie o de un faceprint almacenado.
- Comparacion y consulta sin el modelo: la biblioteca y las comparaciones se ejecutan una vez generados los faceprints.
- Gestion de identidades: nombrar personas, confirmar (`confirm`), rechazar (`reject`), fusionar personas (`merge`), crear una persona nueva (`newPerson`) y obtener sugerencias (`suggestions`).
- Deteccion de rostros girados o invertidos con faceprints equivalentes a los de la version en vertical.
- Ejecucion multiplataforma: iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador (WebAssembly) y Node.js (precompilado para linux-x64, linux-arm64 y darwin-arm64).
- Procesamiento local: ningun rostro sale del dispositivo.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling ni capacidades multilingues al no ser un modelo de lenguaje.

## Casos de uso

- Agrupacion automatica de bibliotecas fotograficas: `FaceLibrary` recibe los faceprints de cada foto y agrupa las caras en personas, permitiendo mostrar las personas prominentes o todas y aplicar nombres y correcciones del usuario. Es adecuado porque la comparacion se ejecuta sin el modelo y no requiere red.
- Busqueda de una persona a partir de una selfie: con los faceprints almacenados, `library.person(for: newFace.faceprint)` devuelve la persona coincidente o `nil` si es alguien nuevo, sin subir la selfie a ningun servidor.
- Verificacion de identidad en aplicaciones de acceso: comparar el faceprint de una captura en vivo con el almacenado para aceptar o rechazar el acceso, manteniendo los datos biometricos en el dispositivo.
- Etiquetado asistido en aplicaciones de gestion fotografica: `suggestions(for:)` propone que un rostro nuevo pertenece a una persona existente y el usuario confirma o rechaza, reduciendo el trabajo manual de etiquetado.
- Deteccion de rostros para censura o recuento: `FaceDetector` localiza rostros y landmarks (descarga de 7,6 MB) para recortar, difuminar o contar caras sin necesidad de generar faceprints.
- Analisis de video para localizar a una persona: el modelo procesa fotogramas sucesivos y compara los faceprints contra una biblioteca, permitiendo encontrar a una persona a lo largo de un video en local.
- Aplicaciones multiplataforma con un unico pipeline: el SDK lee los pixeles de forma identica en todas las plataformas, de modo que una app iOS/Android/web obtiene los mismos bytes de entrada al modelo y resultados consistentes.
- Procesamiento de imagenes grandes en dispositivos con memoria limitada: el limite de 2^25 pixeles al decodificar evita que un fichero enorme consuma su tamano completo en memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explicita; los componentes descargados son pequenos (detector de 7,6 MB y embedder de 9,6 MB), lo que sugiere requisitos muy bajos compatibles con dispositivos moviles.
- GPU recomendadas: no disponible. El modelo esta orientado a ejecucion en dispositivo (Core ML en Apple, Ant Kernels en WebAssembly en navegador), no a GPU de servidor.
- Compatibilidad con GPU de consumo: no disponible como dato explicito, pero el diseno on-device para iOS, Android y navegador indica que funciona en hardware de movil y portatil sin GPU dedicada.
- Opciones de despliegue: SDK desert-ant-core 7.0.1 con paquetes Swift (`.package`), Kotlin (`ai.desertant:face`), JavaScript (`@desert-ant-labs/face`, con subruta `/native` para Node en linux-x64, linux-arm64 y darwin-arm64). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles. Se documenta que la cancelacion de la tarea detiene el analisis y que las imagenes de mas de 2^25 pixeles se reducen al decodificar para acotar el uso de memoria.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia cualitativa, el modelo se posiciona en la categoria de reconocimiento facial on-device con embeddings de 128 dimensiones, pero no se aportan cifras que permitan compararlo con alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| desert-ant-labs/face | no disponible | no aplica | no disponible | source-available (Desert Ant Labs) | Hugging Face + SDK multiplataforma |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo; al ser un sistema biometrico, existe riesgo de disparidad de rendimiento entre demografias que no se cuantifica en la informacion disponible.
- Riesgo de falsos positivos y falsos negativos en la comparacion de faceprints: la model card recomienda confirmar, rechazar y fusionar manualmente, lo que implica que la agrupacion automatica no es infalible.
- Los faceprints son datos biometricos: aunque no salen del dispositivo, su almacenamiento exige cumplir la normativa aplicable (RGPD y similares) y proteger los 512 bytes por rostro.
- La licencia `desert-ant-labs-source-available` es propia y no equivale a una licencia open source estandar; el uso comercial y la redistribucion estan sujetos a los terminos de https://license.desertant.com/, que deben revisarse antes de produccion.
- Limitaciones de contexto o idioma: no aplica al no ser un modelo de texto; no se documenta el numero maximo de rostros por imagen ni el rendimiento con rostros ocluidos, de perfil extremo o de baja resolucion.
- En Android, decodificar con `inPremultiplied = true` elimina el color bajo pixeles transparentes y puede alterar la entrada al modelo; se recomienda `inPremultiplied = false`.
- Las imagenes de mas de 2^25 pixeles se reducen, lo que puede degradar la deteccion de rostros pequenos en imagenes de muy alta resolucion.
- En Node.js es necesario importar la subruta `/native` para inferencia; la importacion por defecto es la build de navegador sobre WebAssembly.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/face
- Pesos v1.1.0: https://huggingface.co/desert-ant-labs/face/tree/v1.1.0
- Demo: https://desertant.com/models/face/
- Licencia: https://license.desertant.com/
- Repositorio SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
