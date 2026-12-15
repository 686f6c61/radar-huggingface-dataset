# desert-ant-labs/eye

## Resumen

Eye es un modelo de clasificación de imágenes desarrollado por Desert Ant Labs, orientado a la comprensión fotográfica en dispositivo (on-device). No es un modelo generativo ni un VLM conversacional: es un clasificador multitarea que etiqueta, puntúa y recorta fotografías, cubriendo escenas (558 categorías), calidad técnica, análisis facial, detección de personas y mascotas, y sensibilidad de contenido. Su relevancia radica en que resuelve tareas de indexado y filtrado fotográfico local sin enviar imágenes a la nube, con pesos de apenas 0,3 GB y despliegue nativo en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.

El modelo se distribuye a través de SDKs propios (Swift, Kotlin, JavaScript) y se ejecuta con LiteRT en Android y Core ML en plataformas Apple, además de kernels WebAssembly en navegador. Cada etiqueta lleva una confianza calibrada de 0 a 1 con dos umbrales recomendados: 0,5 para filtrado general y 0,9 para acciones automáticas de alta precisión como ocultar o eliminar. El proyecto está en estado beta y su licencia es source-available, no open source plena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de imágenes multitarea; no se detalla la topología de red) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen; las etiquetas se exponen como identificadores en el SDK) |
| Licencia | desert-ant-labs-source-available (license: other) |
| Formato de pesos | LiteRT / Core ML (repo de 0,3 GB; pesos v1.2.0 en Hugging Face) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo: no se especifica si emplea un backbone tipo CNN, ViT o híbrido, ni el número de parámetros. Lo que sí se documenta es el pipeline de inferencia: el SDK decodifica las imágenes respetando la orientación EXIF, normaliza el acceso a píxeles de forma idéntica en todas las plataformas e ignora el canal alfa (un píxel transparente cuenta como el color subyacente, igual que Pillow en los pipelines que generaron los resultados del modelo). Las imágenes de más de 2^25 píxeles (33,5 millones, como 8192 x 4096) se reducen a ese límite manteniendo el ratio de aspecto.

No hay datos públicos sobre el conjunto de entrenamiento, el número de imágenes, la composición del dataset ni si se aplicaron técnicas de calibración específicas más allá de la calibración de confianzas por etiqueta. El modelo expone 558 categorías de escena y grupos de etiquetas para tipo de foto, calidad, personas, mascotas y sensibilidad. La versión documentada es v1.2.0.

## Capacidades

- Clasificación de escenas: 558 categorías de escena con confianza calibrada por etiqueta.
- Tipo de foto: `photo`, `selfie`, `screenshot`, `photo_of_screen`, `receipt`, `document`, `id_card`, `whiteboard`, `map`, `chart_or_slide`, `meme_or_graphic`, `illustration_or_art`, `shopping_reference`, `medical_reference`, `repair_reference`, `other` y `reference`.
- Evaluación de calidad y conservación: `keeper`, `forgettable`, `accidental`, `technical_flaw`, `unusable`, `bad_framing`, `bad_lighting`, `test_or_duplicate_shot`, `reference_photo`, `low_content`, `sharp`, `blurry`.
- Análisis facial: detección de caras y atributos como `eyesClosed`.
- Detección de personas y mascotas: etiquetas como `dog`, `people`, `smiling`, `group shot`, `portrait`.
- Puntuación estética: `scores.aesthetic` expresado como percentil (por ejemplo, 0,81 significa mejor que el 81 % de las fotos).
- Recorte inteligente: `bestCrop(aspect:)` devuelve la mejor región de recorte en coordenadas normalizadas 0 a 1.
- Detección de rotación: `rotation` indica el giro necesario para enderezar la imagen.
- Agrupación de duplicados y selección de la mejor toma de una ráfaga (`Eye.duplicates`, `Eye.best`).
- Detección de contenido sensible con umbral estricto (`has(.sensitive, .strict)`).
- Ejecución on-device multiplataforma: iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.

## Casos de uso

- Organización automática de galerías fotográficas: el modelo etiqueta cada foto con tipo, escena, calidad y personas, permitiendo filtrar por `has(.screenshot)`, `has(.receipt)` o `has(.beach)` sin subir imágenes a servidores. Es adecuado porque la inferencia ocurre en el dispositivo con un peso de 0,3 GB.
- Limpieza de bibliotecas: con las etiquetas `blurry`, `accidental`, `test_or_duplicate_shot` y `low_content` se pueden marcar fotos descartables, usando el umbral estricto de 0,9 para acciones automáticas de borrado.
- Selección de la mejor foto de una ráfaga: `Eye.best(of:)` y la puntuación estética permiten elegir la toma superior de una secuencia sin intervención del usuario.
- Moderación de contenido sensible en apps de mensajería o redes: `has(.sensitive, .strict)` con umbral 0,9 sirve para ocultar contenido antes de mostrarlo, con alta precisión para no bloquear fotos legítimas.
- Generación de miniaturas y recortes: `bestCrop(aspect: 1)` produce recortes cuadrados o de otros ratios para avatares y tarjetas, evitando recortes centrados que corten sujetos.
- Indexado de documentos y recibos: las etiquetas `receipt`, `document`, `id_card`, `whiteboard` y `chart_or_slide` permiten clasificar capturas de referencia y archivarlas automáticamente.
- Detección de orientación en pipelines de preprocesado: `rotation` corrige fotos giradas antes de pasarlas a otros modelos o de mostrarlas en la interfaz.
- Aplicaciones de gestión de mascotas: la etiqueta `dog` combinada con `sharp` permite filtrar fotos de mascotas nítidas para álbumes o búsquedas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repo ocupa 0,3 GB, pero no se detalla el consumo en memoria de inferencia.
- GPU recomendadas: no aplica en el sentido habitual; el modelo está diseñado para ejecución on-device con LiteRT (Android) y Core ML (Apple), y en navegador mediante WebAssembly.
- Cabe en hardware consumer: sí, por diseño. Se ejecuta en dispositivos móviles iOS y Android, y en Node con builds precompilados para linux-x64, linux-arm64 y darwin-arm64.
- Opciones de despliegue: SDKs oficiales de Desert Ant Labs para Swift, Kotlin y JavaScript; en Node se usa el subpath `/native`; en navegador, el build WebAssembly con `createImageBitmap` o `ImageData`.
- Latencia y throughput: no disponibles. El SDK permite cancelar la tarea de análisis, lo que sugiere operaciones asíncronas, pero no se publican cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (clasificación fotográfica on-device con etiquetas calibradas y SDK multiplataforma).

## Limitaciones y advertencias

- Licencia source-available: no es open source plena; el uso comercial está sujeto a los términos de https://license.desertant.com/, que deben revisarse antes de integrar el modelo en producción.
- Estado beta: el propio autor marca el modelo como Beta, por lo que la API y el comportamiento pueden cambiar entre versiones.
- Sin datos de entrenamiento ni arquitectura: no se puede evaluar sesgos de dataset ni reproducibilidad.
- Riesgo de falsos positivos en contenido sensible: aunque el umbral 0,9 está pensado para alta precisión, cualquier acción automática de ocultado o borrado debe validarse en el dominio concreto.
- Confianza calibrada pero no auditada externamente: no hay benchmarks públicos que respalden las cifras de calibración.
- Límite de resolución: imágenes de más de 33,5 millones de píxeles se reducen al decodificar, lo que puede perder detalle en fotos de muy alta resolución.
- Canal alfa ignorado: los píxeles transparentes se tratan como el color subyacente, lo que puede afectar a imágenes con transparencias.
- Idiomas no disponibles: las etiquetas se exponen como identificadores; la localización de textos mostrados al usuario corre a cargo de la aplicación.
- Sin soporte documentado de tool calling, agentes ni generación de texto: es exclusivamente un clasificador de imágenes.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/eye
- Pesos v1.2.0: https://huggingface.co/desert-ant-labs/eye/tree/v1.2.0
- Demo: https://desertant.com/models/eye/
- Licencia: https://license.desertant.com/
- Repositorio SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
