# Muapi/Seed-Audio-1.5-API

## Resumen

Muapi/Seed-Audio-1.5-API es el repositorio de integración de la API REST alojada de Seed Audio 1.5, un modelo de audio de ByteDance que abarca generación de voz, música y efectos de sonido a partir de texto e imagen, doblaje de vídeo, separación de pistas y traducción de voz. El repositorio no contiene pesos del modelo: es una guía de integración para un servicio de pago operado por MuAPI, un proveedor independiente que no constituye la API oficial de ByteDance.

La relevancia de esta ficha radica en que permite evaluar el acceso al modelo sin infraestructura propia: un único endpoint (`https://api.muapi.ai/api/v1`) expone cuatro rutas específicas (texto a audio, doblaje de vídeo, separación de pistas y traducción de vídeo) con precios por petición desde 0,18 USD para clips de 30 segundos. La licencia MIT declarada cubre únicamente el código de ejemplo, no los pesos ni el servicio.

No se dispone de información pública sobre arquitectura, número de parámetros, longitud de contexto textual ni cuantizaciones del modelo subyacente: la model card solo documenta la interfaz HTTP, los campos de cada petición y la tarifa orientativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de audio propiedad de ByteDance, acceso solo vía API) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible; límites de la API: prompt de hasta 10000 caracteres (2000 en separación de pistas), clips de 1 a 360 segundos, vídeo de 4 a 360 segundos, audio de 2 a 360 segundos |
| Tipos de cuantizacion | No disponible (no se distribuyen pesos) |
| Idiomas soportados | Inglés como idioma declarado del modelo; traducción de voz de entrada en chino o inglés a 30 idiomas de destino (zh, en, ja, ko, de, fr, pt-BR, es-ES, es-MX, ar, pt-PT, hi, entre otros) |
| Licencia | MIT (código de ejemplo; el servicio es de pago y propiedad de MuAPI) |
| Formato de pesos | No disponible; salidas de audio en mp3, wav, pcm u ogg_opus, con frecuencias de muestreo de 8000, 16000, 24000, 32000, 44100 o 48000 Hz |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna de Seed Audio 1.5: la model card no describe si se trata de un transformer, un modelo de difusión o una arquitectura híbrida, ni detalla el número de parámetros, los tokens de entrenamiento, la composición del dataset o el uso de técnicas de alineación como RLHF o DPO. No hay innovaciones técnicas documentadas (decodificación especulativa, atención lineal u otras).

Lo que sí documenta la tarjeta es la superficie de inferencia: cuatro endpoints REST (`seed-audio-1.5-text-to-audio`, `seed-audio-1.5-video-dubbing`, `seed-audio-1.5-stem-separation`, `seed-audio-1.5-video-translation`) que aceptan peticiones POST con autenticación `x-api-key` y devuelven un `request_id` para consultar el resultado, además de un servidor MCP remoto en `https://api.muapi.ai/mcp` con transporte streamable HTTP y bearer token para integrarlo en agentes.

## Capacidades

- Generación de voz, música y efectos de sonido desde un único prompt de texto de hasta 10000 caracteres.
- Condicionamiento por hasta seis voces de referencia (`audio_urls`) o por una imagen de referencia (`image_url`).
- Control de duración del clip (1 a 360 segundos), formato de salida, frecuencia de muestreo, velocidad (0,5 a 2), volumen (0,5 a 2) y tono (-12 a 12 semitonos).
- Doblaje de vídeo: genera una interpretación de audio alineada con las líneas, la cadencia y el ritmo de un vídeo de referencia (MP4 o MOV de 4 a 360 segundos), a partir del texto hablado completo y con voces de referencia opcionales.
- Separación de pistas: divide una grabación en pistas separadas como voces, efectos de sonido y música de fondo, guiándose por un prompt opcional de hasta 2000 caracteres (WAV o MP3 de 2 a 360 segundos).
- Traducción de voz en vídeo de chino o inglés a 30 idiomas de destino, devolviendo el vídeo y la pista de audio doblados, ficheros de subtítulos, glosarios de hasta 100 entradas, subtítulos propios y realce de diálogo en cuatro niveles (off, low, medium, high).
- Integración con agentes mediante MCP remoto (HTTP con bearer token) y uso con clientes como Claude o Cursor.
- No consta soporte de tool calling en sentido LLM ni razonamiento multi-paso; la única justificación para ese uso sería la orquestación de endpoints vía MCP.

## Casos de uso

- Producción musical y bandas sonoras de vídeo: generar clips de hasta 360 segundos (6 minutos) con un prompt descriptivo, ajustando tonalidad y velocidad, sin gestionar clúster de GPU.
- Localización de vídeo a escala: usar `seed-audio-1.5-video-translation` para traducir vídeos de entrada en chino o inglés a cualquiera de los 30 idiomas de destino (por ejemplo, `es-ES`), obteniendo doblaje, pista de audio y subtítulos; útil para catálogos de contenido y equipos de marketing.
- Doblar vídeos corporativos o formativos: con `seed-audio-1.5-video-dubbing`, sustituir la locución original respetando su ritmo y cadencia (vídeos de 4 a 360 segundos), usando una o varias voces de referencia para mantener la consistencia del personaje o presentador.
- Limpieza de audio para podcast y edición: aplicar `seed-audio-1.5-stem-separation` a una mezcla WAV o MP3 de hasta 6 minutos para separar voz, música y efectos, y poder remezclar o aplicar reducción de ruido posterior.
- Prototipado de videojuegos y apps: generar efectos de sonido y voces con las opciones de tono (-12 a 12) y velocidad (0,5 a 2) para crear variaciones rápidas sin pipelines de TTS propios ni datasets de audio.
- Grabaciones de voz con control fiable de duración: usar `duration` en segundos (1 a 360) para alinear el audio generado con pistas de vídeo, jingles o cuñas publicitarias de duración fija.
- Asistentes y agentes multimodales: registrar el servidor MCP de MuAPI en Claude o Cursor (`claude mcp add --transport http muapi https://api.muapi.ai/mcp`) para que un agente pueda invocar los cuatro endpoints desde un flujo de trabajo automatizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No se requiere GPU propia: la inferencia se ejecuta en la infraestructura de MuAPI y se accede mediante REST o MCP.
- Cliente mínimo: cualquier máquina con acceso a internet, un cliente HTTP o `curl`, y el fichero `generate.py` incluido en el repositorio como ejemplo de envío y sondeo.
- Límites de carga que condicionan el diseño: clips de audio o vídeo de 1 a 360 segundos (texto a audio), vídeo de 4 a 360 segundos (doblaje y traducción), audio de 2 a 360 segundos (separación de pistas), prompt de hasta 10000 caracteres, hasta 6 referencias de audio, hasta 100 entradas de glosario.
- Patrón de ejecución obligatorio: enviar la petición y consultar `GET /predictions/REQUEST_ID/result`, es decir, flujo asíncrono con sondeo; la tarjeta no proporciona latencias ni throughput medidos.
- Coste por petición (precios leídos del endpoint `estimate-cost` el 30 de diciembre de 2026, con opciones por defecto): 0,18 USD para 30 segundos y 2,16 USD para 360 segundos en `seed-audio-1.5-text-to-audio`. Los precios pueden cambiar y la inclusión de medios de referencia puede añadir coste.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye resultados ni especificaciones de modelos comparables de la misma categoría (generación y edición de audio conversacional, TTS o doblaje de vídeo). La única referencia de precio documentada es la de la propia API de MuAPI (0,18 USD por 30 segundos; 2,16 USD por 360 segundos).

## Limitaciones y advertencias

- Este repositorio no contiene pesos: cualquier intento de descargar el modelo para ejecutarlo en local fallará. Se trata de una guía de integración para una API de pago.
- MuAPI es un servicio independiente y no la API oficial de ByteDance; las condiciones del servicio, la disponibilidad y la versión real de Seed Audio 1.5 que sirve el proveedor no están garantizadas por la model card.
- La licencia MIT cubre únicamente el código de ejemplo del repositorio; el uso del modelo tras la API se rige por los términos del servicio de MuAPI, no por la licencia MIT.
- El modelo se declara solo en inglés. Los 30 idiomas de destino de la traducción de vídeo no implican multilingüismo del modelo base: la traducción de voz parte de entradas en chino o inglés.
- La model card exige que las salidas cumplan los términos de MuAPI y la legislación aplicable, advertencia relevante para contenido generado de voz y doblaje (consentimiento de voz, derechos de imagen, plazos legales de uso de obras).
- No hay información pública sobre sesgos, tasas de alucinación en voz o música, ni sobre calidad medible en idiomas distintos del inglés; las salidas no son verificables como exactas y conviene adoptar revisión humana en flujos de producción.
- Enumerar y probar los límites de la API (duración máxima, tamaño de las URLs de referencia, número de peticiones concurrentes) no está documentado en el material disponible; hay que validarlo antes de desplegar cargas grandes.
- Los precios indicados son una lectura puntual del 30 de diciembre de 2026 y pueden cambiar; además, las opciones no listadas usan valores por defecto y los medios de referencia pueden incrementar el coste. Hay que consultar `estimate-cost` antes de lotes grandes.

## Enlaces

- Hugging Face: https://huggingface.co/Muapi/Seed-Audio-1.5-API
- Seed Audio 1.5 en MuAPI: https://muapi.ai/seed-audio
- Playground (texto a audio): https://muapi.ai/playground/seed-audio-1.5-text-to-audio
- Obtención de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Seed-Audio-API
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Base URL de la API REST: https://api.muapi.ai/api/v1
- Endpoint de estimación de coste: https://api.muapi.ai/api/v1/models/seed-audio-1.5-text-to-audio/estimate-cost
