# Muapi/DeepSeek-API

## Resumen

Muapi/DeepSeek-API no es un modelo con pesos publicados, sino un repositorio de integracion que documenta el acceso a una API REST alojada y de pago que expone varios modelos de la familia DeepSeek V4 a traves del agregador independiente MuAPI. El repositorio contiene codigo de ejemplo, configuracion de MCP y una especificacion OpenAPI, pero ninguna matriz de pesos; la licencia MIT declarada cubre unicamente ese codigo auxiliar.

La API ofrece tres rutas: `deepseek-v4-pro` (razonamiento multimodal para tareas complejas de codigo, matematicas y razonamiento multi-paso), `deepseek-v4-flash` (modelo multimodal optimizado para baja latencia en texto e imagen) y `deepseek-v4-1-flash` (modelo multimodal con ventana de contexto de 1M de tokens, comprension de imagen y esfuerzo de razonamiento ajustable). Su relevancia practica reside en que permite integrar capacidades de DeepSeek V4 en productos propios sin desplegar infraestructura GPU, a cambio de depender de un tercero y de un modelo de facturacion por uso.

Es importante distinguir esta pieza de un modelo descargable: no hay arquitectura, numero de parametros ni cuantizaciones disponibles, porque MuAPI no publica detalle tecnico de los modelos subyacentes en esta ficha. Todo lo que sigue refleja unicamente lo documentado en el repositorio y en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo remoto accedido via API REST; el repositorio no incluye pesos ni detalle de arquitectura) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 1M tokens en `deepseek-v4-1-flash`; no disponible para `deepseek-v4-pro` y `deepseek-v4-flash` |
| Tipos de cuantizacion | No disponible (no hay pesos que cuantizar) |
| Idiomas soportados | Ingles (`en`) segun metadatos; no disponible el resto |
| Licencia | MIT (cubre el codigo de ejemplo del repositorio, no los pesos ni el servicio) |
| Formato de pesos | No disponible (el repositorio no contiene pesos) |

Metadatos de la integracion:

| Campo | Valor |
|---|---|
| Pipeline | text-generation |
| Inference | false (inference: false en frontmatter) |
| Base URL | `https://api.muapi.ai/api/v1` |
| Autorizacion | Cabecera `x-api-key` (REST) o `Authorization: Bearer` (MCP) |
| Endpoints | `POST /deepseek-v4-pro`, `POST /deepseek-v4-flash`, `POST /deepseek-v4-1-flash` |
| MCP | `https://api.muapi.ai/mcp` (streamable HTTP) |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-30 |

Campos aceptados por los endpoints `deepseek-v4-pro` y `deepseek-v4-flash`: `prompt` (obligatorio), `system_prompt`, `image_url`, `image_urls`, `temperature`, `max_tokens`, `top_p`, `frequency_penalty`, `presence_penalty` y `stop`. El endpoint `deepseek-v4-1-flash` sustituye la lista de parametros de muestreo por `reasoning_effort` con los valores `none`, `minimal`, `low`, `medium`, `high`, `xhigh` y `max`.

## Arquitectura y entrenamiento

No hay informacion sobre arquitectura. La model card describe los modelos subyacentes como "multimodal reasoning models", pero no detalla si son transformers densos, mezcla de expertos (MoE), hibridos o cualquier otra variante. El repositorio tampoco documenta numero de parametros, datos de entrenamiento, tokens procesados, composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o aprendizaje por refuerzo sobre razonamiento.

La unica peculiaridad tecnica observable es de integracion, no de modelado: el servicio expone un patron asincrono de envio y sondeo. La peticion `POST` al endpoint correspondiente devuelve un `request_id`, y el resultado se obtiene con `GET https://api.muapi.ai/api/v1/predictions/REQUEST_ID/result` con la misma cabecera de autorizacion. Ademas, `deepseek-v4-1-flash` acepta el parametro `reasoning_effort` para graduar el esfuerzo de razonamiento entre siete niveles, lo que sugiere un modo de razonamiento interno configurable; la model card no menciona si se emplean etiquetas think.

## Capacidades

- Generacion de texto a traves de una API REST de un solo turno por peticion (`prompt` + `system_prompt`).
- Comprension de imagen: los tres endpoints aceptan `image_url` y `image_urls`, por lo que gestionan entradas multimodales ademas de texto.
- Razonamiento multi-paso y matematicas: `deepseek-v4-pro` se presenta explicitamente como orientado a razonamiento multi-paso y a tareas matematicas complejas.
- Codigo: los modelos se proponen para tareas de programacion complejas, sin que se detallen benchmarks.
- Generacion de baja latencia: `deepseek-v4-flash` esta optimizado para latencia baja en texto e imagen.
- Contexto muy largo: `deepseek-v4-1-flash` declara una ventana de 1M de tokens.
- Esfuerzo de razonamiento ajustable: `reasoning_effort` con siete niveles (`none` a `max`).
- Integracion con agentes via MCP: el servidor remoto MCP permite registrar el servicio con `claude mcp add --transport http muapi ...` y existe `mcp_config.json` para Cursor.
- Parametros de control de generacion: `temperature`, `max_tokens`, `top_p`, `frequency_penalty`, `presence_penalty` y secuencias de parada (`stop`).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Integracion de razonamiento en agentes con MCP: registrar el servidor remoto `https://api.muapi.ai/mcp` en Claude Code o Cursor y exponer el razonamiento de DeepSeek V4 Pro como herramienta adicional; encaja porque el transporte streamable HTTP y el bearer token permiten conexion sin infraestructura propia.
- Analisis de documentos extensos con `deepseek-v4-1-flash`: procesos de revision de contratos, manuales o informes de cientos de miles de tokens que aprovechan la ventana de 1M y el ajuste de `reasoning_effort` para moderar coste en tareas sencillas.
- Generacion de codigo asistida por API: integrar `deepseek-v4-pro` en un script de revision o generacion de parches en CI mediante la llamada REST; el API expone `system_prompt` y `stop` para acotar el formato de salida.
- Pipelines de vision para texto: clasificacion o descripcion de capturas e imagenes pasadas mediante `image_url`/`image_urls`, con `deepseek-v4-flash` cuando el requisito dominante es la latencia.
- Prototipado rapido de chatbots: un backend donde cada turno se envia como `prompt` + `system_prompt`, delegando la gestion del historial al cliente, sin coste inicial de GPU.
- Evaluacion comparativa de configuraciones: usar `reasoning_effort` en `deepseek-v4-1-flash` para medir el compromiso entre coste y calidad en un mismo flujo de trabajo antes de fijar una configuracion en produccion.
- Aplicaciones con presupuesto de infraestructura cero: equipos que no pueden arrendar GPU dedicada y prefieren facturacion por uso frente a despliegue propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM local: 0 GB; la inferencia se ejecuta en servidores de MuAPI y se accede mediante HTTP.
- GPUs recomendadas: no disponible para los modelos subyacentes, al ser un servicio remoto.
- Consumer GPU: no aplicable, no hay pesos que cargar.
- Despliegue: cliente HTTP generico (`curl`, Python con `generate.py`), servidores MCP compatibles (Claude Code, Cursor) y cualquier lenguaje con soporte de peticiones REST. No aplican vLLM, llama.cpp, Ollama ni TGI porque no se distribuyen pesos.
- Red y latencia: se requiere conexion de salida a `api.muapi.ai`; el modelo de consumo es asincrono (envio y sondeo con `request_id`), por lo que la latencia efectiva depende del tiempo de encolado y del sondeo. No se publican cifras de latencia ni de throughput.
- Almacenamiento: solo el cliente y su `MUAPI_API_KEY`; no hay descarga de artefactos.

## Comparativa con modelos similares

| Aspecto | Muapi/DeepSeek-API | API oficial de DeepSeek | Modelos DeepSeek con pesos abiertos (p. ej. familias V3/R1) |
|---|---|---|---|
| Tipo | Wrapper de terceros sobre API REST | API de primera parte | Pesos descargables |
| Pesos disponibles | No | No | Si |
| Parametros | No disponible | No disponible | No disponible en esta informacion |
| Contexto | 1M en `deepseek-v4-1-flash` | No disponible | No disponible en esta informacion |
| Licencia | MIT limitada al codigo de ejemplo | Terminos de servicio | Licencias propias del repositorio de pesos |
| Proveedor | MuAPI (independiente) | DeepSeek | Cualquiera con GPU suficiente |
| Despliegue propio | No | No | Si |

No hay datos en la informacion proporcionada para comparar rendimiento o parametros con modelos equivalentes de otros fabricantes.

## Limitaciones y advertencias

- El repositorio no contiene pesos; quien busque un modelo descargable debe acudir a otra fuente.
- MuAPI es un servicio independiente y no es la API oficial de DeepSeek; los terminos, disponibilidad y precio dependen de MuAPI.
- La licencia MIT declarada cubre unicamente el codigo de ejemplo, no los pesos (inexistentes aqui) ni el servicio alojado.
- El uso esta sujeto a los terminos de MuAPI y a la legislacion aplicable; los resultados generados deben cumplir esas condiciones.
- Idiomas: los metadatos solo declaran ingles (`en`); el soporte real de otros idiomas no esta documentado.
- No hay informacion sobre sesgos, tasas de alucinacion ni comportamiento en contextos muy largos (el limite de 1M es una declaracion de la card, sin evaluacion publicada).
- La integracion es de un solo turno por peticion: no se documenta gestion de estado ni de historial en el servidor, que debe implementarla el cliente.
- La descarga y el numero de likes son 0, por lo que la integracion no tiene evidencia de uso comunitario.
- Al depender de una API de pago, la latencia y el coste no estan garantizados por contrato y variaran con la carga del servicio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/DeepSeek-API
- Landing en MuAPI: https://muapi.ai/deepseek
- Playground (deepseek-v4-pro): https://muapi.ai/playground/deepseek-v4-pro
- Gestion de claves API: https://muapi.ai/access-keys
- Base URL de la API: https://api.muapi.ai/api/v1
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Ficheros del repositorio citados en la card: `generate.py`, `mcp_config.json`, `openapi.json` (accesibles desde el repositorio en Hugging Face)
