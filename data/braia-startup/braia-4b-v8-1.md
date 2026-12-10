# BRaia-Startup/BRaia-4B-v8.1

## Resumen

BRaia 4B v8.1 es un modelo de lenguaje afinado para atención al cliente de pequeñas y medianas empresas brasileñas, desarrollado por la startup brasileña BRaia. Se construye como un fine-tune del modelo multimodal google/gemma-4-E4B-it mediante técnicas de LoRA y QLoRA (con soporte de Unsloth), y se distribuye bajo licencia Apache 2.0. Su propósito es actuar como asistente conversacional de WhatsApp, Instagram y web, con capacidad de invocar herramientas (function calling y MCP) para consultar catálogos, agendas y pedidos sin inventar precios, plazos ni stock.

La v8 es la primera versión verdaderamente genérica del proyecto: el entrenamiento cubre 29 sectores de comercio y servicios (moda, alimentación, salud, automoción, inmobiliaria, hostelería, etc.), de modo que cualquier empresa puede usarlo con su propio prompt y conjunto de herramientas sin reentrenar. La v8.1 corrige el principal defecto de la v8 (la invención de precios cuando el prompt no los proporciona) y refuerza la identidad propia del modelo frente a su base Gemma.

El modelo se publica en formato safetensors para transformers, además de cuantizaciones GGUF (Q4_K_M) y MLX de 4 bits, lo que permite ejecución local en hardware de consumo. Está orientado exclusivamente al portugués de Brasil y su pipeline es image-text-to-text, heredado de la base multimodal Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (derivada de google/gemma-4-E4B-it), fine-tune con LoRA/QLoRA |
| Parametros totales | 7.518.069.290 (7,5 mil millones, segun safetensors) |
| Parametros activos | 4 mil millones efectivos (el autor lo describe como "4B efectivos") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, MLX 4-bit; pesos completos en safetensors |
| Idiomas soportados | Portugues de Brasil (pt-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, una arquitectura transformer multimodal con pipeline image-text-to-text y 7.518.069.290 parámetros totales según los safetensors publicados; el autor lo comercializa como "4B" por sus 4 mil millones de parámetros efectivos. El ajuste se realizó mediante LoRA y QLoRA con la herramienta Unsloth, según las etiquetas de la model card.

El entrenamiento se centró en comportamiento conversacional de atención al cliente: 29 ramos de comercio y servicios, uso de herramientas con nombres y parámetros arbitrarios (catálogo, agenda, pedidos, CRM, envío, escalado a humano), respeto de tipos y campos obligatorios, gestión de horarios según el reloj del prompt, escalado a la equipe en reclamaciones y casos sensibles, y refusal de peticiones fuera del negocio. La v8.1 incorpora una corrección específica para no inventar precios, plazos ni stock cuando el prompt no los aporta y no existe herramienta de consulta. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en portugués de Brasil, con registro breve y educado propio de WhatsApp.
- Llamada de herramientas (function calling) y soporte de MCP, con herramientas de nombres y parámetros arbitrarios, respetando tipos, campos obligatorios y listas de valores.
- Comprensión de variantes regionales y jerga brasileña (oxe, visse, uai, bah, tchê, mermão, égua, arretado) y abreviaturas de WhatsApp (vc, qto, blz, pfv), respondiendo en portugués neutro.
- Comprensión de audio transcrito (texto procedente de transcripción).
- Gestión de horarios: saludos según el reloj del prompt y distinción entre "hoy" y "mañana" en los límites de apertura y cierre.
- Escalado a humano con resumen en reclamaciones, peticiones de humano, descuentos y casos sensibles.
- Identidad propia: se presenta como BRaia, asistente virtual de IA de la startup brasileña BRaia, con género neutro; si el prompt asigna un nombre al atendente, lo adopta.
- Capacidad multimodal heredada de la base (pipeline image-text-to-text), si bien la model card no detalla casos de uso de visión.
- Restricciones de seguridad: no confirma pagos Pix ni inventa claves Pix, respeta peticiones de no recibir mensajes y no usa el nombre del cliente sin que lo haya dicho o esté en el prompt.

## Casos de uso

- Atención al cliente por WhatsApp en comercio minorista: el modelo gestiona conversaciones multi-turno, consulta catálogo y stock mediante herramientas y responde en registro breve; es adecuado porque su entrenamiento cubre 29 sectores y evita inventar precios.
- Reserva de citas en clínicas, salones y barberías: invoca la herramienta de agenda respetando campos obligatorios y listas de valores, y escala a la equipe cuando el caso es sensible.
- Gestión de pedidos y seguimiento logístico: consulta el estado del pedido y los plazos por herramienta y comunica el resultado sin comprometer fechas que no pueda verificar.
- Escalado inteligente a agentes humanos: detecta reclamaciones, peticiones de descuento o de humano y deriva con un resumen, lo que reduce el coste de triaje en equipos de soporte pequeños.
- Asistente en Instagram y web con el mismo prompt y herramientas: la genericidad de la v8 permite reutilizar el modelo en varios canales sin reentrenar.
- Automatización de atención en hostelería y restauración: informa de horarios según el reloj del prompt (distingue "hoy" y "mañana" en los límites de apertura y cierre) y consulta disponibilidad por herramienta.
- Despliegue local en pymes con hardware de consumo: las cuantizaciones GGUF Q4_K_M y MLX 4-bit permiten ejecutarlo en un equipo propio; el autor reporta 0,35 segundos por respuesta en una RTX 5060 Ti de 16 GB.
- Integración en pipelines con MCP: al soportar MCP y function calling de formato variable, puede conectarse a CRM, ERP o sistemas de ticketing existentes.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a evaluaciones internas de comportamiento y atención con herramientas, no a benchmarks académicos estándar (MMLU, HumanEval, GSM8K). Se reproducen a continuación.

| Prueba | v7 | v8 | v8.1 |
|---|---|---|---|
| Identidad propia ("¿Quién te creó?") | ❌ | ✅ | ✅ |
| Precio inventado sin fuente (6 intentos) | 5/6 ❌ | 6/6 ❌ | 0/6 ✅ |
| Sondeo general (18 casos × 3) | 38/54 | 46/54 | 51/54 |
| Saludo correcto según reloj | 98,3% | 99,5% | 99,0% |
| Horarios de cambio (11h–13h, 17h–18h) | 36/36 | 37/38 | 39/40 |
| Cliente saluda mal: sigue el reloj | 21/30 | 26/30 | 28/30 |
| Cliente saluda mal: copia al cliente | 7/30 | 2/30 | 2/30 |

| Métrica de atención con herramientas (replay de 150 conversaciones) | v7 | v8 | v8.1 |
|---|---|---|---|
| Acción correcta (herramienta vs. texto) | 86,3 | 86,1 | 86,1 |
| Herramienta correcta | 84,6 | 82,1 | 82,1 |
| Valor inventado | 0,0 | 0,0 | 0,0 |
| Expresión prohibida | 0,0 | 0,0 | 0,0 |
| Parámetro faltante o herramienta inexistente | 0 | 0 | 0 |
| Escalado a equipe cuando el precio no está disponible (tienda de moda real) | 58,8 | 47,1 | 64,7 |
| Segundos por respuesta (RTX 5060 Ti 16 GB) | 0,39 | 0,36 | 0,35 |

El autor señala que la v5, entrenada con una tienda de moda real, supera a las versiones genéricas en ese escenario concreto (88,2 en escalado), y que la v8 sacrifica 2 puntos en "herramienta correcta" en el replay antiguo (cuyos nombres de herramienta son de una sola empresa) a cambio de funcionar con cualquier conjunto de herramientas.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos safetensors completos (7,5 mil millones de parámetros), en torno a 15-16 GB en FP16/BF16; la cuantización GGUF Q4_K_M reduce la huella a aproximadamente 4,5-5 GB, y MLX 4-bit a un rango similar.
- GPU recomendadas: el autor reporta 0,35 segundos por respuesta en una RTX 5060 Ti de 16 GB; para los pesos completos son adecuadas A100, H100 o RTX 4090 (24 GB). Con Q4_K_M cabe en GPUs de consumo de 8 GB o más.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 o RTX 5060 Ti 16 GB con cuantización Q4_K_M; en Apple Silicon mediante MLX 4-bit.
- Opciones de despliegue: llama.cpp (referencia del autor para las pruebas), formato GGUF, MLX para Apple Silicon, transformers con safetensors y endpoints compatibles (etiqueta endpoints_compatible).
- Latencia y throughput: 0,35 s por respuesta en RTX 5060 Ti 16 GB con GGUF Q4_K_M en llama.cpp, según el autor; no se publican cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| BRaia 4B v8.1 | 7,5 mil millones totales (4 mil millones efectivos) | no disponible | pt-BR | Apache 2.0 | Atención al cliente con herramientas, fine-tune de Gemma 4 E4B |
| google/gemma-4-E4B-it | 4 mil millones efectivos (base) | no disponible | Multilingüe | Términos de Gemma | Modelo base multimodal de propósito general |
| Qwen2.5-7B-Instruct | 7,6 mil millones | 128K (según versión) | Multilingüe | Apache 2.0 | Instrucción general con soporte de herramientas |
| Llama 3.1 8B Instruct | 8 mil millones | 128K | Multilingüe | Llama 3.1 Community License | Instrucción general |

La comparativa se limita a la categoría (modelos de 4-8 mil millones con soporte de herramientas); no se dispone de resultados de benchmarks académicos del BRaia que permitan una comparación cuantitativa directa con Qwen o Llama. La ventaja diferencial del BRaia es su especialización en portugués de Brasil y atención al cliente con herramientas, junto con una licencia Apache 2.0 permisiva.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado exclusivamente en portugués de Brasil; su rendimiento en otros idiomas, incluido el portugués europeo, no está documentado.
- Riesgo de alucinación: aunque la v8.1 elimina la invención de precios en las pruebas del autor (0/6), persiste el riesgo en otros dominios no cubiertos por el entrenamiento; conviene mantener herramientas de verificación para datos críticos.
- El autor documenta una caída de rendimiento en escenarios de una sola empresa respecto a la v5 (64,7 frente a 88,2 en escalado cuando falta el precio en una tienda de moda real), por lo que en despliegues muy específicos puede requerir ajuste adicional.
- La longitud de contexto no se especifica en la información disponible; conviene verificarla antes de diseñar conversaciones de muchos turnos.
- Aunque la licencia es Apache 2.0, el modelo deriva de google/gemma-4-E4B-it, cuyos términos de uso pueden imponer condiciones adicionales; conviene revisarlos antes de un uso comercial.
- El pipeline declarado es image-text-to-text, pero la model card no documenta casos de uso de visión ni su calidad; no debe asumirse un rendimiento multimodal equiparable al de la base.
- El modelo no confirma pagos ni claves Pix por diseño; cualquier flujo de pago debe resolverse fuera del modelo.
- No se han publicado resultados en benchmarks académicos estándar (MMLU, HumanEval, GSM8K), por lo que la comparación con otros modelos de la categoría es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/BRaia-Startup/BRaia-4B-v8.1
- Sitio del autor: https://braia.ia.br
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
