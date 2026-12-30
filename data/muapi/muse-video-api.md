# Muapi/Muse-Video-API

## Resumen

Muse Video API es un repositorio de integración publicado por Muapi que documenta el acceso, mediante una API REST alojada y de pago, a los modelos de generación de vídeo Muse Video 2 de Meta. El repositorio no contiene pesos: es una guía de integración para consumir los endpoints de Muapi, un servicio independiente que no constituye la API oficial de Meta. La licencia MIT declarada cubre únicamente el código de ejemplo.

La API expone cinco modalidades de generación de vídeo (texto a vídeo, imagen a vídeo, vídeo a vídeo con edición, extensión de vídeo y referencia a vídeo) con clips de 4 a 30 segundos, resolución 720p y audio sincronizado (diálogo, efectos de sonido y música). El precio anunciado arranca en 0,225 USD por petición en las variantes económicas y llega a 2,70 USD para clips de 30 segundos en las variantes estándar.

Su relevancia radica en que permite a desarrolladores acceder a un modelo de vídeo con audio sincronizado y condicionalidad multimodal (hasta 20 imágenes y 5 clips de audio de referencia) sin infraestructura propia, con autenticación por clave única y cálculo de coste previo mediante un endpoint `estimate-cost`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no publica detalles del modelo subyacente) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (se aceptan prompts de hasta 15.000 caracteres; duración de vídeo de 4 a 30 segundos) |
| Tipos de cuantización | no disponible (servicio alojado, no se distribuyen pesos) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT (aplica solo al código de ejemplo; el modelo y la API son de pago) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura en la información disponible. El repositorio es una guía de integración de una API REST y no incluye model card técnica del modelo Muse Video 2 de Meta, pesos, número de tokens de entrenamiento, composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO.

Los únicos datos técnicos disponibles son de interfaz: una única base URL (`https://api.muapi.ai/api/v1`), siete endpoints documentados, autenticación mediante cabecera `x-api-key`, y una descripción funcional que menciona generación de vídeo 720p con audio sincronizado (diálogo, efectos de sonido y música) y preservación de movimiento y voz entre segmentos. La etiqueta `mcp` sugiere compatibilidad con Model Context Protocol, aunque no se detalla en la información proporcionada.

## Capacidades

- Texto a vídeo: genera clips de 4 a 30 segundos en 720p a partir de un prompt de hasta 15.000 caracteres.
- Imagen a vídeo: anima una imagen fija a un vídeo 720p con audio sincronizado.
- Vídeo a vídeo (edición): transforma metraje existente con un prompt, manteniendo el movimiento original, con referencias opcionales de imagen y audio.
- Extensión de vídeo: continúa un vídeo existente generando un nuevo segmento de 4 a 30 segundos con audio sincronizado.
- Referencia a vídeo: genera vídeo a partir de un prompt más hasta 20 imágenes de referencia y 5 clips de audio de referencia, manteniendo consistentes personajes, productos y voces.
- Audio sincronizado nativo: diálogo, efectos de sonido y música generados junto al vídeo.
- Control de relación de aspecto: `1:1`, `16:9`, `9:16`, `4:3`, `3:4` y `21:9`.
- Variantes económicas: `muse-video-2-text-to-video-cheap` y `muse-video-2-reference-to-video-cheap` a mitad de precio.
- No se documenta soporte de tool calling, agentes, modo de razonamiento ni visión más allá de la imagen de entrada.

## Casos de uso

- Publicidad y contenido para redes sociales: generar clips verticales 9:16 de hasta 30 segundos con diálogo y música sincronizados desde un brief de texto, usando `text-to-video` y ajustando `duration` según el formato de la plataforma.
- Edición de metraje existente: reestilizar o modificar material grabado con `video-edit` manteniendo la coreografía o el movimiento original, indicando cambios en el prompt y añadiendo referencias de imagen para fijar la estética.
- Continuación de escenas: prolongar un anuncio o corto ya producido mediante `video-extend`, encadenando segmentos de 4 a 30 segundos para alcanzar piezas más largas.
- Animación de material fotográfico: convertir una fotografía de producto en un vídeo 720p animado con `image-to-video`, útil para fichas de catálogo y demostraciones de producto.
- Vídeo con personajes consistentes: producir series de clips con el mismo personaje o producto mediante `reference-to-video`, aportando hasta 20 imágenes de referencia y 5 clips de audio para fijar voz y apariencia.
- Prototipado de vídeo en preproducción: validar guiones y storyboards a bajo coste empleando la variante `text-to-video-cheap` (0,225 USD por un clip de 5 segundos) antes de invertir en la generación estándar.
- Automatización de pipelines de contenido con presupuesto controlado: integrar la llamada a `estimate-cost` antes de cada generación para calcular el gasto y decidir entre variante estándar o económica según la duración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No requiere hardware propio: el modelo se ejecuta en la infraestructura de Muapi como servicio alojado.
- VRAM para inferencia local: no disponible (no se distribuyen pesos ni hay opción de autoalojamiento documentada).
- GPU recomendadas: no aplica para el consumo de la API; el cliente solo necesita conectividad de red.
- Despliegue: exclusivamente mediante llamadas HTTP a `https://api.muapi.ai/api/v1` con cabecera `x-api-key`; el repositorio referenciado en GitHub contiene ejemplos en código.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Duración de clip | Resolución | Audio sincronizado | Referencias | Licencia |
|---|---|---|---|---|---|---|
| Muse Video API (Muapi) | API REST de pago | 4-30 s | 720p | Sí | Hasta 20 imágenes y 5 audios | MIT solo para el código de ejemplo |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se proporcionan datos de modelos alternativos en la información disponible, por lo que no es posible establecer una comparativa cuantitativa fiable de parámetros, contexto ni rendimiento.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible descargar el modelo ni ejecutarlo localmente; cualquier uso pasa por la API de Muapi.
- Muapi es un proveedor independiente y no la API oficial de Meta; la disponibilidad y los precios pueden cambiar sin aviso.
- Precio variable: los importes citados (0,45 USD por defecto, 0,225 USD en la variante económica para 5 segundos, 2,70 USD y 1,35 USD para 30 segundos) se leyeron del endpoint `estimate-cost` el 30 de diciembre de 2026 y las referencias multimedia pueden incrementar el coste.
- Idioma: la etiqueta de idioma declarada es únicamente inglés (`en`); no hay garantía documentada de calidad con prompts en castellano u otros idiomas.
- Sin datos de benchmarks, sesgos o tasas de alucinación publicados: no es posible evaluar la fidelidad del vídeo generado con métricas objetivas a partir de esta información.
- Los límites de entrada son estrictos: prompt de hasta 15.000 caracteres, 20 imágenes y 5 audios de referencia como máximo y vídeos de 4 a 30 segundos.
- La licencia MIT no cubre el modelo subyacente ni el servicio; para uso comercial hay que atender a los términos de Muapi y de Meta.
- No se documenta soporte de function calling ni de agentes, por lo que la integración en flujos agénticos dependerá de la capa cliente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Muse-Video-API
- Página del modelo en Muapi: https://muapi.ai/muse-video
- Playground: https://muapi.ai/playground/muse-video-2-video-edit
- Obtención de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Muse-Video-API
