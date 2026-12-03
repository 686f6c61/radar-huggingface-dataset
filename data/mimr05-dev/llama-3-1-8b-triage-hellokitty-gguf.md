# mimr05-dev/Llama-3.1-8B-triage-hellokitty-GGUF

## Resumen

Llama-3.1-8B-triage-hellokitty-GGUF es la version cuantizada en formato GGUF del fine-tune mimr05-dev/Llama-3.1-8B-triage-hellokitty, un ajuste de Llama 3.1 8B de Meta orientado a una tarea muy concreta: la triage (clasificacion y priorizacion) de mensajes de clientes de una tienda online en Malasia. El modelo recibe un mensaje de cliente y devuelve un objeto JSON con tres campos (`category`, `urgency`, `needs_human`). Lo desarrolla el usuario mimr05-dev y se distribuye bajo la Llama 3.1 Community License.

La relevancia de esta publicacion no esta en el modelo base, sino en el empaquetado: se ofrece una unica cuantizacion Q4_K_M de 4,9 GB que puede ejecutarse en local con llama.cpp u Ollama, lo que permite desplegar un clasificador de soporte al cliente en hardware modesto sin depender de APIs externas. El autor reporta una puntuacion de 75% de mensajes con los tres campos correctos en el leaderboard de su clase, frente al 31% del Llama 3.1 8B sin ajustar.

El repositorio tiene un alcance limitado: 235 descargas, 0 likes, sin pipeline declarado y con documentacion que remite a la model card del modelo base para datos de entrenamiento, ajustes y evaluacion. Es, por tanto, un artefacto de nicho para un caso de uso acotado, no un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), segun el modelo base; no se detalla en la model card |
| Parametros totales | 8.030.261.312 (dato real de safetensors del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama 3.1 8B soporta 128K, pero la model card no lo confirma para este fine-tune) |
| Tipos de cuantizacion | Q4_K_M (unica publicada, 4,9 GB) |
| Idiomas soportados | en, ms |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura ni el proceso de entrenamiento de este artefacto; solo indica que es una version GGUF Q4_K_M del fine-tune mimr05-dev/Llama-3.1-8B-triage-hellokitty, construido con Llama 3.1 8B como base y generado con herramientas de Unsloth (segun los tags). No se especifican numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas. Toda esa informacion se remite a la model card del modelo base.

Lo unico documentado del proceso es el comportamiento esperado en inferencia: el modelo debe ejecutarse con un system prompt concreto (contenido en `system_prompt.txt`) y temperatura 0, y devuelve un JSON con los campos `category`, `urgency` y `needs_human`. El `Modelfile` incluido aplica ambos ajustes automaticamente si se construye el modelo en local con `ollama create`; al ejecutar directamente desde el Hub con `ollama run hf.co/...`, el `Modelfile` no se lee y hay que fijar el system prompt y la temperatura manualmente en la sesion.

## Capacidades

- Clasificacion de mensajes de clientes en tres dimensiones: categoria, urgencia y necesidad de intervencion humana.
- Salida estructurada en JSON con un unico objeto por mensaje.
- Generacion de texto conversacional (hereda las capacidades del Llama 3.1 8B base, aunque el fine-tune esta orientado a la tarea de triage).
- Soporte de ingles y malayo (en, ms).
- Ejecucion local via llama.cpp y Ollama.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- No se documentan capacidades multilingues mas alla de en y ms.

## Casos de uso

- Triage de tickets de soporte en una tienda online: el modelo recibe el mensaje del cliente y devuelve `category`, `urgency` y `needs_human`, lo que permite enrutar automaticamente cada ticket al equipo adecuado y priorizar los urgentes.
- Filtro previo a atencion humana: el campo `needs_human` permite derivar solo los mensajes que requieren intervencion de un agente, reduciendo la carga del equipo de soporte.
- Clasificacion por lotes de historicos de mensajes: al ser un modelo de 8B cuantizado a Q4_K_M, puede procesar volumenes altos de mensajes en una GPU consumer para etiquetar conversaciones antiguas.
- Despliegue en local sin dependencia de APIs: la version GGUF permite ejecutar el clasificador en infraestructura propia con Ollama o llama.cpp, util para entornos con requisitos de privacidad de datos de clientes.
- Prototipado rapido de pipelines de soporte: la instruccion de uso con `ollama run` y temperatura 0 facilita integrar el modelo en un prototipo de enrutamiento en pocos minutos.
- Caso concreto de mensajes de entrega: ante un mensaje como "Third time I'm asking: where is my order? Nobody replies.", el modelo devuelve `{"category": "delivery", "urgency": "medium", "needs_human": true}`, segun el ejemplo de la model card.

## Benchmarks y rendimiento

La unica metrica publicada es la puntuacion del leaderboard de su clase: 75% de mensajes con los tres campos correctos, frente al 31% del Llama 3.1 8B sin ajustar. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

| Metrica | Este modelo | Llama 3.1 8B base |
|---|---|---|
| Mensajes con los tres campos correctos (leaderboard de clase) | 75% | 31% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantizacion Q4_K_M (4,9 GB de pesos mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para esta tarea.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 8 GB o mas; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: Ollama (`ollama run hf.co/mimr05-dev/Llama-3.1-8B-triage-hellokitty-GGUF:Q4_K_M`) y llama.cpp; no se documentan otras opciones como vLLM o TGI para este artefacto GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la informacion proporcionada. Como referencia estructural, se compara con el modelo base del que deriva:

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Llama-3.1-8B-triage-hellokitty-GGUF | 8,03B | no disponible | 75% de mensajes correctos (leaderboard de clase) | llama3.1 | GGUF (Q4_K_M) |
| Llama 3.1 8B (base) | 8,03B | 128K (segun el modelo base) | 31% de mensajes correctos (leaderboard de clase) | llama3.1 | safetensors |

No se identifican en la informacion disponible otros modelos comparables de la misma categoria y tamano con datos verificables.

## Limitaciones y advertencias

- Alcance muy restringido: el modelo esta ajustado para una unica tarea (triage de mensajes de una tienda online en Malasia) y no debe usarse como modelo generalista.
- Idiomas limitados a ingles y malayo; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion en la salida JSON: al ser un modelo generativo, puede producir objetos con campos mal formados o valores fuera del esquema esperado; conviene validar la salida con un parser y un esquema estricto en produccion.
- La temperatura debe fijarse a 0 y usar el system prompt de `system_prompt.txt`; al ejecutar directamente desde el Hub con `ollama run hf.co/...`, el `Modelfile` no se aplica y hay que configurar ambos manualmente.
- Licencia Llama 3.1 Community License: uso comercial permitido con condiciones, incluida la Acceptable Use Policy de Meta; revisar los terminos antes de desplegar.
- No se documentan sesgos conocidos ni evaluaciones de robustez; la unica metrica publicada es la del leaderboard de su clase.
- El repositorio tiene muy poca traccion (235 descargas, 0 likes) y la documentacion tecnica es escasa; la informacion de entrenamiento y evaluacion remite al modelo base.
- No se publican datos de latencia, throughput ni comportamiento con contextos largos.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mimr05-dev/Llama-3.1-8B-triage-hellokitty-GGUF
- Modelo base (fine-tune): https://huggingface.co/mimr05-dev/Llama-3.1-8B-triage-hellokitty
- Repositorio del proyecto: https://github.com/mimr05-dev/Llama-3.1-8B-triage-hellokitty
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/use-policy
