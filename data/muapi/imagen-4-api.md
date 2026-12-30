# Muapi/Imagen-4-API

## Resumen

Muapi/Imagen-4-API no es un modelo de pesos abiertos, sino un repositorio de integracion que documenta el acceso a Google Imagen 4 a traves de la API REST alojada de MuAPI, un servicio independiente y de pago. El repositorio no contiene pesos del modelo: incluye ejemplos de codigo, configuracion de MCP y especificacion OpenAPI para invocar los endpoints de generacion text-to-image de Imagen 4.

La propuesta resuelve el acceso a un modelo de difusion text-to-image de Google DeepMind sin necesidad de infraestructura propia, con tres variantes por precio y calidad: `google-imagen4` (0,04 USD por peticion por defecto), `google-imagen4-fast` (0,02 USD) y `google-imagen4-ultra` (0,06 USD). Segun la model card, Imagen 4 produce imagenes fotorrealistas con renderizado de texto preciso, resolucion de hasta 2K y marcas de agua SynthID.

Es relevante para desarrolladores que quieren integrar generacion de imagenes en pipelines o agentes mediante una unica clave de API, sin descargar ni servir el modelo. La licencia MIT del repositorio cubre unicamente el codigo de ejemplo, no el modelo subyacente ni el servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion text-to-image de Google DeepMind, detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no aplica (acceso mediante API alojada, sin pesos descargables) |
| Idiomas soportados | en (prompts en ingles segun los metadatos del repositorio) |
| Licencia | MIT (solo cubre el codigo de ejemplo; el modelo y el servicio se rigen por los terminos de MuAPI y de Google) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna de Imagen 4: no se detallan tipo de difusion, backbone, numero de parametros, datos de entrenamiento, numero de tokens ni proceso de ajuste (RLHF, DPO u otros). La model card solo indica que es el modelo text-to-image de Google DeepMind, con salida de hasta 2K, generacion en segundos y marcas de agua SynthID incrustadas en las imagenes generadas.

El repositorio expone tres endpoints REST bajo `https://api.muapi.ai/api/v1`: `POST /google-imagen4`, `POST /google-imagen4-fast` y `POST /google-imagen4-ultra`. Los campos aceptados son `prompt` (obligatorio), `aspect_ratio` (`9:16`, `16:9`, `1:1`, `4:3`, `3:4`; por defecto `1:1`) y `num_images` (`1` a `4`; por defecto `1`). El flujo es asincrono: se envia la peticion, se obtiene un `request_id` y se consulta `GET /predictions/REQUEST_ID/result`. Existe un endpoint `POST /models/google-imagen4/estimate-cost` para consultar el coste antes de ejecutar.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con prompts en ingles.
- Tres variantes: `fast` para borradores y prototipado rapido, `imagen4` como opcion general y `ultra` para fotorrealismo y texturas de nivel produccion.
- Renderizado de texto dentro de la imagen y resolucion de salida de hasta 2K, segun la model card.
- Control de relacion de aspecto entre cinco opciones y generacion de hasta cuatro imagenes por peticion.
- Incrustacion de marcas de agua SynthID en las imagenes generadas.
- Integracion mediante MCP remoto (`https://api.muapi.ai/mcp`, streamable HTTP con bearer token) para usar desde agentes y clientes compatibles.
- No se documentan capacidades de: generacion de video, audio, edicion de imagen con imagen de referencia, tool calling sobre texto ni razonamiento multilingue.

## Casos de uso

- Prototipado de conceptos visuales: usar `google-imagen4-fast` a 0,02 USD por peticion para generar lotes de borradores y seleccionar direcciones creativas antes de pasar a `ultra`.
- Marketing y publicidad: generar piezas en relaciones 16:9, 9:16 y 1:1 con un mismo prompt para adaptar campanas a distintos formatos con un solo flujo de API.
- Storyboards y previsualizacion de escenas: encadenar peticiones con `num_images` de hasta 4 para obtener variantes de plano y revisar composicion antes de produccion.
- Integracion en agentes conversacionales: registrar el servidor MCP de MuAPI en clientes compatibles (por ejemplo, `claude mcp add --transport http muapi ...`) para que un agente pueda generar imagenes bajo demanda.
- Generacion de ilustraciones para contenido editorial: automatizar imagenes de acompanamiento en un CMS llamando al endpoint desde un job programado y consultando el `request_id` hasta obtener el resultado.
- Generacion de imagenes con texto legible: usar la variante `ultra` cuando la imagen deba incluir rotulos o titulos, aprovechando el renderizado de texto que destaca la model card.
- Canalizacion de costes: consultar `estimate-cost` antes de ejecuciones masivas para presupuestar por peticion y por variante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, preferencia humana ni comparativas con otros modelos).

## Requisitos de hardware

- VRAM para inferencia: no aplica en local; el modelo se ejecuta en la infraestructura de MuAPI y se consume por HTTP.
- GPU recomendadas: no aplica; no hay requisitos de GPU para el cliente.
- Cabe en GPU consumer: no aplica, al no haber pesos descargables en el repositorio.
- Opciones de despliegue: llamadas REST con `curl` o Python (`generate.py`), servidor MCP remoto en `https://api.muapi.ai/mcp` y cliente basado en `openapi.json`.
- Latencia y throughput: no disponibles de forma numerica; la model card afirma generacion "en segundos". El patron es asincrono (submit y poll), por lo que la latencia percibida depende del sondeo.
- Coste por peticion por defecto: 0,04 USD (`google-imagen4`), 0,02 USD (`google-imagen4-fast`) y 0,06 USD (`google-imagen4-ultra`), leidos del endpoint `estimate-cost` el 30 de diciembre de 2026.

## Comparativa con modelos similares

La informacion disponible no incluye datos de rendimiento ni especificaciones de modelos alternativos, por lo que la comparativa cuantitativa no esta disponible. Como referencia de categoria, este repositorio se posiciona frente a otras vias de acceso a Imagen 4:

| Alternativa | Tipo de acceso | Precio | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muapi/Imagen-4-API (`fast`) | API REST + MCP de terceros | 0,02 USD/peticion | MIT solo para el codigo | Publica, requiere clave |
| Muapi/Imagen-4-API (`imagen4`) | API REST + MCP de terceros | 0,04 USD/peticion | MIT solo para el codigo | Publica, requiere clave |
| Muapi/Imagen-4-API (`ultra`) | API REST + MCP de terceros | 0,06 USD/peticion | MIT solo para el codigo | Publica, requiere clave |
| API oficial de Google | no disponible en la informacion | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible ejecutar el modelo en local ni auditar su comportamiento.
- MuAPI es un servicio independiente y no la API oficial de Google; la disponibilidad, los precios y los terminos pueden cambiar sin aviso.
- La licencia MIT cubre unicamente el codigo de ejemplo; el uso del modelo y de las imagenes generadas se rige por los terminos de MuAPI y la legislacion aplicable.
- Los prompts se documentan en ingles (`en`); el comportamiento con otros idiomas no esta especificado.
- Los precios indicados corresponden a peticiones por defecto y pueden incrementarse con opciones o medios de referencia; conviene consultar `estimate-cost` antes de ejecuciones grandes.
- El flujo asincrono exige gestionar `request_id` y sondeo; no se documentan limites de tasa ni politicas de reintento.
- Riesgo de sesgo y de alucinacion visual: no hay informacion publicada en la model card sobre evaluaciones de sesgo o fidelidad.
- Las imagenes llevan marcas de agua SynthID, lo que puede afectar a flujos que requieran imagen sin marca.
- No se especifica la resolucion exacta por relacion de aspecto ni los formatos de salida; solo se menciona "hasta 2K".

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Imagen-4-API
- Pagina del producto en MuAPI: https://muapi.ai/imagen-4
- Playground: https://muapi.ai/playground/google-imagen4
- Obtencion de clave de API: https://muapi.ai/access-keys
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Base URL de la API: https://api.muapi.ai/api/v1
- Archivos del repositorio citados en la model card: `generate.py`, `mcp_config.json`, `openapi.json`
