# Muapi/Kling-4.0-Image-API

## Resumen

Este repositorio no contiene pesos de modelo: es una guia de integracion para acceder a Kling 4.0 Image, un modelo de generacion y edicion de imagenes de Kling AI, a traves de la API REST alojada de MuAPI. MuAPI es un servicio independiente y no la API oficial de Kling AI, y la licencia MIT declarada cubre unicamente el codigo de ejemplo del repositorio.

La propuesta cubre cuatro endpoints: generacion de conjuntos coherentes de imagenes (image set), texto a imagen, edicion de imagenes con hasta 10 referencias e imagenes largas orientadas a fichas de producto de comercio electronico o disenos de pagina web. Las salidas llegan a 2K, 4K y 8K, con nueve relaciones de aspecto y prompts de hasta 20.000 caracteres.

Es relevante ahora por su modelo de acceso: una sola clave, facturacion por peticion desde 0,063 USD (2K en texto a imagen) y un servidor MCP remoto que permite conectar la generacion de imagenes a agentes como Claude o Cursor sin infraestructura propia. No se publican datos de arquitectura, parametros ni entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (servicio de API alojada; no se publican detalles del modelo subyacente) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (prompt de hasta 20.000 caracteres) |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | en |
| Licencia | MIT (cubre solo el codigo de ejemplo; el servicio es de pago) |
| Formato de pesos | no disponible (no hay pesos en el repositorio; acceso via REST y MCP) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna, el numero de parametros, los datos de entrenamiento ni el uso de tecnicas como RLHF, DPO o decodificacion especulativa. El repositorio es exclusivamente una capa de integracion: expone endpoints REST (`POST /kling-4.0-image-set`, `/kling-4.0-text-to-image`, `/kling-4.0-image-edit`, `/kling-4.0-long-image`) bajo la base `https://api.muapi.ai/api/v1` y un servidor MCP remoto en `https://api.muapi.ai/mcp` con transporte streamable HTTP y autenticacion por bearer token.

La unica innovacion tecnica documentada es funcional: modo `series` para generar conjuntos coherentes de 2 a 10 imagenes, soporte de hasta 10 imagenes de referencia y hasta 10 "elementos" o sujetos con nombre, resoluciones de hasta 8K, nueve relaciones de aspecto (auto, 9:16, 2:3, 3:4, 1:1, 4:3, 3:2, 16:9, 21:9) y el endpoint de imagen larga con modos `ecommerce` y `webpage` y longitudes `short`, `medium` y `long`. El flujo es asincrono: se envia la peticion, se obtiene un `request_id` y se consulta `/predictions/{REQUEST_ID}/result`.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con prompts de hasta 20.000 caracteres, en resoluciones 2K, 4K y 8K.
- Generacion de conjuntos coherentes (series) de 2 a 10 imagenes en una sola peticion.
- Edicion y composicion de imagenes (image-to-image) con hasta 10 imagenes de referencia y hasta 10 sujetos nominales.
- Generacion de imagenes largas completas: fichas de producto de comercio electronico a partir de fotos de producto, o disenos de pagina web a partir de imagenes de estilo y de sujeto.
- Control de relacion de aspecto con nueve opciones.
- Integracion mediante API REST con autenticacion por clave (`x-api-key`) y mediante servidor MCP remoto para clientes compatibles (Claude, Cursor).
- Estimacion de coste previa a la ejecucion (`/models/{endpoint}/estimate-cost`).
- No se documentan capacidades de razonamiento, codigo, tool calling mas alla del propio MCP, audio, video ni vision analitica.

## Casos de uso

- Comercio electronico: generar una ficha de producto completa (imagen larga) a partir de fotos del producto con `kling-4.0-long-image` y `skill: ecommerce`, en 1K o 2K, reduciendo el trabajo de diseno manual.
- Catalogos y variantes de producto: usar `kling-4.0-image-set` con `count` entre 2 y 10 y hasta 10 sujetos para producir un set coherente de imagenes de un mismo producto con iluminacion y estilo consistentes.
- Prototipado de paginas web: emplear `skill: webpage` con `style_image` y `subject_image` para obtener un diseno de pagina completo antes de pasar a maquetacion.
- Ilustracion editorial y campanas: texto a imagen en 4K u 8K con relacion 16:9 o 9:16 segun el canal (web, redes, prensa), a 0,094 o 0,157 USD por peticion en los endpoints de texto a imagen y edicion.
- Edicion creativa con referencias: combinar hasta 10 imagenes de entrada y sujetos con nombre en `kling-4.0-image-edit` para mantener consistencia de personajes o productos entre tomas.
- Automatizacion con agentes: registrar el servidor MCP en Claude o Cursor y dejar que un agente invoque la generacion o edicion de imagenes dentro de un flujo de trabajo mayor, sin escribir codigo de cliente.
- Generacion de material bajo demanda en aplicaciones: integrar el endpoint `kling-4.0-text-to-image` en un backend y consultar el resultado por `request_id` con sondeo, con estimacion de coste previa para controlar gasto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU local: la inferencia se ejecuta en la infraestructura de MuAPI y se consume por API REST o MCP.
- Cliente: cualquier maquina con acceso a HTTPS; el repositorio incluye un script Python (`generate.py`) de envio y sondeo y ficheros `openapi.json` y `mcp_config.json`.
- VRAM estimada: no aplica en local. No se distribuyen pesos ni cuantizaciones.
- Opciones de despliegue: API REST (`https://api.muapi.ai/api/v1`) o servidor MCP remoto (`https://api.muapi.ai/mcp`, streamable HTTP con bearer token). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el modelo de ejecucion es asincrono con `request_id` y consulta posterior del resultado.
- Coste por peticion (30 de diciembre de 2026): `kling-4.0-image-set` 0,252 / 0,376 / 0,628 USD en 2K / 4K / 8K; `kling-4.0-text-to-image` y `kling-4.0-image-edit` 0,063 / 0,094 / 0,157 USD en 2K / 4K / 8K; `kling-4.0-long-image` 0,470 USD en 1K y 0,549 USD en 2K. Los precios pueden cambiar y las entradas de referencia pueden anadir coste.

## Comparativa con modelos similares

| Modelo | Acceso | Resolucion maxima | Conjuntos coherentes | Licencia | Coste |
|---|---|---|---|---|---|
| Kling 4.0 Image via MuAPI | API REST y MCP de pago | 8K | Si (2-10 imagenes) | MIT solo en codigo de ejemplo | Desde 0,063 USD/peticion |
| Kling 4.0 Image API oficial de Kling AI | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |
| Alternativas de text-to-image open source | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificables de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible ejecucion local, auditoria del modelo ni ajuste fino.
- MuAPI es un servicio independiente, no la API oficial de Kling AI; la disponibilidad, los precios y los terminos dependen de un tercero.
- La licencia MIT se aplica unicamente al codigo de ejemplo; el uso del servicio esta sujeto a los terminos de MuAPI y a la legislacion aplicable, incluida la relativa a las salidas generadas.
- Idioma declarado: solo ingles (`en`); el comportamiento con prompts en castellano no esta documentado.
- Los precios son una lectura del endpoint `estimate-cost` del 30 de diciembre de 2026, pueden cambiar y las entradas de referencia o medios adicionales pueden incrementar el coste; conviene consultar antes de ejecuciones grandes.
- Flujo asincrono obligatorio: hay que almacenar el `request_id` y sondear el resultado; no se documentan garantias de latencia ni de reintentos.
- No se publican datos de sesgos, tasas de alucinacion, evaluaciones de calidad ni limites de uso.
- El modelo aparece con 0 descargas y 0 likes y fue creado el 30 de diciembre de 2026: es un repositorio nuevo, sin adopcion verificable.
- Restricciones legales sobre el contenido generado (derechos de imagen, marcas, personas reales) deben gestionarse en la aplicacion cliente; la documentacion no detalla filtros de contenido.

## Enlaces

- [Hugging Face: Muapi/Kling-4.0-Image-API](https://huggingface.co/Muapi/Kling-4.0-Image-API)
- [Kling 4.0 Image en MuAPI](https://muapi.ai/kling-4-image)
- [Playground](https://muapi.ai/playground/kling-4.0-image-set)
- [Obtener una clave de API](https://muapi.ai/access-keys)
- [Servidor MCP remoto](https://api.muapi.ai/mcp)
