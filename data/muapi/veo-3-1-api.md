# Muapi/Veo-3.1-API

## Resumen

Muapi/Veo-3.1-API no es un modelo de pesos abiertos, sino un repositorio de integración que documenta cómo invocar la API REST alojada de MuAPI para acceder a Veo 3.1, el modelo de generación de vídeo de Google. MuAPI es un servicio independiente, no la API oficial de Google, y el repositorio no contiene pesos del modelo: únicamente guía de integración y código de ejemplo.

La propuesta resuelve un problema de acceso: permite a desarrolladores y creadores llamar a Veo 3.1 mediante una única clave de API y una interfaz REST homogénea, con variantes de texto a vídeo, imagen a vídeo, referencia a vídeo y dos modos acelerados (Fast y Lite). Los clips generados tienen una duración de 8 segundos por defecto, con resoluciones de 720p, 1080p y 4k, y precios por petición que van desde 0,3 USD (Lite a 720p) hasta 3,7 USD (texto a vídeo a 4k).

Su relevancia es práctica: expone un modelo de vídeo de gama alta detrás de una API gestionada y con soporte de servidor MCP remoto, lo que facilita integrarlo en agentes y pipelines sin gestionar infraestructura de GPU. La licencia MIT declarada cubre únicamente el código de ejemplo, no los pesos ni el modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo propietario de Google expuesto vía API; el repositorio no incluye arquitectura ni pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | en |
| Licencia | MIT (solo el código de ejemplo; el modelo subyacente es propietario) |
| Formato de pesos | no disponible (repositorio sin pesos; integración vía REST API y MCP) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna de Veo 3.1 en la documentación proporcionada. El repositorio es una guía de integración de un servicio alojado y no describe el diseño del modelo, el volumen ni la composición de los datos de entrenamiento, ni si se aplicaron técnicas de ajuste como RLHF o DPO.

Lo que sí documenta el repositorio es la capa de acceso: una API REST con base en `https://api.muapi.ai/api/v1`, autenticación mediante cabecera `x-api-key`, un patrón de envío y sondeo por `request_id`, un endpoint de estimación de coste (`estimate-cost`) y un servidor MCP remoto en `https://api.muapi.ai/mcp` con transporte HTTP streamable y autenticación por bearer token.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con control de relación de aspecto (9:16 o 16:9), resolución (720p, 1080p, 4k) y duración (8 segundos por defecto).
- Generación de vídeo a partir de imagen (image-to-video), incluyendo la opción de imagen final (`last_image`) para controlar el cierre del plano.
- Generación de vídeo a partir de hasta tres imágenes de referencia (reference-to-video), pensada para mantener la consistencia de personajes, objetos y estilo.
- Variantes aceleradas: Fast (texto a vídeo de alta velocidad) y Lite (versión ligera para generación más rápida y accesible).
- Audio sincronizado: la documentación menciona audio mejorado y sincronizado; en reference-to-video existe el campo `generate_audio` con valor por defecto `true`.
- Integración con agentes mediante servidor MCP remoto.
- Estimación de coste previa a la ejecución mediante endpoint dedicado.
- No se documentan capacidades de razonamiento, código, matemáticas ni visión fuera del flujo de imagen a vídeo.

## Casos de uso

- Publicidad y redes sociales a bajo coste: la variante Lite a 720p cuesta 0,3 USD por clip de 8 segundos, lo que permite generar lotes de variantes creativas y seleccionar las mejores sin comprometer presupuesto.
- Prototipado rápido de conceptos: con Fast (0,6 USD a 720p) se pueden validar ideas de plano y encuadre antes de escalar a la variante completa o a 4k.
- Animación de storyboards y concept art: la variante reference-to-video acepta hasta tres imágenes de referencia y mantiene la consistencia visual de personajes y estilo, útil para convertir ilustraciones estáticas en secuencias animadas.
- Creación de clips con audio sincronizado: al generar audio por defecto en reference-to-video, se obtienen piezas listas para publicar sin una fase posterior de doblaje o sonorización.
- Integración en agentes y automatizaciones: el servidor MCP remoto permite que un agente invoque la generación de vídeo como una herramienta más dentro de un flujo multi-paso, por ejemplo a partir de un guion generado previamente.
- Control de costes en producción: el endpoint `estimate-cost` permite consultar el precio antes de lanzar una tanda grande, especialmente cuando se añaden medios de referencia que incrementan el coste.
- Generación de vídeo vertical para móvil: el parámetro `aspect_ratio` admite 9:16, adecuado para formatos de redes sociales sin recorte posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No se requiere GPU local: el modelo se ejecuta en la infraestructura de MuAPI y se consume mediante API REST o MCP.
- No se dispone de requisitos de VRAM, GPU recomendadas ni estimaciones de latencia o throughput en la documentación proporcionada.
- El coste se modela por petición y no por tiempo de cómputo: desde 0,3 USD (Lite, 720p) hasta 3,7 USD (texto a vídeo, 4k).
- Opciones de despliegue: llamadas HTTP directas a `https://api.muapi.ai/api/v1` con `x-api-key`, o integración mediante el servidor MCP remoto en `https://api.muapi.ai/mcp` con bearer token.
- El flujo de consumo es asíncrono: se envía la petición, se recibe un `request_id` y se sondea el resultado en `/predictions/REQUEST_ID/result`.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Resoluciones | Duración | Precio por petición | Licencia |
|---|---|---|---|---|---|
| Veo 3.1 vía MuAPI (este repositorio) | API REST gestionada y MCP | 720p, 1080p, 4k | 8 s por defecto | 0,3 a 3,7 USD según variante y resolución | MIT solo para el código de ejemplo; modelo propietario |
| API oficial de Google para Veo 3.1 | API oficial del proveedor | no disponible en esta información | no disponible | no disponible | propietaria |
| Otras variantes de Veo 3.1 en MuAPI (Fast, Lite, R2V) | Mismos endpoints del servicio | 720p, 1080p, 4k | 8 s por defecto | 0,3 a 1,8 USD | MIT solo para el código de ejemplo |

No se dispone de datos de benchmarks ni de comparativas con modelos de vídeo de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible ejecutar el modelo en local ni auditarlo.
- MuAPI es un servicio independiente y no la API oficial de Google; la disponibilidad, el comportamiento y los precios dependen de un tercero.
- Los precios indicados se leyeron del endpoint `estimate-cost` el 30 de diciembre de 2026 y pueden cambiar; los medios de referencia añaden coste.
- La duración por defecto es de 8 segundos, lo que limita la generación de piezas largas en una sola llamada.
- El campo de idioma declarado es únicamente inglés (`en`), por lo que no hay garantía de soporte multilingüe en los prompts.
- La licencia MIT cubre exclusivamente el código de ejemplo, no el modelo subyacente ni los vídeos generados.
- No se documentan sesgos, tasas de alucinación ni métricas de calidad; no hay información sobre restricciones de uso comercial del modelo propietario.
- El consumo es asíncrono con sondeo, lo que exige gestionar reintentos, tiempos de espera y almacenamiento de resultados en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Veo-3.1-API
- Veo 3.1 en MuAPI: https://muapi.ai/veo-3.1
- Playground (texto a vídeo): https://muapi.ai/playground/veo3.1-text-to-video
- Obtención de clave de API: https://muapi.ai/access-keys
- Servidor MCP remoto: https://api.muapi.ai/mcp
