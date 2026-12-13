# aibuildai-inc/ProWork-Auto-27B

## Resumen

AIBuildAI ProWork-Auto-27B es un modelo de lenguaje y vision de 27.781 millones de parametros desarrollado por AIBuildAI (aibuildai-inc) mediante post-entrenamiento sobre Qwen/Qwen3.8-27B. Su proposito especifico es la automatizacion de flujos de trabajo empresariales de varios pasos: interpretar la solicitud de un profesional, consultar y conciliar registros en distintas aplicaciones de negocio (RRHH, operaciones, finanzas, marketing, ventas y soporte) y ejecutar acciones encadenadas mediante tool calling respetando restricciones operativas.

El modelo hereda del base una ventana de contexto de 262.144 tokens y capacidad de entrada de texto e imagen, y se distribuye en bf16 con licencia Apache 2.0. Se sirve con vLLM usando el parser de razonamiento qwen3 y el parser de tool calls qwen3_xml, con decodificacion especulativa MTP.

Es relevante porque ataca un nicho concreto, el de agentes de knowledge work, con un salto medido de 17,0 puntos porcentuales sobre su base en AutomationBench (56,1 % de pass rate frente al 39,1 % implicito del base), quedando a 4,4 puntos de DeepSeek-V4.1-Flash-1017 en configuracion max. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-13.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B); detalles internos no disponibles |
| Parametros totales | 27.781.427.952 (~27,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en bf16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de identificarla como un fine-tune de Qwen/Qwen3.8-27B con relacion base_model_relation: finetune. El tag de pipeline es image-text-to-text, por lo que el modelo acepta entradas multimodales de texto e imagen. El post-entrenamiento se realizo sobre datos propios de AIBuildAI orientados a automatizacion de flujos de trabajo empresariales multi-paso, con enfasis en consulta y conciliacion de registros entre aplicaciones de negocio y ejecucion de acciones mediante llamadas a herramientas.

No se especifica en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card si menciona el uso de decodificacion especulativa mediante MTP (multi-token prediction) en el despliegue con vLLM, con 3 tokens especulativos, lo que reduce la latencia de generacion. Tambien se indica el uso de un parser de razonamiento qwen3, lo que implica que el modelo emite etiquetas think durante la generacion.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking activado por defecto en la configuracion recomendada.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), util para interpretar capturas, documentos escaneados o tablas en imagen.
- Tool calling y function calling mediante el parser qwen3_xml, con soporte de auto tool choice en vLLM.
- Ejecucion de agentes con cadenas de acciones de varios pasos sobre aplicaciones de negocio.
- Consulta y conciliacion de registros entre sistemas (RRHH, operaciones, finanzas, marketing, ventas, soporte).
- Respeto de guardrails operativos definidos por herramientas y politicas.
- Capacidad multilingue limitada al ingles segun el campo language de la model card.
- Generacion de hasta 65.536 tokens de salida por llamada segun los ajustes recomendados.

## Casos de uso

- Conciliacion de facturas de proveedor: el modelo recibe la peticion, consulta las facturas abiertas del trimestre y la hoja de ordenes de compra aprobadas, detecta discrepancias y las reporta en Slack. La ventana de 262.144 tokens permite cargar conjuntos completos de facturas y ordenes en una sola sesion.
- Aprobacion y programacion de pagos: tras validar las facturas contra las ordenes de compra, el modelo ejecuta las acciones de pago mediante tool calls, con el modo thinking para justificar cada decision antes de escribir en el sistema financiero.
- Onboarding de empleados en RRHH: consulta el alta en el sistema de RRHH, verifica la documentacion, crea las cuentas en las aplicaciones internas y notifica al manager, encadenando herramientas de varios sistemas en una sola ejecucion multi-turno.
- Triaje de tickets de soporte: lee el ticket, consulta el historial del cliente en el CRM, comprueba el estado del pedido en operaciones y responde o escala segun la politica, usando la entrada de imagen para interpretar capturas adjuntas por el usuario.
- Revision de campanas de marketing: cruza los datos de rendimiento de campanas con el presupuesto aprobado, identifica desviaciones y genera un informe o alerta, aprovechando el contexto largo para incluir series de datos completas.
- Automatizacion de operaciones de ventas: valida oportunidades del pipeline contra registros de facturacion y contratos, marca inconsistencias y actualiza el CRM mediante tool calls con guardrails definidos por la organizacion.
- Integracion en pipelines internos como agente de back-office: desplegado con vLLM y cliente compatible con OpenAI, se puede insertar en orquestadores de agentes que expongan las herramientas de cada aplicacion de negocio.

## Benchmarks y rendimiento

La unica evaluacion publicada en la model card es AutomationBench, con 600 tareas publicas. La metrica es el pass rate: proporcion de tareas en las que pasan todas las aserciones puntuadas.

| Modelo | Pass rate en AutomationBench (600 tareas) |
|---|---|
| AIBuildAI ProWork-Auto-27B | 56,1 % |
| Qwen/Qwen3.8-27B (base) | 39,1 % (inferido de la diferencia de 17,0 puntos indicada por el autor) |
| DeepSeek-V4.1-Flash-1017 (max) | 60,5 % (inferido de la diferencia de 4,4 puntos indicada por el autor) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible. Las cifras del base y de DeepSeek se derivan de las diferencias explicitas declaradas por el autor, no de valores publicados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 55,6 GB solo para pesos, mas overhead de KV cache; en la practica se necesitan 2 GPU de 80 GB (A100, H100) o configuraciones equivalentes para contexto largo.
- Con cuantizacion a 8 bits, los pesos bajan a unos 28 GB, lo que permite una unica GPU de 40-48 GB (A100 40 GB, L40S, A6000) con contexto reducido.
- Con cuantizacion a 4 bits, los pesos rondan los 14-16 GB, lo que permite ejecucion en consumer GPU de 24 GB (RTX 4090, RTX 3090), aunque el contexto de 262.144 tokens resulta inviable en esa VRAM sin tecnicas adicionales de offload.
- Despliegue recomendado por el autor: vLLM con --max-model-len 262144, --reasoning-parser qwen3, --enable-auto-tool-choice --tool-call-parser qwen3_xml y decodificacion especulativa MTP con 3 tokens especulativos.
- Cliente compatible con la API de OpenAI (por ejemplo, el SDK oficial de Python apuntando a base_url local).
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa MTP con 3 tokens deberia reducir la latencia por token frente a decodificacion autoregresiva estandar, pero no hay cifras publicadas.
- Otros motores (llama.cpp, Ollama, TGI): no se mencionan en la model card; la unica ruta de despliegue documentada es vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AutomationBench (600) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AIBuildAI ProWork-Auto-27B | 27,8 B | 262.144 | 56,1 % | Apache 2.0 | Hugging Face (aibuildai-inc) |
| Qwen/Qwen3.8-27B (base) | 27 B | 262.144 | 39,1 % (derivado) | Apache 2.0 (heredada) | Hugging Face (Qwen) |
| DeepSeek-V4.1-Flash-1017 (max) | no disponible | no disponible | 60,5 % (derivado) | no disponible | no disponible |

La comparativa se limita a los tres modelos mencionados en la model card. No hay informacion sobre otros modelos de la misma categoria (por ejemplo, alternativas de agentes de knowledge work de 20-30 B) en la informacion proporcionada, por lo que no se pueden establecer comparaciones adicionales.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta evaluado y probablemente sea inferior.
- Riesgo de alucinacion en la consulta de registros y en la interpretacion de politicas; el autor recomienda verificar acciones, cambios de datos y restricciones de politica antes de ejecutar escrituras en sistemas de produccion.
- Al ser un fine-tune orientado a agentes de negocio, puede degradarse en tareas generales de codigo, matematicas o conversacion abierta respecto al base; no hay benchmarks que lo confirmen.
- Sesgos conocidos: no documentados en la model card.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones del base Qwen3.8-27B; conviene revisar la licencia del base por si impone terminos adicionales.
- El repositorio tiene 0 descargas y 0 likes, y fue publicado el 2026-12-13: no hay evidencia de uso en produccion ni validacion independiente de los resultados de AutomationBench.
- El unico benchmark publicado es del propio autor, sobre tareas publicas de AutomationBench; no hay evaluaciones de terceros.
- La configuracion recomendada (thinking on, hasta 65.536 tokens de salida) implica coste computacional alto por llamada; en flujos con muchas acciones encadenadas el consumo de tokens puede ser elevado.
- No se documentan tipos de cuantizacion oficiales ni soporte en motores distintos de vLLM, lo que limita el despliegue en entornos sin GPU de datacenter.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aibuildai-inc/ProWork-Auto-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- AutomationBench (referenciado en la model card, sin URL directa en la informacion disponible): no disponible
- Repositorio de codigo, paper o demo: no disponibles en la informacion proporcionada
