# beatapi/Midjourney-API

## Resumen

`beatapi/Midjourney-API` no es un modelo de IA con pesos publicados, sino un repositorio de Hugging Face mantenido por BeatAPI que documenta la integración REST y MCP con dos modelos propietarios de generación de imágenes de Midjourney: `mj-v9` (Midjourney V9) y `mj-v8.2` (Midjourney V8.2). El repositorio contiene guías de integración verificadas, un subconjunto OpenAPI 3.1 (`openapi_midjourney.json`) y configuraciones de cliente MCP remoto (`mcp_config.json`); no incluye checkpoints `.safetensors` ni artefactos de entrenamiento.

El problema que resuelve es el acceso programático a Midjourney: sus interfaces de consumidor (Web y Discord) están orientadas a creadores individuales y el acceso mediante API se reserva a partners empresariales. BeatAPI expone ambas versiones a través de un endpoint REST con pago por uso (`POST https://api.beatapi.io/v1/images/tasks`) y un servidor MCP remoto alojado (`https://beatapi.io/mcp`), con mínimo de 0 USD al mes, validación previa a la facturación que devuelve HTTP 400 sin coste y reembolsos automáticos en tareas fallidas.

Es relevante ahora porque permite integrar la estética editorial de Midjourney (rejillas de 4 imágenes, variaciones, renders de alta resolución) en pipelines de agentes y flujos automatizados sin mantener un bot de Discord. Las capacidades del modelo subyacente son de caja negra: no se publican arquitectura, parámetros ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos propietarios de Midjourney, sin checkpoints públicos) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se distribuyen pesos) |
| Idiomas soportados | en, zh, ja, ko |
| Licencia | MIT (licencia del repositorio de integracion; los modelos subyacentes son de peso cerrado y uso comercial) |
| Formato de pesos | No disponible (el repositorio no contiene pesos; incluye OpenAPI 3.1 JSON y configuracion MCP) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura de Midjourney V9 ni V8.2: son modelos comerciales de peso cerrado sin checkpoints `.safetensors` publicos, y la model card indica explicitamente que el repositorio no contiene pesos ni artefactos de entrenamiento. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de alineacion como RLHF o DPO.

La innovacion destacable del repositorio es de tipo de integracion, no de modelado: un endpoint REST unificado que selecciona la version mediante el campo `model` (`mj-v9` o `mj-v8.2`) y rechaza el flag `--v` con HTTP 400 y coste cero; cabecera `Idempotency-Key` para evitar facturacion duplicada durante 24 horas; validacion previa a la facturacion; reembolsos automaticos en tareas fallidas; webhooks firmados (`POST /v1/webhooks`); y un servidor MCP remoto para uso como herramienta de agentes.

## Capacidades

- Generacion de texto a imagen (text-to-image) con prompts en lenguaje natural y parametros de estilo (`--s`, `--ar`).
- Imagen a imagen (image-to-image) y accion `blend`.
- Rejillas de 4 imagenes por tarea en calidad estandar y HD.
- Variaciones encadenadas sobre un resultado previo (`action: "variation"` con `source_task_id` e `index`, equivalente al boton V3 en la interfaz de Discord).
- Render de alta resolucion con `"quality": "4k"`: una unica imagen de lado mayor de aproximadamente 6K (por ejemplo, 5824 x 3264 en 16:9).
- Control de relacion de aspecto mediante el campo `aspect_ratio`.
- Acceso programatico mediante API REST y como herramienta de agentes a traves de MCP remoto.
- Soporte linguistico declarado para ingles, chino, japones y coreano.
- Sin datos disponibles sobre tool calling nativo sobre el contenido generado, razonamiento o capacidades de vision.

## Casos de uso

- Generacion automatizada de creatividades para campanas: una tarea `mj-v9` con `aspect_ratio` 16:9 y calidad HD devuelve cuatro PNG en 1-2 minutos, utiles para test A/B de anuncios sin intervencion manual.
- Produccion editorial y portadas: la rejilla de cuatro variantes permite seleccionar la mejor composicion y encadenar una accion `variation` sobre el indice elegido para refinar el resultado.
- Assets de producto en comercio electronico: la calidad `4k` entrega una imagen de lado mayor de unos 6K, adecuada para fichas de producto o impresion, en aproximadamente 3 minutos por tarea.
- Agentes autonomos con MCP remoto: un agente conectado a `https://beatapi.io/mcp` puede invocar la generacion de imagenes como herramienta sin integrar codigo especifico de Discord ni gestionar sesiones.
- Pipelines de contenido para marketing multilingue: el endpoint acepta prompts en ingles, chino, japones y coreano, lo que permite generar variantes localizadas por mercado desde un mismo orquestador.
- Generacion bajo demanda con control de costes: la cabecera `Idempotency-Key` evita dobles cargos en reintentos de red y la validacion previa devuelve HTTP 400 sin coste ante payloads invalidos, lo que simplifica la gestion de errores en produccion.
- Automatizacion de prototipado visual: la accion `blend` y la variacion encadenada permiten explorar direcciones visuales de forma iterativa desde un script en Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica: el modelo no se distribuye en pesos y la inferencia se ejecuta en la infraestructura de BeatAPI. No se requiere VRAM local.
- Consumo en cliente: unicamente ancho de banda y almacenamiento para descargar los PNG resultantes (las salidas deben descargarse en un plazo de 7 dias).
- Despliegue: llamadas HTTPS a `https://api.beatapi.io/v1/images/tasks` o conexion MCP a `https://beatapi.io/mcp`; no hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no existen pesos publicos.
- Latencia documentada de las tareas: 1-2 minutos para tareas estandar, HD, `variation` y `blend`; aproximadamente 3 minutos para `4k`. Se recomienda un sondeo de hasta 10 minutos o el uso de webhooks firmados.
- Precio de referencia: la calidad `4k` cuesta 0,10 USD por llamada segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Midjourney V9 / V8.2 via BeatAPI | No disponible | No disponible | No disponible | Modelos propietarios; repositorio bajo MIT | Solo API REST y MCP de pago por uso |
| Modelos open weights de text-to-image (p. ej. familias tipo Stable Diffusion) | No disponible en la informacion proporcionada | No disponible | No disponible | Habitualmente abiertas | Pesos descargables, inferencia local |
| APIs de generacion de imagenes de otros proveedores | No disponible | No disponible | No disponible | Propietarias | API REST |

No se dispone de datos de benchmarks ni de especificaciones verificadas de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible ejecutar el modelo en local ni auditarlo; toda la capacidad depende del servicio de terceros.
- No hay informacion publica sobre arquitectura, parametros, datos de entrenamiento ni alineacion, lo que impide evaluar sesgos de forma independiente.
- Riesgo de artefactos visuales y de adherencia incompleta al prompt inherente a la generacion de imagenes; no se dispone de tasas de fallo publicadas.
- La licencia MIT cubre el contenido del repositorio (guias y ficheros de configuracion), no los modelos subyacentes, que son comerciales y de peso cerrado; el uso comercial esta sujeto a las condiciones de BeatAPI.
- Los prompts no deben incluir `--v`: el endpoint rechaza esa bandera con HTTP 400 y la version se selecciona en el campo `model`.
- Las URLs de salida caducan: los resultados deben descargarse en un plazo de 7 dias.
- Los resultados `4k` no admiten `images` ni acciones de seguimiento.
- Los modelos publicados (V9 y V8.2) y los precios citados corresponden a la informacion del repositorio a 30 de diciembre de 2026; pueden cambiar sin aviso.
- Dependencia de un unico proveedor, BeatAPI, para el acceso programatico a Midjourney.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beatapi/Midjourney-API
- Pagina del servicio: https://beatapi.io/midjourney-api
- Documentacion de Midjourney V9: https://beatapi.io/docs/api-reference/image-api/mj-v9
- Documentacion de Midjourney V8.2: https://beatapi.io/docs/api-reference/image-api/mj-v8-2
- Space de utilidades (constructor de payloads, validador de flags, calculadora de costes): https://huggingface.co/spaces/beatapi/Midjourney-API-Studio
- Dataset de benchmarks de la API: https://huggingface.co/datasets/beatapi/midjourney-api-benchmarks
- Gestion de claves API: https://beatapi.io/dashboard/apikeys
- Endpoint MCP remoto: https://beatapi.io/mcp
