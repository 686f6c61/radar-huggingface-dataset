# Muapi/AI-Music-API

## Resumen

Muapi/AI-Music-API no es un modelo de pesos abiertos, sino un repositorio de integración que documenta el acceso a una API REST alojada y de pago para generar música mediante tres endpoints: `suno-create-music`, `minimax-music-3.0` y `lyria-3-pro`. El autor, Muapi, actúa como intermediario independiente y no como creador oficial de los modelos subyacentes (Suno, MiniMax Music 3.0 y Lyria 3 Pro de Google).

El repositorio tiene como objetivo facilitar la integración de generación de música a partir de texto (text-to-audio) mediante una única clave de API, con precios por petición que parten de 0,1 USD. Incluye ejemplos en Python, un servidor MCP remoto para uso desde agentes y una especificación OpenAPI.

Es relevante para desarrolladores que necesitan capacidades de generación musical sin infraestructura propia, aunque conviene tener presente que los pesos no están disponibles, que la licencia MIT cubre únicamente el código de ejemplo y que las condiciones de uso de los modelos subyacentes quedan fuera de este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT (solo cubre el codigo de ejemplo; los pesos no se distribuyen) |
| Formato de pesos | no disponible (no se publican pesos) |

## Arquitectura y entrenamiento

El repositorio no contiene información sobre la arquitectura de los modelos subyacentes ni sobre sus datos de entrenamiento. Se trata de una capa de integración sobre tres modelos de generación musical alojados en MuAPI: Suno (con versiones V3_5 hasta V6_1 y variantes MINI y WILD), MiniMax Music 3.0 y Lyria 3 Pro de Google. El material sólo describe los parámetros de entrada de cada endpoint (prompt, style, lyrics, bitrate, sample_rate, instrumental, duración, etc.) y la URL base de la API (`https://api.muapi.ai/api/v1`).

## Capacidades

- Generación de canciones completas a partir de texto con voces, letras e instrumentación mediante Suno (`suno-create-music`).
- Generación de canciones con letra estructurada o pistas instrumentales mediante MiniMax Music 3.0 (`minimax-music-3.0`).
- Composición de canciones de hasta tres minutos a partir de género, estado de ánimo, instrumentos y estructura mediante Lyria 3 Pro (`lyria-3-pro`), entregadas como MP3.
- Control de parámetros de estilo: estilo musical, tags negativos, peso de estilo (`style_weight`), restricción de rareza (`weirdness_constraint`), género vocal (`vocal_gender`) y duración (10 a 360 segundos en Suno).
- Condicionamiento por audio y vídeo de referencia (`audio_urls` hasta 10 elementos, `video_urls` hasta 1).
- Soporte de personas de estilo y voz (`persona_id`, `persona_model`).
- Integración con agentes mediante servidor MCP remoto (streamable HTTP, autenticación por bearer token).
- No es un modelo de texto, código ni visión; su dominio es exclusivamente text-to-audio en inglés.

## Casos de uso

- Generación automática de música de fondo para vídeos y podcasts: mediante `lyria-3-pro` o `suno-create-music` se puede producir una pista instrumental (parámetro `instrumental`) en segundos, adecuada para plataformas de contenido que necesitan bandas sonoras sin licencias de terceros.
- Producción musical asistida por prompt: equipos de creación musical pueden iterar estilos con `style_weight` y `negative_tags` para refinar resultados concretos sin infraestructura propia.
- Aplicaciones creativas con letra estructurada: usando `minimax-music-3.0` con el campo `lyrics` (hasta 3000 caracteres) se pueden generar canciones con voces definidas y control de bitrate y frecuencia de muestreo.
- Integración en asistentes con MCP: el servidor MCP remoto permite que un agente conversacional genere música bajo petición en un flujo automatizado (por ejemplo, un chatbot de composición musical que recibe una idea y devuelve una pista).
- Generación condicionada por referencias: los campos `audio_urls` y `video_urls` permiten crear pistas a partir de material existente, útil para flujos de remezcla o adaptación creativa.
- Automatización de contenidos para redes sociales: mediante `submit-and-poll` en Python (`generate.py`), un pipeline puede solicitar pistas cortas y publicar resultados sin intervención manual.
- Prototipado educativo y de investigación sobre generación musical: investigadores pueden experimentar con tres motores distintos mediante una única API, útil para comparativas cualitativas de modelos comerciales cerrados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia local: no aplica; el repositorio no publica pesos y los modelos se ejecutan alojados en MuAPI.
- No requiere GPU; basta un cliente HTTP con acceso a red.
- Despliegue del lado del cliente: cualquier entorno con Python o cURL, incluidos contenedores y funciones serverless.
- Integración con agentes: servidor MCP remoto (`https://api.muapi.ai/mcp`, streamable HTTP, bearer token) que se puede registrar desde Claude, Cursor u otros clientes compatibles.
- Latencia y throughput: no disponibles; el flujo de la API es asíncrono (submit-and-poll, con `request_id` para recuperar el resultado).
- Coste: 0,1 USD por petición por defecto en `suno-create-music`, 0,2 USD en `minimax-music-3.0` y 0,1 USD en `lyria-3-pro` (según la tabla del repositorio, con fecha 30 de diciembre de 2026; los precios pueden cambiar).

## Comparativa con modelos similares

| Aspecto | Muapi AI Music API | Suno API oficial | MiniMax Music 3.0 (directo) | Lyria 3 Pro (Google) |
|---|---|---|---|---|
| Tipo | Capa de integración sobre 3 modelos | Modelo propietario alojado | Modelo propietario alojado | Modelo propietario alojado |
| Pesos publicados | No | No | No | No |
| Acceso | REST alojada de terceros | API oficial de Suno | API de MiniMax | API de Google |
| Precio por petición | 0,1–0,2 USD | no disponible | no disponible | no disponible |
| Idiomas | en | no disponible | no disponible | no disponible |
| Licencia del repo | MIT (solo código) | no disponible | no disponible | no disponible |

No hay datos de benchmarks comparativos disponibles en la información proporcionada. La comparativa refleja únicamente la naturaleza del acceso, no el rendimiento de los modelos.

## Limitaciones y advertencias

- Este repositorio no contiene pesos; no es posible desplegar ni ejecutar los modelos localmente.
- Muapi es un intermediario independiente y no la API oficial del fabricante de los modelos; conviene revisar los términos de servicio de MuAPI y de los modelos subyacentes antes de uso comercial.
- La licencia MIT cubre solo el código de ejemplo; los derechos de uso de las pistas musicales generadas dependen de las condiciones de los proveedores.
- Idioma declarado solo en inglés; no hay soporte documentado para otros idiomas en los campos de prompt y letra.
- Los precios pueden cambiar y los campos opcionales (por ejemplo, material de referencia) pueden incrementar el coste; conviene consultar el endpoint `estimate-cost` antes de ejecuciones grandes.
- No se proporcionan datos sobre sesgos, alucinaciones ni calidad percibida de las pistas generadas.
- Las salidas deben cumplir los términos de MuAPI y la legislación aplicable.
- El uso de material de referencia (audio/vídeo) puede implicar consideraciones de derechos de autor no cubiertas en el repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/AI-Music-API
- AI Music en MuAPI: https://muapi.ai/playground/suno-create-music
- Playground: https://muapi.ai/playground/suno-create-music
- Obtener clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/AI-Music-API
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Base URL de la API: https://api.muapi.ai/api/v1
