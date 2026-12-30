# Muapi/Cydonia-Aion-API

## Resumen

Cydonia-Aion-API es un repositorio de integracion publicado por Muapi que documenta el acceso, mediante una API REST alojada y de pago, a dos modelos de la comunidad orientados a escritura creativa, chat de personajes y ficcion interactiva: Cydonia 24B v4.1 (24 000 millones de parametros, ventana de 131 000 tokens) y Aion Llama 3.1 8B (8 000 millones de parametros, ventana de 32 000 tokens y soporte de tool calling). El repositorio no contiene pesos: es una guia de uso de un servicio gestionado por un tercero independiente del creador original de los modelos.

La propuesta resuelve el problema de desplegar y servir modelos afinados por la comunidad sin infraestructura propia: basta una clave de API para invocar los endpoints `cydonia-24b-v4-1` y `aion-llama-3-1-8b` bajo una URL base comun (`https://api.muapi.ai/api/v1`), con un flujo asincrono de envio y consulta de resultados mediante `request_id`. Ademas, expone un servidor MCP remoto sobre HTTP con streaming para integrar los modelos en clientes de agentes como Claude o Cursor.

Es relevante ahora porque demuestra un patron creciente: empaquetar modelos abiertos de terceros como APIs gestionadas con facturacion por uso y conectores MCP estandar, lo que reduce la barrera de entrada para prototipos de narrativa interactiva y agentes conversacionales. La licencia MIT declarada cubre unicamente el codigo de ejemplo del repositorio, no los modelos ni el servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no publica detalles de arquitectura; los modelos subyacentes son de tipo transformer segun su denominacion, sin confirmacion en la informacion disponible) |
| Parametros totales | 24B (Cydonia 24B v4.1) y 8B (Aion Llama 3.1 8B) |
| Parametros activos | No disponible (no se indica que sean modelos MoE) |
| Longitud de contexto | 131 000 tokens (Cydonia 24B v4.1); 32 000 tokens (Aion Llama 3.1 8B) |
| Tipos de cuantizacion | No disponible (servicio gestionado; no se expone el formato de pesos servido) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (solo para el codigo de ejemplo; los modelos y el servicio se rigen por los terminos de MuAPI) |
| Formato de pesos | No disponible; el repositorio no contiene pesos (`inference: false`) |

Parametros adicionales del servicio:

| Parametro | Valor |
|---|---|
| URL base de la API | `https://api.muapi.ai/api/v1` |
| Endpoints | `POST /cydonia-24b-v4-1`, `POST /aion-llama-3-1-8b` |
| Campos de peticion | `prompt` (obligatorio), `system_prompt`, `max_tokens` (1–32768) |
| Autenticacion | Cabecera `x-api-key` |
| Consulta de resultado | `GET /predictions/REQUEST_ID/result` |
| Servidor MCP | `https://api.muapi.ai/mcp` (streamable HTTP, bearer token) |
| Modelo de facturacion | Por uso, segun tarifas vigentes de MuAPI |

## Arquitectura y entrenamiento

El repositorio no aporta informacion sobre la arquitectura interna, el proceso de entrenamiento, el volumen de tokens, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO de ninguno de los dos modelos. La unica informacion tecnica relevante es que ambos son ajustes finos de la comunidad (community fine-tunes) destinados a escritura creativa, chat de personajes y ficcion interactiva, y que explicitamente no son modelos abliterated (es decir, no se ha eliminado el mecanismo de rechazo). Cydonia 24B v4.1 declara una ventana de 131 000 tokens; Aion Llama 3.1 8B parte de la familia Llama 3.1, declara 32 000 tokens de contexto y soporte de tool calling.

La capa de integracion anade un patron de invocacion asincrono: la peticion POST devuelve un `request_id` y el resultado se recupera con una segunda llamada GET, lo que permite trabajos de generacion largos sin bloquear el cliente. El repositorio incluye un script `generate.py` con logica de envio y sondeo (submit-and-poll) reutilizable para cualquier ruta, ademas de `openapi.json` con la especificacion de la API y `mcp_config.json` para clientes compatibles con MCP. No se documenta ninguna innovacion de decodificacion especulativa, atencion lineal ni tecnicas equivalentes.

## Capacidades

- Generacion de texto en ingles para narrativa: escritura creativa, chat de personajes y ficcion interactiva, segun la descripcion de ambos endpoints.
- Soporte de prompt de sistema (`system_prompt`) para definir persona, estilo o reglas de comportamiento del personaje.
- Control de longitud de salida mediante `max_tokens`, con rango de 1 a 32768 tokens.
- Contexto largo en Cydonia 24B v4.1 (131 000 tokens), adecuado para mantener historiales extensos de conversacion o documentos narrativos largos.
- Tool calling en Aion Llama 3.1 8B, heredado de la base Llama 3.1.
- Integracion con agentes y clientes MCP mediante el servidor remoto `https://api.muapi.ai/mcp` sobre HTTP con streaming y autenticacion por bearer token.
- Invocacion asincrona con sondeo de resultados, apta para generaciones de hasta 32768 tokens.
- No se documenta soporte de vision, audio, modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Chat de personajes para productos de entretenimiento: Cydonia 24B v4.1 con 131 000 tokens de contexto permite mantener personalidades consistentes en conversaciones largas sin perder informacion previa, usando `system_prompt` para fijar la ficha del personaje.
- Ficcion interactiva tipo libro-juego: el endpoint de Cydonia puede generar ramas narrativas coherentes con el historial completo de decisiones del lector gracias a su ventana de 131 000 tokens.
- Prototipado rapido de asistentes conversacionales: con una clave de API y el script `generate.py` se puede validar un producto conversacional en horas, sin aprovisionar GPU ni configurar servidores de inferencia.
- Agentes con herramientas: Aion Llama 3.1 8B soporta tool calling, por lo que puede integrarse como cerebro de agentes que consultan APIs externas o ejecutan funciones dentro de un flujo multi-paso.
- Integracion en entornos de desarrollo con MCP: el servidor MCP remoto permite conectar los modelos a clientes como Claude o Cursor con un solo comando, util para generar o reescribir texto narrativo dentro del IDE.
- Generacion por lotes de contenido editorial: el flujo asincrono de `request_id` y consulta posterior facilita el encolado de muchas generaciones (sinopsis, descripciones, dialogos) sin mantener conexiones abiertas.
- Evaluacion comparativa de modelos de escritura creativa: al exponer dos tamano distintos (8B y 24B) tras la misma API, se pueden comparar calidad y coste por uso con el mismo codigo cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de MMLU, HumanEval, GSM8K ni de evaluaciones de escritura creativa o chat, ni latencias o throughput del servicio.

## Requisitos de hardware

- Al ser una API alojada, no se requiere hardware local para la inferencia: el computo ocurre en la infraestructura de MuAPI.
- VRAM estimada en local (solo si se obtuvieran los modelos originales por otra via, dato no disponible en este repositorio): no disponible.
- GPU recomendadas: no aplica para el uso de la API; no disponible para despliegue propio.
- Cabe en GPU de consumo: no aplica al servicio gestionado; para los modelos subyacentes no hay datos en la informacion disponible.
- Opciones de despliegue: cliente HTTP contra `https://api.muapi.ai/api/v1` (curl, Python con `generate.py`), servidor MCP remoto en `https://api.muapi.ai/mcp` (streamable HTTP con bearer token), configuracion para Cursor via `mcp_config.json` y especificacion `openapi.json` para generacion de clientes. No se soporta despliegue local de pesos desde este repositorio (`inference: false`).
- Latencia y throughput: no disponible. El patron asincrono (submit y poll) sugiere generaciones que pueden tardar mas que una peticion HTTP sincrona, pero no se publican cifras.

## Comparativa con modelos similares

| Aspecto | Cydonia 24B v4.1 (via Muapi) | Aion Llama 3.1 8B (via Muapi) | Alternativas de la misma categoria |
|---|---|---|---|
| Parametros | 24B | 8B | No disponible en la informacion proporcionada |
| Contexto | 131 000 tokens | 32 000 tokens | No disponible |
| Enfoque | Escritura creativa, chat de personajes, ficcion interactiva | Igual, mas tool calling | No disponible |
| Tool calling | No documentado | Si | No disponible |
| Idioma | Ingles | Ingles | No disponible |
| Licencia | Servicio gestionado; MIT solo para el codigo de ejemplo | Igual | No disponible |
| Disponibilidad | API de pago por uso de MuAPI (tercero independiente) | Igual | No disponible |
| Benchmarks | No disponibles | No disponibles | No disponible |

No se dispone de datos de rendimiento ni de listado de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni permite ejecucion local: la unica via de uso es la API de pago de MuAPI.
- MuAPI es un servicio independiente y no la API oficial del creador de los modelos; la disponibilidad, los precios y los terminos pueden cambiar sin aviso.
- La licencia MIT cubre exclusivamente el codigo de ejemplo; los modelos y el servicio se rigen por los terminos de MuAPI y la legislacion aplicable.
- Solo se declara soporte de ingles (`en`); el rendimiento en castellano no esta documentado.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad de los modelos subyacentes.
- El contexto efectivo depende del endpoint: 32 000 tokens en Aion frente a 131 000 en Cydonia; solicitudes mas largas fallaran o se truncaran.
- `max_tokens` esta limitado a 32768 por peticion, independientemente del contexto del modelo.
- Ambos modelos son ajustes de la comunidad para ficcion y chat; su idoneidad para tareas de razonamiento tecnico, codigo o datos sensibles no esta documentada.
- Los modelos no son abliterated, por lo que aplican mecanismos de rechazo; el comportamiento exacto en contenidos sensibles no esta especificado.
- La facturacion es por uso: sin control de cuotas en el cliente, el coste puede crecer con prompts largos y generaciones de hasta 32768 tokens.
- No se publican cifras de latencia, throughput ni SLA, lo que dificulta dimensionar cargas de produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Cydonia-Aion-API
- Pagina del servicio en MuAPI: https://muapi.ai/cydonia-character-chat-api
- Playground: https://muapi.ai/playground/cydonia-24b-v4-1
- Obtencion de clave de API: https://muapi.ai/access-keys
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Script de ejemplo: `generate.py` (en el repositorio)
- Configuracion de Cursor: `mcp_config.json` (en el repositorio)
- Especificacion OpenAPI: `openapi.json` (en el repositorio)
