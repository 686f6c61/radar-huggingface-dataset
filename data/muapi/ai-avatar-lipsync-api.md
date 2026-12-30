# Muapi/AI-Avatar-Lipsync-API

## Resumen

Muapi/AI-Avatar-Lipsync-API no es un modelo de pesos abiertos, sino un repositorio de integracion que documenta el acceso a un conjunto de endpoints REST alojados en MuAPI para generacion de avatares parlantes y sincronizacion labial (lipsync). El repositorio lo publica Muapi, un servicio independiente que actua como intermediario comercial y no como creador oficial de los modelos subyacentes. El pipeline declarado en Hugging Face es `image-to-video`.

La propuesta resuelve un problema concreto: animar retratos o sincronizar audio con video sin desplegar infraestructura de inferencia propia, mediante una unica clave de API y facturacion por peticion. Los endpoints expuestos agrupan varios sistemas distintos bajo una misma interfaz, entre ellos InfiniteTalk, OmniHuman 1.5, Kling v2 Avatar Pro, Sync, LatentSync, VEED, Creatify y LTX-2.3 LipSync, cada uno con campos de entrada propios (imagen, audio, video, resolucion, semilla).

Su relevancia practica es de integracion mas que de investigacion: el repositorio incluye ejemplos en Python, un esquema OpenAPI y configuracion para un servidor MCP remoto, lo que permite conectar los endpoints a clientes compatibles con MCP. No contiene pesos, no es ejecutable en local y la licencia MIT cubre unicamente el codigo de ejemplo del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (API alojada que agrupa varios modelos de imagen/video a video; no se publica arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (inferencia remota; no se ofrecen pesos ni cuantizaciones) |
| Idiomas soportados | en (segun metadatos del repositorio) |
| Licencia | MIT (solo cubre el codigo de ejemplo; el servicio es de pago) |
| Formato de pesos | no disponible; el repositorio no contiene pesos |

## Arquitectura y entrenamiento

No hay informacion disponible sobre arquitectura, datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste (RLHF, DPO u otras) de los modelos subyacentes. El repositorio no incluye tarjetas tecnicas de los modelos, solo la documentacion de la interfaz HTTP.

Lo que si se documenta es la capa de integracion: una API REST con base en `https://api.muapi.ai/api/v1`, autenticada mediante cabecera `x-api-key`, con un patron de envio y consulta asincrona (se envia la peticion, se obtiene un `request_id` y se consulta `/predictions/REQUEST_ID/result`). Ademas se expone un servidor MCP remoto en `https://api.muapi.ai/mcp` con transporte streamable HTTP y autenticacion por bearer token, junto con un archivo `openapi.json` que describe los contratos de cada endpoint.

Los endpoints disponibles y sus entradas obligatorias son los siguientes: `infinitetalk-image-to-video` (imagen y audio, resolucion 480p o 720p), `omnihuman-1-5` (imagen y audio, con mascara opcional, resolucion 720 o 1080, modo rapido y semilla), `kling-v2-avatar-pro` (imagen y audio), `sync-lipsync`, `latentsync-video`, `veed-lipsync` y `creatify-lipsync` (audio y video) y `ltx-2.3-lipsync` (audio, imagen opcional, resolucion 480p, 720p o 1080p y semilla). El precio se consulta en el endpoint `estimate-cost` y puede variar segun los recursos de entrada.

## Capacidades

- Generacion de video de avatar parlante a partir de una imagen fija de cara y un clip de audio.
- Sincronizacion labial video a video sobre material ya grabado (Sync, LatentSync, VEED, Creatify, LTX-2.3 LipSync).
- Animacion de expresiones faciales, movimiento de cabeza y parpadeo en los modelos de avatar (descripcion de Infinitetalk, OmniHuman 1.5 y Kling v2 Avatar Pro).
- Preservacion de identidad y de condiciones de iluminacion y encuadre segun la documentacion de los endpoints de avatar.
- Control de resolucion de salida: 480p y 720p en InfiniteTalk, 720 y 1080 en OmniHuman 1.5, 480p, 720p y 1080p en LTX-2.3 LipSync.
- Reproducibilidad parcial mediante parametro `seed` en OmniHuman 1.5 y LTX-2.3 LipSync.
- Consumo programatico via REST y via MCP para clientes de agentes.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general ni tool calling fuera del propio consumo de la API.

## Casos de uso

- Produccion de video formativo corporativo: se entrega un retrato del instructor y la locucion en audio a `infinitetalk-image-to-video` o `omnihuman-1-5` para obtener un video hablado sin grabar al ponente.
- Doblaje y localizacion de piezas existentes: `latentsync-video` o `sync-lipsync` reciben el video original y la pista de audio traducida, y ajustan el movimiento labial al nuevo idioma.
- Automatizacion de contenido para redes: un script en Python llama a `creatify-lipsync` o `kling-v2-avatar-pro` para generar variantes de un mismo avatar con guiones distintos, controlando resolucion y coste por peticion.
- Agentes conversacionales con salida audiovisual: integracion del servidor MCP en clientes como Claude o Cursor para que un agente invoque la generacion de avatar como una herramienta mas dentro de un flujo multi-paso.
- Prototipado de personajes para videojuegos o animacion: uso de `ltx-2.3-lipsync` con imagen y audio para obtener clips de prueba de 480p a 1080p antes de decidir una produccion mayor.
- Postproduccion en pipelines de edicion: sustitucion de la pista de voz en una toma existente mediante los endpoints video a video, manteniendo encuadre e iluminacion.
- Demostraciones comerciales de bajo coste: el repositorio incluye un endpoint `estimate-cost` para presupuestar una tirada antes de lanzarla y un ejemplo `generate.py` de envio y consulta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no aporta metricas objetivas de calidad, latencia ni fidelidad de sincronizacion para ninguno de los endpoints.

## Requisitos de hardware

- VRAM estimada: no disponible. La inferencia se ejecuta en infraestructura de MuAPI y no existe opcion de ejecucion local.
- GPU recomendadas: no aplicable; el cliente solo necesita capacidad de red.
- Compatibilidad con GPU de consumo: no aplicable, no hay pesos que cargar.
- Opciones de despliegue: consumo del servicio alojado mediante HTTP (`curl`, cliente Python), configuracion MCP para clientes compatibles o generacion de cliente a partir de `openapi.json`. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modelo de invocacion es asincrono (envio, obtencion de `request_id` y consulta de resultado), sin cifras publicadas de tiempo de respuesta.

## Comparativa con modelos similares

No se dispone de datos de parametros, contextos ni benchmarks de los modelos subyacentes, por lo que no es posible una comparativa cuantitativa. A modo de referencia estructural:

| Alternativa | Tipo | Pesos abiertos | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muapi AI Avatar and Lipsync API | API REST alojada (varios modelos) | No | MIT solo para el codigo de ejemplo | Servicio de pago, servidor MCP y OpenAPI |
| LatentSync (endpoint incluido) | Sincronizacion labial video a video | Documentado como endpoint remoto, sin pesos en este repo | no disponible | Via MuAPI |
| Sync, VEED, Creatify (endpoints incluidos) | Sincronizacion labial video a video | No | no disponible | Via MuAPI |
| OmniHuman 1.5, Kling v2 Avatar Pro, InfiniteTalk (endpoints incluidos) | Avatar parlante desde imagen y audio | No | no disponible | Via MuAPI |

## Limitaciones y advertencias

- El repositorio no contiene pesos: no se puede evaluar el modelo, ni auditarlo, ni ejecutarlo en propio entorno. La ficha de Hugging Face es una guia de integracion comercial.
- MuAPI es un servicio independiente y no la API oficial del creador de cada modelo; la disponibilidad, el comportamiento y las condiciones pueden cambiar sin aviso.
- Precio por peticion sujeto a cambios. El coste depende de los parametros y de los recursos de entrada (imagen, audio, video); conviene consultar `estimate-cost` antes de tiradas grandes.
- La licencia MIT ampara solo el codigo de ejemplo del repositorio, no el uso del servicio ni el material generado.
- Idioma soportado declarado: unicamente ingles. No hay garantias documentadas de calidad de sincronizacion en castellano u otros idiomas.
- Riesgo de artefactos, deriva de identidad y de expresiones faciales propio de los modelos generativos de video; no se han publicado evaluaciones al respecto.
- Riesgo legal y etico: los avatares parlantes y el lipsync pueden usarse para suplantacion. El propio repositorio advierte de que las salidas deben cumplir los terminos de MuAPI y la legislacion aplicable.
- Con cero descargas y cero likes en el repositorio, no existe ecosistema de usuarios ni validacion externa observable.
- No se documentan limites de tamano o duracion de los clips de audio, imagen o video de entrada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/AI-Avatar-Lipsync-API
- Pagina del producto en MuAPI: https://muapi.ai/ai-avatar-lipsync-api
- Playground: https://muapi.ai/playground/infinitetalk-image-to-video
- Obtencion de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/AI-Avatar-Lipsync-API
- Base de la API: https://api.muapi.ai/api/v1
- Servidor MCP: https://api.muapi.ai/mcp
