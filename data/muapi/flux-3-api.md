# Muapi/FLUX-3-API

## Resumen

Muapi/FLUX-3-API es un repositorio de integración, no un modelo con pesos publicados. Documenta cómo invocar los modelos de generación de imagen y vídeo de la familia FLUX 3 de Black Forest Labs a través de la API REST alojada y de pago de Muapi, un servicio independiente que no es la API oficial de Black Forest Labs. El repositorio se publica bajo licencia MIT, que cubre únicamente el código de ejemplo; el acceso al modelo se factura por petición, desde 0,45 USD.

La oferta cubre seis endpoints: texto a vídeo (calidad final y modo borrador), imagen a vídeo, transición entre fotograma inicial y final, y texto a imagen en versiones Quality y Fast de FLUX 3.1. Los modelos de vídeo generan clips de 5 a 20 segundos en 720p o 1080p con audio sincronizado nativo opcional, y los de imagen producen salidas de 1K, 2K o 4K en hasta 15 relaciones de aspecto. La relevancia de la ficha es práctica: permite evaluar coste, parámetros de entrada y encaje de FLUX 3 en un pipeline sin descargar pesos.

No hay información pública en este repositorio sobre arquitectura interna, número de parámetros, longitud de contexto ni datos de entrenamiento de FLUX 3; todo lo relativo a especificaciones del modelo se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (arquitectura unificada de imagen, vídeo y audio según la documentación del proveedor; sin detalles técnicos) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (servicio alojado; no se distribuyen pesos) |
| Idiomas soportados | Inglés (prompts en inglés) |
| Licencia | MIT para el código de ejemplo del repositorio; el uso del modelo se rige por los términos del servicio Muapi |
| Formato de pesos | No disponible (el repositorio no contiene pesos; acceso vía API REST) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura de FLUX 3 más allá de describirla como una arquitectura unificada de imagen, vídeo y audio, la misma que Black Forest Labs emplea en su investigación de predicción de acciones. No se proporcionan detalles sobre tipo de red, mecanismo de atención, tokenizador visual, número de parámetros, tamaño del dataset, número de tokens de entrenamiento ni uso de RLHF o DPO. Tampoco se indica si el audio sincronizado se genera de forma conjunta con el vídeo o mediante un módulo acoplado.

La innovación que sí se describe en la documentación es funcional: generación nativa de audio sincronizado opcional en los endpoints de vídeo, control de la duración entre 5 y 20 segundos, selección de resolución 720p o 1080p y un modo borrador de menor coste para iterar prompts antes de renderizar la versión final. En imagen, FLUX 3.1 ofrece resoluciones de hasta 4K y 15 relaciones de aspecto, con prompts de hasta 20 000 caracteres.

## Capacidades

- Generación de vídeo a partir de texto con movimiento coherente y plausibilidad física según la documentación del proveedor, en duraciones de 5 a 20 segundos y resoluciones 720p y 1080p.
- Generación de audio sincronizado nativo opcional en todos los endpoints de vídeo (parámetro `generate_audio`, activado por defecto).
- Modo borrador de texto a vídeo para ideación rápida y storyboarding antes del render final.
- Imagen a vídeo: animación de una imagen fija manteniendo la coherencia con el fotograma de origen.
- Transición entre fotograma inicial y final: interpolación de vídeo entre dos imágenes clave.
- Texto a imagen con FLUX 3.1 en dos variantes, Quality y Fast, con salidas de 1K, 2K y 4K en 15 relaciones de aspecto y formato de salida JPEG o PNG.
- Control de relación de aspecto en vídeo entre siete opciones (21:9, 2:1, 16:9, 4:3, 1:1, 3:4 y 9:16).
- Integración mediante API REST con clave única; el repositorio incluye la etiqueta MCP, aunque no se detalla la implementación.
- No se documentan capacidades de razonamiento, código, tool calling, agentes ni multimodalidad de entrada más allá de las imágenes de referencia en los endpoints de imagen a vídeo.

## Casos de uso

- Storyboarding y previsualización publicitaria: usar `flux-3-text-to-video-draft` a 0,45 USD por clip de 5 segundos para iterar guiones y encuadres, y renderizar solo las versiones aprobadas con `flux-3-text-to-video` en 1080p.
- Animación de producto: `flux-3-image-to-video` anima una fotografía de producto manteniendo la consistencia con el fotograma original, útil para fichas de comercio electrónico y anuncios con audio ambiental generado.
- Transiciones entre escenas: `flux-3-start-end-to-video` permite construir cortes controlados entre dos keyframes, por ejemplo en montajes de vídeo corto o presentaciones de marca.
- Generación de material gráfico a 4K: `flux-3-1-image-text-to-image` a 0,28 USD por imagen en 4K con 15 relaciones de aspecto, para cartelería, banners y fondos que requieran alta resolución y prompts largos de hasta 20 000 caracteres.
- Prototipado de interfaz y contenido editorial: la variante Fast de FLUX 3.1 a 0,015 USD por imagen en 1K permite generar lotes grandes de ilustraciones o placeholders en fases tempranas de diseño.
- Creación de clips con sonido para redes sociales: el formato vertical 9:16 está disponible por defecto y el audio sincronizado evita un paso posterior de diseño sonoro.
- Evaluación comparativa de proveedores: el endpoint `estimate-cost` permite consultar el precio antes de ejecutar lotes grandes, lo que facilita presupuestar integraciones en pipelines de generación de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas cuantitativas de calidad (FVD, CLIP score, FID, MOS) ni comparaciones medidas con otros modelos de vídeo o imagen.

## Requisitos de hardware

- No se requiere hardware local: la inferencia se ejecuta en la infraestructura de Muapi y se accede por HTTPS a `https://api.muapi.ai/api/v1`.
- VRAM local estimada: no aplica, al no distribuirse pesos.
- GPU recomendadas: no aplica para el cliente; cualquier máquina capaz de ejecutar `curl` o un cliente HTTP sirve.
- Despliegue: integración mediante API REST con clave de acceso obtenida en Muapi. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no existen pesos que cargar.
- Latencia y throughput: no disponibles. La documentación solo indica que el modo borrador es más rápido y barato que el modo de calidad final.
- Coste por petición (precios leídos del endpoint `estimate-cost` el 30 de diciembre de 2026, con opciones por defecto): texto a vídeo e imagen a vídeo a 1,25 USD (720p, 5 s), 5 USD (720p, 20 s), 2,1 USD (1080p, 5 s) y 8,4 USD (1080p, 20 s); borrador a 0,45 USD (5 s) y 1,8 USD (20 s); FLUX 3.1 Quality a 0,03, 0,06 y 0,28 USD en 1K, 2K y 4K; FLUX 3.1 Fast a 0,015, 0,04 y 0,11 USD en 1K, 2K y 4K.

## Comparativa con modelos similares

| Modelo / servicio | Tipo de acceso | Resolución y duración | Precio de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX 3 vía Muapi (este repositorio) | API REST de terceros, sin pesos | Vídeo 720p/1080p, 5-20 s con audio; imagen hasta 4K | Desde 0,45 USD por vídeo de 5 s en borrador; desde 0,015 USD por imagen 1K | MIT para el código de ejemplo; servicio de pago | Activo, requiere clave de API |
| FLUX 3 oficial de Black Forest Labs | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |
| Otros generadores de vídeo texto a vídeo | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos verificables en la información proporcionada para comparar FLUX 3 con modelos alternativos de la misma categoría; la tabla recoge únicamente los datos del propio servicio.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo: no es posible ejecutar FLUX 3 en local ni auditar el modelo; todo el cómputo ocurre en servidores de Muapi.
- Muapi es un proveedor independiente y su API no es la oficial de Black Forest Labs; la disponibilidad, los precios y los parámetros pueden cambiar sin aviso del autor original.
- Los precios indicados se leyeron el 30 de diciembre de 2026 y la propia documentación advierte de que pueden variar y de que las entradas adicionales, como medios de referencia, pueden incrementar el coste.
- La licencia MIT del repositorio cubre solo el código de ejemplo; no concede derechos sobre el modelo ni sobre las salidas generadas, que se rigen por los términos de servicio de Muapi.
- Los prompts están orientados a inglés según la etiqueta de idioma del repositorio; no se documenta calidad multilingüe.
- Riesgo de alucinación visual y de incoherencias en el movimiento: no hay métricas publicadas que cuantifiquen la fidelidad física ni la consistencia temporal.
- El audio sincronizado está activado por defecto (`generate_audio: true`), lo que puede añadir coste o resultados no deseados si no se desactiva explícitamente.
- Duración máxima de 20 segundos por clip: los vídeos más largos requieren encadenar varias peticiones con el endpoint de inicio y fin.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Muapi/FLUX-3-API
- FLUX 3 en Muapi: https://muapi.ai/flux-3
- Playground de texto a vídeo: https://muapi.ai/playground/flux-3-text-to-video
- Obtención de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Flux-3-Dev-API
