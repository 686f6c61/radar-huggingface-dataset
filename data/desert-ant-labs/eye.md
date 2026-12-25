# desert-ant-labs/eye

## Resumen

Eye es un modelo de clasificación de imágenes desarrollado por Desert Ant Labs, diseñado para el análisis de fotos en el propio dispositivo (on-device). A diferencia de los modelos de visión-lenguaje de propósito general, Eye se especializa en etiquetado estructurado de fotografías: identifica el tipo de imagen (captura de pantalla, recibo, selfi, documento), el contenido (558 escenas distintas), la calidad técnica (borrosa, ojos cerrados) y la presencia de personas, mascotas y rostros. El modelo también calcula puntuaciones de estética, detecta grupos de fotos duplicadas y propone recortes óptimos.

El modelo se distribuye como SDK multiplataforma con implementaciones nativas en Swift (iOS, macOS, tvOS, visionOS), Kotlin (Android) y JavaScript/TypeScript (navegador mediante WebAssembly y Node con binarios nativos), además de soportar Linux y Windows mediante bytes de píxeles decodificados. El repositorio ocupa 0,3 GB y el modelo se encuentra en estado beta, con la versión de pesos v1.2.0 publicada.

Su relevancia radica en que resuelve la clasificación y curación de librerías fotográficas sin requerir conectividad ni enviar imágenes a servidores externos, con confianzas calibradas (0,5 como umbral recomendado y 0,9 como umbral estricto) que permiten decisiones automatizadas como ocultar o eliminar fotos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de clasificación de imágenes; el SDK menciona "Ant Kernels" para WebAssembly) |
| Parámetros totales | No disponible |
| Parámetros activos | No es un modelo MoE |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (etiquetas y categorías en inglés en el SDK) |
| Licencia | desert-ant-labs-source-available (licencia de código disponible, no open source estándar) |
| Formato de pesos | No disponible (pesos empaquetados para Core ML y binarios nativos; repositorio de 0,3 GB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna ni los datos de entrenamiento del modelo. La model card describe únicamente las capacidades funcionales: clasificación de 558 escenas, detección de tipos de foto, análisis de calidad, detección de rostros y personas, puntuación estética y propuesta de recortes.

Sí se documenta el pipeline de preprocesado compartido entre plataformas: todos los SDK leen los píxeles de forma idéntica, respetan la orientación EXIF, ignoran el canal alfa (un píxel transparente cuenta como el color almacenado debajo, igual que Pillow en los pipelines que generaron los resultados del modelo) y reducen imágenes de más de 2^25 píxeles (33,5 millones, como 8192 x 4096) manteniendo la relación de aspecto. En el navegador, la inferencia se ejecuta mediante "Ant Kernels" en WebAssembly; en Node se distribuyen binarios precompilados para linux-x64, linux-arm64 y darwin-arm64. No se ha publicado información sobre número de tokens, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Clasificación de fotos en 558 escenas distintas, con confianza calibrada por etiqueta.
- Detección del tipo de imagen: foto, selfi, captura de pantalla, foto de pantalla, recibo, documento, tarjeta de identidad, pizarra, mapa, gráfico o diapositiva, meme o gráfico, ilustración o arte, referencia de compra, referencia médica, referencia de reparación, entre otros.
- Etiquetas de curación: conservar (`keeper`), olvidable (`forgettable`), accidental, defecto técnico, inutilizable, mal encuadre, mala iluminación, toma de prueba o duplicado, foto de referencia, bajo contenido.
- Evaluación de calidad técnica: nitidez (`sharp`) y desenfoque (`blurry`).
- Detección de personas, mascotas y rostros, incluyendo estados como ojos cerrados.
- Puntuación de estética (percentil frente al resto de fotos).
- Detección de fotos duplicadas y selección de la mejor foto de una ráfaga (`Eye.best`).
- Propuesta de recorte óptimo para un aspecto dado (`bestCrop`).
- Detección de rotación necesaria (`rotation`) y de contenido sensible (`sensitive`) con umbral estricto.
- Inferencia en dispositivo sin conectividad, multiplataforma (iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador, Node).
- Cancelación cooperativa de tareas de análisis (`CancellationError` en Swift).

## Casos de uso

- Curación automática de librerías fotográficas: el SDK permite filtrar fotos por etiqueta (`photo.has(.dog) && !photo.has(.blurry)`) y agrupar duplicados con `Eye.duplicates`, lo que sirve para reducir el ruido de una librería grande sin subir imágenes a la nube.
- Archivado de documentos y recibos: la detección de `receipt`, `document` e `id_card` con umbral estricto (0,9) permite separar automáticamente material administrativo del resto de fotos antes de actuar sin intervención del usuario.
- Moderación de contenido sensible en dispositivo: la etiqueta `sensitive` con el modo estricto (`has(.sensitive, .strict)`) está pensada para ocultar fotos sin preguntar al usuario, según indica la documentación.
- Selección de la mejor toma de una ráfaga: `Eye.best(of:)` y la puntuación estética permiten quedarse con la mejor foto de una secuencia de disparo antes de guardarla o compartirla.
- Generación de miniaturas y recortes: `bestCrop(aspect: 1)` devuelve una sugerencia de recorte cuadrado en coordenadas 0...1, adecuada para miniaturas de galería o tarjetas en interfaces.
- Organización de galerías en aplicaciones móviles: la combinación de tipo de foto, escenas y calidad permite implementar búsqueda facetada (por ejemplo, filtros de "selfis", "comida", "playa") directamente en el cliente.
- Análisis en el navegador o en Node sin backend de inferencia: la build WebAssembly y los binarios nativos de Node permiten procesar fotos en aplicaciones web o pipelines de servidor sin depender de un servicio externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 0,3 GB, lo que sugiere un modelo compacto apto para inferencia en dispositivo.
- Compatibilidad: iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador (WebAssembly) y Node (binarios para linux-x64, linux-arm64 y darwin-arm64).
- No se detalla VRAM ni memoria RAM necesaria. Dado el tamaño del paquete (0,3 GB), es razonable esperar que quepa en dispositivos móviles actuales y en GPUs de consumo, pero no hay cifras publicadas al respecto.
- No se indican opciones de despliegue estándar como vLLM, llama.cpp, Ollama o TGI: el despliegue es exclusivamente a través de los SDK de Desert Ant (`desert-ant-core`, `ai.desertant:eye`, `@desert-ant-labs/eye`).
- Latencia y throughput: no disponibles. La documentación solo menciona la reducción de imágenes de más de 2^25 píxeles para evitar picos de memoria y la cancelación cooperativa de tareas.

## Comparativa con modelos similares

No hay datos de modelos comparables en la información disponible. Candidatos por categoría (clasificación de imágenes en dispositivo, puntuación estética, detección de rostros y escenas) serían librerías como Apple Vision, ML Kit o modelos de estética como NIMA, pero no se dispone de especificaciones ni resultados comparables en la documentación proporcionada.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eye (desert-ant-labs) | No disponible | No aplica | No disponible | Source-available | iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador, Node |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo está en estado beta según la propia documentación; su comportamiento puede cambiar entre versiones.
- No se publican datos sobre sesgos, composición del dataset ni tasas de alucinación o error por categoría.
- La licencia es "desert-ant-labs-source-available", no una licencia open source estándar; es necesario revisar los términos en https://license.desertant.com/ antes de usarlo comercialmente.
- Las etiquetas y la API están en inglés; no se documenta soporte multilingüe.
- Las confianzas están calibradas, pero las decisiones irreversibles (ocultar, eliminar) requieren el umbral estricto de 0,9 según la propia recomendación.
- El preprocesado ignora el canal alfa; las imágenes con transparencia pueden analizarse con el color subyacente, lo que puede afectar a capturas o gráficos.
- Las imágenes de más de 2^25 píxeles se reducen al decodificarse, por lo que el análisis se realiza sobre una versión reducida.
- En Android, el uso de bitmaps pre-multiplicados puede perder el color bajo píxeles transparentes; la documentación recomienda decodificar con `inPremultiplied = false`.
- No hay información sobre latencia, consumo energético ni requisitos mínimos de memoria en el dispositivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/eye
- Pesos v1.2.0: https://huggingface.co/desert-ant-labs/eye/tree/v1.2.0
- Demo: https://desertant.com/models/eye/
- Licencia: https://license.desertant.com/
- Repositorio del SDK y documentación fuente: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript y TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
