# Muapi/Image-Upscaler-API

## Resumen

Muapi/Image-Upscaler-API no es un modelo de pesos abiertos, sino un repositorio de integración que documenta una API REST alojada y de pago para reescalado de imágenes (super-resolución). Lo publica MuAPI, un servicio independiente que no es el creador oficial de los modelos subyacentes, y expone tres endpoints distintos: `ai-image-upscale`, `topaz-image-upscale` y `seedvr2-image-upscale`.

El repositorio contiene guías de integración, ejemplos de código (script de envío y sondeo en Python, configuración de MCP y especificación OpenAPI), pero explícitamente ninguna ponderación. El pipeline declarado en Hugging Face es `image-to-image` y la inferencia está desactivada en la plataforma (`inference: false`).

Su relevancia es práctica para desarrolladores que necesitan incorporar reescalado de imágenes de alta calidad en un producto sin desplegar infraestructura de GPU propia: se accede con una única clave de API, con precios por petición desde 0,02 USD, y se integra tanto por HTTP como a través de un servidor MCP remoto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (servicio alojado; el modelo subyacente no se documenta) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantización | no disponible (inferencia gestionada por el proveedor) |
| Idiomas soportados | inglés (etiqueta `language: en`) |
| Licencia | MIT (cubre únicamente el código de ejemplo) |
| Formato de pesos | no disponible; el repositorio no contiene pesos |

## Arquitectura y entrenamiento

No se publica información sobre la arquitectura de los modelos que dan servicio a los endpoints. La model card solo describe que `seedvr2-image-upscale` corresponde a SeedVR2, un modelo de difusión-transformer de un paso orientado a restauración de imagen, super-resolución, eliminación de desenfoque y artefactos; y que `topaz-image-upscale` realiza mejora de resolución, nitidez y detalle mediante super-resolución con IA. No hay datos sobre número de parámetros, tokens de entrenamiento, composición del dataset ni técnicas de alineación.

La capa que sí está documentada es la de integración: una API REST con base `https://api.muapi.ai/api/v1`, autenticación por cabecera `x-api-key`, patrón asíncrono de envío (`POST` que devuelve un `request_id`) y posterior consulta del resultado en `/predictions/{REQUEST_ID}/result`. Se ofrece además un servidor MCP remoto en `https://api.muapi.ai/mcp` mediante HTTP con transporte streamable y token bearer, más una especificación OpenAPI y un `mcp_config.json` para Cursor.

## Capacidades

- Super-resolución de imágenes: reconstrucción de detalle y conversión de imágenes borrosas o pixeladas a alta definición mediante el endpoint `ai-image-upscale`.
- Escalado configurable con factores de 1, 2, 4 y 8 en `topaz-image-upscale` (valor por defecto 2), con mejora de nitidez, restauración de texturas y reducción de ruido.
- Resolución de salida seleccionable en `seedvr2-image-upscale` entre 2k, 4k y 8k (valor por defecto 4k), con restauración de color y eliminación de artefactos de compresión.
- Entrada por URL de imagen (`image_url`) en los tres endpoints; el resto de parámetros son opcionales.
- Procesamiento asíncrono: devuelve un identificador de petición que se consulta después para recuperar el resultado.
- Integración con agentes y asistentes mediante MCP remoto, usable desde Claude o Cursor con una línea de configuración.
- Estimación de coste previa mediante el endpoint `estimate-cost`.
- No se documentan capacidades de generación de texto, razonamiento, código, visión descriptiva ni tool calling más allá del propio acceso a la API.

## Casos de uso

- **Comercio electrónico con catálogo antiguo**: subir imágenes de producto de baja resolución a 4k u 8k para fichas de producto y zoom, usando `seedvr2-image-upscale` con `resolution: "4k"` y comprobando el coste con `estimate-cost` antes de procesar el catálogo completo.
- **Restauración de archivo fotográfico**: digitalizar y limpiar fotografías escaneadas con ruido y artefactos de compresión mediante SeedVR2, que está orientado a restauración, deblurring y eliminación de artefactos.
- **Preparación de material para impresión**: ampliar imágenes de 2x a 8x con `topaz-image-upscale` para formatos de impresión de gran tamaño donde se necesita nitidez y bordes definidos.
- **Pipelines de medios en CI/CD**: incorporar la llamada REST en un job que, tras generar miniaturas o capturas, las reescale automáticamente; el patrón submit-and-poll encaja con procesos por lotes donde no se quiere bloquear la petición.
- **Automatización dentro de asistentes con MCP**: registrar el servidor MCP en Claude o Cursor para que un agente pueda reescalar una imagen proporcionada por URL como un paso más de una tarea multi-paso, sin escribir código de integración adicional.
- **Mejora de creatividades publicitarias**: escalar banners y piezas de redes a resoluciones altas antes de su publicación, eligiendo entre los tres motores según el equilibrio entre coste (0,02 USD en `ai-image-upscale` y `seedvr2-image-upscale`, 0,075 USD en `topaz-image-upscale`) y calidad percibida.
- **Prototipado rápido sin GPU**: validar una funcionalidad de mejora de imagen en una aplicación con una única clave de API, sin aprovisionar instancias con GPU ni gestionar pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No se requiere hardware local: la inferencia se ejecuta en la infraestructura de MuAPI y el cliente solo necesita conectividad HTTP.
- No procede estimar VRAM para inferencia, ya que el repositorio no distribuye pesos ni ofrece ejecución local.
- No hay GPU recomendadas ni opciones de despliegue con vLLM, llama.cpp, Ollama o TGI, porque no existe un artefacto de modelo que cargar.
- La integración se realiza por REST (`https://api.muapi.ai/api/v1`), por MCP remoto (`https://api.muapi.ai/mcp`) o mediante el script `generate.py` incluido.
- Latencia y throughput: no disponibles. El patrón asíncrono con `request_id` y consulta posterior implica que el resultado no está garantizado en la misma respuesta.

## Comparativa con modelos similares

| Solución | Tipo | Coste por petición | Resolución / factor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muapi/Image-Upscaler-API (`ai-image-upscale`) | API REST alojada | 0,02 USD | no disponible | MIT (solo código) | clave de API de MuAPI |
| Muapi/Image-Upscaler-API (`topaz-image-upscale`) | API REST alojada | 0,075 USD | factor 1, 2, 4, 8 | MIT (solo código) | clave de API de MuAPI |
| Muapi/Image-Upscaler-API (`seedvr2-image-upscale`) | API REST alojada | 0,02 USD | 2k, 4k, 8k | MIT (solo código) | clave de API de MuAPI |
| SeedVR2 (modelo citado en la card) | Modelo de difusión-transformer de un paso | no disponible | no disponible | no disponible en la información proporcionada | no disponible en la información proporcionada |

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la información proporcionada más allá de la mención a SeedVR2 y Topaz como motores subyacentes.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es una guía de integración para un servicio de pago. La licencia MIT cubre únicamente el código de ejemplo, no los modelos ni el servicio.
- MuAPI es un proveedor independiente y no la API oficial del creador de los modelos; el contrato, la disponibilidad y los precios dependen de ese tercero.
- Los precios indicados se leyeron del endpoint `estimate-cost` el 30 de diciembre de 2026 y pueden cambiar; las entradas adicionales, como medios de referencia, pueden incrementar el coste. Hay que comprobar el coste antes de ejecuciones grandes.
- El uso está sujeto a los términos de MuAPI y a la legislación aplicable, según indica la propia model card.
- No hay información pública sobre sesgos, tasa de alucinación o calidad objetiva de las imágenes generadas.
- La etiqueta de idioma es únicamente inglés (`en`); no se documenta soporte multilingüe en la documentación de la API.
- La documentación no cubre límites de tamaño de imagen de entrada, cuotas por minuto ni gestión de errores más allá del patrón de sondeo.
- Al ser un servicio remoto, la imagen de entrada se envía a un tercero: conviene revisar las implicaciones de privacidad antes de procesar material sensible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Image-Upscaler-API
- Página del producto en MuAPI: https://muapi.ai/image-upscaler
- Playground: https://muapi.ai/playground/ai-image-upscale
- Obtención de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Image-Upscaler-API
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Endpoint de estimación de coste: https://api.muapi.ai/api/v1/models/ai-image-upscaler/estimate-cost
