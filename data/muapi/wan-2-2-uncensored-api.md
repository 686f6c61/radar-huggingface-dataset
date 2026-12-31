# Muapi/Wan-2.2-Uncensored-API

## Resumen

Wan 2.2 Uncensored API no es un modelo con pesos descargables, sino una guía de integración para un servicio alojado y de pago de generación de vídeo a partir de imagen (image-to-video) y de extensión de vídeo (video-to-video). El servicio, operado por MuAPI, expone las rutas "Spicy" de Wan 2.2 con una moderación de contenido relajada, accesibles mediante una API REST con clave y un servidor MCP remoto. Conviene subrayar que "Uncensored" describe ese nivel de servicio de MuAPI y no un producto oficial de Alibaba; el repositorio no contiene ningún peso del modelo.

El interés práctico del recurso reside en que documenta de forma completa los dos endpoints disponibles (`wan2.2-spicy-image-to-video` y `wan2.2-spicy-video-extend`), los campos de petición, los precios por petición (desde 0,2 USD en 480p y 5 segundos hasta 0,63 USD en 720p y 8 segundos) y ejemplos de invocación con curl y Python. La licencia MIT del repositorio cubre únicamente el código de ejemplo, no el modelo subyacente ni el servicio.

Al no publicarse pesos ni arquitectura, esta ficha recoge únicamente los datos verificables de la model card: modalidades soportadas, resolución y duración máximas, precios y condiciones de contenido. Cualquier parámetro técnico del modelo Wan 2.2 original queda fuera del alcance de la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (servicio alojado; no se publican pesos ni arquitectura del modelo Wan 2.2 subyacente) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (no se distribuyen pesos) |
| Idiomas soportados | inglés (campo `language: en`); los prompts se envían en texto libre |
| Licencia | MIT (cubre solo el código de ejemplo del repositorio; el servicio se rige por los términos de MuAPI) |
| Formato de pesos | no disponible (el repositorio no contiene pesos; es una guía de integración de API REST) |
| Modalidades | image-to-video y video-to-video (extensión de vídeo) |
| Resoluciones soportadas | 480p y 720p (por defecto 480p) |
| Duración soportada | 5 y 8 segundos (por defecto 5) |
| Base URL de la API | `https://api.muapi.ai/api/v1` |
| Servidor MCP | `https://api.muapi.ai/mcp` (streamable HTTP, bearer token) |
| Precio por petición | 0,2 USD (480p, 5 s) a 0,63 USD (720p, 8 s) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura, el número de parámetros, los datos de entrenamiento ni el proceso de ajuste del modelo Wan 2.2 subyacente en la información disponible. El repositorio es explícitamente una guía de integración de una API alojada y de pago, sin pesos ni artefacto de modelo descargable.

Lo que sí documenta la model card es la capa de servicio: dos endpoints REST (`POST /wan2.2-spicy-image-to-video` y `POST /wan2.2-spicy-video-extend`), un patrón de envío y consulta por `request_id`, un endpoint de estimación de coste (`estimate-cost`), un servidor MCP remoto y un archivo OpenAPI. El nivel "Spicy" aplica una moderación de contenido relajada, pero según el propio autor no implica uso sin restricciones: las peticiones pueden seguir siendo rechazadas por moderación.

## Capacidades

- Generación de vídeo a partir de una imagen (image-to-video) con movimiento marcado, efectos estilizados e iluminación de alto contraste; la variante "spicy" añade movimiento más dramático, colores más vivos y efectos visuales más expresivos.
- Extensión de vídeo existente (video-to-video): genera fotogramas nuevos que mantienen el estilo original con mayor movimiento y efectos más intensos.
- Control de resolución (480p o 720p) y de duración (5 u 8 segundos) por petición.
- Integración mediante API REST con clave, patrón asíncrono de envío y consulta de resultado.
- Soporte de agentes mediante servidor MCP remoto (streamable HTTP con bearer token), con configuración documentada para Claude y Cursor.
- Estimación de coste previa por endpoint mediante `estimate-cost`.
- No se documentan capacidades de texto, razonamiento, código, visión general ni tool calling fuera de los campos de la propia API.

## Casos de uso

- Prototipado rápido de vídeo vertical para redes sociales: se envía una imagen de portada a `wan2.2-spicy-image-to-video` en 480p y 5 segundos (0,2 USD por petición) para validar conceptos creativos antes de escalar a 720p.
- Animación de material fotográfico o ilustraciones para campañas: el endpoint convierte una única imagen en un clip corto con movimiento y efectos, útil cuando no hay presupuesto para rodaje ni animación manual.
- Ampliación de clips existentes: `wan2.2-spicy-video-extend` permite alargar un vídeo ya producido con fotogramas nuevos que conservan el estilo, útil para alargar piezas cortas a formato de mayor duración.
- Integración en asistentes con MCP: el servidor MCP remoto permite que agentes basados en Claude o Cursor invoquen la generación de vídeo con una petición en lenguaje natural, sin escribir código de cliente HTTP.
- Generación por lotes con control de coste: el endpoint `estimate-cost` permite presupuestar antes de lanzar ejecuciones grandes, algo relevante dado que los precios oscilan entre 0,2 y 0,63 USD por petición.
- Automatización de producción de contenido creativo para adultos: es el nicho declarado del nivel "Spicy", sujeto a las reglas de contenido del servicio (solo mayores de 18 años, prohibición de contenido sexual con menores y de uso de imagen de personas reales sin consentimiento).
- Integración en pipelines existentes mediante REST: el cliente Python `generate.py` acepta cualquier endpoint y cuerpo JSON, lo que facilita encadenarlo en flujos de producción propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No aplica para inferencia local: el repositorio no contiene pesos y el servicio es una API alojada de pago, por lo que no hay requisitos de VRAM ni de GPU por parte del usuario.
- Todo el cómputo (imagen a vídeo y extensión de vídeo hasta 720p y 8 segundos) se ejecuta en la infraestructura de MuAPI.
- El cliente solo necesita conectividad HTTPS, una clave de API (`MUAPI_API_KEY`) y capacidad de enviar peticiones HTTP o de usar un cliente MCP compatible.
- Opciones de despliegue: llamadas REST directas con curl o Python, o servidor MCP remoto (`https://api.muapi.ai/mcp`) para clientes como Claude o Cursor.
- Latencia y throughput: no disponibles; el flujo es asíncrono (envío y consulta posterior del resultado por `request_id`).
- Precio por petición: 0,2 USD (480p, 5 s), 0,32 USD (480p, 8 s), 0,4 USD (720p, 5 s) y 0,63 USD (720p, 8 s), según la lectura del endpoint `estimate-cost` del 31 de diciembre de 2026.

## Comparativa con modelos similares

| Modelo / servicio | Tipo | Resoluciones | Duración | Licencia | Precio | Disponibilidad local |
|---|---|---|---|---|---|---|
| Muapi Wan 2.2 Uncensored API | API alojada (image-to-video y video-to-video) | 480p, 720p | 5 s, 8 s | MIT (solo código de ejemplo) | 0,2 - 0,63 USD por petición | No (sin pesos) |
| Wan 2.2 oficial de Alibaba | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otras APIs de imagen a vídeo | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card aclara que este servicio no es la API oficial de Alibaba, sino un servicio independiente de MuAPI, por lo que la comparación con el Wan 2.2 original no está respaldada por los datos disponibles. No se dispone de información sobre otras alternativas comparables.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible ejecutar el modelo localmente ni auditar los artefactos.
- El término "Uncensored" describe el nivel de servicio "Spicy" de MuAPI (moderación relajada) y no implica uso sin restricciones; el autor advierte de que las peticiones pueden seguir siendo rechazadas por moderación.
- Contenido solo para mayores de 18 años. Está estrictamente prohibido el contenido sexual con menores y el uso de la imagen de personas reales en contenido sexual o sin consentimiento.
- Licencia MIT limitada al código de ejemplo; el uso del servicio se rige por los términos de MuAPI y la legislación aplicable.
- Precios volátiles: las tarifas citadas se leyeron del endpoint `estimate-cost` el 31 de diciembre de 2026 y pueden cambiar; las entradas como medios de referencia pueden incrementar el coste.
- Idiomas: la ficha declara únicamente inglés (`language: en`), por lo que no hay garantía de cobertura multilingüe de los prompts.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo día, lo que implica ausencia de validación comunitaria.
- No hay datos de calidad, benchmarks ni comparativas independientes; la evaluación del rendimiento visual queda a cargo de quien lo pruebe.
- Servicio de pago con dependencia de un tercero: la disponibilidad, los precios y las políticas de contenido de MuAPI pueden cambiar sin control del usuario.
- No se documentan precisamente los datos técnicos del modelo Wan 2.2 subyacente (parámetros, contexto, cuantización), lo que impide evaluar su encaje en entornos locales o privados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Wan-2.2-Uncensored-API
- Wan 2.2 Uncensored en MuAPI: https://muapi.ai/wan-spicy
- Playground (image-to-video): https://muapi.ai/playground/wan2.2-spicy-image-to-video
- Obtención de clave de API: https://muapi.ai/access-keys
- Base URL de la API: https://api.muapi.ai/api/v1
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Estimación de coste: `POST https://api.muapi.ai/api/v1/models/wan2.2-spicy-image-to-video/estimate-cost`
- Archivos de ejemplo incluidos en el repositorio: `generate.py`, `mcp_config.json`, `openapi.json`
