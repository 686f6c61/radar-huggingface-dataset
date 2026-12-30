# Muapi/Leonardo-AI-API

## Resumen

El repositorio Muapi/Leonardo-AI-API no contiene pesos de modelo: es una guia de integracion para acceder, mediante una API REST alojada y de pago, a tres modelos de generacion visual de Leonardo AI (LeonardoAI Phoenix 1.0, Lucid Origin y Motion 2.0) a traves del agregador independiente MuAPI. El problema que resuelve es el acceso unificado con una sola clave a varios modelos de imagen y video de terceros, sin necesidad de gestionar cuentas ni credenciales separadas por proveedor.

Phoenix 1.0 y Lucid Origin son modelos de texto a imagen orientados a resultados fotorrealistas y cinematograficos, con capacidad declarada para renderizar texto dentro de la imagen e interpretar prompts complejos. Motion 2.0 genera videos de 5 segundos a partir de texto, con control de movimiento de camara, iluminacion y dinamica de escena; tambien acepta una imagen de referencia opcional. Los tres se exponen como endpoints HTTP con precios por peticion entre 0,03 y 0,40 USD.

La relevancia practica radica en la integracion: la documentacion incluye un servidor MCP remoto, especificacion OpenAPI y un script de ejemplo en Python, lo que facilita conectar estos modelos a agentes y pipelines automatizados sin desarrollar un cliente propio. La licencia MIT cubre unicamente el codigo de ejemplo, no los modelos ni los resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo propietario accedido via API REST; no se publican detalles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | ingles (campo `language: en`) |
| Licencia | MIT (cubre solo el codigo de ejemplo; los modelos son propietarios y de pago) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

Endpoints y precios por peticion (leidos del endpoint `estimate-cost` el 30 de diciembre de 2026):

| Endpoint | Tipo de salida | Precio por peticion |
|---|---|---|
| `POST /leonardoai-phoenix-1.0` | Texto a imagen | 0,05 USD |
| `POST /leonardoai-lucid-origin` | Texto a imagen | 0,03 USD |
| `POST /leonardoai-motion-2.0` | Texto a video (5 s) e imagen a video | 0,40 USD |

Parametros de entrada por endpoint:

| Endpoint | Campo obligatorio | Campos opcionales |
|---|---|---|
| `leonardoai-phoenix-1.0` | `prompt` | `aspect_ratio`: 1:1, 16:9, 9:16, 3:4, 4:3, 4:5, 5:4, 2:3, 3:2 (por defecto 1:1) |
| `leonardoai-lucid-origin` | `prompt` | `aspect_ratio`: mismas opciones que Phoenix 1.0 |
| `leonardoai-motion-2.0` | `prompt` | `image_url`, `aspect_ratio`: 16:9 o 9:16 (por defecto 16:9) |

## Arquitectura y entrenamiento

No hay informacion disponible sobre arquitectura, numero de parametros, volumen de datos de entrenamiento, composicion del dataset ni metodos de alineacion (RLHF, DPO u otros). Los modelos pertenecen a Leonardo AI y se consumen exclusivamente como servicio alojado; MuAPI actua como intermediario y no publica detalles tecnicos de los modelos subyacentes.

La unica innovacion tecnica documentada es de integracion, no de modelado: exposicion de los tres modelos mediante una API REST bajo una URL base comun (`https://api.muapi.ai/api/v1`), un servidor MCP remoto en `https://api.muapi.ai/mcp` con transporte streamable HTTP y autenticacion por bearer token, y una especificacion OpenAPI incluida en el repositorio (`openapi.json`). El flujo de peticion es asincrono: se envia la peticion, se obtiene un `request_id` y se consulta el resultado en `/api/v1/predictions/REQUEST_ID/result`.

## Capacidades

- Generacion de imagenes a partir de texto con Phoenix 1.0: enfocado a visuales realistas, cinematograficos y detallados, interpretacion de prompts complejos y renderizado de texto dentro de la imagen.
- Generacion de imagenes a partir de texto con Lucid Origin: orientado a retratos fotorrealistas, paisajes, fotografia de producto y arte estilizado.
- Generacion de video de 5 segundos a partir de texto con Motion 2.0, con control declarado sobre movimiento de camara, iluminacion y dinamica de escena.
- Generacion de video a partir de imagen en Motion 2.0 mediante el campo `image_url`.
- Seleccion de relacion de aspecto en los tres endpoints (hasta nueve relaciones en los modelos de imagen; solo 16:9 y 9:16 en video).
- Integracion con agentes y asistentes mediante MCP remoto, compatible con clientes como Claude y Cursor.
- Consulta de coste estimado por peticion mediante el endpoint `estimate-cost`.
- Consulta asincrona de resultados por `request_id`.
- No se documentan capacidades de razonamiento, codigo, matematicas, audio, tool calling generico ni modo de pensamiento extendido.

## Casos de uso

- Ilustracion editorial automatizada: Phoenix 1.0 permite generar imagenes con texto legible dentro de la imagen, lo que resulta adecuado para cabeceras, portadas y piezas de blog donde el rotulo forma parte del diseño; la relacion de aspecto configurable se ajusta al formato del articulo.
- Fotografia de producto para comercio electronico: Lucid Origin genera fotos de producto fotorrealistas a 0,03 USD por peticion con relaciones 1:1, 4:5 o 16:9, ideales para fichas de catalogo y creatividades publicitarias sin sesion de estudio.
- Prototipado rapido de conceptos visuales en diseño: un equipo puede iterar sobre un prompt complejo con Phoenix 1.0 o Lucid Origin y evaluar composiciones antes de encargar produccion, usando el endpoint `estimate-cost` para estimar el gasto de una tanda.
- Creacion de clips promocionales cortos: Motion 2.0 produce videos de 5 segundos a 0,40 USD, utiles para anuncios breves en redes sociales, transiciones de apertura o piezas animadas en formato vertical (9:16) y horizontal (16:9).
- Animacion de imagenes existentes: el campo `image_url` de Motion 2.0 permite convertir una imagen de producto o una ilustracion en un clip animado, escenario habitual en catalogos interactivos y landing pages.
- Orquestacion por agentes con MCP: un asistente conectado al servidor MCP `https://api.muapi.ai/mcp` puede invocar la generacion de imagen o video como una herramienta mas dentro de un flujo multi-paso, por ejemplo para producir la imagen de portada de un documento a partir de su titulo.
- Generacion de arte conceptual para videojuegos y narrativa: los modelos de imagen admiten relaciones como 2:3 y 3:2, utiles para carteles, storyboards y material de mundo en procesos de preproduccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La documentacion no incluye metricas objetivas (FID, CLIP score, evaluaciones humanas ni comparativas numericas) para ninguno de los tres modelos.

## Requisitos de hardware

- No se requiere hardware local: los tres modelos se ejecutan en la infraestructura de MuAPI y se consumen mediante HTTPS.
- VRAM estimada: no aplica, al no distribuirse pesos ni ejecutarse en local.
- GPU recomendadas: no aplica; cualquier maquina con acceso a red puede actuar como cliente.
- Compatibilidad con GPU de consumo: no aplica, aunque el cliente puede ejecutarse en equipos sin GPU dedicada.
- Despliegue: la integracion se realiza con peticiones HTTP desde cualquier lenguaje; el repositorio incluye `generate.py` (patron de envio y consulta en Python), `openapi.json` y `mcp_config.json` para configuracion en Cursor. El servidor MCP admite registro con clientes compatibles mediante transporte HTTP autenticado con bearer token.
- Latencia y throughput: no disponibles. El modelo de ejecucion es asincrono, de modo que el cliente debe consultar el estado de la prediccion; no se documentan tiempos tipicos de generacion ni limites de concurrencia.
- Coste operativo: 0,05 USD por imagen en Phoenix 1.0, 0,03 USD por imagen en Lucid Origin y 0,40 USD por video de 5 segundos en Motion 2.0; las referencias de entrada pueden incrementar el coste.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LeonardoAI Phoenix 1.0 (via MuAPI) | Texto a imagen | no disponible | no disponible | Propietaria; MIT solo en el codigo de ejemplo | API de pago, 0,05 USD/peticion |
| LeonardoAI Lucid Origin (via MuAPI) | Texto a imagen | no disponible | no disponible | Propietaria; MIT solo en el codigo de ejemplo | API de pago, 0,03 USD/peticion |
| LeonardoAI Motion 2.0 (via MuAPI) | Texto/imagen a video (5 s) | no disponible | no disponible | Propietaria; MIT solo en el codigo de ejemplo | API de pago, 0,40 USD/peticion |
| Modelos abiertos de generacion de imagen (por ejemplo, difusores con pesos publicos) | Texto a imagen | no disponible en esta informacion | no disponible | Variables segun modelo | Descarga local y ejecucion propia |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento, calidad de salida ni coste frente a alternativas concretas.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es un modelo ejecutable en local ni descargable para inferencia propia.
- MuAPI es un servicio independiente y no la API oficial de Leonardo AI; los precios, la disponibilidad de endpoints y el comportamiento de los modelos pueden cambiar sin aviso.
- Los precios citados corresponden a lecturas del endpoint `estimate-cost` del 30 de diciembre de 2026 y las opciones no listadas se cobran con valores por defecto; conviene verificar el coste antes de ejecutar lotes grandes.
- Las entradas como medios de referencia pueden aumentar el coste de una peticion.
- El campo de idiomas declarado es unicamente ingles, por lo que la calidad con prompts en castellano no esta garantizada por la documentacion.
- No se publican datos sobre sesgos, tasas de fallo, fidelidad a prompts ni incertidumbre de salida; al ser un modelo de generacion visual, las imagenes resultantes pueden contener artefactos o texto mal renderizado.
- La licencia MIT cubre solo el codigo de ejemplo del repositorio; ejercer derechos sobre las imagenes y videos generados depende de los terminos de MuAPI y del proveedor del modelo.
- Los resultados generados deben cumplir los terminos de MuAPI y la legislacion aplicable, incluyendo las restricciones sobre contenido y derechos de imagen.
- El control de la salida es limitado desde la API: solo se exponen `prompt`, `aspect_ratio` e `image_url` en Motion 2.0; no hay parametros documentados de pasos, semilla, resolucion ni estilos.
- La generacion es asincrona, por lo que los sistemas cliente deben implementar reintentos y consulta de resultados por `request_id`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Leonardo-AI-API
- Leonardo AI en MuAPI: https://muapi.ai/leonardo-ai
- Playground (Phoenix 1.0): https://muapi.ai/playground/leonardoai-phoenix-1.0
- Obtencion de claves de API: https://muapi.ai/access-keys
- URL base de la API: https://api.muapi.ai/api/v1
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Script de ejemplo en el repositorio: `generate.py`
- Configuracion MCP para Cursor: `mcp_config.json`
- Especificacion OpenAPI: `openapi.json`
