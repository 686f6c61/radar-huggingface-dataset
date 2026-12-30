# Muapi/Seedance-2.6-Spicy-API

## Resumen

Seedance 2.6 Spicy es un modelo de generación de vídeo de ByteDance (texto a vídeo, imagen a vídeo y vídeo a vídeo) con audio nativo sincronizado, que se distribuye aquí a través de Muapi, un servicio independiente que expone el modelo como API REST de pago. El repositorio de Hugging Face no contiene pesos: es una guía de integración con ejemplos de llamada a los endpoints, y la licencia MIT cubre únicamente ese código de ejemplo, no el modelo subyacente.

La variante "Spicy" se caracteriza por un nivel de moderación de contenido relajado, orientado a trabajo creativo para audiencias adultas. Los endpoints permiten generar clips de 4 a 30 segundos en 480p, 720p, 1080p o 4K, con relación de aspecto configurable, audio generado de forma nativa y control por semilla.

Es relevante porque ofrece una vía de acceso gestionada (sin necesidad de infraestructura GPU propia) a un modelo de vídeo de gama alta, con precios por petición que van desde 0,46 USD por un clip de 5 segundos en 480p en la variante Flash hasta 52,44 USD por un clip de 30 segundos en 4K. La información disponible no incluye arquitectura, número de parámetros ni datos de entrenamiento del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (generación de vídeo; prompt de hasta 50.000 caracteres) |
| Tipos de cuantizacion | No disponible (modelo servido en remoto; no se publican pesos) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT (solo para el código de ejemplo; el modelo no se distribuye) |
| Formato de pesos | No disponible (el repositorio no contiene pesos; acceso vía API REST) |

Especificaciones de la API:

| Parametro | Valor |
|---|---|
| URL base | `https://api.muapi.ai/api/v1` |
| Tipo de acceso | API REST de pago con clave (API key), con soporte MCP |
| Entrada texto | Prompt de hasta 50.000 caracteres |
| Duraciones | 4-30 segundos (por defecto 5) |
| Resoluciones | 480p, 720p, 1080p, 4K según endpoint |
| Relaciones de aspecto | 16:9, 9:16, 1:1, 4:3, 3:4, 21:9 |
| Audio | Generación de audio nativo sincronizado (activo por defecto) |
| Semilla | -1 a 2147483647 |
| Otros parámetros | `high_bitrate` (por defecto `false`), `images_list` (hasta 30), `audios_list` (hasta 10) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo (tipo de red, mecanismos de atención, tamaño de parámetros) ni el proceso de entrenamiento (volumen de datos, composición del dataset, uso de RLHF o DPO). El repositorio es exclusivamente una capa de integración: no incluye pesos, configuración de modelo ni documentación técnica de ByteDance sobre Seedance 2.6.

Únicamente se documentan las capacidades de la interfaz de inferencia: generación de vídeo desde texto, animación de imagen a vídeo (respetando la relación de aspecto de la imagen), edición de vídeo (reestilizado, nuevo iluminado o cambio de elementos manteniendo la duración original) y extensión de vídeo (continuación hacia delante de 4 a 30 segundos). Se menciona que la variante Flash es la más rápida y barata de la familia, y que existe un nivel de moderación relajado.

## Capacidades

- Generación de vídeo texto a vídeo con audio nativo sincronizado, clips de 4 a 30 segundos.
- Generación de vídeo imagen a vídeo: animación de una imagen con la relación de aspecto original.
- Generación de vídeo vídeo a vídeo: extensión de clips existentes y edición (reestilizado, reiluminación, cambio de elementos).
- Audio nativo generado de forma conjunta con la imagen (activable o desactivable mediante `generate_audio`).
- Resoluciones hasta 4K (720p/1080p/4K en Spicy; 480p/720p/1080p en Flash).
- Relaciones de aspecto múltiples: 16:9, 9:16, 1:1, 4:3, 3:4 y 21:9.
- Control reproducible mediante semilla.
- Integración mediante REST API con clave y soporte de MCP para clientes compatibles.
- Referencias multimodales en edición: hasta 30 imágenes y 10 audios adicionales.
- Prompt de gran longitud (hasta 50.000 caracteres).
- Idioma de prompts: inglés.

## Casos de uso

- Publicidad y vídeo corto para redes sociales: generación de clips verticales (9:16) de 5 a 15 segundos con audio nativo a partir de un guion, sin pipeline de edición. La variante Flash a 480p/720p mantiene el coste por debajo de 1 USD por clip en probas de concepto.
- Previsualización de storyboards y animatics: conversión de una imagen clave (concept art, frame de storyboard) en un clip animado con `image-to-video`, manteniendo la relación de aspecto del original para validar plano y movimiento antes de rodar.
- Extensión de material rodado: continuar hacia delante un plano existente con `video-extend` para cubrir transiciones o prolongar tomas sin volver a generar todo el clip.
- Reestilizado y reiluminación de material existente: aplicar cambios de iluminación o estética a un clip con `video-edit` manteniendo la duración original, útil para adaptar material a distintas campañas.
- Prototipado de cinemáticas para videojuegos: generación de secuencias de apertura o fondos animados de 4 a 10 segundos en 1080p con audio, con semilla fija para iteraciones reproducibles.
- Contenido creativo para adultos: la variante Spicy está orientada a trabajo creativo maduro con moderación relajada, lo que permite escenas que serían rechazadas en las configuraciones estándar de otros proveedores.
- Automatización de pipelines creativos mediante API: uso de la API REST o de integraciones MCP para generar variantes en lote con parámetros de semilla, duración y resolución controlados desde código o CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de calidad de vídeo (FVD, FID, CLIP score), ni evaluaciones humanas, ni comparativas cuantitativas con otros modelos.

## Requisitos de hardware

- No se requiere GPU local: el modelo se ejecuta en la infraestructura de Muapi y se consume por API REST o MCP.
- VRAM local estimada: 0 GB para inferencia del modelo; solo se necesita un cliente HTTP (cualquier máquina con Python, curl o integración MCP).
- Coste por petición (precios en USD leídos el 30 de diciembre de 2026 del endpoint `estimate-cost`):
  - Texto a vídeo Spicy: 720p/5s = 2,185; 720p/30s = 13,11; 1080p/5s = 5,462; 1080p/30s = 32,775; 4K/5s = 8,74; 4K/30s = 52,44.
  - Texto a vídeo Flash: 480p/5s = 0,46; 480p/30s = 2,76; 720p/5s = 0,92; 720p/30s = 5,52; 1080p/5s = 1,84; 1080p/30s = 11,04.
  - Edición de vídeo Spicy: 720p = 2,645; 1080p = 6,612; 4K = 10,58. Flash: 480p = 0,575; 720p = 1,092; 1080p = 2,185.
  - Extensión de vídeo Spicy: 720p/5s = 2,645; 720p/30s = 13,225; 1080p/5s = 6,612; 1080p/30s = 33,062; 4K/5s = 10,58; 4K/30s = 52,9.
  - Imagen a vídeo Spicy: mismos precios que texto a vídeo Spicy.
- Opciones de despliegue: API REST (`https://api.muapi.ai/api/v1`) con clave de API; MCP. No hay despliegue local disponible al no publicarse pesos.
- Latencia y throughput: no disponibles en la información proporcionada.
- Restricción operativa: los precios pueden cambiar y las entradas de referencia (imágenes, audios) pueden incrementar el coste; se recomienda consultar `estimate-cost` antes de ejecuciones grandes.

## Comparativa con modelos similares

No disponibles en la información proporcionada. El repositorio no documenta comparativas con otros modelos de generación de vídeo (ni de ByteDance ni de terceros), y esta ficha no incorpora datos externos. Comparativa interna entre los endpoints documentados:

| Variante | Resolución máxima | Duración | Audio nativo | Precio texto a vídeo (5s, 720p) |
|---|---|---|---|---|
| Seedance 2.6 Spicy | 4K | 4-30 s | Sí | 2,185 USD |
| Seedance 2.6 Flash Spicy | 1080p | 4-30 s | Sí | 0,92 USD |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni información de arquitectura: no es posible descargar, auditar ni ejecutar el modelo localmente.
- La licencia MIT declarada cubre únicamente el código de ejemplo; el uso del modelo subyacente se rige por las condiciones del servicio de Muapi y de ByteDance, no por dicha licencia.
- Muapi es un servicio independiente, no la API oficial de ByteDance; no se garantiza paridad con la API oficial ni disponibilidad a largo plazo.
- La variante "Spicy" tiene una moderación de contenido relajada: debe revisarse el cumplimiento legal y de políticas de plataforma antes de publicar el contenido generado, especialmente en entornos corporativos o en regiones con normativa restrictiva.
- Prompts y documentación solo en inglés; no se documenta soporte de otros idiomas en la entrada.
- Precios variables y costes adicionales por entradas de referencia; los importes altos en 4K (hasta 52 USD por clip de 30 s en texto a vídeo) hacen recomendable estimar costes y validar en resoluciones inferiores.
- No se documentan sesgos, tasa de alucinación visual, fidelidad del audio ni límites de contenido; los repositorios con 0 descargas y 0 likes no ofrecen evidencia de validación por la comunidad.
- No hay información sobre estabilidad de la API, límites de tasa, tiempo de cola ni garantías de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Seedance-2.6-Spicy-API
- Página del modelo en Muapi: https://muapi.ai/seedance-2.6-spicy
- Playground: https://muapi.ai/playground/seedance-2.6-spicy-text-to-video
- Obtención de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Seedance-2.6-Spicy-API
