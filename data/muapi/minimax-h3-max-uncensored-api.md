# Muapi/MiniMax-H3-Max-Uncensored-API

## Resumen

MiniMax H3 Max Uncensored API es una ficha de integración publicada por Muapi para acceder a la variante "Spicy" (tier de MiniMax H3 Max con moderación de contenido relajada) mediante una API REST alojada y de pago. Conviene aclarar desde el principio que este repositorio de Hugging Face **no contiene pesos del modelo**: es una guía de uso de un servicio de terceros, y Muapi no es la API oficial de MiniMax.

El modelo subyacente es un generador de vídeo texto-a-vídeo e imagen-a-vídeo con audio nativo, que produce clips de 5 a 15 segundos en resoluciones de 480p o 768p y con relaciones de aspecto configurables de 21:9 a 9:16. El calificativo "uncensored" describe únicamente el nivel de moderación del tier, no implica ausencia total de filtros: las peticiones pueden seguir siendo rechazadas por moderación.

La relevancia práctica es de tipo económico y de integración: expone cinco endpoints REST (texto-a-vídeo, imagen-a-vídeo y referencia-a-vídeo, en variantes estándar y Turbo) con precios por petición desde 0,144 USD, y soporta integración mediante MCP, lo que facilita conectarlo a agentes y flujos automatizados sin desplegar infraestructura propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de generación de vídeo con audio nativo; detalles de arquitectura no publicados en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (servicio alojado; no se distribuyen pesos) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT (cubre únicamente el código de ejemplo; el servicio está sujeto a los términos de Muapi) |
| Formato de pesos | no disponible (no se publican pesos; acceso por API REST) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo en la documentación disponible. La model card se limita a describir la interfaz: cinco endpoints alojados en `https://api.muapi.ai/api/v1` que cubren texto-a-vídeo, imagen-a-vídeo (con `image_url` y `end_image_url`) y referencia-a-vídeo (hasta 9 imágenes y vídeos de referencia). Las variantes "Turbo" ofrecen el mismo conjunto de parámetros a un precio aproximadamente la mitad que las estándar.

Tampoco hay datos sobre el corpus de entrenamiento, el número de tokens, el proceso de ajuste (RLHF, DPO u otros) ni innovaciones técnicas como decodificación especulativa. Los únicos parámetros de inferencia documentados son `aspect_ratio` (21:9, 16:9, 4:3, 1:1, 3:4, 9:16), `resolution` (480p o 768p), `duration` (5 a 15 segundos), `prompt_expansion_mode` (disabled, balanced o quality) y `seed` (por defecto -1).

## Capacidades

- Generación de vídeo a partir de texto con audio nativo, en resoluciones de 480p y 768p y duraciones de 5 a 15 segundos.
- Generación de vídeo a partir de imagen, con soporte de imagen inicial y final (`image_url`, `end_image_url`).
- Generación de vídeo a partir de referencias multimedia: hasta 9 imágenes o vídeos de referencia para condicionar el resultado.
- Expansión de prompt configurable en tres modos: desactivada, equilibrada y de calidad.
- Control de reproducibilidad mediante semilla (`seed`, con -1 como valor por defecto).
- Integración mediante API REST con clave única y soporte de MCP para conectores de agentes.
- Relaciones de aspecto múltiples: 21:9, 16:9, 4:3, 1:1, 3:4 y 9:16.
- Tier "Spicy" con moderación de contenido relajada, sujeto a reglas de contenido y a posible rechazo por moderación.
- Idioma de los prompts: inglés.

## Casos de uso

- Publicidad y redes sociales verticales: generación de clips de 5 a 15 segundos en 9:16 a 480p o 768p mediante `minimax-h3-max-turbo-spicy-text-to-video`, con coste desde 0,144 USD por petición, adecuado para producir variantes creativas a escala sin infraestructura propia.
- Prototipado rápido de storyboards: uso de imagen-a-vídeo con `image_url` y `end_image_url` para animar fotogramas clave y validar transiciones antes de pasar a producción.
- Creación de contenido con personajes consistentes: el endpoint de referencia-a-vídeo admite hasta 9 imágenes o vídeos de referencia, lo que permite mantener la apariencia de un personaje entre planos.
- Automatización de pipelines de contenido mediante agentes: la exposición como API REST con soporte MCP permite que un agente orqueste la generación de vídeo como un paso más dentro de un flujo multi-paso.
- Generación de vídeo con audio integrado: el modelo produce audio nativo junto con la imagen, lo que elimina la necesidad de un pipeline separado de sonido para clips cortos.
- Evaluación comparativa de tiers: el endpoint `estimate-cost` permite consultar el precio antes de ejecutar lotes grandes, útil para decidir entre la variante estándar y la Turbo según presupuesto y requisitos de calidad.
- Contenido para audiencias adultas con moderación relajada: el tier Spicy está pensado para material dirigido a mayores de 18 años, siempre que cumpla las reglas de contenido de Muapi y la legislación aplicable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No se requiere hardware propio: el modelo se consume como API REST alojada en `https://api.muapi.ai/api/v1`.
- VRAM estimada para inferencia local: no disponible, ya que no se distribuyen pesos.
- GPU recomendadas: no aplica para el consumo vía API; no disponible para un hipotético despliegue local.
- Compatibilidad con GPU de consumo: no aplica en el modelo alojado.
- Opciones de despliegue: cliente HTTP contra los endpoints REST, o integración mediante MCP. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI porque no existen pesos publicados.
- Latencia y throughput: no disponibles en la información proporcionada.
- Coste por petición (leído del endpoint `estimate-cost` el 31 de diciembre de 2026): texto-a-vídeo estándar, 0,287 USD (480p, 5 s), 0,862 USD (480p, 15 s), 0,46 USD (768p, 5 s), 1,38 USD (768p, 15 s); Turbo, 0,144 USD (480p, 5 s), 0,431 USD (480p, 15 s), 0,23 USD (768p, 5 s), 0,69 USD (768p, 15 s). Imagen-a-vídeo y referencia-a-vídeo tienen las mismas tarifas que texto-a-vídeo en sus variantes estándar.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Resolucion / duracion | Audio nativo | Licencia | Precio de referencia |
|---|---|---|---|---|---|
| MiniMax H3 Max Spicy (Muapi) | API REST de pago (terceros) | 480p y 768p; 5-15 s | Sí | MIT solo para el código de ejemplo | Desde 0,144 USD por petición (Turbo 480p, 5 s) |
| MiniMax H3 Max Turbo Spicy (Muapi) | API REST de pago (terceros) | 480p y 768p; 5-15 s | Sí | MIT solo para el código de ejemplo | Desde 0,144 USD por petición |
| MiniMax H3 Max (API oficial de MiniMax) | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |
| Otros generadores texto-a-vídeo | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparación se limita a las variantes documentadas del propio servicio.

## Limitaciones y advertencias

- Este repositorio no contiene pesos: es una guía de integración de un servicio de pago de terceros. Muapi no es la API oficial de MiniMax.
- El término "uncensored" describe el tier "Spicy" con moderación relajada; no significa que el contenido sea irrestricto y las peticiones pueden ser rechazadas por moderación.
- Contenido solo para adultos (18+). Está estrictamente prohibido el contenido sexual con menores, así como representar a personas reales en contenido sexual o usar su imagen sin consentimiento.
- Los precios son dinámicos y pueden cambiar; las entradas adicionales, como medios de referencia, pueden incrementar el coste. Conviene consultar `estimate-cost` antes de ejecutar lotes grandes.
- La licencia MIT cubre únicamente el código de ejemplo; el uso del servicio se rige por los términos de Muapi y la legislación aplicable.
- Idioma soportado únicamente inglés según las etiquetas de la model card.
- No hay información pública sobre sesgos, tasa de alucinación, arquitectura ni rendimiento medido, lo que dificulta la evaluación técnica rigurosa.
- No hay datos de latencia ni de throughput del servicio, lo que complica la planificación de cargas en producción.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (31 de diciembre de 2026), por lo que su historial de mantenimiento es inexistente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/MiniMax-H3-Max-Uncensored-API
- Página del servicio: https://muapi.ai/minimax-h3-spicy
- Playground: https://muapi.ai/playground/minimax-h3-max-spicy-text-to-video
- Obtención de clave de API: https://muapi.ai/access-keys
- Base de la API: https://api.muapi.ai/api/v1
- Endpoint de estimación de coste: https://api.muapi.ai/api/v1/models/minimax-h3-max-spicy-text-to-video/estimate-cost
