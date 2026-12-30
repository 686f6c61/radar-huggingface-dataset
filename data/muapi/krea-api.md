# Muapi/Krea-API

## Resumen

Krea API (Muapi/Krea-API) no es un modelo de pesos abiertos, sino una guia de integracion para una API REST alojada y de pago que da acceso a los modelos de generacion de imagen Krea 2 Turbo a traves del servicio independiente MuAPI. El repositorio de Hugging Face no contiene pesos: incluye documentacion de endpoints, ejemplos de codigo, configuracion de MCP y un esquema OpenAPI. El pipeline declarado es text-to-image y el idioma soportado es ingles.

La propuesta resuelve el acceso a generacion de imagenes de alta calidad sin necesidad de infraestructura propia: un unico endpoint `POST /krea-v2-turbo` permite generar imagenes nativas a 1K y 2K en segundos, con soporte de text-to-image e image-to-image, y una variante `POST /krea-v2-turbo-lora` que admite adaptadores LoRA personalizados. El precio publicado es de 0,015 USD por peticion a 1K y 0,026 USD a 2K, lo que lo hace relevante para prototipado rapido y pipelines que prefieren coste por uso frente a despliegue de GPU.

Al tratarse de un servicio hosted, los parametros internos del modelo (arquitectura, numero de parametros, contexto) no se publican en la informacion disponible. La licencia MIT del repositorio cubre unicamente el codigo de ejemplo, no los pesos ni el servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (servicio hosted; el repositorio no contiene pesos) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (solo codigo de ejemplo; el servicio es de pago y propiedad de MuAPI) |
| Formato de pesos | No disponible (no se distribuyen pesos) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo subyacente (tipo de red, parametros, datos de entrenamiento, tecnicas de ajuste como RLHF o DPO) en la documentacion disponible. El repositorio se limita a describir la interfaz de la API: endpoints, campos de peticion, precios y flujo submit-and-poll.

La innovacion destacable desde el punto de vista de integracion es la exposicion del servicio mediante REST y MCP. La API admite parametros como `aspect_ratio` (con 15 proporciones, por defecto 1:1), `resolution` (1k o 2k, por defecto 1k), `strength` (0-1, por defecto 0.8), `seed` (por defecto -1) e `image_url` para image-to-image. El endpoint LoRA anade el campo `loras` para aplicar adaptadores personalizados. El servidor MCP remoto se encuentra en `https://api.muapi.ai/mcp` (streamable HTTP con bearer token).

## Capacidades

- Generacion de imagenes text-to-image a 1K y 2K nativas.
- Flujos image-to-image mediante el campo `image_url` y el parametro `strength`.
- Soporte de adaptadores LoRA personalizados en el endpoint `krea-v2-turbo-lora`.
- Control de proporcion de aspecto con 15 ratios configurables (de 1:1 a 9:21 y 21:9).
- Control de semilla para reproducibilidad (`seed`).
- Integracion con MCP (streamable HTTP) para uso desde clientes compatibles como Claude Code y Cursor.
- Acceso mediante REST API con autenticacion por cabecera `x-api-key`.
- Endpoint auxiliar de estimacion de coste (`estimate-cost`) para calcular precios antes de ejecuciones grandes.
- No se documentan capacidades de vision, audio, codigo, tool calling ni agentes; el proposito es exclusivamente generacion de imagen.

## Casos de uso

- Prototipado de producto y mockups: generar variaciones de imagenes de producto con proporciones especificas (por ejemplo 1:1 para e-commerce o 16:9 para banners) usando el endpoint text-to-image a 1K, con coste por peticion bajo (0,015 USD).
- Edicion iterativa de imagenes: partir de una imagen de referencia mediante `image_url` y ajustar `strength` (por defecto 0.8) para controlar la fidelidad al original en flujos image-to-image.
- Personalizacion de estilo con LoRA: entrenar adaptadores LoRA propios y aplicarlos mediante `krea-v2-turbo-lora` para campanas de marca consistentes sin reentrenar el modelo base.
- Automatizacion de activos para redes sociales: generar contenidos en ratios verticales (9:16, 4:5) y horizontales (16:9, 2:1) de forma programatica desde un backend que llama a la API.
- Integracion en asistentes y agentes con MCP: conectar el servidor MCP remoto (`https://api.muapi.ai/mcp`) a clientes como Claude Code o Cursor para que un agente genere imagenes durante una sesion de trabajo.
- Generacion a alta resolucion en produccion: usar `resolution: 2k` (0,026 USD por peticion) para fondos, ilustraciones o material impreso, con control de `seed` para reproducibilidad.
- Estimacion y control de costes en pipelines: llamar a `estimate-cost` antes de lotes grandes para validar presupuesto y combinar con el parametro `resolution` segun requisitos de calidad.
- Renderizado rapido en flujos creativos: la documentacion menciona velocidades sub-segundo en el endpoint LoRA y generacion en segundos en Turbo, adecuado para explorar variaciones de prompt con el mismo `seed`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica, el modelo se consume como servicio hosted; no se descargan pesos.
- GPU recomendadas: no aplica en cliente; la inferencia la ejecuta MuAPI en su infraestructura.
- Cabe en consumer GPU: no aplica, no hay inferencia local documentada.
- Opciones de despliegue: cliente HTTP (curl, Python con `generate.py`), integracion MCP via streamable HTTP y configuracion para Cursor (`mcp_config.json`). No se documentan vLLM, llama.cpp, Ollama ni TGI al no haber pesos abiertos.
- Latencia y throughput: se mencionan generacion en segundos (Krea 2 Turbo) y "sub-second speeds" en el endpoint LoRA, aunque no se publican cifras medidas ni throughput por segundo.
- Requisitos de red: acceso HTTPS a `https://api.muapi.ai/api/v1` y una clave de API obtenida en `muapi.ai/access-keys`.

## Comparativa con modelos similares

| Aspecto | Krea API (MuAPI) | Alternativas de pago hosted (p. ej. APIs comerciales de generacion de imagen) | Modelos open weights de text-to-image (p. ej. familias tipo SD/FLUX) |
|---|---|---|---|
| Acceso | REST API hosted, pago por peticion | REST API hosted, pago por peticion | Descarga de pesos, licencia segun familia |
| Coste | 0,015 USD (1K) / 0,026 USD (2K) por peticion | Variable, no disponible | Coste de GPU propia |
| Pesos abiertos | No | No | Si |
| LoRA personalizado | Si (endpoint `krea-v2-turbo-lora`) | Depende del proveedor, no disponible | Si, mediante fine-tuning o adaptadores |
| MCP | Si (streamable HTTP) | No documentado aqui | No aplica |
| Licencia | MIT solo para el codigo de ejemplo | Comercial propietaria | Segun familia (no disponible) |
| Parametros / arquitectura | No disponible | No disponible | Publicados por cada modelo |

No se dispone de datos tecnicos suficientes para comparar rendimiento o calidad de imagen frente a alternativas concretas.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible inferencia local ni auditoria del modelo subyacente.
- La licencia MIT cubre unicamente el codigo de ejemplo; el uso del servicio se rige por los terminos de MuAPI y de Krea, y es de pago.
- MuAPI es un servicio independiente y no la API oficial de Krea; la disponibilidad y el comportamiento pueden variar.
- Los precios publicados pueden cambiar; conviene usar el endpoint `estimate-cost` antes de lotes grandes. Medios de referencia pueden anadir coste.
- El idioma declarado es ingles; no se garantiza la calidad de prompts en otros idiomas.
- No se publican arquitectura, parametros, datos de entrenamiento, sesgos ni resultados de calidad; no es posible evaluar riesgos de sesgo o alucinacion visual con la informacion disponible.
- No se documenta soporte de resoluciones superiores a 2K ni de video.
- Dependencia de red y de disponibilidad del servicio: fallos de la API bloquean el pipeline; se recomienda gestion de reintentos y control de cuotas.
- El uso comercial requiere cumplir los terminos de MuAPI y la legislacion aplicable, incluida la normativa sobre contenido generado.
- No se documentan politicas de privacidad de las imagenes enviadas (`image_url`); revisar los terminos del proveedor antes de enviar datos sensibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Krea-API
- Krea en MuAPI: https://muapi.ai/krea
- Playground (Krea V2 Turbo): https://muapi.ai/playground/krea-v2-turbo
- Obtener clave de API: https://muapi.ai/access-keys
- Base URL de la API: https://api.muapi.ai/api/v1
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Ejemplo Python (referenciado en el repo): `generate.py`
- Esquema OpenAPI (referenciado en el repo): `openapi.json`
- Configuracion Cursor MCP (referenciada en el repo): `mcp_config.json`
