# Muapi/HiDream-API

## Resumen

Muapi/HiDream-API es un repositorio de integracion publicado por Muapi que documenta el acceso a HiDream I1, un modelo de generacion de imagenes a partir de texto (text-to-image) ofrecido como API REST alojada. El repositorio no contiene pesos del modelo: actua como guia de uso, con endpoints, esquema de peticiones, precios y ejemplos de codigo para consumir el servicio.

La propuesta relevante es de tipo operativo mas que de investigacion: permite invocar tres variantes de HiDream I1 (dev, fast y full) mediante una unica clave de API, con precios por peticion que van de 0,008 a 0,04 USD, y ofrece integracion con servidores MCP para usarlo desde asistentes como Claude o Cursor. No se publican datos de arquitectura, parametros ni entrenamiento del modelo subyacente.

Conviene leerlo como una ficha de servicio gestionado: la licencia MIT declarada cubre unicamente el codigo de ejemplo del repositorio, no los pesos ni el modelo, que son propiedad de HiDream y se consumen a traves de una API de pago operada por un tercero independiente (Muapi), no por el desarrollador original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no describe la arquitectura del modelo subyacente) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo text-to-image, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (prompts) |
| Licencia | MIT (cubre el codigo de ejemplo del repositorio; no los pesos ni el servicio) |
| Formato de pesos | no disponible (el repositorio no contiene pesos; se accede via API REST) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo HiDream I1 en la documentacion proporcionada: no se indica si es un transformer de difusion, un modelo con difusion latente u otra variante, ni se detallan parametros, resolucion nativa, mecanismo de atencion o componentes auxiliares (codificador de texto, VAE, etc.). Todo ello queda marcado como no disponible.

Tampoco hay datos sobre el corpus de entrenamiento, numero de tokens o pares imagen-texto, composicion del dataset, metodos de alineacion (RLHF/DPO) ni innovaciones tecnicas. Lo unico verificable es la interfaz expuesta: tres endpoints (`hidream_i1_dev_image`, `hidream_i1_fast_image` y `hidream_i1_full_image`) que aceptan prompt, ancho, alto, numero de imagenes y un campo opcional `model`, con salida por polling a traves de `predictions/{request_id}/result`. Los tres comparten campos de entrada; la diferencia declarada es el equilibrio entre velocidad y fidelidad: fast optimizado para pocas iteraciones y previsualizaciones, dev como variante intermedia, y full como la version mas avanzada para alta resolucion y comprension de prompt.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con prompts en ingles.
- Control de dimensiones de salida mediante los campos `width` y `height` (valor por defecto 1024 x 1024 en las tres variantes).
- Generacion por lotes de 1 a 4 imagenes por peticion mediante el campo `num_images`.
- Seleccion entre tres variantes de calidad/velocidad: dev, fast y full.
- Consumo mediante API REST con autenticacion por cabecera `x-api-key`.
- Integracion con agentes y asistentes a traves de un servidor MCP remoto (transporte HTTP streamable, autenticacion bearer), con configuracion documentada para Claude y Cursor.
- Especificacion OpenAPI incluida en el repositorio (`openapi.json`) para generacion de clientes.
- Patron de envio y consulta asincrono (submit-and-poll) con identificador de peticion.
- No se documentan capacidades de imagen a imagen, inpainting, vision, audio, tool calling ni modo de razonamiento.

## Casos de uso

- Generacion de imagenes para previsualizacion rapida en aplicaciones interactivas: el endpoint `hidream_i1_fast_image`, con un coste de 0,008 USD por peticion, esta pensado para iteraciones en pocos pasos y resultados inmediatos en herramientas de diseno o demos.
- Produccion de material grafico de alta fidelidad: `hidream_i1_full_image` (0,04 USD por peticion) se orienta a creacion de contenido y flujos donde prima el detalle y el seguimiento del prompt sobre la latencia.
- Prototipado de interfaces generativas: integrar el endpoint `hidream_i1_dev_image` (0,02 USD) en un backend para generar ilustraciones o fondos a demanda sin gestionar infraestructura GPU propia.
- Automatizacion de pipelines de marketing: generacion por lotes de 1 a 4 imagenes por llamada con dimensiones configurables para piezas de redes sociales o banners, aprovechando el modelo de precios por peticion para presupuestar el coste.
- Uso desde agentes conversacionales: conectar el servidor MCP (`https://api.muapi.ai/mcp`) a herramientas como Claude o Cursor para que un asistente pueda crear imagenes bajo demanda durante una sesion de trabajo.
- Generacion de assets en entornos sin GPU: al tratarse de un servicio alojado, permite incorporar text-to-image en aplicaciones desplegadas en CPU o en entornos serverless donde no existe capacidad de inferencia local.
- Evaluacion comparativa de variantes: al exponer tres endpoints con distinto coste y calidad, es posible medir en un A/B la relacion calidad-coste de fast frente a dev y full antes de fijar una variante en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas automaticas (FID, CLIP score, preferencia humana u otras), ni comparaciones cuantitativas con modelos de difusion similares. Tampoco se documentan latencias medidas ni throughput.

## Requisitos de hardware

- VRAM para inferencia: no aplica en cliente, ya que el modelo se consume como API alojada; no se requiere GPU local para usar los endpoints.
- GPU recomendadas: no disponible por parte del proveedor; la inferencia se ejecuta en la infraestructura de Muapi y no se especifica el hardware utilizado.
- Compatibilidad con GPU de consumo: no es necesaria para el uso del servicio, al no ejecutarse el modelo en local.
- Opciones de despliegue: cliente HTTP contra `https://api.muapi.ai/api/v1`, servidor MCP remoto en `https://api.muapi.ai/mcp`, script de ejemplo `generate.py` con patron submit-and-poll y especificacion `openapi.json` para generar clientes en otros lenguajes.
- Latencia y throughput: no disponibles. El servicio devuelve un `request_id` y la consulta del resultado se realiza en un segundo paso, lo que implica un modelo asincrono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HiDream I1 (via Muapi) | no disponible | no aplica (text-to-image) | no disponible | MIT solo para el codigo de ejemplo; servicio de pago de terceros | API REST y MCP alojados |
| Alternativas de difusion open source (por ejemplo, familias Stable Diffusion o Flux) | no disponible en la informacion proporcionada | no aplica | no disponible | no disponible en la informacion proporcionada | pesos descargables |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa tecnica rigurosa con precedentes concretos: faltan parametros, resolucion nativa, benchmarks y condiciones de licencia de los modelos alternativos. La unica diferencia verificable es el modo de consumo (API gestionada de pago frente a pesos descargables) y el precio por peticion declarado para HiDream I1 (0,008, 0,02 y 0,04 USD).

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo (`inference: false`); no es posible ejecutar HiDream I1 en local a partir de este recurso.
- Muapi es un servicio independiente y no constituye la API oficial de HiDream; la disponibilidad, precios y calidad dependen de un intermediario.
- La licencia MIT declarada cubre unicamente el codigo de ejemplo. El uso de las imagenes generadas queda sujeto a los terminos de Muapi y a la legislacion aplicable, no a la licencia MIT del repositorio.
- Los precios indicados (0,008, 0,02 y 0,04 USD por peticion) se obtuvieron el 30 de diciembre de 2026 y pueden cambiar; el propio autor recomienda consultar el endpoint `estimate-cost` antes de ejecuciones grandes. Las opciones no listadas se facturan a sus valores por defecto y las entradas adicionales como medios de referencia pueden incrementar el coste.
- Los prompts estan orientados a ingles (`language: en`); no se documenta soporte multilingue.
- No se describen politicas de contenido, filtros de seguridad, sesgos conocidos ni tasas de alucinacion grafica (artefactos, incoherencias en el texto renderizado); en generacion de imagenes estos riesgos son relevantes y no hay informacion publicada.
- El formato de salida solo se especifica como identificador de peticion y consulta de resultado; no se detallan formatos de imagen, resoluciones maximas fuera de los valores por defecto ni tiempos de retencion de los resultados.
- Las descargas y los "likes" del repositorio son cero, y el proyecto no presenta historial de adopcion que permita validar su fiabilidad en produccion.
- No se documenta versionado de la API ni politicas de deprecacion de los endpoints.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/HiDream-API
- Pagina del servicio en Muapi: https://muapi.ai/hidream
- Playground: https://muapi.ai/playground/hidream_i1_dev_image
- Obtencion de clave de API: https://muapi.ai/access-keys
- Endpoint base de la API: https://api.muapi.ai/api/v1
- Servidor MCP: https://api.muapi.ai/mcp
- Ficheros del repositorio: `generate.py` (script de ejemplo), `mcp_config.json` (configuracion para Cursor), `openapi.json` (especificacion OpenAPI)
- No se proporcionan enlaces a papers, blogs tecnicos ni repositorios del modelo HiDream original en la informacion disponible.
