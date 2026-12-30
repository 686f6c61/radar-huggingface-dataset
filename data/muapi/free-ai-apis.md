# Muapi/Free-AI-APIs

## Resumen

Muapi/Free-AI-APIs no es un modelo de inteligencia artificial, sino un repositorio de integración que documenta una colección de endpoints REST alojados en la plataforma MuAPI. El repositorio lo publica Muapi, un servicio independiente que no es el creador oficial de los modelos subyacentes, y no contiene pesos, checkpoints ni artefactos de inferencia. Su función es actuar como guía para desarrolladores que quieren consumir funcionalidades de IA (marcas de agua en imagen y vídeo, perfiles de voz, generación de personajes, clonación de voz para Suno) mediante una única clave de API.

El repositorio se etiqueta con el pipeline `image-to-image` y declara soporte para tareas como `text-to-audio` y `video-to-video`, además de exponer una pasarela REST (`https://api.muapi.ai/api/v1`) y un servidor MCP remoto por HTTP con streamable HTTP y autenticación por bearer token. La licencia MIT declarada cubre únicamente el código de ejemplo del repositorio, no los modelos ni los servicios detrás de la API.

Su relevancia actual es acotada pero concreta: facilita integrar varias capacidades multimodales de terceros sin gestionar credenciales ni SDKs por separado, y publica precios por petición leídos del endpoint `estimate-cost` a fecha de 30 de diciembre de 2026 (todas las rutas listadas figuran a coste cero en el momento de la consulta). No obstante, al tratarse de un envoltorio de API y no de un modelo abierto, cualquier evaluación técnica debe centrarse en los endpoints y en sus límites, no en arquitectura o pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de integración de API REST alojada, sin pesos ni arquitectura de red neuronal publicada |
| Parametros totales | No disponible (no se distribuyen pesos) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) en los metadatos del repositorio; la ruta `suno-voice-clone` acepta además `zh`, `es`, `fr`, `pt`, `de`, `ja`, `ko`, `hi` y `ru` |
| Licencia | MIT (limitada al código de ejemplo; los servicios subyacentes se rigen por los términos de MuAPI) |
| Formato de pesos | No disponible: el repositorio declara explícitamente no contener pesos. Los artefactos auxiliares son `generate.py`, `mcp_config.json` y `openapi.json` |

## Arquitectura y entrenamiento

No existe arquitectura de modelo que describir. El repositorio documenta una capa de orquestación sobre cinco rutas HTTP:

- `POST /add-image-watermark`: marca de agua en imágenes procesada localmente con PIL; parámetros `image_url`, `watermark_image_url`, `position`, `opacity` (0-1, por defecto 0.7) y `scale` (0.1-1, por defecto 0.2).
- `POST /add-video-watermark`: marca de agua en vídeo procesada localmente con FFmpeg; añade `width` y `height` en rango 256-1536 (1024 por defecto) y `scale` con valor por defecto 0.15.
- `POST /gemini-omni-audio`: creación de perfiles de voz con timbre, estilo y emoción personalizables. Acepta 30 identificadores de voz predefinidos (`achernar`, `achird`, `algenib`, `algieba`, `alnilam`, `aoede`, `autonoe`, `callirrhoe`, `charon`, `despina`, `enceladus`, `erinome`, `fenrir`, `gacrux`, `iapetus`, `kore`, `laomedeia`, `leda`, `orus`, `puck`, `pulcherrima`, `rasalgethi`, `sadachbia`, `sadaltager`, `schedar`, `sulafat`, `umbriel`, `vindemiatrix`, `zephyr`, `zubenelgenubi`), un nombre de hasta 210 caracteres, una descripción de voz de hasta 20.000 caracteres y un diálogo de ejemplo de hasta 120 caracteres.
- `POST /gemini-omni-character`: construcción de personajes reutilizables a partir de una imagen de referencia y una descripción textual, con la opción de enlazar un perfil de voz.
- `POST /suno-voice-clone`: clonación de voz cantada en dos tomas; exige un corte de entre 1 y 10 segundos (`vocal_start_s`, `vocal_end_s`), incluye una comprobación de vitalidad antifraude (el sistema devuelve una frase aleatoria para leer) y ofrece clonación gratuita durante el periodo de vista previa.

El patrón de consumo es siempre asíncrono: se envía la petición con la cabecera `x-api-key`, se obtiene un `request_id` y se consulta `GET /predictions/{REQUEST_ID}/result`. No se publica información sobre datos de entrenamiento, alineación (RLHF o DPO) ni innovaciones de inferencia de los modelos subyacentes, que quedan fuera del control del autor del repositorio.

## Capacidades

- Procesado de imagen con marca de agua configurable en posición, opacidad y escala, ejecutado localmente con PIL y sin coste por petición.
- Procesado de vídeo con marca de agua configurable, ejecutado localmente con FFmpeg, con control de resolución entre 256 y 1536 píxeles por dimensión.
- Creación de perfiles de voz reutilizables con descripción libre y diálogo de ejemplo, identificados por un `voice_id`.
- Generación de personajes persistentes a partir de imagen de referencia, texto y perfil de voz asociado.
- Clonación de voz cantada en dos tomas con verificación antifraude y soporte para diez idiomas en la ruta correspondiente.
- Enrutado mediante REST con clave única y patrón submit-and-poll, sin SDK obligatorio.
- Exposición de las mismas rutas como herramientas para agentes a través de un servidor MCP remoto (streamable HTTP, bearer token), compatible con Claude y Cursor mediante el archivo `mcp_config.json`.
- Especificación OpenAPI publicada (`openapi.json`) para generación automática de clientes.
- Estimación de coste previa mediante `POST /api/v1/models/{endpoint}/estimate-cost`.

## Casos de uso

- Integración en un agente conversacional vía MCP: registrar el servidor `https://api.muapi.ai/mcp` con un bearer token permite al agente invocar marcas de agua, perfiles de voz y personajes sin escribir código de cliente HTTP adicional.
- Generación de activos para creadores de contenido: un pipeline que aplique marcas de agua a imágenes y vídeos con posición, opacidad y escala paramétricas sirve para poblar catálogos publicitarios o de stock con branding consistente.
- Producción de vídeos con personajes recurrentes: combinando `gemini-omni-character` con un `voice_id` de `gemini-omni-audio` se mantiene coherencia visual y de voz entre tomas de una serie o campaña.
- Composicion de bandas sonoras con voz clonada: `suno-voice-clone` permite obtener un `voice_id` reutilizable en Suno a partir de una muestra de diez segundos, útil para demos musicales y prototipos.
- Verificación de flujos asíncronos en sistemas backend: el patrón `request_id` más consulta de resultado encaja con colas de trabajos y workers que no requieren conexión persistente.
- Generación automática de clientes a partir de la especificación OpenAPI: equipos que necesitan un SDK en un lenguaje no soportado nativamente pueden compilarlo desde `openapi.json` y consumir las cinco rutas con tipado estricto.
- Control presupuestario previo a ejecuciones masivas: consultar `estimate-cost` antes de lanzar lotes evita sorpresas cuando Muapi modifique tarifas o cuando las entradas de referencia incrementen el coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El repositorio no incluye métricas de calidad de los modelos subyacentes ni latencias medidas. Solo se publican los precios por petición leídos del endpoint `estimate-cost` el 30 de diciembre de 2026, que figuran a 0 USD para los cinco endpoints en su configuración por defecto.

## Requisitos de hardware

- No se requiere hardware de inferencia local: el modelo o los modelos subyacentes se ejecutan en la plataforma alojada de Muapi.
- Las rutas `add-image-watermark` y `add-video-watermark` se describen como procesamiento local con PIL y FFmpeg, por lo que el coste computacional recae en la infraestructura del cliente que las solicita; se recomienda memoria suficiente para decodificar los vídeos hasta 1536x1536.
- GPU recomendadas: no disponible (cálculo delegado al servicio).
- Cabe en GPU de consumo: no aplica para la inferencia; para las dos rutas de procesamiento local basta CPU.
- Opciones de despliegue del cliente: cliente HTTP con `curl`, script de envío y sondeo (`generate.py`) o conexión MCP en Claude y Cursor. No procede vLLM, llama.cpp, Ollama ni TGI, porque no hay pesos que servir.
- Latencia y throughput estimados: no disponible; el autor no publica tiempos de ejecución por endpoint.

## Comparativa con modelos similares

No disponible. No se conocen alternativas comparables de la misma categoría (repositorios de integración de varios endpoints de IA bajo una clave única con puerta MCP) en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni código de modelo: cualquier evaluación de calidad debe hacerse contra los modelos que Muapi expone, no contra este espacio de Hugging Face.
- Muapi es un servicio independiente y no la API oficial del fabricante de los modelos subyacentes; se ha de verificar el cumplimiento de los términos de uso de dichos fabricantes antes de producción.
- La licencia MIT declarada cubre únicamente el código de ejemplo; el uso de la API y los resultados se rigen por los términos de Muapi y la legislación aplicable.
- Los precios citados corresponden al 30 de diciembre de 2026 y Muapi advierte de que pueden cambiar; además, ciertos materiales de entrada pueden encarecer la petición. Requiere validación con `estimate-cost`.
- El procesamiento «gratuito» de las marcas de agua se describe como local (PIL/FFmpeg), lo que puede trasladar el coste al cliente, pero el repositorio no detalla cuánto trabajo se ejecuta en servidor frente a cliente.
- La clonación de voz incorpora una comprobación antifraude de frase aleatoria, pero persisten riesgos evidentes relacionados con el uso indebido de la voz y con la normativa sobre contenidos sintéticos en distintas jurisdicciones.
- El identificador del repositorio (`Free-AI-APIs`) y las etiquetas (`free-ai-`, `free-ai--api`) no describen un modelo concreto y pueden provocar confusión en catálogos de Hugging Face; conviene no confundirlo con un artefacto evaluable.
- El campo de idioma del repositorio declara únicamente inglés, pese a que `suno-voice-clone` acepta diez idiomas; la cobertura multilingüe real de los demás endpoints no está documentada.
- Sesgos conocidos y riesgo de alucinación de los modelos subyacentes: no disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Free-AI-APIs
- Página del servicio en MuAPI: https://muapi.ai/free-ai-apis
- Playground: https://muapi.ai/playground/add-image-watermark
- Obtención de clave de API: https://muapi.ai/access-keys
- Base URL de la API: https://api.muapi.ai/api/v1
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Archivos auxiliares del repositorio: `generate.py`, `mcp_config.json`, `openapi.json`
