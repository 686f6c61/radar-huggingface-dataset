# desert-ant-labs/eye

## Resumen

Eye es un modelo de clasificación de imágenes diseñado para ejecutarse íntegramente en el dispositivo ("on-device"). Lo desarrolla desert-ant-labs y se distribuye en formato LiteRT/TFLite, con soporte para Core ML y despliegue en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node. Su función es etiquetar, puntuar y recortar fotografías: identificar el tipo de imagen (captura de pantalla, recibo, selfi, documento), el contenido (hasta 558 escenas), la calidad técnica (desenfoque, ojos cerrados, inclinación) y la presencia de personas, mascotas y rostros, todo con confidencias calibradas.

El modelo resuelve un problema concreto de las aplicaciones que gestionan fotolibrerías: clasificar y filtrar imágenes localmente, sin enviar datos a la nube, con latencia baja y sin coste de inferencia por servidor. Cada etiqueta incluye una confianza entre 0 y 1 calibrada de forma que los mismos umbrales (0,5 recomendado y 0,9 estricto) funcionan para todas las etiquetas, lo que simplifica la lógica de filtrado en producción.

El repositorio ocupa 0,2 GB y el modelo está en estado beta. No se especifican en la información disponible la arquitectura interna, el número de parámetros ni la longitud de contexto (no aplica al ser un modelo de visión). Es relevante ahora porque ofrece una alternativa de análisis fotográfico local, multiplataforma y con API unificada en Swift, Kotlin y JavaScript, orientada a aplicaciones móviles y de escritorio que necesitan privacidad y funcionamiento sin conexión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de visión para clasificación de imágenes, empaquetado en LiteRT/TFLite) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantización | no disponible (formato LiteRT/TFLite; el SDK selecciona aceleración WebGPU o WebAssembly en navegador) |
| Idiomas soportados | no disponible (las etiquetas de salida están en inglés en la API) |
| Licencia | desert-ant-labs-source-available (licencia de código disponible para fuente, con enlace a license.desertant.com) |
| Formato de pesos | LiteRT/TFLite; soporte Core ML; pesos publicados en la etiqueta v1.1.0 |
| Plataformas | iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador, Node |
| Tamaño del repositorio | 0,2 GB |
| Pipeline | image-classification |
| Estado | beta |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo (tipo de red, número de capas, mecanismo de atención o diseño de la cabeza de clasificación). El modelo se distribuye en formato LiteRT/TFLite, lo que indica una orientación a inferencia eficiente en dispositivos con recursos limitados, y cuenta con soporte para Core ML en el ecosistema Apple. El SDK que lo acompaña decodifica archivos y datos respetando la orientación EXIF, mantiene la resolución completa de píxeles en `UIImage` y permite cancelar el análisis mediante `CancellationError`, lo que sugiere un diseño pensado para integrarse en flujos de trabajo asíncronos de aplicaciones móviles.

Tampoco se detallan los datos de entrenamiento: no se indica el número de imágenes, la composición del dataset, si hubo ajuste fino con preferencias humanas ni técnicas de aumento de datos. La información disponible se limita a las capacidades de salida: 558 escenas, etiquetas de tipo de foto, calidad, personas, rostros y contenido sensible, con confianzas calibradas. La calibración de confidencias es la innovación técnica más destacable documentada: permite usar umbrales idénticos (0,5 y 0,9) en todas las etiquetas, lo que reduce la necesidad de ajustar umbrales por clase en producción.

## Capacidades

- Clasificación del tipo de foto: `photo`, `selfie`, `screenshot`, `photo_of_screen`, `receipt`, `document`, `id_card`, `whiteboard`, `map`, `chart_or_slide`, `meme_or_graphic`, `illustration_or_art`, entre otras, más la etiqueta `reference` para capturas tomadas para recordar algo.
- Detección de escenas: hasta 558 escenas distintas (por ejemplo `beach`, `dog`), con confianza calibrada.
- Evaluación de calidad: `sharp`, `blurry` (marco blando sin sujeto nítido), `bokeh` (sujeto nítido sobre fondo suave), `peak_moment`, `rotated`.
- Análisis de personas: `people`, `group_shot` (tres o más rostros), `portrait` (un rostro principal), `smiling`, `eyes_closed`, `everyone_smiling`, `everyone_looking`, `candid`.
- Análisis de rostros individuales: `eyes_closed`, `smiling`, `looking_at_camera`, `looking_away`, `happy`, `surprised`, accesibles por cada objeto `Face`.
- Detección de contenido sensible: etiqueta `sensitive` (agrupa varias categorías) con umbral estricto recomendado para acciones automáticas.
- Puntuación estética: `scores.aesthetic` (por ejemplo 0,81 indica que la foto es mejor que el 81 % de las fotos).
- Selección de recorte: `bestCrop(aspect:)` devuelve el mejor recorte para una relación de aspecto dada, en coordenadas normalizadas 0–1.
- Detección de rotación: `rotation` indica el giro necesario para enderezar la imagen.
- Agrupación de duplicados: `Eye.duplicates(in:dates:)` devuelve grupos de índices ordenados, con el mejor primero; `Eye.best(of:)` selecciona la mejor toma de una ráfaga.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de texto; es un modelo exclusivamente de visión.

## Casos de uso

- Gestión automática de fotolibrerías: la aplicación analiza cada foto localmente y agrupa duplicados y ráfagas con `Eye.duplicates` y `Eye.best`, permitiendo al usuario conservar la mejor toma sin subir imágenes a la nube; encaja por su ejecución on-device y su API de agrupación.
- Archivado de capturas y documentos: filtrar con `has(.screenshot)`, `has(.receipt)` o `has(.document)` para mover recibos, capturas y documentos a carpetas o flujos de digitalización, aprovechando la clasificación de tipo de foto con confianza calibrada.
- Curación de contenido sensible: usar `has(.sensitive, .strict)` con el umbral 0,9 antes de ocultar o eliminar contenido automáticamente, ya que el propio modelo recomienda el umbral estricto para acciones que actúan sin preguntar.
- Selección de miniaturas y recortes: generar miniaturas cuadradas o con relación de aspecto fija mediante `bestCrop(aspect: 1)`, útil en galerías, redes sociales o catálogos de producto donde se necesita un encuadre consistente.
- Control de calidad en captura: detectar `blurry`, `eyes_closed` o `rotated` en el momento de la captura para pedir al usuario que repita la foto, mejorando la tasa de imágenes utilizables en aplicaciones de documentación o retrato.
- Búsqueda y filtrado por contenido: indexar localmente las etiquetas de escena (558 escenas) y de personas (`group_shot`, `portrait`, `smiling`) para ofrecer búsqueda semántica en la galería sin conexión.
- Aplicaciones de privacidad y cumplimiento: procesar fotos en el dispositivo en iOS, Android o escritorio para evitar el envío de datos personales a servidores, con soporte de WebGPU o WebAssembly en navegador según disponibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 0,2 GB, por lo que el modelo cabe holgadamente en memoria de dispositivos móviles y equipos de escritorio, pero no se detalla el consumo exacto.
- GPU recomendadas: no disponible; el modelo está pensado para ejecución on-device en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño del repositorio (0,2 GB) y el formato LiteRT/TFLite, pero no se confirma en la información disponible.
- Opciones de despliegue: SDK propio con paquetes Swift (`desert-ant-core` desde 6.1.0), Kotlin (`ai.desertant:eye` con BOM 6.1.0) y JavaScript (`@desert-ant-labs/eye` con `@litertjs/core` en navegador y núcleo nativo precompilado en Node). En navegador usa WebGPU si está disponible y WebAssembly en caso contrario, seleccionable con `accelerator: "wasm"` o `"webgpu"`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada; no disponible.

## Limitaciones y advertencias

- El modelo está en estado beta; su API y comportamiento pueden cambiar.
- No se documentan sesgos conocidos ni la composición del dataset de entrenamiento, por lo que no es posible evaluar sesgos demográficos o culturales en las etiquetas de personas, rostros o escenas.
- Riesgo de alucinación: al ser un clasificador de imágenes, el riesgo se traduce en falsos positivos y falsos negativos; las confidencias están calibradas, pero se recomienda el umbral estricto (0,9) para acciones automáticas como ocultar o eliminar.
- Limitaciones de idioma: las etiquetas de la API están en inglés y no se documentan otros idiomas de salida.
- Restricciones de licencia: la licencia es `desert-ant-labs-source-available`, con enlace a license.desertant.com; no se detallan en la información disponible las condiciones exactas para uso comercial, por lo que debe revisarse antes de producción.
- En Linux y Windows es necesario pasar píxeles ya decodificados (`ImagePixels`) en lugar de archivos, lo que añade trabajo de integración.
- En navegador, el rendimiento depende de la disponibilidad de WebGPU; sin ella se usa WebAssembly, con posible menor throughput.
- No se especifican requisitos mínimos de versión de sistema operativo ni de hardware más allá de las plataformas listadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/eye
- Pesos v1.1.0: https://huggingface.co/desert-ant-labs/eye/tree/v1.1.0
- Demo: https://desertant.com/models/eye/
- Licencia: https://license.desertant.com/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Documentación fuente del modelo: https://github.com/Desert-Ant-Labs/desert-ant-core (docs/models/eye.md)
