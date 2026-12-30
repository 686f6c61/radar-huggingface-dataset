# Muapi/Qwen-API

## Resumen

Muapi/Qwen-API es un repositorio de Hugging Face que no contiene pesos de modelo, sino una guia de integracion para consumir los modelos de generacion de imagenes de Qwen (Alibaba) a traves de la API REST alojada y de pago de MuAPI. MuAPI es un servicio independiente y no la API oficial de Alibaba. El repositorio expone cuatro endpoints: `qwen3-text-to-image`, `qwen3-image-to-image`, `qwen-image-2.0-pro` y `qwen2-1-text-to-image`, con precios por peticion desde 0,03 USD.

El interes practico reside en que ofrece acceso unificado con una sola clave a varios modelos de difusion de Qwen para texto a imagen e imagen a imagen, con resoluciones de hasta 2K, reescritura inteligente de prompts, fondos transparentes y soporte de hasta tres imagenes de referencia. Incluye ademas un servidor MCP remoto y una especificacion OpenAPI para integrar la generacion de imagenes en agentes y pipelines.

Al tratarse de una integracion de API y no de un modelo abierto, no hay arquitectura, parametros, contexto ni datos de entrenamiento publicados en la informacion disponible. La licencia MIT declarada cubre unicamente el codigo de ejemplo del repositorio, no los modelos subyacentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (integracion de API; no se publican pesos ni arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (maximo de prompt: 800 caracteres en `qwen3-*`, 5000 en `qwen2-1-text-to-image` y en `negative_prompt`) |
| Tipos de cuantizacion | no disponible (inferencia remota gestionada por MuAPI) |
| Idiomas soportados | en |
| Licencia | MIT (solo cubre el codigo de ejemplo del repositorio) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura de los modelos Qwen subyacentes (tipo de red, parametros, datos de entrenamiento, uso de RLHF o DPO ni innovaciones tecnicas). El repositorio documenta exclusivamente la capa de integracion HTTP: una URL base (`https://api.muapi.ai/api/v1`), cuatro endpoints de generacion, un patron de envio y sondeo (`predictions/REQUEST_ID/result`), un endpoint de estimacion de coste y un servidor MCP remoto en `https://api.muapi.ai/mcp` con transporte HTTP streamable y autenticacion por token bearer.

Los campos de peticion incluyen `prompt`, `negative_prompt`, `resolution` (1K/2K), `aspect_ratio` (hasta 21:9 o 9:21 segun endpoint), `output_format` (png, jpeg, webp), `prompt_extend` o `enhance_prompt`, `background` (opaque/transparent) y `seed` en `qwen2-1-text-to-image`. No se detalla que modelo o version concreta de Qwen hay detras de cada endpoint.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) en cuatro variantes, con resolucion de hasta 2K.
- Edicion de imagenes a partir de texto (image-to-image) con hasta tres imagenes de referencia en `qwen3-image-to-image`.
- Reescribido o mejora automatica de prompts (`prompt_extend` y `enhance_prompt`, activados por defecto).
- Prompts negativos de hasta 5000 caracteres en los endpoints `qwen3-*` y en `negative_prompt`, y prompts de hasta 5000 caracteres en `qwen2-1-text-to-image`.
- Fondos transparentes en `qwen2-1-text-to-image` (`background: transparent`).
- Control de relacion de aspecto en formatos que van de 1:1 a 21:9 y 9:21.
- Seleccion de formato de salida (png, jpeg y, en `qwen2-1-text-to-image`, webp).
- Integracion con agentes mediante MCP remoto y con clientes HTTP mediante especificacion OpenAPI.
- Estimacion de coste por peticion mediante el endpoint `estimate-cost`.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Generacion de ilustraciones editoriales y fotografia realista: usar `qwen3-text-to-image` o `qwen-image-2.0-pro` con `aspect_ratio` 16:9 y resolucion 2K para portadas y articulos, aprovechando la reescritura de prompts para reducir iteraciones manuales.
- Edicion de imagenes de producto: enviar hasta tres imagenes de referencia a `qwen3-image-to-image` para aplicar cambios de estilo y contenido conservando el objeto original, util en catalogos de e-commerce.
- Creacion de recursos con fondo transparente: llamar a `qwen2-1-text-to-image` con `background: transparent` y `output_format: webp` para generar iconos y recortes listos para web sin postproceso.
- Integracion en agentes conversacionales: registrar el servidor MCP remoto (`https://api.muapi.ai/mcp`) en clientes como Claude o Cursor para que un agente pueda generar o editar imagenes como paso adicional de una tarea multi-paso.
- Automatizacion de marketing en multiples formatos: generar la misma escena en 1:1, 16:9 y 9:16 cambiando solo `aspect_ratio`, sin cambiar de proveedor ni de clave de API.
- Estimacion de costes antes de ejecuciones masivas: consultar `estimate-cost` con las opciones reales (por ejemplo 2K frente a 1K) antes de lanzar lotes grandes, dado que los precios van de 0,03 USD a 0,05 USD por peticion.
- Prototipado de pipelines de generacion de imagen: usar el endpoint `predictions/REQUEST_ID/result` para construir un flujo de envio y sondeo en aplicaciones o scripts de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se requiere hardware local: la inferencia se ejecuta en la infraestructura de MuAPI mediante API REST; no hay VRAM ni GPU recomendadas aplicables al cliente.
- Solo es necesario acceso a red hacia `api.muapi.ai` y una clave de API (`x-api-key` o token bearer para MCP).
- No se publican latencias ni throughput estimados para ninguno de los cuatro endpoints; el modelo de ejecucion es asincrono (enviar peticion y consultar `predictions/REQUEST_ID/result`).
- No se dispone de opciones de despliegue local (vLLM, llama.cpp, Ollama o TGI) porque el repositorio no contiene pesos.
- La resolucion de salida afecta al coste (1K: 0,03 USD; 2K: 0,05 USD en los endpoints `qwen3-*` y `qwen2-1-text-to-image`, y 0,09 USD por peticion en `qwen-image-2.0-pro`).

## Comparativa con modelos similares

| Criterio | Muapi/Qwen-API | Modelos Qwen oficiales en Hugging Face | Otros agregadores de API de generacion de imagen |
|---|---|---|---|
| Parametros | no disponible | no disponible en esta informacion | no disponible |
| Contexto | no disponible | no disponible en esta informacion | no disponible |
| Licencia | MIT (solo codigo de ejemplo) | no disponible en esta informacion | no disponible |
| Disponibilidad | API de pago via MuAPI, independiente de Alibaba | pesos y documentacion propia de Alibaba | multiples proveedores de pago |
| Pesos incluidos | no | no disponible en esta informacion | no |

No hay datos suficientes para una comparativa tecnica cuantitativa con modelos o servicios concretos.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es una guia para una API alojada y de pago. La licencia MIT cubre solo el codigo de ejemplo y no garantiza derechos sobre los modelos que dan servicio.
- MuAPI es un servicio independiente, no la API oficial de Alibaba; los terminos, precios y disponibilidad dependen de MuAPI.
- Los precios son leidos del endpoint `estimate-cost` el 30 de diciembre de 2026 y pueden cambiar; las entradas como imagenes de referencia pueden incrementar el coste.
- Limites de prompt estrictos: 800 caracteres en `qwen3-text-to-image` y `qwen3-image-to-image`; 5000 en `qwen2-1-text-to-image`.
- `qwen3-image-to-image` admite un maximo de tres imagenes en `images_list`.
- El unico idioma declarado es ingles (`en`); el rendimiento en castellano y otros idiomas no esta documentado.
- Riesgo de alucinacion y sesgo intrinsecos a modelos generativos de imagen: no hay informacion publicada sobre sesgos, filtros de seguridad ni evaluaciones de calidad.
- Las salidas deben cumplir los terminos de MuAPI y la legislacion aplicable; no se especifican restricciones adicionales de contenido.
- No se documentan garantias de latencia, SLA ni disponibilidad de los endpoints.

## Enlaces

- Hugging Face: https://huggingface.co/Muapi/Qwen-API
- Qwen en MuAPI: https://muapi.ai/qwen-api
- Playground: https://muapi.ai/playground/qwen3-text-to-image
- Obtencion de clave de API: https://muapi.ai/access-keys
- Documentacion OpenAPI del repositorio: `openapi.json`
- Configuracion MCP para Cursor: `mcp_config.json`
- Script de ejemplo submit-and-poll en Python: `generate.py`
- Servidor MCP remoto: https://api.muapi.ai/mcp
