# Muapi/Hunyuan-API

## Resumen

Muapi/Hunyuan-API no es un modelo con pesos publicados, sino un repositorio de integración que documenta el acceso, mediante una API REST alojada de pago, a los modelos generativos de Tencent Hunyuan (texto a vídeo, texto a imagen e imagen a vídeo). Lo publica MuAPI, un servicio independiente que actúa como intermediario comercial, y no constituye la API oficial de Tencent. El repositorio no contiene checkpoints ni archivos de pesos; su licencia MIT cubre únicamente el código de ejemplo y la documentación.

La relevancia de esta ficha es práctica: permite a desarrolladores integrar generación de vídeo e imagen de Hunyuan sin gestionar infraestructura de GPU, a través de una clave única y de cinco endpoints HTTP (`hunyuan-text-to-video`, `hunyuan-fast-text-to-video`, `hunyuan-image-2.1`, `hunyuan-image-3.0` y `hunyuan-image-to-video`), con precios por petición que van de 0,035 a 0,15 dólares. También expone un servidor MCP remoto para usar estos modelos desde agentes y asistentes de código.

La información disponible no detalla arquitectura, número de parámetros ni longitud de contexto de los modelos subyacentes; solo se menciona que Hunyuan Image 3.0 emplea una arquitectura de mezcla de expertos con estilo autoregresivo. Todo lo relativo a especificaciones internas se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible de forma general; para Hunyuan Image 3.0 se indica mezcla de expertos (MoE) con enfoque autoregresivo |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (es una API generativa, no un modelo de chat con ventana de contexto declarada) |
| Tipos de cuantizacion | No disponible (el servicio es alojado; no se distribuyen pesos) |
| Idiomas soportados | Inglés (`en`) según los metadatos del repositorio |
| Licencia | MIT (cubre únicamente el código de ejemplo y la documentación; el servicio es de pago y propiedad de MuAPI) |
| Formato de pesos | No disponible: el repositorio no contiene pesos. La integración se realiza vía API REST (JSON) y MCP |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura de los modelos subyacentes de Tencent Hunyuan más allá de la nota de que Hunyuan Image 3.0 combina mezcla de expertos con un enfoque autoregresivo. Tampoco se documentan datos de entrenamiento, número de tokens, composición del dataset, ni procesos de ajuste como RLHF o DPO. El repositorio es exclusivamente una guía de integración de una API alojada de terceros.

A nivel de integración, la API expone cinco rutas bajo `https://api.muapi.ai/api/v1` con autenticación por cabecera `x-api-key`, un patrón de envío y consulta de resultados (`POST` que devuelve un `request_id` y `GET /predictions/{id}/result`), un endpoint de estimación de coste (`estimate-cost`) y un servidor MCP remoto en `https://api.muapi.ai/mcp` sobre HTTP con token bearer. Se incluyen además una especificación OpenAPI (`openapi.json`), una configuración para Cursor (`mcp_config.json`) y un script de ejemplo `generate.py` con patrón de envío y sondeo.

## Capacidades

- Generación de vídeo a partir de texto con Hunyuan T2V, orientada a escenas con múltiples objetos, acciones humanas y composiciones cinematográficas; admite relaciones de aspecto `1:1`, `16:9` y `9:16`.
- Generación de vídeo rápida a partir de texto (Hunyuan Fast T2V) con menor nivel de detalle pero mayor velocidad, pensada para prototipado.
- Generación de imagen a partir de texto en dos versiones: Hunyuan Image 2.1 (fotorrealismo, retratos, entornos, arte conceptual) y Hunyuan Image 3.0 (prompts complejos y narrativos, renderizado de texto y rótulos, múltiples estilos visuales).
- Animación de imagen a vídeo: Hunyuan I2V recibe una imagen de referencia mediante `image_url` y un prompt, y genera movimiento preservando la integridad de la imagen original.
- Control de resolución en imagen: ancho y alto configurables entre 256 y 1536 píxeles, con valor por defecto de 1024 × 1024.
- Integración MCP remoto para invocar la API desde agentes y clientes compatibles (por ejemplo, Claude CLI o Cursor) mediante token bearer.
- No se documentan capacidades de razonamiento textual, código, tool calling clásico ni despliegue local: el repositorio es una capa de acceso a modelos generativos de imagen y vídeo.

## Casos de uso

- Prototipado rápido de creatividades en vídeo: usar `hunyuan-fast-text-to-video` a 0,05 dólares por petición para generar clips de concepto a partir de prompts y validar guiones o ideas antes de invertir en producción de mayor calidad.
- Producción de vídeo publicitario en vertical: llamar a `hunyuan-text-to-video` con `aspect_ratio: "9:16"` para generar piezas nativas para redes sociales, aprovechando su manejo de escenas con múltiples objetos y acciones humanas.
- Animación de material fotográfico existente: emplear `hunyuan-image-to-video` con `image_url` para dotar de movimiento a retratos o productos manteniendo la integridad de la imagen de partida.
- Generación de ilustraciones y arte conceptual: usar `hunyuan-image-2.1` con resoluciones configurables hasta 1536 × 1536 para crear portadas, fondos o conceptos visuales consistentes.
- Creación de piezas con texto y rotulación: emplear `hunyuan-image-3.0` cuando el prompt incluya descripciones narrativas o requiera renderizar texto y rótulos con coherencia, a 0,065 dólares por petición.
- Automatización dentro de agentes: registrar el servidor MCP de MuAPI en un cliente compatible para que un agente genere vídeos o imágenes como parte de un flujo multi-paso, sin escribir código HTTP ad-hoc.
- Control de costes en pipelines de generación masiva: consultar el endpoint `estimate-cost` antes de lanzar lotes grandes, de modo que el presupuesto se calcule a partir de los precios vigentes y de las entradas opcionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica. Los modelos se ejecutan en la infraestructura de MuAPI y se consumen como servicio alojado; el cliente solo necesita conectividad HTTP.
- GPU recomendadas: no aplica para el usuario del repositorio. No se publica información sobre el hardware que emplea MuAPI para servir los modelos.
- Ejecución en GPU de consumo: no aplica, ya que no se distribuyen pesos ni scripts de inferencia local.
- Opciones de despliegue: la única vía documentada es la API REST (`https://api.muapi.ai/api/v1`) con autenticación `x-api-key`, o el servidor MCP remoto (`https://api.muapi.ai/mcp`) con token bearer. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El patrón es asíncrono (envío y consulta posterior por `request_id`), sin cifras publicadas de tiempo de generación.

## Comparativa con modelos similares

| Modelo/servicio | Tipo de acceso | Modalidades | Parámetros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|---|
| Muapi/Hunyuan-API | API REST alojada de pago (intermediario MuAPI) | Texto a vídeo, texto a imagen, imagen a vídeo | No disponible | No disponible | MIT solo para el código de ejemplo | No (sin pesos) |
| Hunyuan oficial de Tencent | API oficial de Tencent (no documentada en esta ficha) | Según la oferta oficial de Tencent | No disponible | No disponible | No disponible | No confirmada |
| Alternativas comparables de vídeo generativo | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a señalar que este repositorio es un intermediario comercial sobre los modelos Hunyuan de Tencent, sin datos publicados que permitan comparar rendimiento, parámetros o licencia frente a alternativas concretas.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni permite inferencia local; no debe tratarse como un modelo abierto al estilo de los checkpoints en Hugging Face.
- MuAPI es un servicio independiente y no la API oficial de Tencent; conviene verificar el estado del servicio, los acuerdos de nivel de servicio y los términos aplicables antes de usarlo en producción.
- La licencia MIT del repositorio cubre únicamente el código de ejemplo; el uso de la API está sujeto a los términos de MuAPI y al coste por petición, que puede cambiar y aumentar con entradas opcionales como medios de referencia.
- Los precios citados (0,035 a 0,15 dólares por petición) proceden del endpoint `estimate-cost` consultado el 30 de diciembre de 2026 y no son una tarifa garantizada a futuro.
- Los modelos subyacentes se describen en inglés (`en`); no se documenta soporte multilingüe de los prompts.
- No hay datos publicados de sesgos, tasa de alucinación, fidelidad temporal del vídeo ni calidad medida en benchmarks; las afirmaciones sobre realismo o coherencia de movimiento provienen de la descripción comercial de la model card.
- Las salidas generadas deben respetar los términos de MuAPI y la legislación aplicable; no se detallan restricciones específicas de contenido ni de uso comercial más allá de esa cláusula.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el 30 de diciembre de 2026, por lo que no existe historial público de uso que permita validar su madurez.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Hunyuan-API
- Hunyuan en MuAPI: https://muapi.ai/hunyuan
- Playground: https://muapi.ai/playground/hunyuan-text-to-video
- Claves de API: https://muapi.ai/access-keys
- Base URL de la API: https://api.muapi.ai/api/v1
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Ejemplo Python (`generate.py`): https://huggingface.co/Muapi/Hunyuan-API/blob/main/generate.py
- Especificación OpenAPI (`openapi.json`): https://huggingface.co/Muapi/Hunyuan-API/blob/main/openapi.json
- Configuración MCP para Cursor (`mcp_config.json`): https://huggingface.co/Muapi/Hunyuan-API/blob/main/mcp_config.json
