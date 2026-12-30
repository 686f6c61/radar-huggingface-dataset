# Muapi/Image-to-Video-API

## Resumen

Muapi/Image-to-Video-API es un repositorio de Hugging Face que no contiene pesos de ningún modelo, sino una guía de integración para consumir una API REST alojada y de pago que agrupa varios modelos de generación de vídeo a partir de imagen (image-to-video). Lo publica Muapi, un servicio independiente que actúa como intermediario y no como creador oficial de los modelos subyacentes.

La API expone cinco endpoints bajo una URL base común (`https://api.muapi.ai/api/v1`), cada uno respaldado por un modelo distinto: Seedance 2 (ByteDance), Veo 3.1 (Google), Kling 3.0 Pro, WAN 2.7 (Alibaba) y Vidu Q3 Pro. Todos animan una imagen de partida (o varias, en el caso de Seedance) a partir de un prompt textual, con duraciones de entre 1 y 16 segundos según el endpoint, resoluciones desde 360p hasta 4k y, en varios casos, audio nativo o sincronizado.

Su relevancia es práctica: permite acceder con una única clave a varios generadores de vídeo de última generación sin gestionar infraestructura GPU ni descargar pesos, con precios por petición que van desde 0,05 USD (Vidu Q3 Pro en 360p y 1 segundo) hasta 3,75 USD (Seedance 2 en 15 segundos). El repositorio incluye además etiqueta MCP, lo que indica compatibilidad con el protocolo de contexto de modelos para integrarlo como herramienta en agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (servicio de API sobre modelos de terceros; no se publican detalles de arquitectura) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que los modelos sean MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se distribuyen pesos) |
| Idiomas soportados | Ingles |
| Licencia | MIT (cubre únicamente el código de ejemplo; los modelos subyacentes tienen sus propias condiciones) |
| Formato de pesos | No disponible: el repositorio no contiene pesos; el acceso es mediante API REST alojada |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna de los modelos a los que da acceso la API. La model card no describe si los generadores subyacentes son transformers, difusión latente, modelos híbridos u otra familia, ni aporta datos sobre parámetros, tokens de entrenamiento, composición del dataset o métodos de alineación como RLHF o DPO.

Lo que sí documenta la card es la capa de servicio: cinco endpoints REST con campos de entrada tipados (prompt, imagen inicial, imagen final opcional, relación de aspecto, duración, resolución, audio y bitrate alto). El endpoint `seedance-2-image-to-video` admite hasta nueve imágenes en `images_list`, prompt de hasta 4000 caracteres, relaciones de aspecto de 21:9 a 9:16, duraciones de 4 a 15 segundos y resoluciones de 720p, 1080p y 4k. `veo3.1-image-to-video` genera clips de 8 segundos con audio sincronizado. `kling-v3.0-pro-image-to-video` cubre duraciones de 3 a 15 segundos con generación de audio activada por defecto. `wan2.7-image-to-video` acepta prompt negativo y `audio_url` opcional, con duraciones de 2 a 15 segundos. `vidu-q3-pro-image-to-video` admite duraciones de 1 a 16 segundos y audio opcional.

## Capacidades

- Generación de vídeo a partir de imagen (image-to-video) con prompt textual en cinco modelos distintos.
- Control de parámetros de salida por endpoint: duración, resolución (360p a 4k), relación de aspecto y bitrate.
- Audio nativo o sincronizado en Seedance 2, Veo 3.1 y Kling 3.0 Pro; audio opcional en WAN 2.7 y Vidu Q3 Pro.
- Entrada multi-imagen en Seedance 2 (hasta 9 imágenes) y soporte de imagen final (`last_image`) en Veo 3.1, Kling 3.0 Pro y WAN 2.7.
- Prompt negativo en WAN 2.7 y entrada de audio externo mediante `audio_url`.
- Integración mediante API REST con clave única y consumo desde agentes vía MCP (según las etiquetas del repositorio).
- Soporte lingüístico limitado al inglés.
- No se documentan capacidades de razonamiento, código, matemáticas, visión comprensiva ni tool calling más allá de la propia invocación de la API.

## Casos de uso

- Prototipado rápido de vídeo publicitario: animar una imagen de producto con Vidu Q3 Pro a 360p y 1 segundo por 0,05 USD para validar concepto antes de escalar a 1080p o 4k.
- Creación de storyboards animados: usar Seedance 2 con varias imágenes de referencia (`images_list`, hasta 9) para encadenar fotogramas clave en un plano de hasta 15 segundos.
- Generación de clips con audio para redes sociales: Veo 3.1 en formato 9:16 y 8 segundos con audio sincronizado, sin postproducción de sonido.
- Efectos cinematográficos sobre material rodado: Kling 3.0 Pro para animar una sola imagen con movimiento de cámara y física realista, manteniendo estructura e iluminación del original.
- Integración en pipelines de agentes: exponer el endpoint como herramienta MCP para que un asistente genere clips bajo demanda durante una conversación o flujo automatizado.
- Postproducción con pista de audio propia: WAN 2.7 o Vidu Q3 Pro aceptan audio externo (`audio_url` / `audio`) para alinear el vídeo generado con una pista existente.
- Comparativa de proveedores en un mismo entorno: consumir los cinco endpoints con la misma clave y formato de petición para evaluar calidad y coste antes de fijar un modelo.
- Generación de vídeo en aplicaciones sin GPU: delegar la inferencia a la API para productos web o móviles que no pueden asumir coste de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay métricas de FVD, CLIP score, consistencia temporal, latencia ni throughput en la model card.

## Requisitos de hardware

- No requiere GPU local: toda la inferencia se ejecuta en los servidores de Muapi.
- El hardware necesario en cliente es mínimo: cualquier equipo capaz de enviar peticiones HTTP (curl, cliente REST, SDK propio).
- No aplica VRAM estimada, cuantización ni despliegue con vLLM, llama.cpp, Ollama o TGI, ya que no se distribuyen pesos.
- Latencia y throughput: no disponibles; dependen del endpoint y de la carga del servicio.
- Coste por petición como sustituto del coste computacional: desde 0,05 USD (Vidu Q3 Pro, 360p, 1 s) hasta 3,75 USD (Seedance 2, 15 s) o 3,70 USD (Veo 3.1, 4k, 8 s).

## Comparativa con modelos similares

La comparativa pertinente es entre los propios endpoints ofrecidos por la API, todos de la misma tarea:

| Endpoint | Proveedor del modelo | Duracion | Resolucion maxima | Audio | Precio minimo | Precio maximo |
|---|---|---|---|---|---|---|
| seedance-2-image-to-video | ByteDance | 4-15 s | 4k | Nativo | 1,25 USD (5 s) | 3,75 USD (15 s) |
| veo3.1-image-to-video | Google | 8 s | 4k | Sincronizado | 2,50 USD (720p) | 3,70 USD (4k) |
| kling-v3.0-pro-image-to-video | No disponible | 3-15 s | No especificada | Por defecto activo | 0,48 USD (3 s) | 0,96 USD (6 s) |
| wan2.7-image-to-video | Alibaba | 2-15 s | 1080p | Opcional (audio_url) | 0,65 USD (720p, 5 s) | 3,00 USD (1080p, 15 s) |
| vidu-q3-pro-image-to-video | No disponible | 1-16 s | 1080p | Opcional | 0,05 USD (360p, 1 s) | 0,64 USD (1080p, 4 s) |

Frente a alternativas fuera de la API (por ejemplo, despliegue local de modelos de image-to-video open source), esta solución no exige hardware ni pesos, pero introduce dependencia de un tercero, coste por petición y condiciones de licencia ajenas a la MIT del repositorio de ejemplo.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es una guía de integración de un servicio de pago. Quien espere un modelo descargable no lo encontrará.
- Muapi es un servicio independiente, no la API oficial de ByteDance, Google, Alibaba ni de los demás creadores; las condiciones, disponibilidad y calidad dependen del intermediario.
- La licencia MIT cubre solo el código de ejemplo, no los modelos subyacentes ni el servicio.
- Los precios indicados se leyeron del endpoint `estimate-cost` el 30 de diciembre de 2026 y pueden cambiar; las entradas adicionales (por ejemplo, medios de referencia) pueden incrementar el coste.
- No hay datos sobre sesgos, tasas de alucinación visual o fallos de coherencia temporal; al ser generación de vídeo, la evaluación debe ser cualitativa y por caso de uso.
- El soporte de idioma declarado es solo inglés, lo que puede afectar a prompts en castellano.
- No se documentan límites de tasa, acuerdos de nivel de servicio ni política de privacidad de los medios enviados (imágenes, audio): deben verificarse antes de usarla con material sensible o en producción.
- Las capacidades varían por endpoint (audio, resolución, duración, imagen final, prompt negativo); una petición escritas para un endpoint puede no ser válida en otro.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Image-to-Video-API
- Image to Video en MuAPI: https://muapi.ai/playground/seedance-2-image-to-video
- Playground: https://muapi.ai/playground/seedance-2-image-to-video
- Claves de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Image-to-Video-API
- Endpoint de estimación de coste: https://api.muapi.ai/api/v1/models/seedance-2-image-to-video/estimate-cost
