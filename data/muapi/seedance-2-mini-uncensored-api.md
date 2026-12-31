# Muapi/Seedance-2-Mini-Uncensored-API

## Resumen

Este repositorio de Hugging Face no contiene pesos de un modelo, sino una guia de integracion para una API REST alojada y de pago operada por MuAPI. El servicio que documenta es Seedance 2 Mini en su variante "Spicy", una capa de moderacion relajada sobre las rutas de generacion de video de Seedance 2 Mini, atribuidas en las etiquetas del repositorio a ByteDance. "Uncensored" describe esa capa de moderacion, no un nombre de producto de ByteDance, y no implica ausencia total de restricciones.

El servicio expone tres endpoints: texto-a-video, imagen-a-video y una ruta de referencia multimodal ("omni reference") que acepta imagenes, videos y audio como condicionantes. La tarifa publicada arranca en 0,4 USD por peticion en 480p y 5 segundos, y escala a 2,25 USD en 720p y 15 segundos. El acceso se realiza con una clave de API, y existe tambien un servidor MCP remoto.

La relevancia de esta ficha es fundamentalmente practica: se trata de una alternativa gestionada para generar video sin desplegar infraestructura propia, con la salvedad de que el contenido generado esta sujeto a moderacion, a los terminos de MuAPI y a la legislacion aplicable. El repositorio es de acceso abierto en su codigo de ejemplo bajo licencia MIT, pero el uso del servicio implica costes y condiciones propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (servicio gestionado; no se publican detalles del modelo subyacente) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (limite de prompt: 20 000 caracteres) |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | ingles (etiqueta `en` en el repositorio) |
| Licencia | MIT (cubre unicamente el codigo de ejemplo; el servicio se rige por los terminos de MuAPI) |
| Formato de pesos | no aplica; no hay pesos en el repositorio (integracion via API REST) |

Especificaciones del servicio:

| Parametro | Valor |
|---|---|
| Pipeline | text-to-video (mas image-to-video y omni-reference) |
| Inferencia gestionada | si (hosted API, `inference: false` en el repo) |
| URL base | `https://api.muapi.ai/api/v1` |
| Resoluciones | 480p, 720p |
| Duracion | 4-15 segundos (por defecto 5) |
| Relaciones de aspecto | 21:9, 16:9, 4:3, 1:1, 3:4, 9:16 (por defecto 16:9) |
| Audio | generacion de audio activada por defecto (`generate_audio`) |
| Referencias por peticion | hasta 9 imagenes, hasta 3 videos y hasta 3 audios (solo en omni-reference) |
| Precio | 0,4 USD (480p/5 s) a 2,25 USD (720p/15 s) por peticion |
| Protocolo | REST con clave `x-api-key`; servidor MCP remoto en `https://api.muapi.ai/mcp` (streamable HTTP, bearer token) |

## Arquitectura y entrenamiento

No se publica informacion sobre la arquitectura del modelo subyacente: el repositorio no incluye pesos, configuracion de red, datos de entrenamiento ni detalles de procedimiento de ajuste. Las etiquetas asocian el servicio a ByteDance y a la familia Seedance 2 Mini, pero MuAPI se declara un servicio independiente y no la API oficial de ByteDance, por lo que no es posible verificar desde esta informacion la relacion tecnica exacta con los modelos originales.

La unica informacion tecnica concreta disponible es de nivel de integracion: tres rutas de generacion (texto-a-video, imagen-a-video y omni-reference con condicionantes multimodales), parametros de control de resolucion, duracion, relacion de aspecto, bitrate alto y generacion de audio, y una capa de moderacion descrita como "relajada" pero no eliminada. No hay datos sobre resolucion de entrenamiento, numero de tokens o clips, ni sobre tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con prompts de hasta 20 000 caracteres.
- Animacion de imagenes (image-to-video) aceptando hasta 9 imagenes de entrada por peticion.
- Generacion condicionada por referencias multimodales: hasta 9 imagenes, 3 videos y 3 audios combinados con un prompt de texto.
- Generacion de audio asociada al video, activada por defecto.
- Control de salida: relacion de aspecto (seis opciones, incluidas verticales 9:16 y 3:4), duracion de 4 a 15 segundos, resolucion 480p o 720p y opcion de bitrate alto.
- Integracion programatica mediante API REST con autenticacion por clave y patron asincrono de envio y consulta (`request_id` seguido de `/predictions/REQUEST_ID/result`).
- Integracion con agentes y asistentes mediante servidor MCP remoto compatible con clientes como Claude y Cursor.
- Estimacion de coste previa a la ejecucion mediante el endpoint `estimate-cost`.
- Uso restringido a contenido para adultos (18+) en la capa "Spicy", con prohibicion expresa de contenido sexual con menores y de uso de la imagen de personas reales sin consentimiento.

## Casos de uso

- Prototipado rapido de piezas de video publicitarias: con prompts de hasta 20 000 caracteres y seis relaciones de aspecto, un equipo de marketing puede generar variantes verticales (9:16) y horizontales (16:9) de un mismo concepto a 0,4 USD por clip en 480p antes de escalar a 720p.
- Animacion de material grafico existente: la ruta image-to-video permite animar hasta 9 imagenes por peticion, util para convertir ilustraciones o fotogramas clave en clips de 4 a 15 segundos sin infraestructura de GPU propia.
- Generacion de video con audio integrado para redes sociales: la opcion `generate_audio` activada por defecto reduce el numero de herramientas en el pipeline al entregar video y sonido en una sola llamada.
- Flujos de referencia multimodal para continuidad visual: la ruta omni-reference, con hasta 3 videos y 3 audios de referencia, sirve para mantener estilo, personaje o ambientacion entre planos en series cortas de clips.
- Automatizacion dentro de agentes conversacionales: el servidor MCP remoto permite que un asistente invoque la generacion de video como una herramienta mas, util en prototipos de agentes creativos o asistentes de produccion.
- Generacion por lotes con control de costes: el endpoint `estimate-cost` y el precio fijo por peticion permiten presupuestar campanas de decenas o cientos de clips antes de lanzar la ejecucion.
- Exploracion creativa con menor restriccion de estilo: la capa "Spicy" esta pensada para prompts con mayor contraste y movimiento mas dramatico, adecuada en entornos de previsualizacion profesional para adultos bajo las condiciones del proveedor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de calidad de video, FVD, evaluaciones humanas, latencias medidas ni comparativas con otros modelos de generacion de video. Los unicos datos cuantitativos publicados son de precio por peticion y de parametros de entrada y salida.

## Requisitos de hardware

- No se requiere hardware propio: la inferencia se ejecuta en la infraestructura de MuAPI y el cliente solo necesita conexion HTTPS y una clave de API.
- No aplica VRAM local; el repositorio no contiene pesos que puedan ejecutarse en GPU de consumo.
- Cliente minimo: cualquier entorno capaz de realizar peticiones HTTP (curl, Python con `requests`), o un cliente MCP compatible con transporte HTTP streamable.
- Opciones de despliegue: ninguna local; el acceso es exclusivamente mediante la API REST en `https://api.muapi.ai/api/v1` o el servidor MCP en `https://api.muapi.ai/mcp`.
- Latencia y throughput: no disponibles. El patron documentado es asincrono (envio de peticion, obtencion de `request_id` y consulta posterior del resultado), pero no se publican tiempos medios de generacion ni limites de concurrencia.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Parametros | Contexto / entrada | Precio | Licencia | Notas |
|---|---|---|---|---|---|---|
| Seedance 2 Mini Uncensored (MuAPI) | API REST y MCP gestionada | no disponible | Prompt de hasta 20 000 caracteres; hasta 9 imagenes, 3 videos y 3 audios de referencia | 0,4-2,25 USD por peticion | MIT solo para el codigo de ejemplo | Capa "Spicy" con moderacion relajada; no es la API oficial de ByteDance |
| API oficial de Seedance / ByteDance | API gestionada del fabricante | no disponible | no disponible | no disponible | terminos del proveedor | Referencia nominal del modelo base; no se dispone de datos comparativos en esta informacion |
| Modelos text-to-video autoalojados de codigo abierto | Pesos descargables, ejecucion local | no disponible | no disponible | coste de GPU propia | variable segun modelo | Alternativa si se requiere control total y sin dependencia de terceros; no se aportan datos concretos en la informacion disponible |

No se dispone de datos verificables de parametros, contexto ni rendimiento de los modelos comparados en la informacion proporcionada, por lo que la comparativa se limita a la naturaleza del acceso y del modelo de costes.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible ejecutar el modelo localmente, auditar su comportamiento ni reproducir resultados sin depender del servicio de MuAPI.
- "Uncensored" no significa sin restricciones: la propia documentacion indica que las peticiones pueden ser rechazadas por moderacion y que el uso debe cumplir los terminos de MuAPI y la legislacion aplicable.
- Contenido solo para adultos (18+); prohibicion estricta de contenido sexual con menores y de representar a personas reales en contenido sexual o usar su imagen sin consentimiento.
- MuAPI es un servicio independiente y no la API oficial de ByteDance; no hay garantia documentada sobre la identidad exacta del modelo subyacente ni sobre su version.
- La licencia MIT cubre unicamente el codigo de ejemplo; el uso del servicio se rige por terminos separados que pueden cambiar.
- Los precios indicados se leyeron del endpoint `estimate-cost` el 31 de diciembre de 2026, pueden variar y las referencias multimedia pueden incrementar el coste.
- El soporte de idiomas declarado es solo ingles (`en`), por lo que la calidad con prompts en castellano no esta documentada.
- No hay informacion sobre sesgos, tasas de alucinacion o artefactos visuales; en generacion de video esto se traduce en riesgo de incoherencias temporales, anatomias incorrectas o texto ilegible en escena, no medido en esta ficha.
- Dependencia operativa de un tercero: caidas, cambios de politica de moderacion o retirada de endpoints afectarian directamente a produccion.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el mismo dia de la ficha, por lo que no existe historial de uso ni validacion de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Seedance-2-Mini-Uncensored-API
- Pagina del servicio en MuAPI: https://muapi.ai/seedance-2.5-spicy
- Playground (text-to-video, tier Spicy): https://muapi.ai/playground/seedance-2-mini-spicy-text-to-video
- Obtencion de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Seedance-2-Spicy-API
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Documento OpenAPI: `openapi.json` (incluido en el repositorio)
- Configuracion MCP para Cursor: `mcp_config.json` (incluido en el repositorio)
- Script de ejemplo submit-and-poll: `generate.py` (incluido en el repositorio)
