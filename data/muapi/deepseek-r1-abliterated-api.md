# Muapi/DeepSeek-R1-Abliterated-API

## Resumen

DeepSeek-R1-Abliterated-API es un repositorio de integración de Muapi que documenta el acceso a una API REST alojada y de pago para dos variantes "abliterated" de destilaciones de razonamiento de DeepSeek R1: una basada en Qwen de 32B y otra basada en Llama de 70B. No contiene pesos del modelo: se trata exclusivamente de una guía de integración con ejemplos de código, esquema OpenAPI y configuración de un servidor MCP remoto.

El problema que resuelve es el acceso gestionado a modelos de razonamiento con la capa de rechazo eliminada (abliteration), evitando al desarrollador el despliegue de infraestructura GPU propia. La relevancia es limitada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no publica datos de entrenamiento ni benchmarks, y la licencia MIT cubre solo el código de ejemplo, no los modelos servidos.

Ambos endpoints exponen una ventana de contexto de 16K tokens según la documentación del endpoint, aunque el campo `max_tokens` admite valores de 1 a 32768.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (destilación de razonamiento de DeepSeek R1 sobre Qwen 32B y Llama 70B); detalles internos no disponibles |
| Parametros totales | 32B (endpoint `deepseek-r1-qwen-32b-abliterated`) y 70B (endpoint `deepseek-r1-llama-70b-abliterated`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16K tokens (según descripción de los endpoints) |
| Tipos de cuantizacion | No disponible (servicio gestionado, cuantización no publicada) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT (cubre solo el código de ejemplo; el uso de la API se rige por los términos de MuAPI) |
| Formato de pesos | No disponible; el repositorio no incluye pesos (`inference: false`) |

## Arquitectura y entrenamiento

El repositorio describe dos modelos servidos: DeepSeek R1 Distill Qwen 32B Abliterated y DeepSeek R1 Distill Llama 70B Abliterated. Son destilaciones de razonamiento de DeepSeek R1 construidas sobre las arquitecturas base de Qwen (32B) y Llama (70B), según la descripción textual de la model card. No se proporciona información sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni sobre el procedimiento concreto de abliteration aplicado.

La única innovación documentada es de tipo de integración, no de modelado: la API emplea un patrón asíncrono de envío y consulta (el POST devuelve un `request_id` que se consulta en `GET /predictions/{REQUEST_ID}/result`), y ofrece un servidor MCP remoto con transporte HTTP *streamable* y autenticación por bearer token para integrar el modelo en agentes y asistentes compatibles con MCP (Claude, Cursor).

## Capacidades

- Generación de texto en inglés con modo de razonamiento heredado de la destilación de DeepSeek R1.
- Cadena de pensamiento en la salida (etiquetas think) según el comportamiento habitual de las destilaciones R1; no confirmado explícitamente en la model card.
- Integración vía API REST con dos endpoints por variante de modelo.
- Soporte de `system_prompt` para control de instrucciones de sistema.
- Servidor MCP remoto (`https://api.muapi.ai/mcp`) para invocación desde agentes y clientes MCP.
- Esquema OpenAPI disponible (`openapi.json`) para generación automática de clientes.
- No se documentan capacidades de visión, audio, tool calling nativo ni ejecución de código.

## Casos de uso

- **Integración rápida de razonamiento sin GPU propia:** un equipo que necesite respuestas con traza de razonamiento puede llamar al endpoint de 32B mediante `curl` o el script `generate.py` sin aprovisionar hardware, pagando por uso.
- **Evaluación comparativa de abliteration:** investigadores que estudien el efecto de eliminar la capa de rechazo pueden consultar ambas variantes (32B y 70B) con el mismo prompt y comparar las salidas.
- **Agentes con MCP:** el servidor MCP remoto permite registrar la API como herramienta en Claude o Cursor con `claude mcp add --transport http muapi ...`, útil para asistentes de desarrollo que necesiten un generador de texto de razonamiento.
- **Generación de texto en pipelines asíncronos:** el patrón submit-and-poll (`request_id` + endpoint de resultado) encaja en colas de trabajos por lotes donde no se quiere bloquear la petición HTTP.
- **Prototipado de productos con control de sistema:** el campo `system_prompt` permite fijar el rol del asistente en aplicaciones de chat o generación de contenido antes de decidir un despliegue propio.
- **Pruebas de robustez de filtros de contenido:** equipos de seguridad que auditen salvaguardas pueden usar una variante abliterated como referencia de comportamiento sin restricciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de ningún otro conjunto de evaluación, ni para las variantes de 32B ni de 70B.

## Requisitos de hardware

- **Inferencia:** no aplica al usuario; el modelo se ejecuta en la infraestructura de MuAPI y se consume por HTTP.
- **VRAM local (solo si se replicase el modelo abliterated subyacente):** no disponible en la información proporcionada. Como referencia orientativa no verificada, un modelo de 32B en 4 bits requiere del orden de 18-20 GB de VRAM y uno de 70B en 4 bits del orden de 40 GB; estos valores no proceden de la documentación del repositorio.
- **GPU recomendadas:** no aplica (servicio gestionado); no se especifica hardware del proveedor.
- **Consumer GPU:** no aplica al consumo de la API. El cliente solo necesita conectividad a internet.
- **Opciones de despliegue:** cliente HTTP (curl), Python (`generate.py`), servidor MCP remoto para Claude y Cursor, y generación de clientes a partir de `openapi.json`. No se ofrecen pesos GGUF, safetensors ni opciones de despliegue local (vLLM, llama.cpp, Ollama, TGI).
- **Latencia y throughput:** no disponibles. El patrón asíncrono submit-and-poll implica al menos dos peticiones por generación; no se publican cifras de latencia ni de tokens por segundo.
- **Límites de generación:** `max_tokens` acepta valores de 1 a 32768; el contexto del modelo en los endpoints se indica como 16K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Acceso | Licencia | Notas |
|---|---|---|---|---|---|
| Muapi DeepSeek-R1-Abliterated-API (Qwen 32B) | 32B | 16K | API REST de pago | MIT (código); términos MuAPI para el servicio | Variante abliterated; sin benchmarks publicados |
| Muapi DeepSeek-R1-Abliterated-API (Llama 70B) | 70B | 16K | API REST de pago | MIT (código); términos MuAPI para el servicio | Variante abliterated; sin benchmarks publicados |
| DeepSeek R1 Distill Qwen 32B (original) | 32B | No disponible en esta ficha | Pesos abiertos en Hugging Face | No disponible en esta ficha | Sin abliteration; referencia base de la variante de 32B |
| DeepSeek R1 Distill Llama 70B (original) | 70B | No disponible en esta ficha | Pesos abiertos en Hugging Face | No disponible en esta ficha | Sin abliteration; referencia base de la variante de 70B |

## Limitaciones y advertencias

- El repositorio no contiene pesos: quien espere descargar el modelo para ejecutarlo en local no encontrará safetensors ni GGUF.
- Es un servicio de terceros no oficial: MuAPI es un proveedor independiente y no la API oficial del creador del modelo.
- La licencia MIT se aplica únicamente al código de ejemplo; el uso del servicio se rige por los términos de MuAPI y la legislación aplicable.
- Modelos abliterated: la eliminación de la capa de rechazo incrementa el riesgo de generar contenido dañino, sesgado o ilegal; requieren filtros y supervisión en producción.
- Riesgo de alucinación propio de las destilaciones de razonamiento de DeepSeek R1; no hay benchmarks que cuantifiquen su precisión.
- Idioma: solo inglés (`en`) declarado; el rendimiento en castellano no está garantizado ni documentado.
- Contexto de 16K tokens: inferior al de muchas alternativas actuales, lo que limita tareas de documentos largos.
- Dependencia de un proveedor único: sin SLA, precios ni latencias publicados en la información disponible, y con 0 descargas y 0 likes, lo que indica ausencia de validación comunitaria.
- `inference: false` en los metadatos: la infraestructura de Hugging Face no ejecuta el modelo; no hay demo integrada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/DeepSeek-R1-Abliterated-API
- Página del producto en MuAPI: https://muapi.ai/deepseek-r1-abliterated-api
- Playground: https://muapi.ai/playground/deepseek-r1-qwen-32b-abliterated
- Gestión de claves de API: https://muapi.ai/access-keys
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Base URL de la API: https://api.muapi.ai/api/v1
