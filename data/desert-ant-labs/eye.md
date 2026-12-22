# desert-ant-labs/eye

## Resumen

Eye es un modelo de clasificación y análisis de imágenes desarrollado por Desert-Ant Labs, diseñado para funcionar íntegramente en el dispositivo (on-device). No es un modelo generativo: etiqueta, puntúa y recorta fotografías, identificando el tipo de imagen (captura de pantalla, recibo, selfie, documento), el contenido (558 escenas), la calidad técnica (desenfoque, ojos cerrados, encuadre) y la presencia de personas y mascotas, todo con confianza calibrada.

Su relevancia radica en el despliegue multiplataforma mediante SDK nativos para iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node, con pesos de 0,3 GB en el repositorio. Esto permite a las aplicaciones indexar, filtrar y organizar bibliotecas fotográficas localmente, sin enviar imágenes a servidores externos, lo que resulta crítico por privacidad y latencia.

El modelo se encuentra en estado Beta y se distribuye bajo una licencia source-available propia de Desert-Ant Labs, no abierta en sentido estricto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | desert-ant-labs-source-available (licencia propia, enlace en la model card) |
| Formato de pesos | no disponible (repo de 0,3 GB; SDK propio con builds para Core ML, WebAssembly y binarios nativos) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo, el número de parámetros, el volumen de datos de entrenamiento ni si se emplearon técnicas de ajuste como RLHF o DPO. Tampoco se especifica el tipo de backbone (transformer, CNN u otro).

Lo que sí se documenta es el pipeline de inferencia: el SDK decodifica las imágenes respetando la orientación EXIF, ignora el canal alfa (tratando los píxeles transparentes según el color subyacente, igual que Pillow), y reduce imágenes de más de 2^25 píxeles (33,5 millones, como 8192 x 4096) manteniendo la relación de aspecto. La inferencia en navegador se ejecuta sobre "Ant Kernels" compilados a WebAssembly, y en Node se distribuyen binarios precompilados para linux-x64, linux-arm64 y darwin-arm64. Las salidas incluyen etiquetas con confianza calibrada de 0 a 1, puntuaciones de estética, detección de caras, personas y mascotas, rotación detectada y recortes sugeridos.

## Capacidades

- Clasificación de tipo de foto: `photo`, `selfie`, `screenshot`, `photo_of_screen`, `receipt`, `document`, `id_card`, `whiteboard`, `map`, `chart_or_slide`, `meme_or_graphic`, `illustration_or_art`, `shopping_reference`, `medical_reference`, `repair_reference`, `other` y `reference`.
- Etiquetado de escenas: 558 escenas distintas (playa, perro, etc.).
- Evaluación de calidad: `sharp`, `blurry`, `bad_framing`, `bad_lighting`, `technical_flaw`, `low_content`, `unusable`.
- Criterios de conservación o descarte: `keeper`, `forgettable`, `accidental`, `test_or_duplicate_shot`, `reference_photo`.
- Análisis de personas y caras: detección de caras, personas, mascotas, plano grupal, retrato y estado de ojos cerrados.
- Puntuación estética: `scores.aesthetic` con interpretación percentil (por ejemplo, 0,81 significa mejor que el 81 % de las fotos).
- Detección de contenido sensible: etiqueta `sensitive` con umbral estricto.
- Recorte inteligente: `bestCrop(aspect:)` devuelve una región en coordenadas 0...1.
- Detección de rotación: indica el giro necesario para enderezar la imagen.
- Agrupación de duplicados y selección del mejor disparo de una ráfaga (`Eye.duplicates`, `Eye.best`).
- Confianza calibrada con dos umbrales recomendados: 0,5 (equilibrio precisión/recall) y 0,9 (alta precisión para acciones automáticas).
- No dispone de generación de texto, razonamiento, tool calling ni capacidades multilingües documentadas.

## Casos de uso

- Organización automática de bibliotecas fotográficas: filtrar por tipo (capturas, recibos, documentos) y agrupar duplicados con `Eye.duplicates` para reducir almacenamiento y facilitar la búsqueda.
- Archivado de recibos y documentos: detectar `receipt` o `document` con umbral 0,5 y mover esas imágenes a una colección dedicada, con umbral 0,9 si se va a renombrar o mover sin confirmación.
- Curación de ráfagas: usar `Eye.best(of:)` para seleccionar el mejor disparo según calidad técnica y estética, descartando los `test_or_duplicate_shot` y `blurry`.
- Moderación local de contenido sensible: ocultar automáticamente fotos con etiqueta `sensitive` en umbral estricto (0,9) antes de mostrarlas en galerías compartidas o en pantallas de bloqueo.
- Generación de miniaturas y recortes: emplear `bestCrop(aspect: 1)` para crear miniaturas cuadradas centradas en el sujeto sin recortar caras, útil en apps de mensajería o feeds.
- Enderezado de imágenes: leer `photo.rotation` para corregir automáticamente fotos tomadas en horizontal o vertical sin depender solo de EXIF.
- Búsqueda semántica en la galería: indexar las 558 escenas y las etiquetas de personas y mascotas para permitir consultas del tipo "perro en la playa" en local.
- Aplicaciones de gestión de referencias visuales: detectar `shopping_reference`, `medical_reference` o `repair_reference` para clasificar capturas tomadas para recordar algo.
- Procesamiento en servidor Node sin GPU: el subpath `/native` permite ejecutar el análisis en pipelines backend (linux-x64, linux-arm64, darwin-arm64) sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El modelo está pensado para ejecutarse en CPU/NPU del dispositivo; el repositorio ocupa 0,3 GB, lo que sugiere un modelo pequeño apto para móviles.
- GPU recomendadas: no aplica; el despliegue es on-device (Core ML en Apple, binarios nativos en Android, Linux, Windows y Node, WebAssembly en navegador).
- Cabe en GPU de consumo: no es el escenario de uso previsto; la model card no documenta requisitos de GPU.
- Opciones de despliegue: SDK propio de Desert-Ant Labs para Swift (paquete 7.0.3), Kotlin (`ai.desertant:eye`), JavaScript (`@desert-ant-labs/eye` para navegador y `/native` para Node). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que las imágenes de más de 33,5 millones de píxeles se reducen al decodificar para evitar consumo excesivo de memoria, y que la cancelación de la tarea detiene el análisis con `CancellationError`.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (clasificación de imágenes on-device con etiquetado de escenas y calidad).

## Limitaciones y advertencias

- Estado Beta: el propio autor lo marca como Beta, por lo que la API y los pesos pueden cambiar entre versiones (los pesos actuales son v1.2.0).
- Licencia source-available: no es una licencia de código abierto estándar; el uso comercial está sujeto a los términos de https://license.desertant.com/, que deben revisarse antes de integrar el modelo en productos.
- Sin información sobre sesgos: la model card no documenta sesgos conocidos en la detección de personas, caras o escenas.
- Riesgo de falsos positivos y negativos: las etiquetas tienen confianza calibrada, pero no se publican métricas de precisión o recall por etiqueta; para acciones irreversibles (borrado, ocultación) se recomienda el umbral estricto de 0,9.
- Contenido sensible: la etiqueta `sensitive` no sustituye a un sistema de moderación dedicado; se desconoce su cobertura y tasa de error.
- Idiomas: no aplica al ser un modelo de visión; no se documenta soporte de texto en imágenes (OCR) pese a detectar recibos y documentos.
- Manejo de transparencia: los píxeles con alfa se tratan según el color subyacente; en Android es necesario decodificar con `inPremultiplied = false` para conservar ese color.
- Imágenes de gran tamaño: se reducen a 33,5 millones de píxeles al decodificar, lo que puede afectar al análisis de detalles finos en imágenes muy grandes.
- Sin benchmarks públicos: no hay datos comparativos que permitan validar el rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/eye
- Pesos v1.2.0: https://huggingface.co/desert-ant-labs/eye/tree/v1.2.0
- Demo: https://desertant.com/models/eye/
- Licencia: https://license.desertant.com/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
