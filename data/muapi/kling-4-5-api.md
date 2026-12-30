# Muapi/Kling-4.5-API

## Resumen
Muapi/Kling-4.5-API es un repositorio de integracion, no un modelo con pesos descargables: documenta el acceso mediante API REST alojada y de pago a Kling 4.5 (Kling AI) a traves del servicio independiente MuAPI. El repositorio no contiene "safetensors", GGUF ni ningun otro tipo de pesos; su contenido son guias de uso, ejemplos de codigo, un fichero "openapi.json" y configuracion de MCP. La licencia MIT declarada cubre unicamente el codigo de ejemplo.

El sistema subyacente es un modelo de generacion de video texto-a-video, imagen-a-video y video-a-video (pipeline declarado: text-to-video). MuAPI expone cuatro endpoints: "kling-4.5-text-to-video", "kling-4.5-image-to-video", "kling-4.5-reference-to-video" (hasta 9 imagenes de referencia) y "kling-4.5-draft-to-video" (render a 1080p a partir de un borrador de 480p). Genera videos de 3 a 45 segundos a 480p o 1080p, con prompts de hasta 20.000 caracteres (52.000 en reference-to-video) y tarifas desde 0,66 USD por peticion.

Es relevante ahora como referencia practica de acceso programatico a un generador de video comercial de ultima generacion para desarrolladores que despliegan pipelines de medios, agentes con MCP o prototipos sin gestionar infraestructura de GPU. Conviene subrayar que MuAPI no es la API oficial de Kling AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se publica; el repositorio solo documenta una API alojada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible; los prompts admiten hasta 20.000 caracteres (52.000 en reference-to-video) |
| Tipos de cuantizacion | no disponible (el modelo no se distribuye en pesos) |
| Idiomas soportados | en |
| Licencia | MIT (solo cubre el codigo de ejemplo; el servicio es de pago y sujeto a los terminos de MuAPI) |
| Formato de pesos | no disponible: el repositorio no contiene pesos |

## Arquitectura y entrenamiento
No hay informacion sobre la arquitectura interna del modelo (tipo de bloque, difusion, transformer o hibrido), el numero de parametros ni el proceso de entrenamiento. El repositorio se limita a describir la capa de servicio: cuatro endpoints REST bajo "https://api.muapi.ai/api/v1", autenticacion con cabecera "x-api-key", un patron de envio y consulta por "request_id" contra "/predictions/{id}/result" y un servidor MCP remoto en "https://api.muapi.ai/mcp" (HTTP con streaming y token bearer).

Los parametros operativos si estan documentados: resolucion 480p o 1080p, duracion de 3 a 45 segundos (10 por defecto), relaciones de aspecto "auto", 16:9, 9:16, 1:1, 4:3, 3:4 y 21:9 (salvo image-to-video, que no las lista), y la capacidad de "imagen inicial" y "imagen final" en image-to-video. El modo borrador genera 480p que se puede promocionar a 1080p conservando movimiento, composicion, audio, duracion y relacion de aspecto, con ventana de actualizacion de 7 dias.

## Capacidades
- Generacion de video texto-a-video en 480p y 1080p, de 3 a 45 segundos, con prompts de hasta 20.000 caracteres.
- Imagen-a-video animando una imagen de inicio, con imagen final opcional.
- Video-a-video / reference-to-video con entre 1 y 9 imagenes de referencia (personajes, productos, atrezzo o escenarios) y prompts de hasta 52.000 caracteres.
- Modo borrador (Draft Mode) a 480p con promocion posterior a 1080p mediante "kling-4.5-draft-to-video".
- Relaciones de aspecto multiples: auto, 16:9, 9:16, 1:1, 4:3, 3:4 y 21:9 (endpoints text-to-video y reference-to-video).
- Integracion via REST y via MCP (uso desde clientes compatibles como Claude Code o Cursor).
- Endpoint de estimacion de coste ("estimate-cost") para calcular el precio antes de lanzar lotes.
- No se declaran capacidades de razonamiento textual, codigo ni matematicas: el proposito es la generacion de video.

## Casos de uso
- Prototipado rapido de anuncios: generar clips verticales 9:16 de 380p en borrador (0,66 USD por 10 segundos) para validar guiones y elegir el que se promociona a 1080p, reduciendo el coste de iteracion frente a renderizar todo en alta resolucion.
- Producto en movimiento para comercio electronico: usar "kling-4.5-reference-to-video" con hasta 9 fotografias de un producto para mantener consistencia de marca en clips de 3 a 45 segundos.
- Animacion de storyboards: convertir imagenes clave generadas o fotografiadas en imagen-a-video con imagen inicial y final para controlar la transicion entre planos.
- Contenido editorial y redes sociales: generar clips de 21:9 o 1:1 con prompts largos (hasta 20.000 caracteres) describiendo encuadre, camara y atmosfera.
- Agentes automatizados con MCP: registrar el servidor "https://api.muapi.ai/mcp" en un asistente de codigo o agente para que solicite clips bajo demanda dentro de un flujo de produccion contenido.
- Pipelines de medios en CI: invocar los endpoints con curl o el script "generate.py" (patron de envio y consulta) para prototipar catalogos de video sin aprovisionar GPU.
- Estimacion de presupuesto antes de lotes grandes: llamar al endpoint "estimate-cost" y presupuestar hasta 11,07 USD por clip de 1080p y 45 segundos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM para inferencia: no aplica. El modelo se ejecuta en la infraestructura de MuAPI; el cliente solo necesita conectividad HTTP.
- GPU recomendadas: no disponible (no se requiere GPU local para consumir la API).
- Ejecucion en GPU de consumo: no procede, al no distribuirse pesos.
- Opciones de despliegue: llamadas REST a "https://api.muapi.ai/api/v1" con cabecera "x-api-key"; cliente Python de ejemplo ("generate.py"); servidor MCP remoto en "https://api.muapi.ai/mcp".
- Latencia y throughput: no disponibles en la informacion proporcionada; el patron documentado es asincrono (envio y consulta del resultado por "request_id").

## Comparativa con modelos similares

| Aspecto | Muapi/Kling-4.5-API | Kling AI (API oficial) | Otros modelos de video locales |
|---|---|---|---|
| Tipo de distribucion | API REST/MCP de terceros | API oficial del proveedor | Pesos descargables |
| Pesos disponibles | No | No (servicio) | Si (segun modelo) |
| Licencia | MIT solo para codigo de ejemplo | No disponible en esta ficha | Variable |
| Precio | Desde 0,66 USD por peticion | No disponible | Coste de GPU |

No hay datos suficientes en la informacion disponible para comparar rendimiento de calidad frente a alternativas concretas; se recomienda contrastar con pruebas propias si el proyecto requiere una decision de proveedor.

## Limitaciones y advertencias
- El repositorio no contiene pesos de modelo: es solo una guia de integracion a un servicio de pago. La licencia MIT cubre exclusivamente el codigo de ejemplo, no el modelo ni el servicio.
- MuAPI es un servicio independiente y no es la API oficial de Kling AI; la disponibilidad, precios y condiciones pueden cambiar sin aviso. Los precios citados fueron leidos del endpoint "estimate-cost" el 30 de diciembre de 2026.
- Los inputs adicionales, como medios de referencia, pueden encarecer la peticion; hay que verificar el coste antes de lanzar lotes grandes.
- Los borradores de 480p solo pueden promocionarse a 1080p dentro de una ventana de 7 dias.
- Idiomas: solo se declara ingles ("en"); no se garantiza la calidad con prompts en castellano.
- Las salidas deben cumplir los terminos de MuAPI y la legislacion aplicable; el repositorio no documenta politicas de contenido ni de sesgos.
- No hay informacion sobre sesgos, tasa de alucinacion visual, limites de throughput ni SLA; conviene prever reintentos y gestion de colas en produccion.
- Repositorio recien creado (30 de diciembre de 2026) con 0 descargas y 0 likes: sin validacion comunitaria conocida.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Muapi/Kling-4.5-API
- Kling 4.5 en MuAPI: https://muapi.ai/kling-4.5
- Playground (text-to-video): https://muapi.ai/playground/kling-4.5-text-to-video
- Obtener clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Kling-4.5-API
- Base URL de la API: https://api.muapi.ai/api/v1
- Servidor MCP remoto: https://api.muapi.ai/mcp
