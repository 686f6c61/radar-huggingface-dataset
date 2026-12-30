# Muapi/Low-Refusal-LLM-API

## Resumen

Low-Refusal LLM API es un repositorio de integracion publicado por Muapi que documenta el acceso a una API REST alojada de pago para modelos de lenguaje con baja tasa de rechazo. El repositorio no contiene pesos: actua como guia de integracion para dos endpoints, `hermes-4-405b` y `venice-abliterated`, ambos con ventana de contexto de 128K tokens y orientados a generacion de texto en ingles.

La propuesta de valor es el acceso mediante una unica clave API a modelos de gran escala (el primero de ellos declarado como un modelo de 405.000 millones de parametros con razonamiento hibrido), evitando al usuario el despliegue de infraestructura GPU. Muapi se presenta explicitamente como un servicio independiente y no como la API oficial de los creadores de los modelos.

Es relevante ahora porque consolida en un mismo contrato HTTP dos alternativas de baja censura, expone un servidor MCP remoto para integrarse en agentes y herramientas de desarrollo, y ofrece un esquema OpenAPI mas un script de ejemplo en Python. La licencia MIT del repositorio solo cubre el codigo de ejemplo, no los modelos servidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (API alojada; el endpoint `hermes-4-405b` se describe como razonamiento hibrido) |
| Parametros totales | No disponible en el repositorio; la ruta `hermes-4-405b` sugiere 405B para ese endpoint |
| Parametros activos | No disponible |
| Longitud de contexto | 128K tokens (ambos endpoints) |
| Tipos de cuantizacion | No disponible (el servicio es gestionado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT para el codigo de ejemplo del repositorio |
| Formato de pesos | No disponible; el repositorio no contiene pesos |
| Pipeline | text-generation |
| Inferencia local | No (`inference: false`) |
| Maximo de tokens de salida | 1–32768 (`max_tokens`) |
| URL base | `https://api.muapi.ai/api/v1` |
| Transporte MCP | Streamable HTTP en `https://api.muapi.ai/mcp` |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion de los modelos servidos. El repositorio es unicamente una capa de integracion: describe endpoints, campos de peticion y flujo de autenticacion, y remite a la documentacion de Muapi para los detalles del modelo subyacente. El endpoint `hermes-4-405b` se presenta como un modelo de chat con razonamiento hibrido de Nous Research, con ventana de 128K tokens, conocido por su capacidad de direccionamiento (steerability) y su baja tasa de rechazo. El endpoint `venice-abliterated` se describe como un modelo de chat generalista de 128K tokens ajustado para rechazar con menor frecuencia que los asistentes convencionales.

El flujo de uso es asincrono: se envia `POST /hermes-4-405b` o `POST /venice-abliterated` con `prompt` (obligatorio), `system_prompt` (opcional) y `max_tokens` (opcional, 1–32768), y se devuelve un `request_id` que se consulta en `GET /predictions/{REQUEST_ID}/result`. La autenticacion se realiza con la cabecera `x-api-key`. Para entornos de agentes se ofrece un servidor MCP remoto con autenticacion bearer, mas un archivo `openapi.json` y una configuracion lista para Cursor.

## Capacidades

- Generacion de texto en ingles con ventana de contexto de 128K tokens.
- System prompt configurable para controlar el tono y el comportamiento del modelo.
- Razonamiento hibrido en el endpoint `hermes-4-405b` (alternancia entre respuesta directa y razonamiento extendido, segun la descripcion del autor).
- Politica de baja tasa de rechazo, pensada para minimizar negativas innecesarias ante peticiones legitimas.
- Integracion via API REST con patron submit-and-poll.
- Soporte de agentes mediante servidor MCP remoto (streamable HTTP, bearer token).
- Compatibilidad con clientes MCP como Claude Code y Cursor.
- SDK implicito en Python: el script `generate.py` permite reutilizar el patron con cualquier ruta del servicio.
- Salida de hasta 32768 tokens por peticion.
- Capacidades multimodal, de vision, audio o matematica avanzada: no disponibles en la informacion descrita.

## Casos de uso

- Asistencia conversacional con documentos largos: con 128K tokens de contexto se pueden pasar contratos, informes o bases de codigo completas en una sola peticion a traves del endpoint `hermes-4-405b`.
- Investigacion sobre dinamicas de rechazo: los dos endpoints permiten comparar la tasa de negativas entre un modelo con razonamiento hibrido y una variante abliterated usando el mismo prompt y los mismos parametros.
- Prototipado rapido sin GPU: el patron `POST endpoint` mas consulta de `request_id` evita aprovisionar infraestructura de inferencia para validar ideas o generar datos sinteticos.
- Redaccion tecnica y creativa con control fino: el `system_prompt` permite fijar estilo, registro y restricciones de formato antes de generar, util en pipelines de generacion de contenido.
- Evaluacion y benchmarking de prompts: el campo `max_tokens` (1–32768) permite reproducir condiciones de longitud comparables entre corridas para medir calidad y coste.
- Agentes autonomas con MCP: registrar `https://api.muapi.ai/mcp` como servidor MCP y autorizar con bearer permite que un agente llame al modelo como herramienta desde Claude Code o Cursor.
- Automatizacion de tareas en lote: generacion de resumenes, clasificaciones o reescrituras sobre grandes volumenes de texto en ingles, facturado por uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica inferencia local: el repositorio declara `inference: false` y no contiene pesos.
- VRAM requerida en cliente: ninguna; solo conectividad HTTP y una clave API.
- GPU recomendadas para servidor gestionado: no disponibles (infraestructura de Muapi).
- Cabe en GPU de consumo: no procede, al ser un servicio remoto.
- Opciones de despliegue: llamadas REST directas, script de Python (`generate.py`) y servidor MCP remoto; no procede vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la naturaleza asincrona (enviar peticion y consultar `request_id`) implica que el tiempo de finalizacion depende de la cola del servicio.
- Coste: facturado por uso; consultar la pagina de precios de Muapi.

## Comparativa con modelos similares

| Criterio | Muapi Low-Refusal LLM API | Hermes 4 405B (Nous Research) | Venice Abliterated (Venice) | Alternativas locales (p. ej. Llama 3.x 70B) |
|---|---|---|---|---|
| Naturaleza | API gestionada de pago | Modelo abierto | Modelo abierto | Modelo abierto |
| Parametros | No disponible (405B en `hermes-4-405b`) | 405B | No disponible | 70B o inferior |
| Contexto | 128K | 128K | 128K | 128K en la mayoria |
| Politica de rechazo | Baja (segun el autor) | Baja (steerability, segun el autor) | Baja (abliterated) | Estandar con rechazo moderado |
| Licencia | MIT solo para el codigo de ejemplo; el acceso se rige por terminos de Muapi | Segun el modelo subyacente | Segun el modelo subyacente | MIT o licencia comunitaria |
| Requiere infraestructura GPU | No | Si | Si | Si |

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es un modelo descargable y requiere una clave API de pago.
- Muapi es un servicio independiente y no la API oficial de los creadores; la autenticidad de las salidas no esta respaldada por los autores originales del modelo.
- La licencia MIT cubre unicamente el codigo de ejemplo del repositorio; el uso del servicio y las salidas se rige por los terminos de Muapi y la legislacion aplicable.
- Idioma limitado a ingles segun los metadatos; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion no cuantificado: no hay resultados de benchmarks publicados en el repositorio.
- La politica de baja tasa de rechazo implica menor filtrado: es responsabilidad del integrador aplicar moderacion en produccion y cumplir los terminos del servicio.
- No hay informacion sobre sesgos, datos de entrenamiento, versionado del modelo detrás del endpoint ni SLA de disponibilidad.
- Regimiento de coste variable: el precio por uso puede cambiar; conviene monitorizar el consumo en flujos de alto volumen.
- El modelo `hermes-4-405b` es de gran tamaÃ±o; no hay informacion sobre cuantizacion ni precision de servicio en los endpoints.
- No se documenta soporte de tool calling nativo ni de razonamiento estructurado mediante etiquetas think en estos endpoints.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Low-Refusal-LLM-API
- Producto en Muapi: https://muapi.ai/low-refusal-llm-api
- Playground (Hermes 4 405B): https://muapi.ai/playground/hermes-4-405b
- Gestion de claves API: https://muapi.ai/access-keys
- Base URL de la API: https://api.muapi.ai/api/v1
- Servidor MCP remoto: https://api.muapi.ai/mcp
