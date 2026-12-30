# Muapi/Image-Face-Swap-API

## Resumen
Muapi/Image-Face-Swap-API es un repositorio de integracion que documenta el acceso a un servicio de intercambio de rostros sobre imagenes ("face swap") ofrecido como API REST alojada por MuAPI, un proveedor independiente. El repositorio no contiene pesos de modelo: recoge la guia de uso, los endpoints, los campos de la peticion, los precios y la configuracion de un servidor MCP remoto para invocar el servicio desde agentes y clientes compatibles.

El servicio resuelve la tarea de image-to-image de sustituir el rostro de una imagen de entrada por el de una imagen de referencia, con algoritmos de reconocimiento facial y mezclado que, segun la documentacion del autor, preservan tono de piel, iluminacion y geometria facial. Su relevancia practica radica en que expone un modelo propietario no distribuido como una API de pago por peticion desde 0,02 USD, sin necesidad de desplegar infraestructura de GPU.

Al tratarse de un envoltorio de API y no de un modelo publicado, los datos habituales de arquitectura, parametros, contexto, cuantizacion o entrenamiento no estan disponibles. La licencia MIT declarada cubre unicamente el codigo de ejemplo del repositorio, no el servicio subyacente ni sus pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo propietario accedido via API) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (etiqueta `en` del repositorio) |
| Licencia | MIT (solo codigo de ejemplo; servicio de pago sujeto a los terminos de MuAPI) |
| Formato de pesos | No disponible; el repositorio no contiene pesos. Interfaz: REST (JSON) y MCP remoto (streamable HTTP) |

Datos adicionales de la ficha del repositorio: pipeline `image-to-image`, `inference: false`, autor Muapi, 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 30 de diciembre de 2026.

## Arquitectura y entrenamiento
No se ha publicado informacion sobre la arquitectura del modelo subyacente, el volumen o composicion de los datos de entrenamiento, ni sobre tecnicas de ajuste como RLHF o DPO. La documentacion disponible describe unicamente la capa de servicio: un endpoint `POST /ai-image-face-swap` en la base `https://api.muapi.ai/api/v1` que recibe las URL de la imagen base y de la imagen de origen del rostro, un indice objetivo opcional (0-10, por defecto 0) y devuelve un `request_id` que se consulta despues en `GET /predictions/REQUEST_ID/result`.

La unica innovacion tecnica declarada por el autor es el procedimiento de deteccion y mezclado facial que, segun la model card, conserva el tono de piel, la iluminacion y la geometria facial. No se detallan el detector facial, el modelo generativo ni el pipeline de postprocesado empleados. El repositorio incluye un cliente Python de envio y sondeo (`generate.py`), una especificacion OpenAPI (`openapi.json`) y una configuracion de MCP para Cursor (`mcp_config.json`).

## Capacidades
- Intercambio de rostros entre dos imagenes mediante una unica llamada REST.
- Seleccion del rostro objetivo cuando la imagen contiene varias caras, mediante el campo `target_index` (rango 0-10, valor por defecto 0).
- Conservacion declarada de tono de piel, iluminacion y geometria facial durante el mezclado.
- Flujo asincrono de envio y sondeo: la peticion devuelve un `request_id` y el resultado se recupera en un segundo endpoint.
- Integracion con agentes y asistentes mediante el servidor MCP remoto en `https://api.muapi.ai/mcp` (transporte streamable HTTP con token bearer).
- Autenticacion simple mediante cabecera `x-api-key`.
- Estimacion de coste previa a la ejecucion mediante el endpoint `models/ai-image-face-swap/estimate-cost`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision por comprension ni audio.

## Casos de uso
- Pruebas de concepto de edicion fotografica automatizada: un estudio puede enviar pares de imagenes y el indice de rostro a sustituir para generar variantes de una sesion sin instalar modelos locales, pagando 0,02 USD por peticion.
- Generacion de avatares y material de marca para equipos de producto: el endpoint devuelve una imagen lista para usar a partir de una foto base y una referencia de rostro, integrable en un pipeline de aprovisionamiento de perfiles.
- Prototipado de funciones de efectos en aplicaciones moviles o web: el cliente envia las URL de la foto del usuario y de la plantilla, sondea el `request_id` y muestra el resultado, sin asumir costes de GPU en el backend propio.
- Automatizacion via agentes con MCP: un asistente registrado con `claude mcp add --transport http muapi ...` puede invocar el intercambio de rostros como una herramienta mas dentro de un flujo multimodal de edicion de imagenes.
- Evaluacion comparativa de proveedores de face swap: al ser un endpoint REST con coste por peticion y estimador de precio, permite medir calidad y latencia frente a alternativas autoalojadas antes de comprometerse con una solucion.
- Procesado por lotes bajo control de coste: el endpoint `estimate-cost` permite calcular el gasto de un lote antes de lanzarlo, util en tareas de previsualizacion de contenido o pruebas A/B de piezas graficas.
- Integracion en herramientas de escritorio basadas en Cursor o clientes MCP equivalentes para edicion asistida de imagenes por instrucciones en lenguaje natural.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad, latencia ni throughput.

## Requisitos de hardware
- No requiere GPU ni VRAM local: la inferencia se ejecuta en la infraestructura alojada de MuAPI.
- Unico requisito de cliente: conectividad HTTPS a `https://api.muapi.ai`, una clave de API valida y capacidad de sondeo del endpoint de resultados.
- Recomendacion de cliente: cualquier maquina moderna; el coste computacional local se limita a serializar JSON y descargar la imagen resultante.
- Opciones de despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI, al no existir pesos. Las opciones reales son llamadas REST directas (curl, `generate.py`) o el servidor MCP remoto con transporte streamable HTTP.
- Latencia y throughput estimados: no disponibles. El flujo es asincrono (envio y sondeo de `request_id`), por lo que la latencia percibida depende del intervalo de sondeo y de la cola del proveedor.
- Coste por uso: 0,02 USD por peticion por defecto, leido del endpoint `estimate-cost` el 30 de diciembre de 2026; las opciones no listadas usan sus valores por defecto y los precios pueden cambiar.

## Comparativa con modelos similares

| Criterio | Muapi/Image-Face-Swap-API | Alternativas autoalojadas de face swap (p. ej. InsightFace/InSwapper) | Otros servicios de API de edicion de imagen |
|---|---|---|---|
| Tipo de entrega | API REST y MCP remoto alojados | Pesos descargables e inferencia local | API REST alojada |
| Parametros y arquitectura | No disponibles | No disponibles en esta ficha | No disponibles en esta ficha |
| Longitud de contexto | No disponible (no aplica) | No disponible (no aplica) | No disponible (no aplica) |
| Control de datos | Imagenes enviadas a un tercero | Los datos permanecen en la infraestructura propia | Imagenes enviadas a un tercero |
| Licencia | MIT solo para el codigo de ejemplo | Sujeta a la licencia de cada proyecto | Sujeta a los terminos de cada proveedor |
| Coste | 0,02 USD por peticion | Coste de GPU y mantenimiento propio | Variable segun proveedor |
| Disponibilidad de pesos | No (no hay pesos) | Si | No |

No se dispone en la informacion proporcionada de datos de rendimiento de estas alternativas que permitan una comparacion cuantitativa; las filas correspondientes figuran como no disponibles.

## Limitaciones y advertencias
- El repositorio no contiene pesos: no es posible ejecutar el modelo offline ni auditar la arquitectura o los datos de entrenamiento.
- El servicio es de terceros: MuAPI es un proveedor independiente y no la API oficial del creador del modelo; la licencia MIT del repositorio no se extiende al servicio.
- Riesgo de uso indebido y de suplantacion de identidad: el intercambio de rostros esta sujeto a los terminos de MuAPI y a la legislacion aplicable mencionada en la model card; no se documentan mecanismos de consentimiento ni de deteccion de deepfakes.
- Sesgos y exactitud: no disponibles; no hay informacion sobre el comportamiento con distintos tonos de piel, condiciones de iluminacion, oclusiones, perfiles o imagenes de baja resolucion.
- Idioma: el repositorio solo declara soporte de ingles; no se documenta comportamiento multilingue en mensajes o metadatos.
- Riesgo de alucinacion: no aplica a generacion de texto, pero si existe riesgo de artefactos o resultados visualmente incorrectos, sin metricas publicadas para medirlo.
- Precios y disponibilidad cambian: la propia documentacion advierte de que las tarifas pueden variar y que las entradas de referencia pueden anadir coste; conviene consultar `estimate-cost` antes de lotes grandes.
- Flujo asincrono: las integraciones deben implementar sondeo de `request_id` y gestion de errores, no asumir respuesta sincronica.
- Privacidad: las imagenes se envian a una API externa; no se documentan politicas de retencion ni de borrado.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Muapi/Image-Face-Swap-API
- Playground de la API: https://muapi.ai/playground/ai-image-face-swap
- Obtencion de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Image-Face-Swap-API
- Base de la API REST: https://api.muapi.ai/api/v1
- Servidor MCP remoto: https://api.muapi.ai/mcp
