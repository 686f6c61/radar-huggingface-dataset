# Muapi/Wan-3.0-Uncensored-API

## Resumen

Wan 3.0 Uncensored API es una ficha de integración para el nivel "Spicy" de Wan 3.0 ofrecido por MuAPI, un servicio independiente que no pertenece a Alibaba. Se trata de una API REST alojada y de pago que expone rutas de generación de vídeo (texto a vídeo, imagen a vídeo y referencia a vídeo) con moderación de contenido relajada, bajo la etiqueta comercial "uncensored", que no implica ausencia total de restricciones. El repositorio de Hugging Face no contiene pesos del modelo: únicamente documenta endpoints, parámetros, precios y ejemplos de cliente.

El modelo subyacente corresponde a la familia Wan 3.0 de generación de vídeo, accesible mediante tres endpoints: `wan3.0-spicy-text-to-video`, `wan3.0-spicy-image-to-video` y `wan3.0-spicy-reference-to-video`. Las peticiones admiten resolución (480p, 720p, 1080p), relación de aspecto, duración de 2 a 30 segundos, audio sincronizado activado por defecto, modo de razonamiento opcional y semilla. El precio público mínimo es de 0,275 USD por petición en 480p y 5 segundos, y escala hasta 6,6 USD en 1080p y 30 segundos.

Su relevancia actual radica en que permite experimentar con generación de vídeo de alta fidelidad sin infraestructura propia, incluyendo integración con agentes mediante un servidor MCP remoto. No obstante, al ser un servicio de terceros sin pesos publicados ni benchmarks, su evaluación técnica queda limitada a la documentación de la API.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de generación de vídeo de la familia Wan 3.0; no se documenta la arquitectura interna) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la duración máxima de vídeo es de 30 segundos) |
| Tipos de cuantización | no disponible (servicio alojado, sin pesos publicados) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT (solo cubre el código de ejemplo; el acceso a la API se rige por los términos de MuAPI) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna del modelo subyacente Wan 3.0 más allá de su propósito (generación de vídeo con audio sincronizado y modo de razonamiento opcional). Tampoco se documentan el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO. La única referencia estructural es la existencia de tres modalidades de entrada: prompt de texto, imagen inicial (con imagen final opcional) y multimodalidad de referencia con hasta 10 imágenes, 5 vídeos y 5 audios.

El rasgo técnico diferencial del servicio es su exposición como API REST de terceros con un endpoint de estimación de coste (`estimate-cost`), un modelo asíncrono de envío y sondeo (`request_id` y consulta de resultado) y un servidor MCP remoto que permite invocar las rutas desde clientes como Claude o Cursor. El campo `thinking_mode` (desactivado por defecto) sugiere un modo de razonamiento del propio modelo de generación, sin más detalle técnico disponible.

## Capacidades

- Generación de vídeo a partir de texto con audio sincronizado, en resoluciones de 480p, 720p y 1080p.
- Animación de imagen a vídeo, con soporte de fotograma final opcional (`last_image`).
- Generación guiada por referencias: hasta 10 imágenes, 5 vídeos y 5 audios para coherencia visual y sonora.
- Control de relación de aspecto entre `adaptive`, `16:9`, `9:16`, `1:1`, `4:3` y `3:4`.
- Duración configurable entre 2 y 30 segundos, con valor por defecto de 5.
- Audio sincronizado activado por defecto (`enable_audio`), desactivable.
- Modo de razonamiento opcional (`thinking_mode`, desactivado por defecto).
- Semilla reproducible (`seed`) para control de la generación.
- Integración mediante API REST y servidor MCP remoto con autenticación por token bearer.
- Contenido orientado a adultos con moderación relajada (nivel "Spicy"), sujeta a rechazo por moderación y a los términos de servicio.
- Cobertura lingüística limitada al inglés según la model card.

## Casos de uso

- Prototipado rápido de vídeo publicitario: se puede lanzar una petición 720p de 5 segundos por 0,55 USD para validar una idea creativa antes de comprometer un pipeline de producción, usando el endpoint de estimación de coste para controlar el presupuesto.
- Animación de material fotográfico existente en marketing: el endpoint imagen a vídeo permite dar movimiento y audio a una fotografía de producto o de campaña, con la opción de fijar el fotograma final para controlar el cierre del plano.
- Generación de vídeo con coherencia multi-referencia para vídeo musical o piezas audiovisuales: el endpoint de referencia admite hasta 10 imágenes, 5 vídeos y 5 audios, lo que permite mantener consistencia de personajes, estética y sincronía sonora en piezas de hasta 30 segundos.
- Integración en agentes conversacionales mediante MCP: al exponer las rutas como herramientas en un servidor MCP remoto, un agente puede encadenar la redacción del prompt, la generación del vídeo y la consulta del resultado sin salir de su bucle de razonamiento.
- Automatización de proxies de contenido para foros o redes sociales: un backend puede invocar texto a vídeo con relación de aspecto 9:16 para publicar clips verticales, configurando la semilla para facilitar la reproducibilidad y el control de calidad.
- Generación de sonido y audio ambiente sincronizado: con `enable_audio` activado por defecto, el servicio devuelve vídeo con pista sonora en una sola petición, lo que evita un paso posterior de producción de audio.
- Evaluación comparativa de proveedores de vídeo: la existencia de un endpoint de coste en vivo y de tres modalidades diferenciadas permite medir coste por segundo de vídeo y calidad por resolución en una matriz de pruebas reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La documentación no incluye métricas de calidad de vídeo (FVD, CLIP, VBench ni similares), ni comparativas cuantitativas con otras APIs de generación de vídeo. Tampoco se publican cifras de latencia o de tiempo de generación por segundo de vídeo.

## Requisitos de hardware

- Al tratarse de un servicio alojado, no se requiere VRAM ni GPU propia para la inferencia: el cómputo ocurre en la infraestructura de MuAPI.
- Cliente mínimo: cualquier máquina con conexión HTTPS y capacidad de ejecutar `curl` o Python para el patrón de envío y sondeo.
- Opciones de despliegue: no hay despliegue local disponible, ya que el repositorio no incluye pesos. El consumo se realiza exclusivamente vía REST (`https://api.muapi.ai/api/v1`) o vía MCP (`https://api.muapi.ai/mcp`).
- Requisitos de red: clave de API (`x-api-key` en REST, token bearer en MCP) y almacenamiento temporal de las URLs de entrada (`image_url`, `last_image`, `images_list`, `videos_list`, `audios_list`), que deben ser accesibles públicamente.
- Latencia y throughput: no disponibles. El modelo de ejecución es asíncrono (envío con `request_id` y consulta posterior del resultado), sin tiempos públicos de cola ni de finalización.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada sobre otras APIs de generación de vídeo (por ejemplo, servicios equivalentes de terceros o la propia API oficial de Alibaba). La model card únicamente aclara que MuAPI es un servicio independiente y no la API oficial de Alibaba, sin aportar métricas de comparación.

| Modelo / servicio | Parámetros | Contexto / duración | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wan 3.0 Uncensored API (MuAPI) | no disponible | no disponible; vídeo de hasta 30 s | MIT (código de ejemplo); acceso bajo términos de MuAPI | API alojada de pago, REST y MCP |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo: no es posible inspeccionar, auditar ni ejecutar el modelo localmente.
- Servicio de pago por petición: el precio mínimo es de 0,275 USD y llega a 6,6 USD por petición en 1080p y 30 segundos; los precios pueden cambiar y los medios de referencia pueden añadir coste.
- Riesgo de contenido: la etiqueta "not-for-all-audiences" y el nivel "Spicy" implican contenido orientado a adultos; se prohíbe contenido sexual con menores y la representación sexual de personas reales sin consentimiento.
- "Uncensored" no significa ausencia de moderación: las peticiones pueden ser rechazadas por el sistema de moderación y todo uso queda sujeto a los términos de MuAPI y a la legislación aplicable.
- La licencia MIT cubre únicamente el código de ejemplo del repositorio, no el modelo ni el servicio.
- Cobertura lingüística declarada únicamente en inglés, lo que limita el uso con prompts en castellano u otros idiomas.
- No hay información sobre sesgos, tasas de alucinación, estabilidad temporal del vídeo ni calidad del audio sincronizado.
- Al ser un servicio de terceros sobre la familia Wan, no existe garantía de que corresponda al producto oficial de Alibaba ni de continuidad del servicio.
- La ausencia total de benchmarks y de métricas de latencia dificulta la construcción de acuerdos de nivel de servicio o la comparación objetiva con alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Wan-3.0-Uncensored-API
- Página del servicio Wan 3.0 Spicy en MuAPI: https://muapi.ai/wan-spicy
- Playground de texto a vídeo: https://muapi.ai/playground/wan3.0-spicy-text-to-video
- Obtención de clave de API: https://muapi.ai/access-keys
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Base URL de la API REST: https://api.muapi.ai/api/v1
