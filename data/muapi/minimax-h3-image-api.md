# Muapi/MiniMax-H3-Image-API

## Resumen

MiniMax H3 Image API es un repositorio de integración publicado por Muapi que documenta el acceso, mediante API REST alojada y de pago, al modelo de generación de imágenes MiniMax H3 Image, desarrollado por MiniMax. El repositorio no contiene pesos del modelo: es una guía de integración con ejemplos de código, definiciones OpenAPI y configuración de un servidor MCP remoto. Muapi es un servicio independiente y no la API oficial de MiniMax.

El paquete cubre dos modalidades de generación —texto a imagen y edición de imagen con hasta 16 referencias— y dos niveles de servicio: el estándar y una variante Highspeed. Ambas admiten 13 relaciones de aspecto, salidas en 1K, 2K o 4K y formatos PNG, JPG y WebP. El precio por petición va de 0,03 USD a 0,18 USD según el nivel y la resolución.

Su relevancia práctica es la de un punto de acceso gestionado: permite consumir un modelo de difusión de MiniMax sin infraestructura propia, con facturación por petición y una interfaz común REST y MCP. La licencia MIT declarada en el repositorio cubre únicamente el código de ejemplo, no los pesos ni el servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de generación de imágenes servido como API; no se publican detalles de arquitectura) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) según los metadatos del repositorio |
| Licencia | MIT (aplica solo al código de ejemplo; el modelo y el servicio son de terceros) |
| Formato de pesos | No disponible: el repositorio no contiene pesos |

Especificaciones del servicio asociado:

| Parametro | Valor |
|---|---|
| Base URL | `https://api.muapi.ai/api/v1` |
| Endpoints | `POST /minimax-h3-image-text-to-image`, `POST /minimax-h3-image-highspeed-text-to-image`, `POST /minimax-h3-image-edit`, `POST /minimax-h3-image-highspeed-edit` |
| Resoluciones | `1K`, `2K`, `4K` (por defecto `1K`) |
| Relaciones de aspecto | `1:1`, `1:2`, `2:1`, `2:3`, `3:2`, `3:4`, `4:3`, `4:5`, `5:4`, `9:16`, `16:9`, `9:21`, `21:9` (por defecto `1:1`) |
| Formatos de salida | `png`, `jpg`, `webp` (por defecto `png`) |
| Imágenes de referencia en edición | Hasta 16 por petición |
| Autenticación | Cabecera `x-api-key` (REST); token Bearer (MCP) |
| MCP remoto | `https://api.muapi.ai/mcp` (streamable HTTP) |
| Precio (estándar) | 0,03 USD en 1K y 2K; 0,09 USD en 4K |
| Precio (Highspeed) | 0,06 USD en 1K y 2K; 0,18 USD en 4K |

## Arquitectura y entrenamiento

No disponible. La documentación proporcionada no describe la arquitectura de MiniMax H3 Image (difusión, transformer o variantes híbridas), el volumen o composición de los datos de entrenamiento, ni si se aplicaron técnicas de ajuste como RLHF o DPO. El repositorio actúa exclusivamente como capa de integración y no reproduce información del modelo subyacente.

Lo único verificable en la documentación es el comportamiento funcional de la interfaz: en los endpoints de texto a imagen se incluye un "prompt enhancement" incorporado, y en los de edición se acepta un lote de hasta 16 imágenes de referencia combinadas con una instrucción textual. El campo `inference: false` en los metadatos confirma que la inferencia no se ejecuta en este repositorio.

## Capacidades

- Generación de imágenes a partir de texto con mejora automática de la instrucción (prompt enhancement).
- Edición de imágenes combinando hasta 16 imágenes de referencia con una instrucción textual.
- Control de relación de aspecto entre 13 opciones, desde `9:21` hasta `21:9`.
- Salida en tres resoluciones: 1K, 2K y 4K.
- Exportación en PNG, JPG y WebP.
- Dos niveles de servicio: estándar y Highspeed (el rápido al doble de precio).
- Integración mediante API REST con patrón asíncrono de envío y sondeo (`request_id` + endpoint de resultado).
- Integración mediante servidor MCP remoto sobre streamable HTTP con token Bearer, compatible con clientes como Claude o Cursor.
- Definición OpenAPI incluida en el repositorio (`openapi.json`).
- Capacidad de texto a imagen y de imagen a imagen, según los tags del repositorio.
- Generación de vídeo, audio, razonamiento, código o tool calling: no disponibles en la información proporcionada.

## Casos de uso

- Generación de ilustraciones para web y blog: llamadas a `minimax-h3-image-text-to-image` con una relación de aspecto fija (por ejemplo `16:9` o `4:3`) y salida en WebP a 2K; el coste de 0,03 USD por petición permite generar lotes completos sin infraestructura GPU propia.
- Edición de producto en comercio electrónico: usar `minimax-h3-image-edit` con varias fotos de referencia del mismo artículo (hasta 16) para producir variantes de fondo o composiciones consistentes, manteniendo la identidad visual del producto.
- Prototipado de assets a 4K para impresión o creatividades: el nivel estándar a 4K cuesta 0,09 USD por imagen, frente a 0,18 USD en Highspeed, lo que permite elegir entre coste y velocidad según la fase del proyecto.
- Automatización de flujos creativos con agentes: conectar el servidor MCP remoto (`https://api.muapi.ai/mcp`) a un cliente compatible para que un agente solicite imágenes o ediciones como un paso más dentro de un flujo multi-paso.
- Generación masiva en pipelines de CI o de contenido: el patrón submit-and-poll con `request_id` permite lanzar peticiones en paralelo y recoger resultados de forma desacoplada, integrándolo en scripts de publicación programada.
- Exploración rápida en cuaderno o playground: usar el playground de Muapi para validar instrucciones y relaciones de aspecto antes de fijar los parámetros en código; después se trasladan los mismos campos (`prompt`, `aspect_ratio`, `resolution`, `output_format`) a la llamada REST.
- Control previo de coste en producción: consultar el endpoint `estimate-cost` antes de ejecutar lotes grandes para presupuestar según resolución y nivel de servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La documentación no incluye métricas de calidad de imagen (FID, CLIP score, evaluaciones humanas) ni comparativas de latencia o throughput más allá de la distinción entre nivel estándar y Highspeed sin cifras concretas.

## Requisitos de hardware

- VRAM para inferencia local: no aplica. El servicio es una API alojada y el repositorio no contiene pesos; la inferencia en local no está soportada (`inference: false`).
- GPU recomendadas: no disponibles, al ser una API gestionada por terceros.
- Ejecución en GPU de consumo: no aplica; no hay artefactos descargables ejecutables.
- Opciones de despliegue: cliente REST propio (el repositorio incluye `generate.py`), servidor MCP remoto (`https://api.muapi.ai/mcp`) con configuración para Cursor (`mcp_config.json`), y clientes que consuman la especificación OpenAPI (`openapi.json`). No hay despliegue con vLLM, llama.cpp, Ollama ni TGI porque no existen pesos.
- Latencia y throughput: no disponibles en cifras. La única indicación es la existencia de una variante Highspeed con precio doble (0,06 USD en 1K/2K y 0,18 USD en 4K frente a 0,03 y 0,09 USD), lo que sugiere menor tiempo de respuesta sin datos concretos.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Resoluciones | Imágenes de referencia | Licencia del repositorio | Precio por petición |
|---|---|---|---|---|---|
| MiniMax H3 Image vía MuAPI (este) | API REST y MCP de pago | 1K, 2K, 4K | Hasta 16 | MIT (solo código de ejemplo) | 0,03 a 0,18 USD |
| MiniMax H3 Image API oficial | No disponible en la información | No disponible | No disponible | No disponible | No disponible |
| Modelos de difusión open source autoalojados | Pesos descargables | No disponible | No disponible | No disponible | No aplica (coste de GPU) |

No se dispone de datos de benchmarks ni de especificaciones de arquitectura de alternativas comparables en la información proporcionada; la comparación con otros modelos de la misma categoría queda como no disponible.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni permite ejecución local: cualquier uso implica depender del servicio de Muapi y de su disponibilidad.
- Muapi es un proveedor independiente, no la API oficial de MiniMax; el comportamiento, la disponibilidad y los precios pueden diferir de los del servicio oficial.
- La licencia MIT cubre únicamente el código de ejemplo. Los términos de uso del modelo y de las salidas se rigen por los términos de Muapi y por la legislación aplicable, según se indica en la model card.
- Los precios se leyeron del endpoint `estimate-cost` el 30 de diciembre de 2026 y pueden cambiar; las entradas como medios de referencia pueden añadir coste. Conviene consultar `estimate-cost` antes de ejecutar lotes grandes.
- El idioma declarado es únicamente inglés (`en`), por lo que el rendimiento con instrucciones en castellano no está garantizado.
- No se publican datos de sesgos, tasas de alucinación visual o fidelidad de edición; no hay métricas de calidad verificables.
- El estado del repositorio (0 descargas, 0 likes, creado y actualizado el mismo día) indica una publicación muy reciente y sin validación comunitaria.
- La salida debe cumplir los términos de Muapi y la legislación aplicable; no se detallan restricciones específicas sobre contenido generado.
- No hay información sobre límites de tasa, tamaños máximos de archivo en `images_list` ni formatos aceptados en las imágenes de referencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/MiniMax-H3-Image-API
- Página del modelo en MuAPI: https://muapi.ai/minimax-h3-image
- Playground (texto a imagen): https://muapi.ai/playground/minimax-h3-image-text-to-image
- Obtención de clave API: https://muapi.ai/access-keys
- Configuración MCP remota: https://api.muapi.ai/mcp
