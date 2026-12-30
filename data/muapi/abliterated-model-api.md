# Muapi/Abliterated-Model-API

## Resumen

"Abliterated Model API" no es un modelo con pesos publicados, sino un repositorio de integracion de Hugging Face que documenta el acceso a cuatro endpoints de texto a traves de la API REST alojada del proveedor independiente MuAPI. El repositorio no contiene checkpoints, tokenizador ni ficheros de configuracion: solo codigo de ejemplo (un script `generate.py`, un `mcp_config.json` y un `openapi.json`) bajo licencia MIT, mientras que la inferencia real se factura por uso en `https://api.muapi.ai/api/v1`.

Segun la documentacion del autor, los cuatro endpoints —`abliterated-model`, `abliterated-model-large`, `abliterated-model-large-v2` y `abliterated-model-large-flash`— exponen modelos de razonamiento modificados mediante "abliteration" para reducir la tasa de rechazos, con ventanas de contexto declaradas de 262K y 1M tokens y soporte de entrada de imagen y tool calling en algunas variantes. La variante Flash se describe como construida sobre DeepSeek V4.1 Flash.

Su relevancia es de tipo practico: permite evaluar modelos "abliterated" sin desplegar infraestructura propia, mediante una clave de API unica, polling de resultados por `request_id` y un servidor MCP remoto compatible con clientes como Claude o Cursor. La contrapartida es que ni la arquitectura, ni el numero de parametros, ni la identidad exacta de los modelos subyacentes estan publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el autor no publica la arquitectura de los modelos servidos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262K tokens (`abliterated-model`); 1M tokens (`abliterated-model-large`, `-large-v2` y `-large-flash`) |
| Tipos de cuantizacion | no disponible (inferencia gestionada por el proveedor) |
| Idiomas soportados | ingles (`language: en`) |
| Licencia | MIT, limitada al codigo de ejemplo del repositorio; el uso de la API se rige por los terminos de MuAPI |
| Formato de pesos | no disponible (el repositorio no contiene pesos; acceso solo por API REST y MCP) |

## Arquitectura y entrenamiento

La informacion disponible no especifica arquitectura interna, numero de parametros, datos de entrenamiento, numero de tokens, composicion del dataset ni si se empleo RLHF, DPO u otra tecnica de alineamiento. El unico dato tecnico de construccion es la aplicacion del metodo conocido como "abliteration", que consistiria, segun la descripcion de la model card, en una modificacion destinada a reducir el comportamiento de rechazo de los modelos. Tampoco se identifica el modelo base de las variantes `default`, `large` y `large-v2`; solo la variante Flash se atribuye explicitamente a DeepSeek V4.1 Flash.

Los rasgos diferenciales declarados son operativos, no arquitectonicos: ventanas de contexto de 262K y 1M tokens, entrada multimodal de imagen en los endpoints `abliterated-model` y `abliterated-model-large-flash`, soporte de tool calling en los tres endpoints "large", cacheado automatico de prompt en la variante Flash y un limite de salida de 32768 tokens por peticion.

## Capacidades

- Generacion de texto a texto en ingles, con soporte de `system_prompt` y control de `max_tokens` entre 1 y 32768.
- Razonamiento multiturno dentro de una misma peticion mediante contexto extendido: 262K tokens en el endpoint base y 1M tokens en los endpoints "large".
- Entrada de imagen por URL (`image_url`) en `abliterated-model` y `abliterated-model-large-flash`.
- Tool calling declarado en `abliterated-model-large`, `abliterated-model-large-v2` y `abliterated-model-large-flash`.
- Reduccion del comportamiento de rechazo mediante abliteration, segun la model card.
- Acceso programatico por REST (`POST /abliterated-model*` y `GET /predictions/{request_id}/result`) y por servidor MCP remoto sobre HTTP con transporte streamable.
- Cacheado automatico de prompt en la variante Flash.

## Casos de uso

- Integracion rapida en prototipos: llamar a `POST /abliterated-model` con una clave y un JSON con `prompt` permite obtener una primera respuesta sin aprovisionar GPU ni descargar pesos.
- Procesamiento de documentos extensos: los 1M tokens de contexto de los endpoints "large" permiten enviar contratos, informes o bases de codigo completas en una unica peticion sin troceado manual.
- Analisis asistido de imagenes en pipelines: los endpoints con `image_url` permiten clasificar o describir capturas, graficos y diagramas dentro de un flujo automatizado junto a la instruccion de texto.
- Agentes con herramientas: el soporte de tool calling de las variantes "large" facilita construir bucles de razonamiento con invocacion de funciones externas.
- Automatizacion desde clientes MCP: registrar `https://api.muapi.ai/mcp` como servidor MCP remoto con `Authorization: Bearer` habilita el uso de los endpoints desde asistentes compatibles con MCP, como Claude o Cursor.
- Evaluacion comparativa de modelos abliterated: exponer dos o tres variantes tras la misma interfaz REST simplifica pruebas A/B sobre tasa de rechazo, latencia y calidad de respuesta.
- Generacion iterativa con sondeo asincrono: el patron submit-and-poll con `request_id` encaja en trabajos por lotes donde las respuestas largas se recuperan en segundo plano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia local: no aplicable. El repositorio no distribuye pesos y todos los endpoints se ejecutan en la infraestructura de MuAPI.
- VRAM estimada: no disponible para el usuario final; el calculo de capacidad corresponde al proveedor.
- GPU recomendadas: no disponibles. El coste se determina por consumo a traves de la clave de API, no por hardware propio.
- Opciones de despliegue: cliente REST sobre `https://api.muapi.ai/api/v1`, servidor MCP remoto en `https://api.muapi.ai/mcp` (HTTP, bearer token) y el script `generate.py` incluido en el repositorio. No hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no existen pesos publicos.
- Latencia y throughput: no disponibles; las llamadas son asincronas y requieren sondeo en `GET /predictions/{request_id}/result`.

## Comparativa con modelos similares

| Criterio | Muapi Abliterated Model API | Modelos abliterated autoalojados (familia tipica) | APIs de proveedor sin abliteration |
|---|---|---|---|
| Parametros | no disponible | publicados en la model card del modelo base | habitualmente publicados |
| Contexto | 262K o 1M tokens declarados | depende del modelo base (tipicamente 32K-128K) | variable segun proveedor |
| Pesos descargables | no | si (safetensors o GGUF) | no |
| Licencia del codigo | MIT | depende del modelo base | no aplicable |
| MCP | si, servidor remoto incluido | no incluido | raro |
| Tool calling | si en las variantes large | depende del formato de chat | si en modelos recientes |

Los nombres concretos de los modelos comparables no aparecen en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible auditar el modelo, reproducir los resultados ni verificar la identidad del modelo servido detras de cada endpoint.
- MuAPI se declara como servicio independiente y no como la API oficial del creador del modelo; la procedencia del modelo subyacente no esta confirmada salvo la referencia a DeepSeek V4.1 Flash.
- La abliteration reduce los rechazos por diseno, lo que incrementa el riesgo de generar contenido que los modelos alineados filtrarian; cualquier despliegue en produccion deberia llevar filtros propios.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados para ninguna de las variantes.
- Solo se declara soporte de ingles (`language: en`); el rendimiento en castellano no esta documentado.
- La licencia MIT cubre unicamente el codigo de ejemplo; no concede derechos sobre los modelos servidos ni sobre los resultados, que se rigen por los terminos de MuAPI y la legislacion aplicable.
- El uso es de pago por consumo: sin clave valida los endpoints no responden, y no se publica tabla de precios en la informacion disponible.
- `inference: false` en los metadatos de Hugging Face: el pipeline de la plataforma no puede ejecutar el modelo desde el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Muapi/Abliterated-Model-API
- Pagina del servicio: https://muapi.ai/abliterated-model-api
- Playground: https://muapi.ai/playground/abliterated-model
- Claves de API: https://muapi.ai/access-keys
- Base URL REST: https://api.muapi.ai/api/v1
- Servidor MCP: https://api.muapi.ai/mcp
