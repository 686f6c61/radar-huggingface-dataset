# jehanazmin/Llama-3.1-8B-triage-SJECT

## Resumen

Llama-3.1-8B-triage-SJECT es un adaptador LoRA (PEFT) publicado por el usuario jehanazmin sobre el modelo base unsloth/Llama-3.1-8B-Instruct. No es un modelo preentrenado desde cero, sino un ajuste fino especializado en una única tarea: la triaje (clasificación y priorización) de mensajes de atención al cliente para una tienda online en Malasia. El modelo recibe un mensaje de cliente y devuelve un objeto JSON con exactamente tres campos: categoría, urgencia y si requiere intervención humana.

El problema que resuelve es concreto y operativo: enrutar automáticamente tickets de soporte hacia la categoría correcta (delivery, refund_return, product_fault, payment_billing, account_access, general_enquiry), asignar un nivel de urgencia (low, medium, high) y decidir si el caso debe escalarse a un agente humano (needs_human: true/false). Es relevante como ejemplo de especialización mediante LoRA de bajo coste sobre un modelo abierto de 8B, con un dataset pequeño (780 ejemplos) y un pipeline reproducible con Unsloth.

Arquitectura y tamaño heredados del base: transformer decoder-only de 8.030 millones de parámetros, contexto nativo de 131.072 tokens (aunque el entrenamiento se hizo con 1.024). El repositorio pesa 0,4 GB porque contiene únicamente los pesos del adaptador, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA |
| Parametros totales | 8.030 millones (modelo base Llama-3.1-8B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens en el base; 1.024 tokens durante el entrenamiento del adaptador |
| Tipos de cuantizacion | no disponible en el repo (el base admite FP16, BF16, INT8, INT4, GGUF mediante herramientas externas) |
| Idiomas soportados | en, es, fr, hi, ms, ta, zh (declarados); entrenamiento real centrado en inglés, inglés malasio, malayo, code-switching y chino |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se entrenó con LoRA sobre unsloth/Llama-3.1-8B-Instruct usando la librería Unsloth. Configuración reportada: 3 épocas, rango LoRA 32, alpha 32, dropout 0,05, módulos objetivo todas las capas lineales, optimizador AdamW de 8 bits, scheduler lineal con 10 pasos de warmup, batch size 2 con acumulación de gradiente 4 (batch efectivo 8), weight decay 0,01, learning rate 2e-4, semilla 3407, gradient checkpointing de Unsloth y entrenamiento solo sobre las respuestas del asistente (assistant completions only). No se usó packing.

El dataset de entrenamiento contiene 780 ejemplos en formato JSONL con mensajes system/user/assistant. Distribución por categoría: refund_return 174, delivery 151, payment_billing 124, product_fault 119, account_access 112, general_enquiry 100. Por urgencia: medium 440, low 178, high 162. Por needs_human: false 434, true 346. La pérdida media de entrenamiento reportada es de aproximadamente 0,0272. Según la model card, parte de los ejemplos son sintéticos. No se documenta uso de RLHF ni DPO.

## Capacidades

- Clasificación de mensajes de cliente en seis categorías predefinidas (delivery, refund_return, product_fault, payment_billing, account_access, general_enquiry).
- Asignación de urgencia en tres niveles (low, medium, high).
- Decisión binaria de escalado a humano (needs_human true/false).
- Salida estructurada en JSON con exactamente tres campos, pensada para consumo programático.
- Comprensión de inglés, inglés malasio, malayo, code-switching y ejemplos multilingües (incluido chino) según el dataset de entrenamiento.
- Generación de texto conversacional heredada del base, aunque el ajuste la orienta casi exclusivamente a la tarea de triaje.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Enrutamiento automático de tickets en un helpdesk: el modelo recibe el mensaje del cliente y devuelve la categoría para asignarlo al equipo adecuado (logística, devoluciones, facturación, etc.), reduciendo el triaje manual.
- Priorización de colas de soporte: la etiqueta de urgencia permite ordenar la bandeja de entrada y atender primero los casos high antes que los medium o low.
- Detección de escalado a humano: el campo needs_human permite desviar automáticamente casos complejos o sensibles a agentes humanos, evitando respuestas automáticas inadecuadas.
- Preprocesamiento en pipelines de CRM o e-commerce: la salida JSON se puede insertar directamente en un sistema de ticketing (Zendesk, Freshdesk, Odoo) como metadatos del ticket.
- Análisis de volumen de incidencias: agregando las categorías y urgencias generadas se pueden construir dashboards de calidad de servicio y detectar picos de product_fault o refund_return.
- Filtro previo a un chatbot generativo: usar el triaje como primera etapa para decidir si el mensaje se responde con plantilla, con un LLM generativo o se escala, reduciendo coste y riesgo.
- Soporte multilingüe en el sudeste asiático: al cubrir inglés malasio, malayo y code-switching, encaja en comercios con clientes que mezclan idiomas en un mismo mensaje.

## Benchmarks y rendimiento

La model card reporta una única métrica de evaluación: 81 % de acierto sobre un conjunto de 100 mensajes (triage_test_100_questions.xlsx), comparando el modelo base y el ajustado con el mismo prompt y configuración de generación. No se detalla la métrica exacta (exact match del JSON, acierto por campo o ponderada) ni se publican resultados por categoría, urgencia o needs_human. No hay datos de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

| Evaluación | Resultado |
|---|---|
| Acierto global en triage_test_100_questions | 81 % (modelo ajustado) |
| Acierto del modelo base en el mismo conjunto | no disponible en la información proporcionada |
| Desglose por categoría / urgencia / needs_human | no disponible |

## Requisitos de hardware

- El adaptador LoRA pesa 0,4 GB, pero requiere cargar el modelo base Llama-3.1-8B-Instruct completo para inferencia.
- VRAM estimada en FP16/BF16: en torno a 16 GB solo para pesos, más overhead de activaciones y KV cache; práctico en GPUs de 24 GB (RTX 3090, RTX 4090, A10G, L4).
- En cuantización INT8: aproximadamente 8-9 GB de VRAM; en INT4/GGUF Q4: en torno a 5-6 GB, lo que permite ejecución en GPUs consumer de 8 GB con contexto corto.
- GPUs recomendadas para producción: A100 40/80 GB, H100, L40S para alto throughput; RTX 4090 o A10G para despliegues pequeños.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador; vLLM y TGI admiten adaptadores LoRA; llama.cpp/Ollama requieren fusionar previamente el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; para una tarea de clasificación con max_new_tokens=100 y temperatura 0, la latencia será baja en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-triage-SJECT | 8B (adaptador LoRA) | 131k (base), entrenado a 1k | Triaje de soporte en JSON | Llama 3.1 Community | Hugging Face (16 descargas) |
| Llama-3.1-8B-Instruct (base) | 8B | 131k | Instrucciones generales | Llama 3.1 Community | Amplia |
| Qwen2.5-7B-Instruct | 7B | 131k | Instrucciones generales multilingüe | Apache 2.0 | Amplia |
| Mistral-7B-Instruct | 7B | 32k | Instrucciones generales | Apache 2.0 | Amplia |

La comparación directa con clasificadores dedicados (por ejemplo, modelos BERT pequeños ajustados para clasificación) no está disponible en la información proporcionada. Frente a los modelos generalistas de la tabla, la ventaja de este adaptador es la salida JSON fija y el ajuste específico a la tarea; su desventaja es el dataset pequeño y la ausencia de benchmarks comparables.

## Limitaciones y advertencias

- Puede clasificar mal mensajes ambiguos o que contienen varios problemas a la vez.
- La urgencia es subjetiva y puede asignarse de forma incorrecta.
- Las decisiones de escalado a humano pueden fallar; casos de alto riesgo, complejos o relacionados con seguridad deberían revisarse siempre por una persona.
- El rendimiento puede degradarse con slang, errores ortográficos, expresiones informales o idiomas poco representados en el entrenamiento.
- El dataset (780 ejemplos, parte sintéticos) es pequeño frente al tráfico real y no cubre todos los escenarios.
- Puede generar JSON inválido o etiquetas fuera del conjunto permitido; es imprescindible validar la salida antes de usarla en producción.
- Es una herramienta de apoyo a la decisión, no un sustituto del soporte humano.
- Licencia Llama 3.1 Community: uso comercial permitido con condiciones (atribución, política de uso aceptable, obligaciones para modelos derivados de más de 700 millones de parámetros). La model card menciona también "apache-2.0" en la sección de subida, lo que genera ambigüedad; prevalece la licencia del modelo base.
- El repositorio tiene muy poca tracción (16 descargas, 0 likes) y no hay evidencia de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/jehanazmin/Llama-3.1-8B-triage-SJECT
- Repositorio GitHub: https://github.com/jehanazmin/Llama-3.1-8B-triage-SJECT
- Modelo base: https://huggingface.co/unsloth/Llama-3.1-8B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
