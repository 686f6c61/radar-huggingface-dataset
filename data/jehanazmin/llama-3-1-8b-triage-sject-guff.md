# jehanazmin/Llama-3.1-8B-triage-SJECT-GUFF

## Resumen

Llama-3.1-8B-triage-SJECT-GUFF es un ajuste fino (fine-tuning) del modelo unsloth/Llama-3.1-8B-Instruct, desarrollado por el usuario jehanazmin, orientado a una tarea muy concreta: la triaje automatico de mensajes de atencion al cliente para una tienda online en Malasia. El modelo clasifica cada mensaje entrante en una de seis categorias (delivery, refund_return, product_fault, payment_billing, account_access, general_enquiry), le asigna un nivel de urgencia (low, medium, high) y determina si requiere intervencion humana (needs_human). La salida es un objeto JSON de tres campos.

Tecnicamente es un adaptador LoRA (rango 32, alpha 32, dropout 0.05, todos los modulos lineales) entrenado con Unsloth sobre el modelo base de 8.030 millones de parametros. El entrenamiento uso 780 ejemplos en formato JSONL durante 3 epocas, con contexto de 1024 tokens y un learning rate de 2e-4. El repositorio incluye pesos en safetensors y una conversion a GGUF para su uso con llama.cpp.

Su relevancia radica en que demuestra un patron habitual y util: especializar un modelo generalista de 8B mediante LoRA para una tarea de clasificacion estructurada con salida JSON, con un coste de entrenamiento bajo y un resultado reportado del 81% de acierto sobre 100 mensajes de prueba. Es, por tanto, un ejemplo practico de destilacion de una tarea operativa concreta, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud usada en entrenamiento); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (la model card menciona conversion a GGUF; no se detallan los niveles concretos) |
| Idiomas soportados | en, es, fr, hi, ms, ta, zh |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador LoRA) y GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre Llama-3.1-8B-Instruct, un transformer decoder-only con atencion causal estandar. El ajuste se realiza mediante LoRA (Low-Rank Adaptation) con rango 32 y alpha 32, aplicado a todos los modulos lineales, lo que permite entrenar un conjunto reducido de parametros sin modificar los pesos originales. El entrenamiento se ejecuto con Unsloth, usando el optimizador AdamW de 8 bits, scheduler lineal con 10 pasos de warmup, batch efectivo de 8 (batch 2 x acumulacion de gradientes 4), weight decay 0.01, gradient checkpointing de Unsloth y "assistant completions only" activado (la perdida se calcula solo sobre las respuestas del asistente). Se desactivo el packing y no se hizo offload de capas.

El dataset de entrenamiento consta de 780 ejemplos en formato JSONL con mensajes de sistema, usuario y asistente, cubriendo las seis categorias de triaje. La distribucion reportada es: refund_return 174, delivery 151, payment_billing 124, product_fault 119, account_access 112 y general_enquiry 100. Por urgencia: medium 440, low 178, high 162. Por needs_human: false 434, true 346. Los ejemplos incluyen ingles, ingles malasio, malayo, code-switching y ejemplos multilingues con chino. La perdida media de entrenamiento reportada es de aproximadamente 0.0272. No se menciona el uso de RLHF ni DPO; el ajuste es puramente supervisado (SFT) sobre el modelo instruct.

## Capacidades

- Clasificacion de mensajes de atencion al cliente en seis categorias predefinidas.
- Asignacion de nivel de urgencia en tres niveles (low, medium, high).
- Decision binaria de escalado a humano (needs_human: true/false).
- Generacion de salida estructurada en JSON con exactamente tres campos.
- Manejo de mensajes ambiguos, con multiples problemas y con lenguaje informal.
- Soporte de code-switching y mezcla de idiomas (ingles, malayo, chino, entre otros).
- Capacidad multilingue heredada del modelo base (en, es, fr, hi, ms, ta, zh), aunque el entrenamiento se centra en el contexto malasio.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion proporcionada.

## Casos de uso

- Triaje automatizado de bandeja de entrada: el modelo recibe cada mensaje entrante de un cliente y devuelve el JSON con categoria, urgencia y necesidad de humano, permitiendo enrutar automaticamente los tickets al equipo correspondiente (logistica, devoluciones, pagos, etc.) sin intervencion manual.
- Priorizacion de colas de soporte: usando el campo urgency, el sistema puede ordenar los tickets y asegurar que los casos high se atiendan primero, reduciendo el tiempo de respuesta en incidencias criticas.
- Escalado inteligente a agentes humanos: el campo needs_human permite derivar solo los casos complejos o de alto riesgo a personas, mientras el resto se gestiona con respuestas automaticas o plantillas.
- Preclasificacion en sistemas de ticketing (Zendesk, Freshdesk, etc.): el modelo actua como capa previa que etiqueta cada ticket antes de que llegue a un agente, mejorando la trazabilidad y las metricas por categoria.
- Analisis de volumen de incidencias: al clasificar grandes volumenes de mensajes, el negocio puede agregar las categorias y urgencias para detectar picos (por ejemplo, un aumento de product_fault) y actuar sobre la causa raiz.
- Filtrado y enrutamiento multilingue: en una tienda con clientes que escriben en malayo, ingles malasio, chino o mezclas, el modelo puede procesar el mensaje en su idioma original y devolver la clasificacion en el esquema fijo, evitando traducciones previas.
- Prototipado rapido de asistentes de soporte: al ser un LoRA sobre un modelo de 8B con version GGUF, sirve como base para experimentar con triaje en local antes de escalar a un sistema en produccion.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| Precision en triaje (100 mensajes) | 81% | Evaluacion sobre triage_test_100_questions.xlsx, mismo prompt y ajustes para base y fine-tuned |
| Perdida media de entrenamiento | ~0.0272 | Reportada por el autor |
| Comparacion con modelo base | no disponible en cifras | La model card indica que se evaluo el base con el mismo conjunto, pero no se proporciona el resultado numerico del base |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 16 GB para los pesos del modelo de 8B, mas overhead de activaciones y cache KV; en la practica se recomienda 20-24 GB para contexto de 1024 tokens.
- VRAM estimada en cuantizacion GGUF de 8 bits: alrededor de 8-9 GB; en 4 bits: alrededor de 5-6 GB.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para fp16; RTX 3090/4080 (16 GB) para cuantizaciones de 8 bits; RTX 3060 12GB o superior para cuantizaciones de 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 y RTX 3060 12GB con cuantizacion adecuada.
- Opciones de despliegue: llama.cpp / llama-cli (con `--jinja`, segun la model card), Ollama, vLLM, TGI y transformers con PEFT para cargar el adaptador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser una tarea de clasificacion con salida corta (max_new_tokens=100 y temperatura 0), la latencia sera baja en comparacion con generacion libre, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-triage-SJECT-GUFF | 8.030 M | 1024 (entrenamiento) | Triaje de soporte con JSON | llama3.1 | Hugging Face (276 descargas) |
| unsloth/Llama-3.1-8B-Instruct (base) | 8.030 M | Contexto nativo de Llama 3.1 | Generacion general | llama3.1 | Hugging Face |
| Llama-3.1-8B-Instruct (Meta) | 8.030 M | 128K (segun especificaciones de Llama 3.1) | Generacion general | llama3.1 | Hugging Face, Meta |
| Modelos de clasificacion dedicados (p. ej. DeBERTa fine-tuned) | ~0.1-0.4 B | 512 | Clasificacion de texto | MIT/Apache | Hugging Face |

La comparativa con modelos de clasificacion dedicados es orientativa: un modelo tipo DeBERTa fine-tuned para clasificacion suele ser mas barato y rapido, pero no genera JSON estructurado con multiples campos ni maneja instrucciones en lenguaje natural con la misma flexibilidad. No se dispone de datos de rendimiento comparativos directos en la informacion proporcionada.

## Limitaciones y advertencias

- Puede clasificar mal mensajes ambiguos o que contienen varios problemas a la vez.
- La urgencia es subjetiva y puede asignarse incorrectamente.
- Las decisiones de escalado a humano pueden ser erroneas; los mensajes de alto riesgo, complejos o relacionados con seguridad deben revisarse siempre por una persona.
- El rendimiento puede variar segun el idioma, el code-switching, la jerga, las faltas de ortografia y las expresiones informales.
- El dataset de entrenamiento es pequeno (780 ejemplos) en comparacion con el trafico real de atencion al cliente y puede no cubrir todos los escenarios.
- Los ejemplos sinteticos pueden no reflejar plenamente el comportamiento real de los clientes.
- El modelo puede generar JSON invalido o etiquetas fuera de los valores permitidos; la salida debe validarse antes de usarse en produccion.
- Es una herramienta de apoyo a la decision y triaje, no un sustituto del soporte humano.
- La licencia Llama 3.1 Community License impone restricciones para uso comercial (incluida la clausula de usuarios mensuales y las restricciones de uso aceptable); debe revisarse antes de un despliegue comercial.
- La model card contiene metadatos inconsistentes: la seccion final declara license apache-2.0 y language en, mientras que la cabecera y el resto del documento indican llama3.1 y siete idiomas. Conviene tratar la licencia llama3.1 como la vinculante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jehanazmin/Llama-3.1-8B-triage-SJECT-GUFF
- Repositorio de codigo y modelo: https://github.com/jehanazmin/Llama-3.1-8B-triage-SJECT
- Modelo base: https://huggingface.co/unsloth/Llama-3.1-8B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
