# Muapi/Grok-4-API

## Resumen

Muapi/Grok-4-API no es un modelo con pesos publicados: es un repositorio de integracion que documenta como invocar los modelos Grok 4 (versiones 4.3, 4.5, 4.6 y 4.7) de xAI a traves de la API REST alojada por MuAPI. MuAPI es un servicio independiente y no la API oficial de xAI, y el propio autor aclara en la model card que el repositorio no contiene pesos.

La relevancia de esta ficha es practica: sirve para evaluar rapidamente un acceso gestionado por tokens a un modelo multimodal de razonamiento con esfuerzo de razonamiento ajustable (`low`, `medium`, `high`, `xhigh`) y busqueda web integrada, sin necesidad de infraestructura GPU propia. El coste publicado va de 2,50 $/M tokens de entrada y 5,00 $/M de salida (grok-4-3) a 1,40 $/M de entrada y 4,20 $/M de salida (grok-4-7).

Al ser una capa de API, la arquitectura, el tamano de parametros, la longitud de contexto y los datos de entrenamiento no estan disponibles en la informacion proporcionada. La licencia MIT del repositorio cubre unicamente el codigo de ejemplo, no los modelos subyacentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo propietario de xAI accedido via API; la model card no detalla arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no aplica (inferencia alojada; no se distribuyen pesos) |
| Idiomas soportados | en |
| Licencia | MIT (solo el codigo de ejemplo del repositorio; los modelos subyacentes son propietarios) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna de Grok 4 ni de sus variantes 4.3, 4.5, 4.6 y 4.7. La model card unicamente caracteriza los endpoints como modelos multimodales de razonamiento que aceptan entradas mixtas de texto e imagen, con esfuerzo de razonamiento ajustable y herramientas de busqueda web integradas. No se publican datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

Lo que si esta documentado es la interfaz de integracion: base URL `https://api.muapi.ai/api/v1`, endpoints asincronos (`POST /grok-4-3`, `/grok-4-5`, `/grok-4-6`, `/grok-4-7`) y variantes de streaming en vivo via SSE (`/grok-4-3/stream`, etc.), con recuperacion de resultados mediante `GET /predictions/REQUEST_ID/result`. Se incluye tambien un servidor MCP remoto en `https://api.muapi.ai/mcp` (streamable HTTP con bearer token), pensado para integrar el modelo en clientes como Claude o Cursor.

## Capacidades

- Generacion de texto a partir de instrucciones en ingles (`pipeline_tag: text-generation`), con campo `prompt` obligatorio y `system_prompt` opcional.
- Entrada multimodal de imagen: los campos `image_url` e `image_urls` permiten adjuntar una o varias imagenes junto al texto; la model card describe los endpoints como modelos multimodales de razonamiento con entradas mixtas de texto e imagen.
- Esfuerzo de razonamiento ajustable mediante `reasoning_effort`, con valores `low`, `medium`, `high` y `xhigh` (por defecto `low`).
- Busqueda web integrada, activable con el campo booleano `web_search` (por defecto `false`).
- Ejecucion asincrona con `request_id` y sondeo de resultados, ademas de streaming en tiempo real via SSE.
- Integracion con agentes y herramientas a traves del servidor MCP remoto y de la especificacion OpenAPI incluida en el repositorio.
- Capacidades multilingues: la unica lengua declarada es `en`; no hay evidencia en la informacion disponible de soporte para otros idiomas.
- No se documenta soporte de tool calling / function calling en sentido estricto, ni audio, ni modo de pensamiento con etiquetas think; el control de razonamiento se expone solo a traves de `reasoning_effort`.

## Casos de uso

- Analisis de documentos con imagenes: enviando capturas, diagramas o paginas escaneadas en `image_urls` junto a una pregunta y `reasoning_effort` en `high`, el endpoint devuelve una respuesta razonada; util para extraccion de datos de facturas o revision de disenos.
- Investigacion con informacion actual: activando `web_search` en una tarea de sintesis, el modelo incorpora resultados de busqueda sin que el cliente tenga que construir su propio pipeline de recuperacion.
- Asistente integrado en un IDE o cliente de escritorio: mediante el servidor MCP en `https://api.muapi.ai/mcp`, herramientas como Claude o Cursor pueden invocar Grok 4 con una clave bearer, sin escribir codigo de integracion HTTP.
- Generacion de texto en lote via API asincrona: el patron `request_id` mas sondeo de resultados permite encolar muchas peticiones sin mantener conexiones abiertas, adecuado para tareas de clasificacion o resumen por lotes.
- Interfaces conversacionales con salida progresiva: el endpoint `/stream` via SSE permite mostrar la respuesta token a token en aplicaciones web donde la latencia percibida importa.
- Control de costes por complejidad de tarea: fijar `reasoning_effort` en `low` para tareas triviales y en `high` o `xhigh` solo para problemas complejos reduce el consumo de tokens de salida facturados a 4,20-5,00 $/M.
- Comparativa rapida entre versiones del modelo: al exponer cuatro endpoints con precios distintos (de 2,50/5,00 $/M a 1,40/4,20 $/M), permite evaluar versiones 4.3 a 4.7 con el mismo codigo de cliente cambiando solo la ruta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se requiere GPU: la inferencia se ejecuta en la infraestructura de MuAPI y se accede mediante HTTPS.
- No aplica VRAM local; el unico requisito de cliente es conectividad a `https://api.muapi.ai/api/v1` y una clave de API (`MUAPI_API_KEY`, enviada en la cabecera `x-api-key`).
- No hay despliegue posible con vLLM, llama.cpp, Ollama o TGI, ya que el repositorio no contiene pesos y la model card indica `inference: false`.
- Latencia y throughput: no disponibles. El flujo asincrono con `request_id` y el streaming SSE son los mecanismos documentados para gestionar los tiempos de respuesta, pero no se publican cifras de latencia ni de tokens por segundo.
- Coste operativo estimado: basado en tokens, entre 1,40 y 2,50 $ por millon de tokens de entrada y entre 4,20 y 5,00 $ por millon de tokens de salida, segun la version del endpoint.

## Comparativa con modelos similares

| Aspecto | Muapi/Grok-4-API (Grok 4 via MuAPI) | API oficial de xAI | Modelos open weight de razonamiento (p. ej. familias Llama, Qwen) |
|---|---|---|---|
| Parametros | no disponible | no disponible | disponible en la model card de cada modelo |
| Contexto | no disponible | no disponible | disponible en la model card de cada modelo |
| Rendimiento | sin benchmarks en la informacion disponible | no disponible en esta busqueda | varian por modelo |
| Licencia | MIT solo para codigo de ejemplo; modelo propietario | propietaria | habitual: licencias abiertas (Apache 2.0, Llama Community, MIT) |
| Disponibilidad | API gestionada por un tercero independiente de xAI | API del proveedor original | pesos descargables y autoalojables |
| Despliegue local | no | no | si |

La comparativa concreta con modelos de parametros y benchmark equivalentes no esta disponible, ya que no se ofrecen datos tecnicos del modelo subyacente ni resultados medidos.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible ejecutar el modelo en local ni auditar su comportamiento con replicaciones propias.
- MuAPI es un servicio independiente y no la API oficial de xAI; no hay garantia documentada de paridad de versiones, disponibilidad ni continuidad del servicio.
- La licencia MIT cubre unicamente el codigo de ejemplo; el uso de los modelos subyacentes se rige por las condiciones de MuAPI y de xAI, que no se detallan en la informacion disponible.
- Idioma declarado: solo `en`. El comportamiento en castellano no esta garantizado ni evaluado en la documentacion.
- No se publican cifras de longitud de contexto, parametros, benchmarks ni limites de tasa, lo que dificulta dimensionar aplicaciones en produccion.
- Los precios y la lista de versiones disponibles (4.3 a 4.7) pueden cambiar; la propia model card remite a la pagina de precios actual.
- Riesgo de alucinacion inherente a los modelos generativos: no hay informacion sobre tasas medidas de error ni sobre calibracion de la busqueda web.
- La salida debe respetar los terminos de MuAPI y la legislacion aplicable segun la propia model card.
- Existe el riesgo de confusion entre este repositorio de integracion y un modelo open source real: el identificador `Muapi/Grok-4-API` puede llevar a pensar que se distribuyen pesos, cuando no es asi.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Grok-4-API
- Grok 4 en MuAPI: https://muapi.ai/grok-4
- Playground: https://muapi.ai/playground/grok-4-3
- Obtener clave de API: https://muapi.ai/access-keys
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Documentacion del modelo subyacente (xAI): no disponible en la informacion proporcionada
- Paper o nota tecnica de Grok 4: no disponible en la informacion proporcionada
