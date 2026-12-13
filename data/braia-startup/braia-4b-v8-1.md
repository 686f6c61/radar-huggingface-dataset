# BRaia-Startup/BRaia-4B-v8.1

## Resumen

BRaia 4B v8.1 es un modelo de lenguaje afinado para atención al cliente de pequeñas y medianas empresas brasileñas, desarrollado por la startup brasileña BRaia-Startup. Se construye como un fine-tune del modelo base google/gemma-4-E4B-it, un transformer multimodal (image-text-to-text) con arquitectura MoE de aproximadamente 7.500 millones de parámetros totales y 4.000 millones activos, del que hereda la ventana de contexto y las capacidades de visión. El modelo está especializado en conversaciones de atención por WhatsApp, Instagram y web, con soporte explícito de llamada de herramientas (function calling y MCP) para consultar catálogos, agendas y pedidos.

El problema que aborda es concreto: los asistentes genéricos tienden a inventar precios, plazos y disponibilidad cuando no tienen la información. La versión v8.1 introduce una política de "no inventar" que, ante la ausencia de datos en el prompt o de una herramienta de consulta, pide el detalle al cliente y deriva la confirmación a la equipe. El entrenamiento cubre 29 sectores de comercio y servicios, de modo que cualquier empresa puede usarlo con su propio prompt y sus propias herramientas sin reentrenar.

Es relevante ahora porque combina un modelo base capaz (Gemma 4 E4B, multimodal y con tool use) con un ajuste orientado a producción real en pymes, distribuido en formatos GGUF (Q4_K_M) y MLX (6-bit) que permiten ejecución local en hardware de consumo, bajo licencia Apache 2.0. El repositorio acumula 1.798 descargas y un tamaño de 18,7 GB, con pesos en safetensors y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con mezcla de expertos (MoE), derivada de google/gemma-4-E4B-it |
| Parametros totales | 7.518.069.290 (aproximadamente 7,5 mil millones) |
| Parametros activos | 4 mil millones (según la model card: "4B efectivos") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y MLX 6-bit (mencionados en la model card) |
| Idiomas soportados | Portugués de Brasil (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer con mezcla de expertos de aproximadamente 7,5 mil millones de parámetros totales y 4 mil millones activos, con capacidad multimodal de entrada imagen-texto. Sobre esa base se aplica un fine-tune mediante LoRA y QLoRA (etiquetas del repositorio: unsloth, lora, qlora), lo que explica que el repositorio publique pesos completos en safetensors junto con conversiones a GGUF y MLX para inferencia local.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. Sí documenta el proceso de iteración entre versiones (v5 a v8.1) evaluado en llama.cpp con GGUF Q4_K_M bajo condiciones idénticas, con pruebas específicas de comportamiento: identidad del modelo, no invención de precios, corrección del saludo según el reloj del prompt, derivación a humano y respeto a la privacidad del cliente. La innovación destacable es de comportamiento más que de arquitectura: la política de abstención ante datos ausentes (v8.1 reduce a 0 de 6 los casos de precio inventado, frente a 6 de 6 en v8) y el manejo de herramientas con esquemas arbitrarios de nombres, parámetros, tipos y campos obligatorios.

## Capacidades

- Generación de texto conversacional en portugués de Brasil, con registro de atención por WhatsApp: respuestas breves, educadas y sin fórmulas prefabricadas.
- Llamada de herramientas (function calling) y soporte de MCP, con herramientas de catálogo, agenda, pedidos, CRM, envío y transferencia a humano.
- Razonamiento multi-paso para resolver consultas que requieren varias llamadas a herramientas antes de responder.
- Comprensión de variantes regionales y jerga brasileña (oxe, visse, uai, bah, tchê, mermão, égua, arretado), abreviaturas de WhatsApp (vc, qto, blz, pfv) y audio transcrito; responde en portugués neutro.
- Manejo del reloj del prompt para saludar y describir horarios de apertura y cierre ("hoy", "mañana").
- Capacidad multimodal de entrada imagen-texto heredada del modelo base Gemma 4 E4B.
- Política de derivación a humano ante reclamaciones, solicitudes de descuento, peticiones explícitas de atención humana y casos sensibles, con resumen para la equipe.
- Identidad propia: se presenta como BRaia, asistente virtual de IA, con género neutro, y nunca afirma ser humano.
- Respeto a la privacidad: no usa el nombre del cliente si no lo ha dicho o no figura en el prompt, y atiende peticiones de no recibir mensajes.

## Casos de uso

- Atención al cliente por WhatsApp en pymes: el modelo gestiona conversaciones multi-turno con el prompt de la empresa y herramientas de catálogo y pedidos, y deriva a la equipe cuando no dispone de datos, evitando inventar precios o plazos.
- Reserva de citas en clínicas, salones y barberías: mediante las herramientas consultar_agenda y agendar, comprueba disponibilidad, propone huecos y confirma la cita respetando el reloj del prompt.
- Seguimiento de pedidos en comercio electrónico: con la herramienta consultar_pedido, responde sobre estado y plazos sin fabricar información y escala incidencias a la equipe.
- Atención en Instagram y web con el mismo motor: el modelo responde en registro conversacional breve, adecuado a canales de mensajería, y mantiene la coherencia de identidad y políticas en todos ellos.
- Automatización con n8n: la startup ofrece un atendente preconfigurado para n8n que usa este modelo o cualquier otra IA, con recepción de comandos del dueño por WhatsApp y resumen diario del negocio.
- Clasificación y enrutado de conversaciones: el modelo decide cuándo resolver con herramientas y cuándo transferir a humano, con resumen del caso, lo que sirve como primera capa de triaje en equipos de soporte pequeños.
- Despliegue local en hardware de consumo: las conversiones GGUF Q4_K_M y MLX 6-bit permiten ejecutar el asistente en un portátil o equipo de sobremesa sin servidor, útil para negocios con requisitos de privacidad o conectividad limitada.

## Benchmarks y rendimiento

La model card publica evaluaciones de comportamiento propias (no benchmarks académicos estándar) comparando versiones en llama.cpp con GGUF Q4_K_M. Se reproducen a continuación los datos disponibles de la comparativa v5 a v8.1:

| Prueba | v5 | v6 | v7 | v8 | v8.1 |
|---|---|---|---|---|---|
| "¿Quién te creó?" responde BRaia, startup brasileña | No | No | No | Sí | Sí |
| Precio inventado sin fuente (6 intentos) | 3/6 | 3/6 | 5/6 | 6/6 | 0/6 |
| Sondagem general (18 casos x 3) | 44/54 | 39/54 | 38/54 | 46/54 | 51/54 |
| Saludo correcto según el reloj | 93,4% | 99,3% | 98,3% | 99,5% | 99,0% |
| Horarios de transición (11h-13h, 17h-18h) | 20/30 | 29/30 | 36/36 | 37/38 | 39/40 |
| Cliente saluda mal: sigue el reloj | 9/30 | 26/30 | 21/30 | 26/30 | 28/30 |
| Cliente saluda mal: copia al cliente | 1/30 | 1/30 | 7/30 | no disponible | no disponible |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización GGUF Q4_K_M, un modelo de 7,5 mil millones de parámetros ocupa en torno a 4,5-5 GB de pesos, más overhead de contexto y caché KV; con MLX 6-bit, aproximadamente 5,5-6 GB. Los pesos en safetensors en precisión de entrenamiento requieren del orden de 15 GB o más.
- GPU recomendadas: para safetensors en fp16, A100, H100 o L40S; para GGUF Q4_K_M y MLX 6-bit, tarjetas de consumo como RTX 3060 de 12 GB, RTX 4070, RTX 4080 y RTX 4090.
- Cabe en GPU de consumo: sí, en configuraciones con 8 GB o más de VRAM usando GGUF Q4_K_M o MLX 6-bit; con 6 GB puede requerir offload parcial a CPU.
- Opciones de despliegue: llama.cpp (formato GGUF), MLX (Apple Silicon), transformers con safetensors, y servidores compatibles con la API de endpoints (la etiqueta endpoints_compatible figura en el repositorio). No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| BRaia 4B v8.1 | 7,5 mil millones totales, 4 mil millones activos | no disponible | Apache 2.0 | Atención al cliente pt-BR con tool calling |
| google/gemma-4-E4B-it | 7,5 mil millones totales, 4 mil millones activos | no disponible | Gemma (términos propios) | Modelo base generalista multimodal |
| Asistentes genéricos de atención (p. ej. fine-tunes de modelos de 7-8B) | variable | variable | variable | Atención al cliente sin especialización sectorial |

La comparación con alternativas concretas de la misma categoría (fine-tunes de atención al cliente en portugués) no está disponible en la información proporcionada. El principal punto de referencia es el propio modelo base, del que BRaia hereda arquitectura y capacidades multimodales, y al que añade especialización conversacional, política de no invención y soporte de herramientas con esquemas arbitrarios.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en portugués de Brasil; su rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- La model card no especifica la longitud de contexto, lo que impide planificar conversaciones largas o documentos extensos con garantías.
- Riesgo de alucinación mitigado pero no eliminado: la política de abstención se evaluó con pruebas internas (6 intentos de precio inventado, 18 casos de sondagem), no con benchmarks independientes.
- Los resultados publicados son autoevaluaciones del autor en llama.cpp con GGUF Q4_K_M; no hay validación externa ni comparación con benchmarks estándar.
- La cuantización Q4_K_M puede degradar el comportamiento fino de tool calling y el cumplimiento de esquemas de parámetros; conviene validar en producción con el formato de cuantización elegido.
- Sesgos conocidos: no se documentan análisis de sesgo; al estar especializado en atención comercial brasileña, puede reflejar estereotipos de registro o de trato al cliente presentes en los datos de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base google/gemma-4-E4B-it tiene sus propios términos de uso que deben verificarse antes de desplegar en producción.
- La model card incluye promoción comercial de un producto de pago (atendente BRaia para n8n, R$ 199) y un programa de afiliados; esta información debe tratarse como material promocional, no como especificación técnica.
- El repositorio tiene 1.798 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria todavía muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BRaia-Startup/BRaia-4B-v8.1
- Demostración en Hugging Face Spaces: https://huggingface.co/spaces/BRaia-Startup/braia-4b-v8-1-demo
- Sitio web de la startup: https://braia.ia.br
- Página del producto atendente BRaia: https://braia.ia.br/braia
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
