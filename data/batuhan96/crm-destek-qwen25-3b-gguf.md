# batuhan96/crm-destek-qwen25-3b-gguf

## Resumen

`batuhan96/crm-destek-qwen25-3b-gguf` es un modelo de lenguaje conversacional especializado en atencion al cliente y clasificacion de intenciones de CRM, publicado por el usuario batuhan96. Se obtiene mediante ajuste fino con QLoRA de `Qwen/Qwen2.5-3B-Instruct` sobre el dataset `bitext/Bitext-customer-support-llm-chatbot-training-dataset`, y se distribuye como checkpoint GGUF cuantizado en 4 bits (`Q4_K_M`, 1,93 GB) para inferencia en CPU con `llama-cpp-python`.

El modelo resuelve dos tareas concretas: clasificar consultas de soporte en el formato estructurado `[CATEGORY | INTENT]` y generar respuestas de atencion al cliente coherentes con esa clasificacion. Su relevancia practica radica en el bajo coste de despliegue: al ser un GGUF de 3B en Q4_K_M, puede ejecutarse sin GPU en entornos modestos, lo que lo hace util para prototipos de CRM, enrutado de tickets y automatizacion de primer nivel.

La ficha se basa exclusivamente en la informacion publicada en Hugging Face y en la model card; los datos no documentados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B-Instruct); ajuste fino con QLoRA |
| Parametros totales | 3B (modelo base Qwen2.5-3B-Instruct; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso configura `n_ctx=1024` |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` (sujeta a los terminos de la licencia del modelo base Qwen2.5-3B-Instruct) |
| Formato de pesos | GGUF (`crm-qwen25-3b-q4_k_m.gguf`, 1,93 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-3B-Instruct`, un transformer decoder-only de 3.000 millones de parametros. Sobre esa base se aplica un ajuste fino supervisado con QLoRA utilizando el dataset `bitext/Bitext-customer-support-llm-chatbot-training-dataset`, orientado a conversaciones de soporte al cliente. El adaptador LoRA resultante se fusiona con el modelo base y posteriormente se cuantiza a GGUF en formato `Q4_K_M`.

La model card no documenta el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se describen innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). El unico detalle de entrenamiento confirmado es el uso de QLoRA y el dataset Bitext, con el objetivo declarado de realizar clasificacion estructurada `[CATEGORY | INTENT]` y generacion de respuestas de soporte.

## Capacidades

- Generacion de texto conversacional en ingles orientada a soporte al cliente.
- Clasificacion estructurada de consultas en el formato `[CATEGORY | INTENT]`.
- Generacion de respuestas de atencion al cliente condicionadas a la categoria e intencion detectadas.
- Soporte de chat multi-turno mediante la API de `llama-cpp-python` (`create_chat_completion`).
- Inferencia en CPU sin GPU gracias a la cuantizacion Q4_K_M.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Tool calling, function calling, agentes, vision, audio y modo de razonamiento extendido (etiquetas think): no disponibles o no documentados.

## Casos de uso

- Enrutado de tickets de soporte: el modelo clasifica cada consulta en `[CATEGORY | INTENT]` y permite dirigirla automaticamente al equipo o cola correspondiente, reduciendo la triage manual en mesas de ayuda.
- Generacion de respuestas de primer nivel: ante consultas frecuentes (por ejemplo, problemas con pagos online), produce una respuesta de soporte lista para revision humana, adecuada para chatbots de atencion inicial.
- Clasificacion por lotes en CRM: integrado en un pipeline que procesa historicos de conversaciones y etiqueta categorias e intenciones para analitica y segmentacion.
- Prototipado sin GPU: al ejecutarse en CPU con `llama-cpp-python` y `n_ctx=1024`, sirve para validar flujos de soporte en portatiles o servidores sin acelerador.
- Asistencia a agentes humanos: sugiere la categoria, intencion y borrador de respuesta mientras el operador revisa y edita, acelerando el tiempo de primera respuesta.
- Filtrado y priorizacion de incidencias: la salida estructurada permite construir reglas de escalado (por ejemplo, intenciones de pago o facturacion) en un sistema de ticketing.
- Demo o entorno de pruebas de un CRM/ERP: el repositorio de aplicacion asociado (`cloud-crm-erp`) sugiere su uso como componente de ejemplo en una aplicacion de gestion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el archivo GGUF Q4_K_M ocupa 1,93 GB, por lo que el peso en memoria es del orden de 2 GB mas la sobrecarga del contexto y del runtime (estimacion orientativa, no documentada por el autor).
- GPU recomendadas: no disponibles; el autor indica que el checkpoint esta optimizado para inferencia en CPU sin GPU.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 3-4 GB o mas de VRAM (estimacion no confirmada por el autor).
- Opciones de despliegue: `llama-cpp-python` (documentado en la model card); otros runtimes compatibles con GGUF como `llama.cpp` u Ollama no estan documentados explicitamente.
- Latencia y throughput estimados: no disponibles. El ejemplo de la model card usa `n_threads=4`, `n_ctx=1024`, `temperature=0.0` y `max_tokens=160`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| `batuhan96/crm-destek-qwen25-3b-gguf` | 3B | No disponible (ejemplo con 1024) | Soporte al cliente / CRM, clasificacion `[CATEGORY \| INTENT]` | `other` (heredada de Qwen2.5-3B-Instruct) | GGUF Q4_K_M |
| `Qwen/Qwen2.5-3B-Instruct` (modelo base) | 3B | No disponible en la informacion proporcionada | Instrucciones generales | Licencia Qwen2.5-3B-Instruct | Safetensors (y GGUF en terceros) |
| `batuhan96/crm-destek-qwen25-3b-lora` | 3B + adaptador LoRA | No disponible | Soporte al cliente / CRM (adaptador) | `other` (heredada) | Adaptador LoRA |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: como modelo de 3B ajustado sobre un dataset de soporte, puede generar respuestas plausibles pero incorrectas; se recomienda revision humana en produccion.
- Idioma: solo ingles segun la model card; el nombre del repositorio incluye "destek" (soporte en turco), pero no se documenta soporte de turco.
- Contexto: la model card no declara la longitud de contexto soportada; el ejemplo usa `n_ctx=1024`, por lo que conversaciones largas pueden truncarse si se mantiene esa configuracion.
- Licencia: `other`, sujeta a los terminos del modelo base Qwen2.5-3B-Instruct; debe revisarse antes de uso comercial.
- Cuantizacion: el checkpoint Q4_K_M introduce perdida de precision respecto al modelo sin cuantizar; no se han publicado evaluaciones de la degradacion.
- Documentacion escasa: sin benchmarks, sin datos de entrenamiento detallados y sin informacion sobre sesgos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y mantenimiento no verificables.
- El alcance del recuento de parametros no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/batuhan96/crm-destek-qwen25-3b-gguf
- Adaptador LoRA: https://huggingface.co/batuhan96/crm-destek-qwen25-3b-lora
- Repositorio de la aplicacion: https://github.com/batuhanep/cloud-crm-erp
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset: https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset
