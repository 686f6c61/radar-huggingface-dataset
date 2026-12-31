# Muapi/Seedance-2.6-Uncensored-API

## Resumen
Seedance 2.6 Uncensored API es un repositorio de Hugging Face que no contiene pesos de modelo: actúa como guía de integración para un servicio de generación de vídeo alojado y de pago operado por MuAPI. El servicio expone los modelos Seedance 2.6 en su nivel "Spicy", una variante con moderación de contenido relajada, a través de una API REST con clave única. Según el autor, "Uncensored" describe ese nivel de servicio y no es un nombre de producto de ByteDance.

La relevancia de este repositorio es de tipo práctico: documenta seis endpoints de generación y edición de vídeo (texto a vídeo, imagen a vídeo, edición de vídeo, extensión de vídeo, primer y último fotograma, y referencia a vídeo) con sus campos de petición, precios y límites operativos. El modelo subyacente, Seedance 2.6, es una tecnología de ByteDance para vídeo, pero MuAPI no es la API oficial de ByteDance.

La última actualización del repositorio es del 31 de diciembre de 2026, con 0 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (servicio alojado; no se publican detalles del modelo subyacente) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no hay pesos publicados) |
| Idiomas soportados | inglés (según metadatos del repositorio) |
| Licencia | MIT (cubre únicamente el código de ejemplo; el servicio se rige por los términos de MuAPI) |
| Formato de pesos | no disponible (el repositorio no contiene pesos; se consume mediante API) |

## Arquitectura y entrenamiento
No disponible. El repositorio no incluye detalles de arquitectura, datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO. Únicamente se documenta la interfaz de servicio.

El servicio expone seis endpoints bajo la URL base `https://api.muapi.ai/api/v1`, todos orientados a vídeo y con audio nativo sincronizado: texto a vídeo (`seedance-2.6-spicy-text-to-video`), imagen a vídeo (`seedance-2.6-spicy-image-to-video`), edición de vídeo (`seedance-2.6-spicy-video-edit`), extensión de vídeo (`seedance-2.6-spicy-video-extend`), transición entre primer y último fotograma (`seedance-2.6-spicy-first-last-frame`) y referencia a vídeo (`seedance-2.6-spicy-reference-to-video`). Este último acepta hasta 30 imágenes de referencia, 10 vídeos de referencia y 10 clips de audio, y usa marcadores como `@Image1`, `@Video1` y `@Audio1` en el prompt. El campo `prompt` admite hasta 50 000 caracteres.

## Capacidades
- Generación de vídeo desde texto con duraciones de 4 a 30 segundos y resoluciones de 720p, 1080p y 4K.
- Generación de vídeo desde una imagen (imagen a vídeo), respetando la relación de aspecto de la imagen.
- Edición de vídeo existente: restilizado, reiluminación o cambio de elementos, conservando la longitud original.
- Extensión de vídeo hacia delante en tramos de 4 a 30 segundos.
- Generación de transiciones suaves entre un fotograma inicial y uno final.
- Generación condicionada por referencias multimodales: hasta 30 imágenes, 10 vídeos y 10 clips de audio.
- Audio nativo sincronizado controlable mediante `generate_audio` (valor por defecto: `true`).
- Relaciones de aspecto configurables: 16:9, 9:16, 1:1, 4:3, 3:4 y 21:9.
- Control de reproducibilidad mediante semilla (`seed`, rango -1 a 2147483647) y opción `high_bitrate`.
- Integración con API REST y con servidor MCP, según los tags del repositorio.

## Casos de uso
- Producción audiovisual para agencias: generación de clips de 5 a 30 segundos en 4K con audio sincronizado a partir de un prompt detallado, usando el endpoint de texto a vídeo para prototipar escenas antes de rodar.
- Animación de stock fotográfico: conversión de una fotografía fija en un clip de 4 a 30 segundos mediante el endpoint de imagen a vídeo, manteniendo la relación de aspecto de la imagen de origen.
- Publicidad en vertical: generación de clips 9:16 para redes sociales con la relación de aspecto configurable y audio nativo, sin necesidad de postproducción separada.
- Edición y versionado de clips existentes: restilizado o cambio de iluminación de material ya rodado mediante el endpoint de edición, conservando la longitud original del clip.
- Extensión de tomas cortas: alargar planos de archivo añadiendo de 4 a 30 segundos al final con el endpoint de extensión, útil en montajes documentales.
- Transiciones controladas: creación de transiciones entre dos fotogramas clave del guion gráfico con el endpoint de primer y último fotograma.
- Consistencia de personajes y estilo: uso de hasta 30 imágenes, 10 vídeos y 10 audios de referencia con el endpoint de referencia a vídeo para mantener coherencia visual en series de clips.
- Integración en pipelines de automatización: consumo de los endpoints mediante la API REST o un servidor MCP para encadenar generación, edición y extensión dentro de un flujo de trabajo programático.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no aplica; el servicio es una API alojada y no requiere ejecutar inferencia en local.
- GPU recomendadas: no aplica para el cliente; la inferencia se ejecuta en la infraestructura de MuAPI.
- Cabe en GPU de consumo: sí, en el sentido de que el cliente solo necesita conexión de red y una clave de API; no hay cómputo local.
- Opciones de despliegue: API REST (`https://api.muapi.ai/api/v1`) y servidor MCP; no se ofrece despliegue local del modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

Costes publicados por petición (leídos del endpoint `estimate-cost` el 31 de diciembre de 2026, con opciones no listadas en sus valores por defecto):

| Endpoint | Opciones | Precio (USD) |
|---|---|---|
| texto a vídeo | 720p, 5 s | 2,185 |
| texto a vídeo | 720p, 30 s | 13,11 |
| texto a vídeo | 1080p, 5 s | 5,462 |
| texto a vídeo | 1080p, 30 s | 32,775 |
| texto a vídeo | 4k, 5 s | 8,74 |
| texto a vídeo | 4k, 30 s | 52,44 |
| edición de vídeo | 720p | 2,645 |
| edición de vídeo | 1080p | 6,612 |
| edición de vídeo | 4k | 10,58 |
| extensión de vídeo | 720p, 5 s | 2,645 |
| extensión de vídeo | 720p, 30 s | 13,225 |
| extensión de vídeo | 1080p, 5 s | 6,612 |
| extensión de vídeo | 1080p, 30 s | 33,062 |
| extensión de vídeo | 4k, 5 s | 10,58 |
| extensión de vídeo | 4k, 30 s | 52,9 |

Los endpoints de imagen a vídeo, primer y último fotograma, y referencia a vídeo comparten la tabla de precios del endpoint de texto a vídeo (2,185 USD a 720p/5 s hasta 52,44 USD a 4k/30 s). Los precios pueden variar y los medios de referencia pueden incrementar el coste.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento del modelo subyacente.

## Limitaciones y advertencias
- El repositorio no contiene pesos: no es posible ejecutar el modelo en local ni auditarlo; el uso depende de un proveedor externo.
- "Uncensored" no significa uso sin restricciones: las peticiones pueden ser rechazadas por la moderación del servicio.
- Uso exclusivo para adultos (18+). Prohibido el contenido sexual con menores, la representación de personas reales en contenido sexual y el uso de la imagen de cualquier persona sin consentimiento.
- MuAPI es un servicio independiente y no la API oficial de ByteDance.
- La licencia MIT del repositorio cubre solo el código de ejemplo; el uso del servicio se rige por los términos de MuAPI y la legislación aplicable.
- Los precios son variables y readquiridos a través del endpoint `estimate-cost`; las entradas de referencia multimedia pueden aumentar el coste.
- No se publican detalles sobre sesgos, tasas de alucinación, límites de idioma más allá del inglés ni comportamiento en producción.
- En el momento de la consulta, el repositorio registra 0 descargas y 0 likes, por lo que no hay validación comunitaria publicada.
- La documentación de campos de la model card está truncada en el bloque de imagen a vídeo; los parámetros enumerados son los visibles.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Muapi/Seedance-2.6-Uncensored-API
- Página del servicio: https://muapi.ai/seedance-2.6-spicy
- Playground: https://muapi.ai/playground/seedance-2.6-spicy-text-to-video
- Obtención de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Seedance-2.6-Spicy-API
