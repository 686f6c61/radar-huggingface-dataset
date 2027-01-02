# beatapi/Nano-Banana-3-API

## Resumen

Nano Banana 3 es un modelo multimodal de generacion y edicion de imagenes desarrollado por Google DeepMind, orientado a produccion grafica no destructiva: recorte nativo con transparencia RGBA, descomposicion en capas PNG alineadas y reescalado hasta 8K que preserva la composicion. El repositorio `beatapi/Nano-Banana-3-API` no contiene pesos del modelo, sino guias de integracion REST verificadas, un subconjunto de especificacion OpenAPI 3.1 y configuraciones de cliente MCP remoto mantenidas por BeatAPI.

El modelo es de pesos cerrados y no publica checkpoints en formato `.safetensors` ni GGUF; el acceso se realiza exclusivamente a traves de API HTTP. Su relevancia actual radica en la combinacion de tres capacidades poco frecuentes en modelos de difusion o generacion de imagen: exportacion de 3 a 6 capas PNG editables, transparencia alfa nativa y soporte de hasta 14 imagenes de referencia por peticion, todo ello a precios por imagen planos.

El repositorio esta etiquetado con `text-to-image` y declara soporte para ingles, chino, japones y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de generacion de imagen de pesos cerrados; la documentacion no detalla si es difusion, transformer autorregresivo o hibrido) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | en, zh, ja, ko |
| Licencia | MIT (aplicada al repositorio de integracion; el modelo es propietario y de pesos cerrados) |
| Formato de pesos | no disponible (sin checkpoints publicos; acceso via REST y MCP remoto) |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura interna del modelo (tipo de red, parametros, corpus de entrenamiento, numero de tokens, ni si se emplearon tecnicas de alineacion como RLHF o DPO). La documentacion del repositorio indica unicamente que se trata de un modelo comercial de Google DeepMind de pesos cerrados para generacion y edicion de imagen multimodal, con capacidad declarada de descomposicion en capas y transparencia nativa.

A nivel de interfaz, si se documenta la capa de servicio: un endpoint REST asincrono `POST https://api.beatapi.io/v1/images/tasks` con encabezado `Idempotency-Key`, sondeo de estado `GET /v1/tasks/{task_id}` cada 5 segundos, un subconjunto OpenAPI 3.1 incluido en el repositorio y un servidor MCP remoto en `https://beatapi.io/mcp` para integracion con agentes.

## Capacidades

- Generacion de texto a imagen y edicion de imagen a imagen, con hasta 14 imagenes de referencia por peticion a coste adicional cero.
- Descomposicion nativa en 3 a 6 capas PNG alineadas (primer plano, sujeto, tipografia y fondo) editables por separado.
- Exportacion con canal alfa nativo en RGBA (recortes transparentes).
- Reescalado hasta 8K preservando la composicion original.
- 15 relaciones de aspecto, incluidas ultra anchas de 4:1 y 8:1 para banners.
- Soporte de tipografia densa (texto legible en la imagen generada).
- Acceso mediante REST API y MCP remoto, compatible con orquestacion de agentes y herramientas.
- Validacion previa a la facturacion: los parametros invalidos devuelven HTTP 400 sin coste y las tareas fallidas se reembolsan automaticamente.
- Idiomas: la interfaz acepta prompts en ingles, chino, japones y coreano.
- No se documentan capacidades de video, audio, tool calling generico ni razonamiento multi-paso fuera del uso via MCP.

## Casos de uso

- **Produccion de banners para comercio electronico**: generar hero banners ultra anchos (4:1 y 8:1) con tipografia integrada y hasta 14 imagenes de referencia de producto, manteniendo coherencia de marca entre variantes.
- **Pipeline de materiales de marketing con capas editables**: la descomposicion en 3 a 6 capas PNG permite que un disenador reciba sujeto, tipografia y fondo por separado, evitando rehacer la generacion cuando solo cambia el texto o el fondo.
- **Recortes transparentes para catalogos de producto**: la salida RGBA nativa permite integrar el objeto generado directamente sobre plantillas web o video sin pasos de eliminacion de fondo en Photoshop.
- **Reescalado de arte final a 8K**: a partir de una render 1K o 2K validada por el equipo creativo, se escala a 8K preservando composicion, util para impresion gran formato o vallas digitales.
- **Generacion automatizada de creatividades con agentes**: mediante el servidor MCP remoto, un agente puede invocar la generacion de imagenes como herramienta dentro de flujos de trabajo de contenido, con idempotencia para evitar duplicados y con validacion previa al gasto.
- **Variantes de producto con referencias multiples**: enviando las fotos del producto como referencias en una unica peticion, se generan escenas coherentes (estudios de fotografia, interiores, exteriores) sin reentrenar ni ajustar el modelo.
- **Posters y material impreso**: la salida en capas mas 8K permite entregar archivos listos para imprenta con elementos de texto por separado.
- **Integracion en plataformas de contenido con presupuesto predecible**: el precio plano por imagen hasta 8K facilita modelar costes por pieza grafica en productos SaaS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica despliegue local: el modelo es de pesos cerrados sin checkpoints publicos y se consume exclusivamente como API alojada.
- VRAM estimada para inferencia: no disponible; el cálculo corresponde al proveedor.
- GPU recomendadas para autoalojamiento: no disponible (no es posible).
- Ejecucion en GPU de consumo: no viable localmente; la ejecucion es remota y desde el cliente solo se necesita un cliente HTTP.
- Despliegue: llamadas REST a `https://api.beatapi.io/v1/images/tasks`, servidor MCP remoto en `https://beatapi.io/mcp` o configuracion de cliente MCP con `mcp_config.json`.
- Patron de integracion recomendado: envio con `Idempotency-Key`, sondeo de estado cada 5 segundos y descarga del resultado dentro de las 72 horas de retencion documentadas.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Precios por imagen (`nano-banana-3-beta`, tarifa plana): 0,020 USD en 1K y 2K; 0,028 USD en 4K; 0,036 USD en 8K, con hasta 14 referencias sin coste adicional.

## Comparativa con modelos similares

| Modelo | Proveedor | Parametros | Contexto | Rendimiento | Licencia / acceso | Notas |
|---|---|---|---|---|---|---|
| Nano Banana 3 | Google DeepMind via BeatAPI | no disponible | no disponible | no disponible | Modelo propietario, acceso API | Capas PNG, RGBA, 8K, 15 relaciones de aspecto, 14 referencias |
| Muse Image 2 (`muse-image-2`) | BeatAPI | no disponible | no disponible | no disponible | Modelo propietario, acceso API | 0,008 USD por imagen en 1K–2K; sin 8K ni capas |
| Midjourney (`mj-v9` / `mj-v8.2`) | Midjourney via BeatAPI | no disponible | no disponible | no disponible | Propietario, acceso API | Estetica editorial, rejillas de 4 imagenes, flujo de variaciones |
| Muse Video 2 (`muse-video-2`) | BeatAPI | no disponible | no disponible | no disponible | Propietario, acceso API | Video a partir de keyframes a 0,01 USD/segundo |

## Limitaciones y advertencias

- Este repositorio de Hugging Face no contiene pesos ni artefactos de entrenamiento; solo guias de integracion, OpenAPI y configuracion MCP.
- El modelo es de pesos cerrados: no se puede autoalojar, auditar el entrenamiento ni hacer ajuste fino local.
- No se publican especificaciones internas (arquitectura, parametros, datos de entrenamiento); cualquier evaluacion tecnica profunda depende de documentacion externa del proveedor.
- La licencia MIT etiquetada aplica al repositorio de integracion, no al modelo subyacente, cuyo uso comercial se rige por las condiciones del proveedor.
- Las imagenes generadas quedan disponibles durante al menos 72 horas; es responsabilidad del cliente archivar los resultados antes de ese plazo.
- Riesgo de sesgos y de alucinacion visual (artefactos en tipografia densa o recortes complejos): no hay informes publicados de evaluacion, por lo que conviene validacion humana en produccion.
- Los precios y comparativas estan fechados en diciembre de 2026 y pueden variar; la tasa de ahorro frente a Google oficial depende de la verificacion del proveedor.
- El soporte multilingue documentado se limita a en, zh, ja y ko; el comportamiento en otros idiomas no esta verificado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beatapi/Nano-Banana-3-API
- Pagina del servicio Nano Banana 3 API: https://beatapi.io/nano-banana-3-api
- Prompts de Nano Banana 3: https://beatapi.io/nano-banana-3-prompts
- Referencia de la API: https://beatapi.io/docs/api-reference/image-api/nano-banana-3-beta
- Guia y ejemplos: https://nanobanana3api.app/
- Space Layer Cost Workbench: https://huggingface.co/spaces/beatapi/Nano-Banana-3-Layer-Cost-Workbench
- Space MCP Kit: https://huggingface.co/spaces/beatapi/Nano-Banana-3-MCP-Kit
- Dataset de prompts de produccion: https://huggingface.co/datasets/beatapi/nano-banana-3-production-prompts
- Endpoint REST: https://api.beatapi.io/v1/images/tasks
- Servidor MCP remoto: https://beatapi.io/mcp
- Muse Image 2 API: https://beatapi.io/muse-image-2-api
- Midjourney API: https://beatapi.io/midjourney-api
- Muse Video 2 API: https://beatapi.io/muse-video-2-api
