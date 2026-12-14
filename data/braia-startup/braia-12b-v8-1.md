# BRaia-Startup/BRaia-12B-v8.1

## Resumen

BRaia-12B-v8.1 es un ajuste fino (finetune) de `google/gemma-4-12b-it` desarrollado por la startup brasileña BRaia-Startup, especializado en atención al cliente para pequeñas y medianas empresas de Brasil. El modelo está entrenado para conversar como un agente de WhatsApp: respuestas cortas y educadas, sin frases prefabricadas, y con capacidad de consultar catálogos, agendas y pedidos mediante llamadas a herramientas (function calling en formato OpenAI y MCP) sin inventar precios, plazos, stock ni horarios.

La versión 12B es la hermana mayor de BRaia-4B-v8.1: elige mejor la herramienta adecuada y sigue con más fidelidad prompts largos y reglas de negocio, a cambio de mayor consumo de memoria y menor velocidad. El entrenamiento cubre 29 sectores comerciales y de servicios (moda, peluquería canina, pizzería, clínica, taller, inmobiliaria, hotel, etc.), de modo que cualquier empresa puede usar el modelo con su propio prompt y sus propias herramientas sin reentrenar nada.

La v8.1 es un entrenamiento corto sobre la v8 que corrige un defecto concreto: cuando el sistema no definía ninguna herramienta, el modelo a veces filtraba el código crudo de llamada a herramienta en la respuesta al cliente (5 de 18 preguntas de prueba). Tras el ajuste, ese fallo desapareció en las pruebas del autor. El modelo se distribuye en GGUF (de Q2 a BF16), con plantilla de chat embebida, y bajo licencia Apache 2.0. El repositorio ocupa 65,1 GB e incluye también el adaptador LoRA (PEFT) sobre Gemma 4 12B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de `google/gemma-4-12b-it`; detalles internos de la arquitectura base no disponibles) |
| Parametros totales | 12 mil millones (según denominación del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_M, Q4_K_M, Q6_K, Q8_0, BF16; adaptador LoRA en PEFT |
| Idiomas soportados | Portugués (pt, pt-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, LoRA (PEFT) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12b-it` y se ha ajustado mediante LoRA/QLoRA (el repositorio incluye el adaptador `lora/` de 0,3 GB sobre Gemma 4 12B). La model card menciona herramientas de Unsloth en el flujo de entrenamiento. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO.

El entrenamiento está orientado a tareas de atención al cliente en portugués de Brasil: comprensión de jerga regional, abreviaturas de WhatsApp (*vc, qto, blz, pfv*) y audio transcrito; respuestas en portugués neutro sin imitar acentos; uso de tablas de precios y opciones incluidas en el prompt; saludos condicionados por el reloj del prompt ("hoy"/"mañana" según la tienda haya abierto o cerrado); y gestión de derivaciones a un humano con resumen. La v8.1 añade un ajuste corto sobre la v8 con ejemplos de conversaciones sin herramientas, tablas en el prompt, resultados vacíos o con error, cambios de horario e identidad, para eliminar la fuga de código de llamada a herramienta en la respuesta al cliente.

## Capacidades

- Generación de texto conversacional en portugués de Brasil, con estilo de agente de atención al cliente (respuestas breves y educadas).
- Llamada a herramientas (function calling) en formato OpenAI (`tools` y `tool_calls`), mediante la plantilla nativa de Gemma 4.
- Compatibilidad con MCP a través del cliente (n8n MCP Client Tool, LM Studio, agentes con SDK MCP): el modelo no habla MCP directamente, el cliente convierte las herramientas MCP en `tools` estándar.
- Comprensión de tablas de precios y opciones incluidas en el prompt, sin confundir un ítem con otro.
- Entendimiento de jerga regional brasileña, abreviaturas de WhatsApp y texto de audio transcrito.
- Identidad propia: se presenta como BRaia, asistente virtual de IA de la startup brasileña BRaia; no afirma ser humano; adopta el nombre de atendente si el prompt se lo asigna.
- Gestión de horarios: saluda según el reloj del prompt y distingue "hoy" de "mañana" según la apertura o cierre de la tienda.
- Derivación a un humano con resumen ante quejas, peticiones de humano o solicitudes de descuento.
- Restricciones de seguridad: no confirma que un Pix haya llegado, no inventa precio/stock/plazo sin fuente, respeta peticiones de no recibir mensajes y no usa el nombre del cliente si no está en el prompt.
- Capacidad de visión mediante el proyector `braia-12b-v8.1-mmproj-BF16.gguf` (0,2 GB), solo si se envían imágenes.

## Casos de uso

- Atención al cliente en WhatsApp para pymes: el modelo gestiona conversaciones multi-turno con abreviaturas y jerga brasileña, consultando catálogo o agenda mediante herramientas y derivando a un humano cuando corresponde. Es adecuado porque el entrenamiento cubre 29 sectores y el estilo de respuesta imita a un buen atendente de WhatsApp.
- Integración con n8n, LM Studio o vLLM mediante function calling: las herramientas de la empresa se exponen como `tools` en `/v1/chat/completions` y el modelo devuelve `tool_calls` que el sistema ejecuta. Encaja en pipelines existentes compatibles con OpenAI sin adaptar el modelo.
- Automatización de pedidos y reservas en comercios locales: el modelo consulta disponibilidad, confirma tras la respuesta exitosa de la herramienta y evita afirmar "agendado" o "registrado" antes de que la herramienta confirme.
- Atención en Instagram y web con el mismo backend: la ventana de contexto (no disponible) y el soporte de tablas en el prompt permiten reutilizar el mismo modelo para canales donde los precios y opciones se inyectan dinámicamente.
- Filtrado y derivación de reclamaciones: el modelo detecta quejas, peticiones de humano o solicitudes de descuento y genera un resumen para el equipo, reduciendo el tiempo de triaje en bandejas de soporte.
- Atención con imágenes (fotos de producto, comprobantes): con el proyector de visión `mmproj-BF16.gguf` el modelo puede procesar imágenes enviadas por el cliente en el flujo de atención.
- Despliegue local en pymes sin infraestructura cloud: la versión Q4_K_M (7,4 GB) cabe en una GPU de 12 GB y se ejecuta con llama.cpp o LM Studio, lo que permite atender en local sin enviar datos de clientes a terceros.
- Portal de autoservicio con MCP: conectando un servidor MCP de la empresa a un cliente compatible (n8n, SDK MCP), el modelo puede operar sobre catálogo, CRM y logística sin escribir integraciones específicas.

## Benchmarks y rendimiento

Resultados publicados por el autor, todos en GGUF Q4_K_M sobre llama.cpp con la plantilla embebida en el archivo:

| Test | v8 | v8.1 |
|---|---:|---:|
| Sondagem geral (18 preguntas × 3 rondas) | 48/54 | 53/54 |
| Código de herramienta filtrado sin herramienta definida | 5 de 18 | 0 de 18 |
| Acierto general en 120 casos con fuente de datos | 86,7% | 83,3% |
| Acción correcta (herramienta × texto) | 84,7% | 86,9% |
| Herramienta correcta | 88,2% | 88,2% |
| Valor inventado | 0% | 0% |
| Derivación al equipo ante precio sin fuente (tienda de moda real) | 82,4% | 70,6% |
| Saludo correcto según reloj (150 casos) | 80% (1) | 90% |

(1) La v8 se midió antes de corregir la regla de madrugada (0h-4h59 = "boa noite"), por lo que los números de saludo no son totalmente comparables.

El autor advierte que estas pruebas son propias, con conversaciones de empresas brasileñas, y no sustituyen la evaluación con los datos del cliente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: Q2_K 4,8 GB (experimental, no evaluado), Q3_K_M 6,1 GB (no evaluado), Q4_K_M 7,4 GB (recomendado, probado), Q6_K 9,8 GB, Q8_0 12,7 GB, BF16 23,8 GB. El proyector de visión añade 0,2 GB.
- GPU recomendadas por el autor: placa de 12 GB o más para Q4_K_M; 16 GB para Q6_K; 16 GB o más para Q8_0.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o superiores para Q4_K_M; en 16 GB para Q6_K y Q8_0.
- Opciones de despliegue: llama.cpp, LM Studio, vLLM, LiteLLM, gateways compatibles con OpenRouter y el nodo AI Agent de n8n. La plantilla de chat está embebida en cada GGUF, por lo que no hace falta `--chat-template-file`.
- Latencia y throughput: no disponibles en la información proporcionada. El autor indica que la versión 12B es más lenta que la 4B y requiere más memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| BRaia-12B-v8.1 | 12B (fine-tune de Gemma 4 12B) | No disponible | pt-BR | Apache 2.0 | GGUF, safetensors, LoRA |
| BRaia-4B-v8.1 (mismo autor) | 4B | No disponible | pt-BR | Apache 2.0 | GGUF, safetensors, LoRA |
| google/gemma-4-12b-it (base) | 12B | No disponible | Multilingüe (no detallado) | No disponible en la información | safetensors |

BRaia-4B-v8.1 es la alternativa directa del mismo autor: menor tamaño, más rápida y con menores requisitos de memoria, a cambio de menor precisión al elegir herramientas y al seguir prompts largos. Gemma 4 12B IT es el modelo base, sin el ajuste específico de atención al cliente en portugués de Brasil ni las restricciones de negocio (no inventar precios, no confirmar Pix, derivación a humano). No se dispone de datos comparativos de rendimiento entre BRaia-12B-v8.1 y otros modelos de atención al cliente en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado con conversaciones de empresas brasileñas, puede reflejar sesgos de ese dominio.
- Riesgo de alucinación: el autor reporta 0% de valores inventados en sus pruebas con fuente de datos, pero el modelo puede pedir detalles cuando falta información; no obstante, la evaluación es propia y no sustituye pruebas con datos del cliente.
- Limitaciones de idioma: solo portugués (pt, pt-BR); no se garantiza rendimiento en otros idiomas.
- Limitaciones de contexto: la longitud de contexto no está disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base (`google/gemma-4-12b-it`) tiene su propia licencia que debe verificarse antes de producción.
- Caveats para producción: el autor advierte explícitamente de probar con el prompt y las herramientas propios antes de desplegar; las cuantizaciones Q2_K y Q3_K_M no están evaluadas y pueden degradar la calidad; la versión 12B es más lenta y consume más memoria que la 4B; la derivación al equipo ante precio sin fuente bajó del 82,4% (v8) al 70,6% (v8.1), lo que conviene vigilar en flujos de venta.
- El modelo no habla MCP directamente: la conexión al servidor MCP la realiza el cliente (n8n, LM Studio, SDK MCP).
- Las acciones como enviar fotos, avisar al equipo o agendar deben implementarse como herramientas, no como marcadores en el texto; el modelo solo afirma haber realizado la acción tras la respuesta exitosa de la herramienta.

## Enlaces

- Hugging Face: https://huggingface.co/BRaia-Startup/BRaia-12B-v8.1
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Versión 4B: https://huggingface.co/BRaia-Startup/BRaia-4B-v8.1
- Sitio del autor: https://braia.ia.br
