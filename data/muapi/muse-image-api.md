# Muapi/Muse-Image-API

## Resumen

Muse Image API no es un modelo con pesos descargables, sino una guia de integracion para acceder al modelo de generacion y edicion de imagenes Muse Image (atribuido a Meta) a traves de la API REST alojada de MuAPI, un servicio independiente y de pago. El repositorio de Hugging Face no contiene pesos: la licencia MIT cubre unicamente el codigo de ejemplo, mientras que el uso del modelo se rige por los terminos de MuAPI.

La API expone dos endpoints: uno de text-to-image, que genera imagenes a partir de un prompt describiendo sujeto, escena, composicion, iluminacion y estilo, y otro de edicion por instruccion en lenguaje natural sobre hasta 10 imagenes de referencia simultaneas. El precio indicado en la model card es de 0,02 USD por peticion por defecto en ambos endpoints, consultado el 30 de diciembre de 2026, con posibilidad de variar.

Su relevancia practica radica en que ofrece acceso gestionado (sin infraestructura propia) a un modelo de imagen de Meta con soporte de MCP y especificacion OpenAPI, lo que facilita integrarlo en agentes y flujos automatizados. No se dispone de informacion sobre arquitectura interna, tamano de parametros ni contexto del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo alojado; el repositorio solo contiene guia de API) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT (solo cubre el codigo de ejemplo; el servicio es de pago y se rige por los terminos de MuAPI) |
| Formato de pesos | no disponible; no se distribuyen pesos (acceso via REST API) |

Especificaciones adicionales de la interfaz:

| Parametro | Valor |
|---|---|
| Pipeline | text-to-image (y edicion imagen-a-imagen) |
| Inferencia en Hugging Face | false |
| URL base | https://api.muapi.ai/api/v1 |
| Endpoints | POST /muse-image-text-to-image, POST /muse-image-edit |
| Relaciones de aspecto | 1:1 (por defecto), 16:9, 9:16, 4:3, 3:4, 21:9 |
| Formatos de salida | webp (por defecto), png, jpeg |
| Imagenes de referencia (edicion) | hasta 10 |
| Precio | 0,02 USD por peticion (por defecto), ambos endpoints |
| Protocolo de agentes | MCP sobre HTTP con streaming, token bearer en https://api.muapi.ai/mcp |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura del modelo subyacente (tipo de red, parametros, datos de entrenamiento, tecnicas de alineacion como RLHF o DPO ni innovaciones tecnicas). El repositorio no contiene pesos ni documentacion tecnica del modelo: unicamente describe la interfaz HTTP, los campos de peticion, la politica de precios y los ejemplos de llamada.

La unica informacion estructural relevante atane a la API: el endpoint de text-to-image acepta un prompt obligatorio, una relacion de aspecto opcional y un formato de salida opcional; el endpoint de edicion acepta ademas una lista de hasta 10 imagenes de referencia, lo que permite ediciones por instruccion, composiciones y transformaciones de estilo sobre varias fuentes. El flujo es asincrono: la peticion devuelve un `request_id` que debe consultarse en `/predictions/REQUEST_ID/result`.

## Capacidades

- Generacion de imagenes texto-a-imagen a partir de prompts que describen sujeto, escena, composicion, iluminacion, ambiente y estilo.
- Edicion de imagenes guiada por instrucciones en lenguaje natural.
- Composicion y transformacion de estilo combinando hasta 10 imagenes de referencia en una misma peticion.
- Control de relacion de aspecto entre seis opciones (1:1, 16:9, 9:16, 4:3, 3:4, 21:9).
- Seleccion de formato de salida entre webp, png y jpeg.
- Integracion con agentes mediante servidor MCP remoto (HTTP con streaming y token bearer).
- Especificacion OpenAPI disponible para generar clientes.
- Idiomas: solo ingles segun los metadatos del repositorio.
- No se documentan capacidades de vision, audio, tool calling generico ni razonamiento textual.

## Casos de uso

- Generacion de imagenes de producto para comercio electronico: el endpoint text-to-image produce imagenes de catalogo a partir de una descripcion de producto, iluminacion y fondo, con relacion de aspecto seleccionable (por ejemplo 1:1 para fichas de producto) y salida en webp para reducir peso.
- Edicion de fotografias por instruccion: usar `/muse-image-edit` con una imagen de referencia y un prompt para aplicar cambios concretos (fondo, iluminacion, estilo) sin escribir codigo de manipulacion de imagen.
- Composicion con multiples referencias: combinar hasta 10 imagenes en una peticion permite crear escenas con varios elementos de referencia o transferir estilo entre varias fuentes, util en campanas de diseno.
- Generacion de variantes creativas para marketing: automatizar lotes de imagenes con distintas relaciones de aspecto (16:9 para banners, 9:16 para movil, 21:9 para cabeceras) a un coste fijo por peticion de 0,02 USD.
- Integracion en flujos de agentes con MCP: registrar el servidor MCP de MuAPI en un cliente compatible (se muestra la configuracion para Claude con transporte HTTP y para Cursor) para que un agente genere o edite imagenes como paso adicional de una tarea.
- Prototipado rapido con bajo coste de infraestructura: el acceso es puramente REST, sin gestion de GPU ni descarga de pesos, adecuado para validar ideas o demos con un unico API key.
- Automatizacion via script submit-and-poll: el ejemplo `generate.py` permite enviar peticiones a cualquiera de los endpoints y consultar el resultado por `request_id`, facilitando su integracion en pipelines existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se requiere hardware propio para la inferencia: el modelo se ejecuta en la infraestructura de MuAPI y se consume por REST/MCP.
- VRAM para inferencia local: no disponible (no se distribuyen pesos).
- GPU recomendadas: no aplica para el consumo via API.
- Opciones de despliegue: API REST (https://api.muapi.ai/api/v1) y servidor MCP remoto (https://api.muapi.ai/mcp, streamable HTTP con token bearer). No se documentan despliegues locales como vLLM, llama.cpp u Ollama porque no hay pesos publicos.
- Latencia y throughput: no disponibles; el flujo asincrono usa `request_id` y sondeo al endpoint de resultado, pero no se ofrecen cifras de latencia.

## Comparativa con modelos similares

No se dispone de datos sobre arquitectura, rendimiento ni otras caracteristicas del modelo subyacente, por lo que la comparativa con alternativas de la misma categoria no esta disponible. Los datos contrastables de la oferta son operativos: precio de 0,02 USD por peticion por defecto, edicion con hasta 10 imagenes de referencia, seis relaciones de aspecto, tres formatos de salida y acceso via REST y MCP.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible ejecutar el modelo localmente ni auditarlo.
- MuAPI es un servicio independiente, no la API oficial de Meta; el modelo se atribuye a Meta segun la model card.
- La licencia MIT cubre solo el codigo de ejemplo; el uso del modelo se rige por los terminos de MuAPI y la legislacion aplicable.
- Precios sujetos a cambios y a costes adicionales por entradas como medios de referencia; se recomienda consultar `estimate-cost` antes de lotes grandes.
- Idiomas soportados: solo ingles segun los metadatos; no hay informacion sobre calidad con prompts en otros idiomas, incluido el castellano.
- No hay informacion sobre sesgos, riesgo de alucinacion visual, fidelidad a instrucciones ni comportamiento con contenido sensible.
- Sin datos de rendimiento ni benchmarks, la eleccion frente a alternativas no puede fundamentarse en metricas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales publicas de adopcion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Muse-Image-API
- Pagina del modelo en MuAPI: https://muapi.ai/muse-image
- Playground text-to-image: https://muapi.ai/playground/muse-image-text-to-image
- Obtencion de API key: https://muapi.ai/access-keys
- Servidor MCP: https://api.muapi.ai/mcp
- Ficheros del repositorio citados en la model card: `generate.py`, `mcp_config.json`, `openapi.json` (disponibles en https://huggingface.co/Muapi/Muse-Image-API/tree/main)
