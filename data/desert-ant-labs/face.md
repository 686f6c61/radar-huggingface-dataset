# desert-ant-labs/face

## Resumen

Face es un modelo de extraccion de caracteristicas de imagen (image-feature-extraction) orientado a reconocimiento y emparejamiento facial en dispositivo, desarrollado por Desert-Ant-Labs. Su funcion es detectar rostros en fotografias y generar para cada uno un "faceprint" de 128 numeros (512 bytes) que apunta en la misma direccion para la misma persona, lo que permite comparar rostros, buscar a una persona en una biblioteca de fotos a partir de una selfie y agrupar una fototeca por personas sin necesidad de ejecutar el modelo en cada comparacion.

El modelo se distribuye como parte de un SDK multiplataforma (Swift, Kotlin y JavaScript/TypeScript) con soporte para iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node. La propuesta es completamente on-device: ninguna cara sale del dispositivo. El paquete incluye dos componentes: un detector (`FaceDetector`, 7,6 MB) que localiza rostros y cinco puntos de referencia, y un embedder (`Face`, 9,6 MB) que anade los faceprints.

Es relevante ahora porque ofrece una alternativa de codigo fuente disponible (source-available) a APIs de reconocimiento facial en la nube, con pesos ligeros (repo de 0,1 GB), ejecucion en WebAssembly en navegador y en Core ML/nativo en movil, y una biblioteca local (`FaceLibrary`) que gestiona identidades, nombres y correcciones del usuario de forma persistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de extraccion de caracteristicas de imagen; el detector y el embedder son componentes separados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen); no disponible |
| Licencia | desert-ant-labs-source-available (license: other) |
| Formato de pesos | no disponible (pesos version v1.1.0 en el repositorio; incluye artefactos Core ML y kernels WebAssembly segun la documentacion) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna del modelo en la documentacion disponible. Por la descripcion funcional, se trata de un pipeline de dos etapas: un detector de rostros que localiza caras y cinco landmarks, y un embedder que produce un vector de 128 dimensiones por rostro. El embedder esta disenado para que rostros de la misma persona tengan faceprints proximos en el espacio de embeddings, independientemente de la orientacion: la documentacion indica que detecta rostros girados lateralmente o invertidos y que sus faceprints coinciden con los de la misma cara en posicion vertical.

No hay datos disponibles sobre numero de tokens de entrenamiento, composicion del dataset, ni sobre el uso de tecnicas como RLHF o DPO (no aplicables a un modelo de vision). Tampoco se detalla si el entrenamiento uso perdidas contrastivas, triplet loss u otra funcion de similitud. Un detalle tecnico destacable es la normalizacion de lectura de pixeles entre plataformas: todos los SDK leen los pixeles de la misma forma para que una foto llegue al modelo como los mismos bytes en cada plataforma, ignorando el canal alfa, y las imagenes de mas de 2^25 pixeles (33,5 millones, como 8192 x 4096) se reducen manteniendo la relacion de aspecto.

## Capacidades

- Deteccion de rostros en imagenes con caja delimitadora en coordenadas normalizadas 0...1 (origen arriba a la izquierda).
- Deteccion de cinco landmarks faciales mediante `FaceDetector`.
- Generacion de faceprints de 128 numeros (512 bytes) por rostro mediante el embedder.
- Emparejamiento facial: determinar si dos rostros pertenecen a la misma persona comparando faceprints.
- Busqueda de una persona en una biblioteca de fotos a partir de una selfie.
- Agrupacion automatica de una fototeca por personas (`FaceLibrary`), con nombres, confirmaciones, rechazos, fusiones y sugerencias.
- Deteccion de rostros girados lateralmente o invertidos, con faceprints consistentes con la orientacion vertical.
- Lectura correcta de orientacion EXIF en la decodificacion de archivos y `Data`.
- Cancelacion de tareas de analisis mediante `CancellationError`.
- Ejecucion multiplataforma: iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador (WebAssembly) y Node (linux-x64, linux-arm64, darwin-arm64).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling ni capacidades multilingues: es un modelo exclusivamente de vision.

## Casos de uso

- Organizacion automatica de fototecas personales: `FaceLibrary` agrupa los faceprints de una biblioteca de fotos en personas y permite nombrarlas, corregir agrupaciones erroneas y fusionar identidades. Las comparaciones se ejecutan sin el modelo, por lo que el coste de re-agrupar tras una correccion es minimo.
- Busqueda de una persona por selfie: dado un faceprint de consulta, el SDK recorre los faceprints almacenados y devuelve la persona coincidente (`library.person(for:)`), lo que permite localizar todas las fotos de alguien sin re-procesar las imagenes.
- Indexado de videos: la documentacion menciona el emparejamiento facial "a traves de un video"; se puede procesar fotograma a fotograma y acumular faceprints en la biblioteca para localizar apariciones de una persona.
- Privacidad en aplicaciones moviles: al ejecutarse en dispositivo con Core ML en Apple y en Android nativo, ninguna imagen ni faceprint necesita salir del telefono, lo que encaja en apps de galeria, notas o mensajeria con requisitos de privacidad estrictos.
- Recorte, desenfoque o conteo de rostros: usando solo `FaceDetector` (7,6 MB) se pueden obtener cajas y landmarks para aplicar desenfoque o censura en editores de imagen y pipelines de publicacion, sin descargar el embedder.
- Aplicaciones web sin backend de vision: la build de navegador con kernels WebAssembly permite ejecutar deteccion y emparejamiento en el cliente, util en herramientas de organizacion de fotos que no quieren subir imagenes a un servidor.
- Control de acceso o verificacion local en escritorio: en Linux y Windows se pueden pasar pixeles RGBA decodificados (`ImagePixels`) y comparar el faceprint contra una referencia almacenada, sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,1 GB y los componentes descargables son pequenos (detector de 7,6 MB y embedder de 9,6 MB), lo que sugiere requisitos de memoria muy bajos, pero no se publican cifras de VRAM.
- GPU recomendadas: no disponible. El modelo esta disenado para ejecucion en dispositivo (CPU/GPU/NPU del terminal) y en navegador via WebAssembly, no para servidores con GPU dedicada.
- Cabe en hardware consumer: si, por el tamano de los artefactos (7,6 MB + 9,6 MB) y el enfoque on-device en movil, escritorio y navegador.
- Opciones de despliegue: SDK oficial de Desert-Ant-Labs para Swift (paquete `desert-ant-core` desde 7.0.3), Kotlin (`ai.desertant:face`, BOM 7.0.3) y JavaScript (`@desert-ant-labs/face`, con subruta `/native` para Node en linux-x64, linux-arm64 y darwin-arm64). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia de categoria, existen otros modelos de embeddings faciales de proposito general (por ejemplo, familia ArcFace o modelos de reconocimiento facial de InsightFace), pero no se incluyen en la documentacion datos que permitan una comparacion cuantitativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| desert-ant-labs/face | no disponible | no aplica | no disponible | source-available | Hugging Face + SDK oficial |
| Alternativas de embeddings faciales | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se publican datos de sesgo ni de precision por demografia; el reconocimiento facial es una tecnologia con riesgo conocido de sesgo diferencial por genero, edad y tono de piel, y no hay informacion que permita evaluarlo en este modelo.
- Riesgo de falsos positivos y falsos negativos en el emparejamiento: la documentacion no indica umbrales ni tasas de error (FAR/FRR), por lo que cualquier uso critico requiere validacion propia.
- El modelo no genera texto ni razona; no debe esperarse nada fuera de deteccion y extraccion de embeddings.
- Restricciones de licencia: la licencia es `desert-ant-labs-source-available` (license: other), con enlace a https://license.desertant.com/. No es una licencia open source estandar; es necesario revisar los terminos antes de cualquier uso comercial o redistribucion.
- Dependencia de un SDK propietario y de una version concreta (7.0.3 en los ejemplos); cambios de version o de plataforma pueden afectar a la integracion.
- En Android, para conservar el color bajo pixeles transparentes hay que decodificar con `inPremultiplied = false`; con bitmaps premultiplicados se pierde esa informacion.
- Las imagenes de mas de 2^25 pixeles se reducen al decodificar, lo que puede afectar a la deteccion de rostros pequenos en imagenes de muy alta resolucion.
- La documentacion de la model card esta generada desde un repositorio externo (`desert-ant-core`); los cambios en Hugging Face se sobrescriben.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/face
- Pesos v1.1.0: https://huggingface.co/desert-ant-labs/face/tree/v1.1.0
- Demo: https://desertant.com/models/face/
- Licencia: https://license.desertant.com/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
