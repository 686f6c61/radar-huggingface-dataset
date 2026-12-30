# Muapi/PixVerse-API

## Resumen

Muapi/PixVerse-API es un repositorio de integración que documenta el acceso a los modelos de generación de vídeo PixVerse (versiones 4.5, 5, 5.5, V6 y V6 Max) a través de la API REST alojada de MuAPI, un servicio independiente y de pago que no constituye la API oficial de PixVerse. El repositorio no contiene pesos de modelo: es una guía de integración con ejemplos de código, esquemas de petición y tarifas por petición. La licencia MIT cubre únicamente el código de ejemplo.

La propuesta resuelve la generación de vídeo a partir de texto (text-to-video) y de imagen (image-to-video) sin necesidad de infraestructura propia, mediante endpoints HTTP bajo una única clave de API. Los modelos cubiertos permiten resoluciones de 360p a 1080p, duraciones de 5 a 15 segundos según versión, relaciones de aspecto de 16:9 a 21:9 y, en V6 y V6 Max, audio generado de forma opcional. El precio por petición parte de 0,135 USD en `pixverse-v6-max-text-to-video` a 360p y 5 segundos, y llega a 1,47 USD en la misma variante a 1080p y 15 segundos.

Es relevante ahora porque ofrece una vía de integración unificada (REST y MCP) para evaluar varias generaciones de PixVerse con un solo contrato de API, lo que simplifica la comparación de versiones y el prototipado de productos de vídeo generativo sin gestionar GPU ni pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (servicio alojado; no se publica la arquitectura del modelo subyacente) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se distribuyen pesos; inferencia exclusivamente vía API) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT para el código de ejemplo del repositorio; el acceso a la API es de pago y sujeto a los términos de MuAPI |
| Formato de pesos | No disponible: el repositorio no contiene pesos (`inference: false`) |

Especificaciones de la interfaz de API:

| Parametro | Valor |
|---|---|
| URL base | `https://api.muapi.ai/api/v1` |
| Endpoints | `POST /pixverse-v5-t2v`, `/pixverse-v6-t2v`, `/pixverse-v4.5-t2v`, `/pixverse-v5.5-t2v`, `/pixverse-v6-max-text-to-video`, `/pixverse-v5-i2v` |
| Resoluciones | 360p, 540p, 720p, 1080p |
| Duraciones | 5 y 8 s (v4.5, v5, v5.5, v5-i2v); hasta 15 s en V6 Max; V6 admite duración configurable con valor por defecto de 5 s |
| Relaciones de aspecto | 9:16, 16:9, 1:1, 4:3, 3:4; V6 añade 2:3, 3:2 y 21:9 |
| Audio | Opcional en V6 y V6 Max mediante `generate_audio_switch` (por defecto `false`) |
| Autenticación | Clave de API de MuAPI |
| Endpoint de coste | `POST /models/{modelo}/estimate-cost` |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura, el número de parámetros, el volumen de datos de entrenamiento ni el proceso de alineación de los modelos PixVerse subyacentes en la documentación disponible. El repositorio es exclusivamente una capa de integración: define campos de petición, valores aceptados y precios, y remite a la API alojada de MuAPI para la inferencia.

Los elementos técnicos documentados son de interfaz: selección de resolución y duración por petición, relaciones de aspecto configurables, generación de audio nativa opcional en las variantes V6 y V6 Max, y exposición de los endpoints mediante REST y MCP. La disponibilidad de MCP facilita la conexión con clientes de agentes que consumen herramientas por ese protocolo.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) en las variantes v4.5, v5, v5.5, V6 y V6 Max.
- Generación de vídeo a partir de imagen (image-to-video) mediante `pixverse-v5-i2v`.
- Resoluciones de salida de 360p a 1080p y duraciones de 5 a 15 segundos según endpoint.
- Relaciones de aspecto múltiples: 9:16, 16:9, 1:1, 4:3 y 3:4; hasta 21:9 en V6.
- Audio generado opcionalmente en V6 y V6 Max (`generate_audio_switch`).
- Control de cámara y seguimiento de prompt reforzado en V6 Max, según la descripción del endpoint.
- Estilos específicos en v5.5: fantasía estilizada, anime, mundos surrealistas, entornos atmosféricos y movimiento de cámara fluido.
- Integración mediante API REST y MCP.
- Estimación de coste por petición antes de la ejecución.
- No disponible: tool calling, razonamiento multi-paso, visión de entrada distinta de la imagen de referencia en i2v, ni capacidades de texto conversacional.

## Casos de uso

- Prototipado de anuncios cortos: generar clips de 5 a 8 segundos a 720p con `pixverse-v5-t2v` (0,5 USD por petición a 720p y 5 s) para validar conceptos creativos antes de producir con equipo humano.
- Publicación vertical para redes sociales: usar `aspect_ratio` 9:16 con 1080p y 5 segundos en `pixverse-v6-t2v` (0,585 USD) para obtener piezas listas para formatos de móvil.
- Vídeo con audio nativo: emplear `pixverse-v6-max-text-to-video` con `generate_audio_switch` activado para generar clips de hasta 15 segundos con sonido sin pasar por un pipeline de doblaje o música separado.
- Animación de imágenes de producto: invocar `pixverse-v5-i2v` con una fotografía como referencia para producir un plano animado de 5 segundos a 1080p (0,6 USD), útil en fichas de comercio electrónico.
- Exploración estilística para animación y fantasy: usar `pixverse-v5.5-t2v`, descrito para fantasía estilizada, anime y entornos atmosféricos, en la fase de previsualización de una serie o corto.
- Integración en herramientas de agentes: conectar los endpoints por MCP para que un agente solicite clips bajo demanda dentro de un flujo de creación de contenido, consultando antes `estimate-cost` para controlar el gasto.
- Control de presupuesto en lotes grandes: llamar a `POST /models/{modelo}/estimate-cost` antes de cada lote y elegir resolución y duración en función del coste (de 0,135 a 1,47 USD por petición en V6 Max).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No se requiere GPU local: la inferencia se ejecuta en la infraestructura de MuAPI y el cliente solo necesita conectividad HTTP.
- No hay requisitos de VRAM, GPU recomendada ni posibilidad de ejecución en GPU de consumo, porque no se distribuyen pesos.
- Despliegue: cualquier cliente HTTP capaz de llamar a `https://api.muapi.ai/api/v1`; el repositorio menciona REST y MCP. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un servicio alojado sin pesos.
- Latencia y throughput: no disponibles. El coste por petición está documentado; el tiempo de respuesta no.
- Almacenamiento local: no aplica, salvo el necesario para descargar los vídeos generados.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Resolución máxima | Duración máxima | Audio nativo | Precio por petición | Licencia |
|---|---|---|---|---|---|---|
| PixVerse V6 Max (vía MuAPI) | API de pago | 1080p | 15 s | Sí, opcional | Desde 0,135 USD (360p, 5 s) hasta 1,47 USD (1080p, 15 s) | MIT en el código de ejemplo; API de pago |
| PixVerse V6 (vía MuAPI) | API de pago | 1080p | No especificada (por defecto 5 s) | Sí, opcional | Desde 0,165 USD (360p, 5 s) hasta 0,585 USD (1080p, 5 s) | MIT en el código de ejemplo; API de pago |
| PixVerse V5 (vía MuAPI) | API de pago | 1080p | 8 s | No documentado | Desde 0,3 USD (360p, 5 s) hasta 1,2 USD (1080p, 8 s) | MIT en el código de ejemplo; API de pago |
| Otros modelos text-to-video | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación se limita a las variantes de PixVerse documentadas en el propio repositorio, ya que no se aportan datos de modelos de terceros.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible ejecución local, ajuste fino ni auditoría del modelo subyacente.
- MuAPI es un servicio independiente y no la API oficial de PixVerse; la disponibilidad, los precios y el comportamiento pueden cambiar sin aviso. Los precios citados se leyeron del endpoint `estimate-cost` el 30 de diciembre de 2026.
- Los precios son por petición y pueden incrementarse con entradas adicionales, como medios de referencia; conviene consultar `estimate-cost` antes de ejecuciones grandes.
- Idioma declarado: únicamente inglés (`en`); no hay garantía documentada de buen rendimiento con prompts en castellano.
- Solo se documentan 0 descargas y 0 likes en el repositorio, lo que indica ausencia de validación comunitaria.
- No hay información sobre sesgos, tasa de alucinación visual, fidelidad de movimiento ni métricas de calidad; no se han publicado benchmarks.
- La licencia MIT cubre el código de ejemplo, no los modelos ni el servicio: el uso comercial del vídeo generado depende de los términos de MuAPI y de PixVerse, no detallados aquí.
- Ausencia de datos sobre latencia, límites de tasa, política de retención de datos y tratamiento de contenido generado.
- Los campos y valores aceptados varían entre versiones (por ejemplo, `pixverse-v6-t2v` admite más relaciones de aspecto y duración configurable, mientras que v5 fija 5 u 8 segundos); una integración debe validar el esquema por endpoint.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/PixVerse-API
- PixVerse en MuAPI: https://muapi.ai/pixverse
- Playground (PixVerse V5 T2V): https://muapi.ai/playground/pixverse-v5-t2v
- Obtención de clave de API: https://muapi.ai/access-keys
- Documentación de modelos y precios en MuAPI: https://muapi.ai/models
- Endpoint de estimación de coste: https://api.muapi.ai/api/v1/models/pixverse-v5-t2v/estimate-cost
