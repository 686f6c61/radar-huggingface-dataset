# desert-ant-labs/face

## Resumen

Face es un modelo de extraccion de caracteristicas de imagen desarrollado por desert-ant-labs, disenado especificamente para reconocimiento y emparejamiento de rostros en dispositivo (on-device). Convierte cada rostro detectado en una imagen en un "faceprint": un vector de 128 numeros que apunta en la misma direccion para la misma persona, lo que permite comparar identidades sin necesidad de ejecutar el modelo en cada comparacion.

El modelo se distribuye como un SDK multiplataforma (iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node) con pesos de aproximadamente 0,1 GB en el repositorio. Se compone de dos piezas: un detector de rostros de 7,6 MB (FaceDetector) y un embedder de 9,6 MB (Face), que juntos permiten localizar rostros, agrupar una fototeca por personas y buscar a alguien a partir de una selfie, todo sin que ningun rostro salga del dispositivo.

Su relevancia actual radica en el enfoque de privacidad: el emparejamiento se realiza comparando faceprints almacenados localmente, no mediante inferencia remota. La libreria incluye gestion de identidades (nombrar, confirmar, rechazar, fusionar personas) y funciona en todos los sistemas operativos principales, incluyendo navegador via WebAssembly.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de extraccion de caracteristicas de imagen; detector + embedder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos empaquetados para Core ML, Ant Kernels/WebAssembly y binarios nativos) |
| Idiomas soportados | no aplica (modelo de imagen; no hay datos de idiomas) |
| Licencia | desert-ant-labs-source-available (enlace: https://license.desertant.com/) |
| Formato de pesos | no disponible (repositorio de 0,1 GB; builds especificos por plataforma: Core ML, WebAssembly, binarios nativos linux-x64, linux-arm64 y darwin-arm64) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de la red (tipo de backbone, capas, funcion de perdida) ni los datos de entrenamiento. Lo que si se documenta es el diseno funcional: el sistema se divide en dos modulos. FaceDetector localiza rostros y cinco puntos de referencia facial con un modelo de 7,6 MB; Face anade el embedder de 9,6 MB que genera el faceprint de 128 dimensiones (512 bytes en formato `.data`). El detector puede usarse de forma independiente para recortar, difuminar o contar rostros sin descargar el embedder.

El pipeline incluye preprocesado comun en todos los SDK para garantizar que una imagen llega al modelo como los mismos bytes en cada plataforma: decodificacion respetando la orientacion EXIF, tratamiento del canal alfa (el pixel transparente cuenta como el color subyacente, igual que en Pillow) y reduccion de imagenes de mas de 2^25 pixeles (33,5 millones, como 8192 x 4096) manteniendo la relacion de aspecto. El modelo tambien detecta rostros girados lateralmente o invertidos, y sus faceprints coinciden con los de los mismos rostros en posicion vertical. No se documenta el uso de RLHF, DPO ni tecnicas de entrenamiento especificas.

## Capacidades

- Deteccion de rostros en imagenes con cajas delimitadoras normalizadas (0 a 1, origen arriba a la izquierda).
- Extraccion de cinco puntos de referencia faciales (landmarks) por rostro.
- Generacion de faceprints de 128 dimensiones comparables por similitud vectorial.
- Emparejamiento de rostros: determinar si dos caras pertenecen a la misma persona.
- Agrupacion automatica de una fototeca en personas (`FaceLibrary`).
- Busqueda de una persona en una libreria a partir de una selfie.
- Gestion de identidades: nombrar personas, confirmar o rechazar asignaciones, fusionar personas, crear personas nuevas y obtener sugerencias.
- Deteccion de rostros girados o invertidos dentro de la foto.
- Cancelacion de tareas en curso (`CancellationError` en Swift).
- Funcionamiento sin conexion y sin salida de datos del dispositivo.
- Soporte multiplataforma: iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador (WebAssembly) y Node.
- En Android, decodificacion con `inPremultiplied = false` para conservar el color bajo pixeles transparentes.

## Casos de uso

- Organizacion de fototecas personales: agrupar miles de fotos por persona con `FaceLibrary` y asignar nombres manualmente; las sugerencias del modelo aceleran el etiquetado sin enviar imagenes a la nube.
- Busqueda de una persona a partir de una selfie: el usuario toma una foto y el sistema compara su faceprint contra los almacenados localmente para localizar todas las apariciones de esa persona en el dispositivo.
- Edicion de fotos con difuminado de terceros: usar solo `FaceDetector` (7,6 MB) para localizar rostros y aplicar desenfoque al publicar una imagen, sin necesidad de descargar el embedder.
- Control de acceso o verificacion local en aplicaciones moviles: comparar el faceprint de un rostro en tiempo real contra uno enrolado previamente, con la inferencia y la comparacion enteramente en el dispositivo.
- Aplicaciones de galerias o gestores de medios: integrar la agrupacion de personas como funcionalidad nativa en apps de Android, iOS o escritorio, reutilizando los faceprints guardados en SQLite o JSON.
- Procesado por lotes en servidor o escritorio (Linux, Windows, Node): analizar archivos de video o directorios de fotos con los binarios nativos, sin dependencia de un servicio externo.
- Aplicaciones web de privacidad: ejecutar el emparejamiento en el navegador mediante el build WebAssembly, evitando el envio de imagenes a un backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; los pesos ocupan aproximadamente 0,1 GB en repositorio y los modulos individuales pesan 7,6 MB (detector) y 9,6 MB (embedder), lo que sugiere requisitos muy bajos, pero no hay cifras oficiales de memoria en ejecucion.
- GPU recomendadas: no disponible. El modelo se disena para ejecucion on-device en CPU y aceleradores locales (Core ML en Apple, Ant Kernels en WebAssembly, binarios nativos), no se documenta uso de GPU dedicada.
- Cabida en GPU consumer: no disponible; el enfoque es on-device, no de servidor con GPU.
- Opciones de despliegue: SDKs oficiales para Swift (paquete desert-ant-core 7.1.1), Kotlin (`ai.desertant:face`, BOM 7.1.1), JavaScript (`@desert-ant-labs/face`, con subruta `/native` para Node en linux-x64, linux-arm64 y darwin-arm64) y build WebAssembly para navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo que permitan una comparativa cuantitativa. La informacion disponible no incluye modelos comparables evaluados con las mismas metricas.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero al tratarse de un modelo de reconocimiento facial debe asumirse el riesgo habitual de disparidad entre grupos demograficos; no hay datos disponibles para cuantificarlo.
- Riesgo de falsos positivos y falsos negativos en el emparejamiento: la model card no publica umbrales ni tasas de error recomendadas.
- El modelo esta orientado a imagenes; no procesa texto y no hay datos sobre el comportamiento con rostros parcialmente ocluidos, ninos o imagenes de muy baja calidad.
- La licencia es "desert-ant-labs-source-available", no open source estandar; las condiciones de uso comercial deben consultarse en https://license.desertant.com/ antes de integrarlo en produccion.
- En Android, si se decodifica con premultiplicacion, el color bajo pixeles transparentes se pierde y puede alterar el resultado; la propia documentacion indica usar `inPremultiplied = false`.
- Las imagenes de mas de 2^25 pixeles se reducen al decodificar, lo que puede afectar a rostros muy pequenos en imagenes de muy alta resolucion.
- La documentacion indica que la model card se genera desde `docs/models/face.md` en el repositorio desert-ant-core y que los cambios directos en Hugging Face se sobrescriben; conviene consultar el repositorio como fuente canonica.
- No hay datos publicados de idiomas, benchmarks ni cuantizacion; cualquier decision de produccion debe validarse con pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/face
- Pesos v1.1.0: https://huggingface.co/desert-ant-labs/face/tree/v1.1.0
- Demo: https://desertant.com/models/face/
- Licencia: https://license.desertant.com/
- Repositorio SDK (desert-ant-core): https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
