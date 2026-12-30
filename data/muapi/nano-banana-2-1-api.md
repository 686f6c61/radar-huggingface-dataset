# Muapi/Nano-Banana-2.1-API

## Resumen

Muapi/Nano-Banana-2.1-API es un repositorio de integracion, no un modelo con pesos descargables. Documenta y ejemplifica el acceso mediante API REST alojada de MuAPI a Nano Banana 2.1, el modelo de generacion y edicion de imagenes de Google basado en Gemini, con salida de hasta 4K. El repositorio incluye codigo de ejemplo, especificacion OpenAPI y configuracion de MCP, pero no contiene archivos de pesos.

El problema que resuelve es el de dar acceso programatico a un modelo de generacion de imagenes de terceros sin requerir infraestructura propia: un unico endpoint y una clave de API permiten generar imagenes desde texto o editar imagenes existentes (hasta 14 imagenes de referencia en la ruta de edicion). Es relevante por su modelo de coste por peticion, con precios publicados de 0,04 USD (1K), 0,06 USD (2K) y 0,135 USD (4K) por peticion, y por la integracion con agentes mediante un servidor MCP remoto. MuAPI es un servicio independiente y no la API oficial de Google.

La arquitectura interna del modelo subyacente, el numero de parametros y los datos de entrenamiento no se detallan en la informacion disponible. La licencia MIT del repositorio cubre unicamente el codigo de ejemplo, no los pesos ni el servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de imagen de Google basado en Gemini, segun la model card) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se distribuyen pesos) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (solo codigo de ejemplo del repositorio) |
| Formato de pesos | No disponible: el repositorio no contiene pesos; acceso via API REST |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura subyacente de Nano Banana 2.1 mas alla de que la model card lo describe como el modelo de imagenes de Google basado en Gemini, con generacion y edicion de imagenes hasta 4K, buena adherencia al prompt y texto legible dentro de la imagen. No hay datos sobre numero de parametros, tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

Lo que si se documenta es la capa de integracion de MuAPI: dos endpoints HTTP (`POST /nano-banana-2-1` para texto a imagen y `POST /nano-banana-2-1-edit` para edicion), con estimacion de coste consultable via `POST /models/nano-banana-2-1/estimate-cost` y un servidor MCP remoto en `https://api.muapi.ai/mcp` con transporte streamable HTTP y autenticacion por bearer token. La edicion admite hasta 14 imagenes de entrada (`images_list`) y relaciones de aspecto que van de 1:1 a 8:1 o 1:8, con formatos de salida JPG y PNG.

## Capacidades

- Generacion de imagenes a partir de texto (texto a imagen) con resoluciones de 1K, 2K y 4K.
- Edicion de imagenes a partir de hasta 14 imagenes de referencia.
- Relaciones de aspecto configurables: 1:1, 1:4, 1:8, 2:3, 3:2, 3:4, 4:1, 4:3, 4:5, 5:4, 8:1, 9:16, 16:9, 21:9 y Auto.
- Renderizado de texto legible dentro de la imagen, segun la descripcion del autor.
- Adherencia al prompt reforzada, segun la descripcion del autor.
- Acceso programatico via API REST con clave (`x-api-key`) y patron de envio y consulta asincrona por `request_id`.
- Integracion con agentes mediante servidor MCP remoto, configurable en Claude y Cursor.
- Solo idioma ingles (`en`).

## Casos de uso

- Procesamiento por lotes de imagenes de producto: usar `/nano-banana-2-1` con el campo `prompt` y `aspect_ratio` fijo para generar fichas de catalogo coherentes en formato 1:1 o 4:3, consultando el coste con `estimate-cost` antes de cada lote.
- Edicion de material de marketing con varias referencias: la ruta `/nano-banana-2-1-edit` acepta hasta 14 imagenes, lo que permite mantener personajes o productos consistentes entre variantes.
- Generacion de ilustraciones para blog o redes: la opcion `resolution` de 1K a 0,04 USD por peticion permite pre-visualizar composiciones a bajo coste y regenerar a 4K solo las seleccionadas.
- Integracion en agentes conversacionales: registrar el servidor MCP remoto de MuAPI en Claude o Cursor permite a un agente invocar la generacion o edicion como una herramienta mas dentro de un flujo multi-paso.
- Creacion de banners y piezas con texto incrustado: la model card afirma texto legible en imagen, adecuado para piezas con titulares y relaciones de aspecto panoramicas (16:9, 21:9) o verticales (9:16).
- Automatizacion de prototipado visual en pipelines de CI: el codigo de ejemplo en Python (`generate.py`) permite enviar peticiones y consultar el resultado por `request_id`, integrable en un script de generacion de assets para entornos de desarrollo.
- Generacion bajo demanda desde aplicaciones web: usar los endpoints como backend de un editor ligero, delegando el coste por peticion en el usuario final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplicable. El modelo no se distribuye; la inferencia la ejecuta MuAPI en su infraestructura.
- GPU recomendadas: no aplicable en el cliente; no se especifican las GPU del servidor.
- Encaje en GPU de consumo: no aplicable.
- Despliegue: consumo exclusivamente mediante API REST (`https://api.muapi.ai/api/v1`) o servidor MCP remoto (`https://api.muapi.ai/mcp`). No hay opciones de despliegue local con vLLM, llama.cpp, Ollama o TGI, ya que no existen pesos.
- Latencia y throughput: no disponibles. El flujo es asincrono: se envia la peticion, se obtiene un `request_id` y se consulta `/predictions/REQUEST_ID/result`.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Resolucion de salida | Licencia | Coste | Disponibilidad |
|---|---|---|---|---|---|
| Nano Banana 2.1 via MuAPI (este repositorio) | API REST y MCP de terceros | Hasta 4K | MIT solo para codigo de ejemplo | 0,04 a 0,135 USD por peticion | Alojada, requiere clave de MuAPI |
| API oficial de Google para Nano Banana 2.1 | API de Google | No disponible en la informacion proporcionada | No disponible | No disponible | Oficial del fabricante |
| Otros generadores de imagen via API de terceros | API REST | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar parametros, contexto o rendimiento con alternativas concretas.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo: no es posible ejecutarlo en local ni auditarlo.
- MuAPI es un servicio independiente y no la API oficial de Google; los terminos, la disponibilidad y los precios dependen de un tercero.
- Los precios indicados (0,04 / 0,06 / 0,135 USD por peticion para 1K / 2K / 4K) se leyeron del endpoint `estimate-cost` el 30 de diciembre de 2026 y pueden cambiar; las entradas como medios de referencia pueden incrementar el coste.
- La licencia MIT cubre unicamente el codigo de ejemplo, no el uso del servicio ni las imagenes generadas.
- Las salidas deben cumplir los terminos de MuAPI y la legislacion aplicable; no se detallan restricciones adicionales de uso comercial en la informacion disponible.
- Idioma soportado declarado: solo ingles.
- No hay informacion sobre sesgos, tasas de alucinacion visual ni limites de contexto del modelo subyacente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso.
- Para agentes, la integracion MCP requiere gestionar el bearer token con la misma cautela que una clave de API.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Nano-Banana-2.1-API
- Pagina del servicio en MuAPI: https://muapi.ai/nano-banana-2.1
- Playground: https://muapi.ai/playground/nano-banana-2-1
- Obtener clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Nano-Banana-2.1-API
- Base URL de la API: https://api.muapi.ai/api/v1
- Servidor MCP remoto: https://api.muapi.ai/mcp
