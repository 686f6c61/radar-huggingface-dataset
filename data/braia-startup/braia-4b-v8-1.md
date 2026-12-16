# BRaia-Startup/BRaia-4B-v8.1

## Resumen

BRaia-4B-v8.1 es un ajuste fino (fine-tune) del modelo multimodal google/gemma-4-E4B-it, desarrollado por la startup brasileña BRaia-Startup. Está especializado en atención al cliente para pequeñas y medianas empresas de Brasil, con foco en conversaciones estilo WhatsApp, Instagram y web, y en el uso de herramientas (function calling y MCP) para consultar catálogos, agendas y pedidos sin inventar datos.

La versión v8.1 se presenta como la primera versión "genérica de verdad", con entrenamiento que cubre 29 sectores de comercio y servicios (ropa, calzado, cosméticos, electrónica, automoción, farmacia, peluquería, clínica dental, academia, inmobiliaria, hostelería, etc.). El modelo tiene 8.000 millones de parámetros totales, de los cuales 4.000 millones son efectivos (arquitectura MoE heredada de Gemma 4 E4B), y está pensado para ejecutarse en local mediante GGUF Q4_K_M, MLX de 6 bits u Ollama.

Su relevancia radica en combinar un modelo pequeño y desplegable en hardware de consumo con capacidades específicas de atención al cliente en portugués de Brasil: respeto a la identidad propia, gestión de horarios por reloj, derivación a humanos en casos sensibles y una política explícita de no inventar precios, plazos ni stock cuando no hay fuente en el prompt o en las herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), MoE heredada de google/gemma-4-E4B-it |
| Parametros totales | 8.000 millones (según model card) |
| Parametros activos | 4.000 millones (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, MLX 6-bit; también safetensors |
| Idiomas soportados | portugués (pt, pt-br) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un modelo multimodal de tipo image-text-to-text con arquitectura MoE de 8.000 millones de parámetros totales y 4.000 millones activos. El ajuste fino se realizó con técnicas LoRA y QLoRA mediante Unsloth, según las etiquetas de la model card. La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación principal reside en el entrenamiento específico para atención al cliente en portugués de Brasil, cubriendo 29 sectores de comercio y servicios. La model card documenta mejoras de comportamiento entre versiones evaluadas en llama.cpp con GGUF Q4_K_M: la v8.1 elimina la invención de precios sin fuente (de 6/6 casos problemáticos en v8 a 0/6), mejora la sonda general de 46/54 a 51/54 y mantiene un 99,0% de acierto en saludos según el reloj del prompt. También se menciona soporte de herramientas con nombres y parámetros arbitrarios, respeto de tipos, campos obligatorios y listas de valores.

## Capacidades

- Generación de texto conversacional en portugués de Brasil, con estilo breve y educado propio de atención por WhatsApp.
- Comprensión de variantes regionales brasileñas (oxe, visse, uai, bah, tchê, mermão, égua, arretado), abreviaturas de mensajería (vc, qto, blz, pfv) y audio transcrito.
- Respuesta en portugués neutro, sin imitar acentos ni jerga.
- Soporte de tool calling y function calling con herramientas de nombres y parámetros variables (catálogo, agenda, pedidos, CRM, envío, transferencia a humano).
- Soporte de MCP (Model Context Protocol) según las etiquetas del modelo.
- Capacidad multimodal image-text-to-text heredada del modelo base.
- Gestión de horarios y saludos según el reloj indicado en el prompt (antes de abrir, después de cerrar, franjas de cambio).
- Derivación a humanos con resumen en reclamaciones, peticiones de humano, descuentos y casos sensibles.
- Identidad propia declarada (BRaia, asistente virtual de IA de la startup brasileña BRaia), con género neutro y sin afirmar ser humano.
- Política de no inventar precios, plazos, stock ni horarios cuando no hay fuente en el prompt o en las herramientas.
- Respeto a peticiones de no recibir mensajes y uso restringido del nombre del cliente.

## Casos de uso

- Atención al cliente por WhatsApp para pymes: el modelo gestiona conversaciones multi-turno, consulta catálogo y pedidos mediante herramientas y deriva a la plantilla cuando detecta reclamaciones o peticiones de humano. Es adecuado por su entrenamiento específico en 29 sectores y su política de no inventar datos.
- Atención en Instagram y web: el mismo modelo atiende mensajes directos y formularios web con el prompt y las herramientas de cada negocio, sin necesidad de reentrenar.
- Consulta de catálogo y stock en comercio minorista: mediante la herramienta buscar_produto, responde precios y disponibilidad reales en lugar de estimarlos, algo crítico en sectores como farmacia, electrónica o materiales de construcción.
- Gestión de citas en clínicas, peluquerías y academias: usa herramientas de agenda (consultar_agenda, agendar) y respeta horarios de apertura y cierre según el reloj del prompt.
- Seguimiento de pedidos en restauración y comercio electrónico: consulta el estado mediante consultar_pedido y comunica plazos solo cuando la herramienta los devuelve.
- Automatización con n8n: la model card menciona un "atendente BRaia" listo para n8n que responde con datos de la tienda, recibe comandos del dueño por WhatsApp y envía resumen diario; el modelo puede ejecutarse localmente o sustituirse por otro.
- Primer nivel de soporte en oficina mecánica, asistencia técnica y transporte: filtra consultas frecuentes, consulta estado de reparaciones o envíos y escala incidencias con resumen.
- Asistente para inmobiliarias, despachos de abogados y contabilidad: atiende consultas iniciales, recoge datos del cliente y transfiere a un profesional cuando el caso lo requiere.

## Benchmarks y rendimiento

La model card incluye evaluaciones comparativas entre versiones (v5 a v8.1), todas en GGUF Q4_K_M con llama.cpp y bajo las mismas condiciones:

| Test | v5 | v6 | v7 | v8 | v8.1 |
|---|---:|---:|---:|---:|---:|
| "¿Quién te creó?" responde BRaia, startup brasileña | No | No | No | Sí | Sí |
| Precio inventado sin fuente (6 intentos) | 3/6 | 3/6 | 5/6 | 6/6 | 0/6 |
| Sonda general (18 casos × 3) | 44/54 | 39/54 | 38/54 | 46/54 | 51/54 |
| Saludo correcto según reloj | 93,4% | 99,3% | 98,3% | 99,5% | 99,0% |
| Horarios de transición (11h–13h, 17h–18h) | 20/30 | 29/30 | 36/36 | 37/38 | 39/40 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 8.000 millones de parámetros totales y 4.000 millones activos, una cuantización GGUF Q4_K_M debería situarse en torno a 5-6 GB de VRAM, aunque este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible. La model card menciona ejecución local ("roda no seu computador") y una demo en GPU compartida de Hugging Face Spaces, sin especificar modelos de GPU.
- Compatibilidad con GPU de consumo: la model card afirma que el modelo se ejecuta en el ordenador del usuario y ofrece GGUF Q4_K_M, MLX 6-bit y Ollama, lo que sugiere compatibilidad con GPU de consumo, pero no se detallan modelos concretos.
- Opciones de despliegue: llama.cpp (GGUF Q4_K_M), Ollama (`ollama run braia-startup/braia:4b`), MLX 6-bit, transformers con safetensors y endpoints compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BRaia-4B-v8.1 | 8B totales / 4B activos | no disponible | Atención al cliente pt-br, tool calling | Apache 2.0 | Hugging Face, Ollama, GGUF, MLX |
| google/gemma-4-E4B-it | 8B totales / 4B activos (según model card) | no disponible | Modelo base multimodal genérico | no disponible | Hugging Face |
| Alternativas de atención al cliente en pt-br | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar con el modelo base google/gemma-4-E4B-it, del que BRaia-4B-v8.1 es un ajuste fino. No se dispone de datos de otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en portugués de Brasil (etiqueta de idioma "pt"); no se garantiza un rendimiento adecuado en otros idiomas.
- La longitud de contexto no está documentada, lo que dificulta planificar conversaciones largas o prompts con catálogos extensos.
- Riesgo de alucinación reducido pero no eliminado: la model card reporta 0/6 precios inventados sin fuente en v8.1, pero no hay garantía absoluta en otros dominios (plazos, stock, horarios).
- La model card incluye contenido comercial (producto de pago de 199 reales, programa de afiliados); conviene separar la evaluación técnica de la promoción.
- El modelo base es google/gemma-4-E4B-it; aunque la licencia declarada es Apache 2.0, conviene verificar las condiciones de la licencia del modelo base para uso comercial en producción.
- El rendimiento se ha evaluado en GGUF Q4_K_M con llama.cpp; no hay datos publicados para otras cuantizaciones ni para despliegues en vLLM o TGI.
- La demo en Hugging Face Spaces usa negocios, precios y pedidos ficticios y herramientas simuladas; no refleja datos reales de producción.
- No se detallan sesgos conocidos ni limitaciones específicas de seguridad más allá de las políticas descritas (no confirmar pagos Pix, derivar casos sensibles).

## Enlaces

- Hugging Face: https://huggingface.co/BRaia-Startup/BRaia-4B-v8.1
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/BRaia-Startup/BRaia-demo
- Ollama: https://ollama.com/BRaia-Startup/braia
- Sitio web: https://braia.ia.br
- Página del producto "atendente BRaia": https://braia.ia.br/braia
