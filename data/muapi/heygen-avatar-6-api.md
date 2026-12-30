# Muapi/HeyGen-Avatar-6-API

## Resumen

HeyGen Avatar 6 API es un repositorio de Hugging Face publicado por Muapi que actúa como guía de integración para una API REST alojada del modelo HeyGen Avatar 6, orientado a la generación de vídeo con avatar y sincronización labial (audio-to-video e image-to-video). El repositorio no contiene pesos del modelo: es un wrapper comercial gestionado por Muapi, un servicio independiente que no constituye la API oficial de HeyGen.

El modelo resuelve la creación de vídeos de personas hablando a partir de una imagen fija, un vídeo de personaje animado o un avatar público de HeyGen, sincronizados con audio de entre 2 y 60 segundos o con texto en el caso de avatares públicos. La salida se produce en resolución 1080p o 2K con proporciones de aspecto configurables (16:9, 9:16, 1:1, 4:5 y 5:4).

Su relevancia práctica es de tipo operativo: expone dos endpoints (estándar y turbo) con precios por petición de 0,12 a 0,34 USD, e incluye servidor MCP remoto para integrar la generación de vídeo en flujos de agentes. La licencia MIT del repositorio cubre únicamente el código de ejemplo, no el modelo ni el servicio.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo alojado, sin pesos publicados) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; el audio de entrada admite 2-60 segundos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (solo código de ejemplo; el modelo y el servicio son de pago) |
| Formato de pesos | No disponible: el repositorio no contiene pesos; la integración es vía API REST |

Parámetros adicionales de la API:

| Parametro | Valor |
|---|---|
| Endpoints | `POST /heygen-avatar-6` y `POST /heygen-avatar-6-turbo` |
| Resoluciones de salida | 1080p y 2K |
| Proporciones de aspecto | 16:9, 9:16, 1:1, 4:5, 5:4 (por defecto 16:9) |
| Entradas admitidas | Hasta 1 imagen (`images_list`), vídeo (`video_url`), avatar público (máx. 200 caracteres), audio (`audio_url`) o texto (máx. 1000 caracteres) |
| Voz | Máx. 200 caracteres; por defecto `Warm Pro Narrator` |
| Prompt | Máx. 1200 caracteres |
| Precio estándar | 0,24 USD (1080p) / 0,34 USD (2K) por petición |
| Precio turbo | 0,12 USD (1080p) / 0,22 USD (2K) por petición |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo HeyGen Avatar 6 en la información disponible. La card únicamente describe la modalidad (generación de vídeo con avatar a partir de imagen, vídeo o avatar público, sincronizada con audio o texto) y el formato de integración: una API REST en `https://api.muapi.ai/api/v1`, con un esquema asíncrono de envío y consulta (se obtiene un `request_id` y se consulta posteriormente en `/predictions/REQUEST_ID/result`).

Tampoco se documentan el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO. Se indica explícitamente que el repositorio no contiene pesos y que Muapi actúa como servicio independiente.

## Capacidades

- Generación de vídeo con avatar sincronizado labialmente a partir de imagen fija (image-to-video) o vídeo de personaje animado.
- Generación de vídeo a partir de audio de 2 a 60 segundos (audio-to-video).
- Generación a partir de texto para avatares públicos de HeyGen (máximo 1000 caracteres).
- Selección de voz para la locución (por defecto `Warm Pro Narrator`, hasta 200 caracteres).
- Control de proporción de aspecto (16:9, 9:16, 1:1, 4:5, 5:4) y resolución (1080p, 2K).
- Variante turbo con menor coste y latencia respecto al endpoint estándar.
- Integración con servidores MCP remotos (`https://api.muapi.ai/mcp`, streamable HTTP con token bearer).
- Consumo desde herramientas compatibles con MCP como Claude CLI y Cursor.
- No se documentan capacidades de texto, razonamiento, matemáticas, código, tool calling adicional ni visión más allá de la imagen de entrada.

## Casos de uso

- Formación corporativa: generar vídeos explicativos con un avatar a partir de una foto y un guion en audio, en 1080p o 2K, para catálogos de onboarding sin necesidad de rodaje.
- Publicidad para redes sociales: usar el aspect ratio 9:16 o 1:1 con el endpoint turbo para producir variantes verticales y cuadradas a 0,12 USD por petición, lo que permite iterar sobre creatividades con coste unitario bajo.
- Atención al cliente y vídeos de producto: convertir un texto de hasta 1000 caracteres en una locución de avatar público, útil para demos y respuestas en vídeo dentro de flujos automatizados.
- Localización de vídeo: sustituir la pista de audio por una nueva locución de entre 2 y 60 segundos sobre un avatar específico, generando versiones por campaña sin regrabar.
- Integración en flujos de agentes: conectar el servidor MCP de Muapi para que un asistente programe la generación y recuperación de vídeos como paso dentro de una cadena multi-paso.
- Automatización de contenidos periodísticos o divulgativos: enviar primero el prompt y el audio, y consultar después el resultado mediante el `request_id`, encajando el patrón asíncrono en un pipeline existente.
- Prototipado rápido de presentadores: evaluar un avatar de HeyGen con una sola imagen y un audio corto antes de invertir en material definitivo, aprovechando el cálculo de coste previo (`/estimate-cost`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El modelo se ejecuta en la infraestructura de Muapi; no requiere GPU propia.
- VRAM estimada para inferencia: no disponible (servicio alojado).
- GPU recomendadas: no aplica, el cómputo ocurre en servidor.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: no hay despliegue local; las opciones de integración son API REST (`https://api.muapi.ai/api/v1`) y servidor MCP remoto (`https://api.muapi.ai/mcp`).
- Latencia y throughput: no disponibles; el patrón de envío y consulta por `request_id` implica un procesamiento asíncrono.
- Coste operativo: 0,24 USD (1080p) y 0,34 USD (2K) en el endpoint estándar; 0,12 USD (1080p) y 0,22 USD (2K) en turbo, por petición, según la consulta al endpoint `estimate-cost` del 30 de diciembre de 2026.

## Comparativa con modelos similares

No disponible en la información proporcionada. La card no menciona modelos comparables ni publica métricas que permitan una comparación con alternativas de generación de vídeo con avatar.

## Limitaciones y advertencias

- El repositorio no contiene pesos; no es posible ejecutar el modelo en local ni auditar su comportamiento.
- Muapi es un servicio independiente y no la API oficial de HeyGen; la disponibilidad y los términos dependen de Muapi y de HeyGen.
- La licencia MIT cubre únicamente el código de ejemplo, no el modelo ni el servicio; el uso de los endpoints es de pago.
- Los precios indicados corresponden al 30 de diciembre de 2026 y pueden cambiar; las entradas adicionales como medios de referencia pueden incrementar el coste.
- Idioma soportado: únicamente inglés (en).
- El audio de entrada está limitado a 2-60 segundos y el texto a 1000 caracteres, lo que restringe la duración máxima de los vídeos generados.
- Límite de una única imagen en `images_list` y de 200 caracteres en los campos `avatar` y `voice`.
- Riesgo de alucinación, sesgos y calidad visual: no documentados en la información disponible.
- Las salidas deben cumplir los términos de Muapi y la legislación aplicable; el uso de avatares reales exige verificar derechos de imagen.
- Aviso explícito de la card: el contenido del repositorio es una guía de integración, no un modelo descargable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/HeyGen-Avatar-6-API
- Página del modelo en Muapi: https://muapi.ai/heygen-avatar-6
- Playground: https://muapi.ai/playground/heygen-avatar-6
- Obtención de API key: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/HeyGen-Avatar-6-API
- Endpoint de estimación de coste: https://api.muapi.ai/api/v1/models/heygen-avatar-6/estimate-cost
- Servidor MCP: https://api.muapi.ai/mcp
