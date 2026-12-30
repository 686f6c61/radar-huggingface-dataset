# Muapi/AI-Spicy-Image-Generator-API

## Resumen

Muapi/AI-Spicy-Image-Generator-API no es un modelo de IA en sentido estricto, sino un repositorio de integracion publicado por Muapi que documenta el acceso a una API REST alojada y de pago para generacion de imagenes. El repositorio no contiene pesos: su contenido es una guia de endpoints, esquemas de peticion, precios y ejemplos de codigo (curl y Python) para invocar los servicios de Muapi.

La API expone seis endpoints de generacion y edicion de imagenes agrupados bajo la marca de producto "AI Spicy Image Generator": Grok Imagine (texto a imagen), WAN 2.7 (texto a imagen con modo de razonamiento) y cuatro variantes de Qwen 3.0 y Qwen 3.0 Pro en modalidades texto a imagen e imagen a imagen. Los precios publicados van de 0,03 a 0,08 USD por peticion segun resolucion (1k o 2k) y endpoint.

Es relevante para desarrolladores que necesitan capacidades de generacion de imagenes sin desplegar infraestructura de inferencia: basta una clave de API contra `https://api.muapi.ai/api/v1`, con un patron de envio y sondeo (`request_id` + endpoint de resultados). Muapi es un servicio independiente y no la API oficial de los creadores de los modelos subyacentes. La licencia MIT cubre unicamente el codigo de ejemplo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de integracion de API; los modelos subyacentes son modelos de difusion de terceros no descritos) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE propio) |
| Longitud de contexto | No disponible (limites de prompt: 800 caracteres en los endpoints Qwen 3.0 y 3.0 Pro; 5000 caracteres en `negative_prompt`; sin limite documentado en Grok Imagine y WAN 2.7) |
| Tipos de cuantizacion | No disponible (inferencia gestionada en servidor; no se distribuyen pesos) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (solo codigo de ejemplo; el acceso a la API es de pago y se rige por los terminos de Muapi) |
| Formato de pesos | No disponible (el repositorio no incluye pesos) |

## Arquitectura y entrenamiento

No hay informacion sobre arquitectura ni entrenamiento de los modelos subyacentes en la documentacion disponible. El repositorio es una capa de integracion HTTP sobre modelos de terceros: Grok Imagine (atribuido a xAI en la propia model card), Alibaba WAN 2.7 y Qwen 3.0 / Qwen 3.0 Pro. No se publican detalles de datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de ajuste como RLHF o DPO.

Los unicos elementos tecnicos documentados son los de la interfaz: parametros de control como `aspect_ratio` (relaciones de 9:16 a 21:9 segun endpoint), `resolution` (`1k` o `2k`), `output_format` (`png` o `jpeg`), `prompt_extend` (reescritura inteligente del prompt, activada por defecto en Qwen), `negative_prompt` y `thinking_mode` (activado por defecto en WAN 2.7). El endpoint de Grok Imagine devuelve 6 imagenes por peticion.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) en seis endpoints con distintos niveles de calidad.
- Edicion de imagenes existentes a partir de texto (image-to-image) mediante `qwen3-image-to-image` y `qwen3-pro-image-to-image`, con hasta 3 imagenes de referencia en `images_list`.
- Reescritura automatica de prompts (`prompt_extend`) para mejorar la calidad del resultado en los endpoints Qwen.
- Prompts negativos de hasta 5000 caracteres para control fino de la salida en los endpoints Qwen.
- Modo de razonamiento (`thinking_mode`) en WAN 2.7 para mejorar la calidad de imagen.
- Control de relacion de aspecto y resolucion (1k / 2k) y formato de salida (PNG / JPEG).
- Integracion via API REST con autenticacion por cabecera `x-api-key` y patron asincrono de sondeo de resultados.
- Soporte de MCP (etiqueta declarada en la model card) y ejemplos en Python y curl.
- No se documentan capacidades de generacion de texto, codigo, matematicas, audio o video.

## Casos de uso

- Generacion de creatividades para marketing: llamadas a `qwen3-pro-text-to-image` en resolucion 2k para banners y anuncios por 0,08 USD por peticion, con `aspect_ratio` ajustado a cada formato (1:1, 16:9, 9:16).
- Edicion de imagenes de producto: `qwen3-pro-image-to-image` permite introducir hasta 3 imagenes de referencia y transformar el aspecto o el estilo conservando el contenido, util en catalogos de ecommerce.
- Prototipado visual en estudios de diseno: `grok-imagine-text-to-image` devuelve 6 imagenes por peticion, lo que permite explorar variaciones de concepto con un solo gasto de 0,05 USD.
- Generacion de concept art y escenas: la model card atribuye a Grok Imagine buen rendimiento en escenas vivas, personajes y entornos con iluminacion y profundidad, adecuado para previsualizaciones de juego o cine.
- Agentes y automatizacion con MCP: la etiqueta `mcp` indica disponibilidad de integracion en entornos de agente, de modo que un asistente pueda invocar generacion o edicion de imagenes como una herramienta mas dentro de un flujo multi-paso.
- Flujos de edicion por lotes con control de coste: el endpoint `estimate-cost` permite consultar el precio antes de lanzar un lote grande, algo critico cuando las entradas de referencia pueden incrementar el coste.
- Generacion asistida con razonamiento mejorado: `wan2.7-text-to-image` con `thinking_mode` en `true` (valor por defecto) ofrece un segundo nivel de calidad cuando el ajuste del prompt es la parte dificil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica: la inferencia se ejecuta en los servidores de Muapi (`inference: false` en la model card). El cliente solo necesita conectividad HTTPS y una clave de API.
- No requiere GPU local, VRAM ni cuantizacion; el coste es por peticion (0,03 USD en 1k y 0,05 USD en 2k para Qwen 3.0; 0,04 USD y 0,08 USD para Qwen 3.0 Pro; 0,05 USD por defecto en Grok Imagine y WAN 2.7).
- Opciones de despliegue: integracion via REST sobre `https://api.muapi.ai/api/v1` con cabecera `x-api-key`, patron de envio (`POST /<endpoint>`) y sondeo (`GET /predictions/REQUEST_ID/result`), y ejemplo Python `generate.py` incluido en el repo.
- Latencia y throughput: no disponibles; dependen del endpoint, la resolucion y la carga del servicio.

## Comparativa con modelos similares

| Aspecto | Muapi AI Spicy Image Generator API | Qwen 3.0 text-to-image (directo) | WAN 2.7 (directo) |
|---|---|---|---|
| Naturaleza | Agregador de API de pago | Modelo de terceros | Modelo de terceros |
| Pesos publicados | No | No disponible en esta ficha | No disponible en esta ficha |
| Contexto de prompt | 800 caracteres (Qwen) / no disponible (Grok, WAN) | No disponible | No disponible |
| Licencia | MIT solo para codigo de ejemplo | No disponible | No disponible |
| Coste | desde 0,03 USD por peticion | No disponible | No disponible |

Nota: los modelos subyacentes (Grok Imagine, Qwen 3.0, WAN 2.7) no se evaluan aqui con datos propios; la comparativa refleja unicamente lo documentado en el repositorio.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni codigo de inferencia; no es utilizable en local ni offline.
- Muapi es un servicio independiente, no la API oficial de los creadores de los modelos; los terminos, la disponibilidad y la calidad dependen de un intermediario comercial.
- La licencia MIT cubre solo el codigo de ejemplo, no el acceso al servicio ni los resultados generados, que se rigen por las condiciones de Muapi.
- Los precios cambian; la model card indica leer el endpoint `estimate-cost` antes de lotes grandes. Las entradas de referencia pueden encarecer la peticion.
- El idioma declarado es unicamente ingles; el comportamiento con prompts en castellano no esta documentado.
- Limite de 800 caracteres en el `prompt` de los endpoints Qwen 3.0 y 3.0 Pro, lo que restringe prompts complejos.
- Riesgo de contenidos inapropiados o sesgados inherente a la generacion de imagenes; la model card no describe filtros ni politicas de moderacion.
- No hay resultados de benchmarks publicados, por lo que no es posible verificar de forma independiente la calidad relativa de los endpoints.
- No se documentan limites de tasa (rate limits), politicas de retencion de datos ni nivel de servicio (SLA).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/AI-Spicy-Image-Generator-API
- Producto en Muapi: https://muapi.ai/ai-spicy-image-generator
- Playground: https://muapi.ai/playground/grok-imagine-text-to-image
- Claves de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Spicy-AI-Image-Generator-API
