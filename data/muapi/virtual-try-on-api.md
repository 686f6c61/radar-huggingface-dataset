# Muapi/Virtual-Try-On-API

## Resumen

`Muapi/Virtual-Try-On-API` no es un modelo con pesos publicados, sino una guia de integracion de una API REST alojada y de pago para la tarea de virtual try-on (cambio de prendas sobre imagenes de personas). La publica Muapi, un servicio independiente que revende el acceso a un modelo de terceros; la model card indica explicitamente que Muapi no es la API oficial del creador del modelo. El repositorio contiene code de ejemplo bajo licencia MIT, pero no incluye checkpoints ni configuraciones de arquitectura.

El endpoint disponible es `POST /ai-dress-change`, que recibe dos URL de imagen (`model_image_url` y `garment_image_url`) y devuelve una imagen con la prenda aplicada sobre la persona. El precio de referencia leido el 30 de diciembre de 2026 es de 0,1 USD por peticion por defecto. El pipeline declarado en Hugging Face es `image-to-image` y el tag de inferencia es `false`, lo que confirma que el modelo no se puede ejecutar localmente desde este repositorio.

Es relevante como referencia de integracion para equipos de e-commerce o moda que quieran incorporar try-on sin desplegar infraestructura de GPU, con acceso via REST y servidor MCP remoto compatible con clientes como Claude o Cursor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (API alojada; no se publica arquitectura del modelo subyacente) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (tag de idioma en la model card) |
| Licencia | MIT (cubre el codigo de ejemplo; no los pesos, que no se distribuyen) |
| Formato de pesos | No disponible (inferencia deshabilitada; no hay pesos en el repositorio) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo subyacente ni sobre sus datos de entrenamiento, numero de tokens, composicion del dataset o tecnicas de ajuste (RLHF, DPO u otras). El repositorio actua unicamente como capa de integracion: expone endpoints REST sobre una API de terceros.

Lo unico documentado a nivel tecnico es la interfaz de la API: base URL `https://api.muapi.ai/api/v1`, endpoint `POST /ai-dress-change` con dos campos obligatorios (`model_image_url` y `garment_image_url`), un endpoint auxiliar `estimate-cost` para consultar precios en vivo y un endpoint `predictions/{request_id}/result` para recuperar el resultado. Se ofrece tambien un servidor MCP remoto en `https://api.muapi.ai/mcp` con transporte HTTP streamable y autenticacion mediante bearer token, ademas de una especificacion OpenAPI entregada en el repositorio.

## Capacidades

- Virtual try-on: aplica una prenda definida por `garment_image_url` sobre una persona definida por `model_image_url` y devuelve una imagen generada.
- Cambio de vestuario en imagenes estaticas (`ai-dress-change`), orientado a moda, e-commerce y pruebas virtuales.
- Integracion via REST API con clave en cabecera `x-api-key`.
- Servidor MCP remoto para uso desde agentes y asistentes compatibles con Model Context Protocol.
- Flujo asincrono de envio y consulta: devuelve un `request_id` para recuperar despues el resultado.
- Consulta previa de coste por peticion mediante `estimate-cost`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, audio ni soporte multilingue mas alla del tag `en`.

## Casos de uso

- E-commerce de moda: generar imagenes de producto donde la prenda se muestra puesta sobre un modelo, a partir de una foto de la prenda y otra del modelo, sin sesion fotografica adicional.
- Probador virtual en tienda online: permitir al usuario subir su foto y la imagen de la prenda para visualizar el resultado antes de comprar, delegando la inferencia a la API alojada.
- Catalogos y fichas de producto: producir variantes visuales de un mismo modelo con distintas prendas para poblar una ficha de catalogo.
- Prototipado rapido de integraciones: usar los ejemplos del repositorio (`generate.py`, `openapi.json`) para validar el flujo submit-and-poll en una aplicacion web antes de invertir en infraestructura propia.
- Agentes de compras con MCP: conectar el servidor MCP remoto a un asistente (Claude, Cursor o similar) para que ejecute un try-on dentro de un flujo conversacional de recomendacion de moda.
- Previsualizacion creativa en marketing: generar composiciones de vestuario para campanas a partir de material ya existente, reduciendo coste de produccion grafica.
- Control de presupuesto en pipelines automaticos: consultar `estimate-cost` antes de una ejecucion masiva para validar coste con un precio unitario de referencia de 0,1 USD por peticion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad visual (FID, LPIPS, SSIM), evaluaciones humanas ni comparativas con otros modelos de virtual try-on.

## Requisitos de hardware

- No se requiere hardware propio: el modelo se ejecuta en infraestructura de Muapi y se consume via API HTTP. No hay inferencia local posible desde este repositorio (tag `inference: false`).
- VRAM estimada para inferencia: no aplica; no disponible.
- GPU recomendadas: no aplica; el requisito real es un cliente con conectividad HTTPS hacia `api.muapi.ai`.
- Opciones de despliegue: llamada REST directa (curl, Python, Node, etc.), servidor MCP remoto y cliente compatible con OpenAPI. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI al no haber pesos.
- Latencia y throughput: no publicados. El flujo es asincrono (envio y polling del `request_id`), por lo que la latencia efectiva depende del encolado y del tiempo de generacion del servicio.
- Coste como recurso equivalente: 0,1 USD por peticion en `ai-dress-change` segun el endpoint `estimate-cost` consultado el 30 de diciembre de 2026; los precios pueden cambiar y el material de referencia añadido puede aumentar el coste.

## Comparativa con modelos similares

No hay datos comparativos publicados en la informacion disponible. Los modelos de virtual try-on open source sobre los que existe literatura (por ejemplo, lineas derivadas de OOTDiffusion o IDM-VTON) no aparecen citados en la model card, y no se puede establecer comparativa numerica sin inventar datos. Tabla con los campos solicitados y valor no disponible:

| Aspecto | Virtual-Try-On-API (Muapi) | Alternativas open source |
|---|---|---|
| Parametros | No disponible | No disponible |
| Contexto | No aplica / no disponible | No disponible |
| Rendimiento | No publicado | No disponible |
| Licencia | MIT solo sobre codigo de ejemplo | No disponible |
| Disponibilidad | API de pago alojada + MCP remoto | No disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es un modelo descargable y no se puede ejecutar en local.
- Muapi es un servicio independiente y no la API oficial del creador del modelo original; depende de un tercero para la inferencia y la disponibilidad.
- Precio variable: el documento aclara que los precios pueden cambiar y que las entradas con medios de referencia pueden incrementar el coste. Hay que consultar `estimate-cost` antes de ejecuciones grandes.
- La licencia MIT cubre unicamente el codigo de ejemplo, no el modelo ni los terminos del servicio de Muapi.
- Idiomas: solo se declara `en`; no hay informacion sobre el tratamiento de prompts en otros idiomas.
- Riesgo de fallos en la generacion de imagenes (prendas mal ajustadas, artefactos en manos, texto o bordes) que no puede cuantificarse porque no hay benchmarks publicados.
- Sesgos potenciales del modelo subyacente (representacion de cuerpos, tonos de piel o tipos de prenda) no documentados; no hay auditoria publicada.
- Restricciones de uso: las salidas deben cumplir los terminos de Muapi y la legislacion aplicable; no se detallan clausulas sobre uso comercial de las imagenes generadas.
- Requiere gestion de credenciales (`x-api-key` o bearer token MCP) y de URL publicas o accesibles para `model_image_url` y `garment_image_url`.
- Sin garantia de tiempo de respuesta ni de disponibilidad del endpoint documentada en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Virtual-Try-On-API
- Pagina del servicio Virtual Try-On en Muapi: https://muapi.ai/virtual-try-on-api
- Playground: https://muapi.ai/playground/ai-dress-change
- Obtener clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Virtual-Try-On-API
- Base URL de la API: https://api.muapi.ai/api/v1
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Endpoint de estimacion de coste: https://api.muapi.ai/api/v1/models/ai-dress-change/estimate-cost
