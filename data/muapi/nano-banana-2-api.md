# Muapi/Nano-Banana-2-API

## Resumen

Muapi/Nano-Banana-2-API no es un modelo de pesos abiertos, sino una guia de integracion para acceder mediante API REST alojada y de pago a Nano Banana 2 (identificado en la model card como Gemini 3.1 Flash Image), el modelo de generacion de imagenes de Google. El repositorio lo mantiene Muapi, un servicio independiente que no es la API oficial de Google, y expone dos endpoints: `nano-banana-2` para generacion texto-a-imagen y `nano-banana-2-edit` para edicion imagen-a-imagen.

La propuesta de valor es el acceso gestionado con una unica clave, precios por peticion desde 0,06 USD a 1k de resolucion y soporte de hasta 4k, ademas de un servidor MCP remoto para integrarlo en clientes como Claude o Cursor. Es relevante para desarrolladores que quieren incorporar generacion y edicion de imagenes de alta fidelidad sin desplegar infraestructura propia ni gestionar cuotas de Google.

El repositorio no contiene pesos, no permite inferencia local (`inference: false`) y la licencia MIT cubre unicamente el codigo de ejemplo, no el modelo subyacente ni el servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo propietario de Google, solo accesible via API) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | en |
| Licencia | MIT (solo codigo de ejemplo; el modelo y el servicio no se cubren) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, el numero de parametros, los datos de entrenamiento ni el proceso de alineacion de Nano Banana 2. La model card lo describe como el modelo de generacion de imagenes mas avanzado de Google, con enfasis en velocidad, salida de alta fidelidad hasta 4k y consistencia de personajes, pero no aporta detalles tecnicos verificables.

Lo unico documentado es la capa de integracion de Muapi: una API REST con base `https://api.muapi.ai/api/v1`, autenticacion mediante cabecera `x-api-key`, un patron asincrono de envio y sondeo (`POST /nano-banana-2` devuelve un `request_id` que se consulta en `/predictions/REQUEST_ID/result`) y un servidor MCP remoto en `https://api.muapi.ai/mcp` con transporte streamable HTTP y token bearer.

## Capacidades

- Generacion de imagenes a partir de texto (`POST /nano-banana-2`) con prompt obligatorio.
- Edicion de imagenes (`POST /nano-banana-2-edit`) a partir de una lista de imagenes de referencia (`images_list`), orientada a consistencia de personajes.
- Resoluciones de salida seleccionables: 1k, 2k y 4k.
- Formatos de salida jpg y png.
- Relaciones de aspecto configurables: 1:1, 1:4, 1:8, 2:3, 3:2, 3:4, 4:1, 4:3, 4:5, 5:4, 8:1, 9:16, 16:9, 21:9 y Auto.
- Opcion `google_search` (desactivada por defecto) para fundamentar la generacion en busqueda web.
- Integracion con agentes y herramientas mediante MCP remoto y especificacion OpenAPI incluida en el repositorio.
- No se documentan capacidades de vision, audio, tool calling nativo ni modo de razonamiento.

## Casos de uso

- Generacion de imagenes para marketing y redes sociales: con `aspect_ratio` configurable (9:16, 1:1, 16:9) y salida en 1k por 0,06 USD, se pueden producir lotes de creatividades por canal sin infraestructura propia.
- Edicion y retoque de producto: el endpoint `nano-banana-2-edit` acepta `images_list` y un prompt, lo que permite sustituir fondos, cambiar iluminacion o adaptar una foto de catalogo a distintos formatos.
- Consistencia de personajes en series visuales: la model card destaca la consistencia de personajes como capacidad diferencial, util para storyboards, comics o campanas con un mismo protagonista a lo largo de varias piezas.
- Generacion asistida por busqueda web: activando `google_search` se pueden generar imagenes ancladas en informacion actual, por ejemplo ilustraciones de eventos o productos recientes.
- Integracion en asistentes y agentes via MCP: registrando el servidor MCP de Muapi en Claude o Cursor, un agente puede invocar la generacion de imagenes como una herramienta mas dentro de un flujo multi-paso.
- Prototipado rapido de interfaces y assets: la API REST con respuesta asincrona y el script `generate.py` permiten integrar la generacion en pipelines de CI o herramientas internas con pocas lineas de codigo.
- Produccion de material en alta resolucion: la opcion 4k a 0,12 USD por peticion cubre impresion o pantallas grandes sin necesidad de reescalado posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere hardware local: el modelo se ejecuta en la infraestructura de Muapi y se consume por HTTP. No hay VRAM ni GPU asociada al cliente.
- No cabe en GPU de consumo porque no se distribuyen pesos; no existe despliegue local con vLLM, llama.cpp, Ollama ni TGI.
- El cliente solo necesita conectividad HTTPS y una clave de API (`MUAPI_API_KEY`).
- El patron de consumo es asincrono: se envia la peticion, se recibe un `request_id` y se sondea el resultado, por lo que la latencia depende de la cola y la resolucion solicitada (no se publican cifras de latencia ni throughput).
- El coste por peticion es de 0,06 USD (1k), 0,09 USD (2k) y 0,12 USD (4k), tanto para generacion como para edicion, segun el endpoint `estimate-cost` consultado el 30 de diciembre de 2026.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nano Banana 2 (via Muapi) | no disponible | no disponible | no disponible | MIT solo para el codigo de ejemplo | API REST de pago y MCP |
| API oficial de Google (Gemini 3.1 Flash Image) | no disponible | no disponible | no disponible | condiciones de Google | API oficial de Google |
| Otros modelos texto-a-imagen open source | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible ejecutar el modelo en local ni auditarlo.
- Muapi es un servicio independiente y no la API oficial de Google; la disponibilidad, el comportamiento y el precio dependen de un intermediario.
- La licencia MIT cubre unicamente el codigo de ejemplo; el uso del modelo subyacente y del servicio se rige por los terminos de Muapi y de Google.
- Los precios son por peticion y pueden cambiar; las entradas adicionales, como medios de referencia, pueden incrementar el coste. Conviene consultar `estimate-cost` antes de ejecuciones grandes.
- El idioma declarado es unicamente ingles (`en`), lo que puede limitar la calidad de prompts en castellano.
- No se documentan sesgos, tasas de alucinacion visual ni evaluaciones de seguridad.
- Las salidas deben cumplir los terminos de Muapi y la legislacion aplicable; no se detallan restricciones adicionales de uso comercial.
- No hay informacion sobre latencia, limites de tasa ni SLA.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Nano-Banana-2-API
- Nano Banana 2 en Muapi: https://muapi.ai/nano-banana
- Playground: https://muapi.ai/playground/nano-banana-2
- Obtencion de clave de API: https://muapi.ai/access-keys
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Base de la API REST: https://api.muapi.ai/api/v1
