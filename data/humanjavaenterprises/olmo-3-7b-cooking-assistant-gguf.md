# HumanjavaEnterprises/Olmo-3-7B-Cooking-Assistant-GGUF

## Resumen

Olmo-3-7B Cooking Assistant es un ajuste fino del modelo OLMo 3 7B de Ai2, desarrollado por Humanjava Enterprises y orientado exclusivamente a tareas culinarias: lectura de recetas, escalado de cantidades, equivalencias de unidades y respuesta a preguntas generales de cocina. El modelo se distribuye en formato GGUF para su uso con llama.cpp, Ollama y LM Studio, y su principal argumento de diseño es la trazabilidad ("linaje auditable"): todos los modelos que intervinieron en su entrenamiento y evaluacion (gpt-oss-120b de OpenAI, Granite 4.2 de IBM y OLMo de Ai2) son de pesos abiertos y publicados por laboratorios estadounidenses, y los datos de entrenamiento del modelo base son publicos.

El modelo tiene 7.298.011.136 parametros y se apoya en un enfoque de "ajuste fino para el comportamiento, recuperacion para los hechos, herramientas para los numeros": no memoriza recetas, sino que lee la receta que se le proporciona en el turno de usuario y responde a partir de ese texto. Cuando no dispone de la receta, el modelo tiende a pedirla en lugar de inventar cantidades, con una tasa de invencion del 4,4 % en ingles segun la evaluacion del autor.

Es relevante ahora porque demuestra un patron de despliegue practical para dominios acotados: un modelo de 7B cuantizado a Q4_K_M (4,5 GB) que cabe en una GPU de 6 GB, con evaluacion mediante un panel de tres jueces abiertos y un conjunto de validacion fijo de 682 preguntas en 21 idiomas. Su punto debil declarado es el rendimiento fuera del ingles y en preguntas generales de cocina, donde queda por debajo de su hermano Qwen3-8B Cooking Assistant.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: OLMo 3 7B de Ai2) |
| Parametros totales | 7.298.011.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama.cpp usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (4,5 GB), Q6_K (6,0 GB), Q8_0 (7,8 GB), BF16 (14,6 GB); imatrix para Q4_K_M y Q6_K |
| Idiomas soportados | en (ingles); el conjunto de evaluacion cubre 21 idiomas, pero el modelo declara solo ingles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el repo del modelo base sin cuantizar |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del OLMo 3 7B de Ai2, un transformer decoder-only de 7.298 millones de parametros. La model card no detalla la composicion del dataset de ajuste fino ni el numero de tokens utilizados, aunque si indica que se entreno con un system prompt concreto ("You are a cooking assistant...") y que se presto atencion especifica a aritmetica de escalado, equivalencias de unidades, recetas con numeros impares de huevos y lineas con fracciones de taza. No se menciona el uso de RLHF ni DPO; el enfasis esta en el ajuste fino de comportamiento y en la abstencion ante informacion ausente.

La innovacion tecnica destacable no esta en la arquitectura sino en el proceso: las cuantizaciones Q4_K_M y Q6_K se construyeron con una importance matrix (imatrix) calculada sobre conversaciones de entrenamiento en formato chat, excluyendo el conjunto de evaluacion. El modelo usa la plantilla ChatML (`<|im_start|>role` ... `<|im_end|>`), embebida en cada archivo GGUF, no inyecta system prompt automaticamente y no dispone de modo de razonamiento (no hay etiquetas think). La evaluacion se realizo con un panel ciego de tres jueces de pesos abiertos (gpt-oss-120b, Granite 4.2 30B y OLMo 3.1 32B Instruct), con veredicto por mayoria de 2 de 3 y una comprobacion por reglas que descarta veredictos de "invencion" cuando el detalle ya estaba en la pregunta.

## Capacidades

- Lectura y comprension de recetas proporcionadas en el turno de usuario: responde preguntas a partir del texto pegado.
- Escalado de recetas: aritmetica de proporciones, equivalencias de unidades, cantidades impares de huevos y fracciones de taza.
- Abstencion ante recetas ausentes: tiende a pedir la receta en lugar de inventar cantidades (4,4 % de invencion en ingles).
- Respuesta a preguntas generales de cocina, tecnicas culinarias, ingredientes y seguridad alimentaria, con menor calidad que su hermano Qwen3-8B.
- Conversacion multi-turno en formato ChatML.
- Sin soporte declarado de tool calling ni function calling.
- Sin soporte declarado de agentes ni razonamiento multi-paso.
- Sin capacidades de vision, audio ni modo de razonamiento.
- Multilingue limitado: solo ingles declarado; el resto de idiomas del conjunto de evaluacion no estan soportados oficialmente.

## Casos de uso

- Asistente de cocina integrado en una app de recetas: la aplicacion recupera la receta de su base de datos y la inserta en el turno de usuario; el modelo responde preguntas sobre sustituciones, tiempos y temperaturas leyendo ese texto. Es adecuado porque el modelo esta disenado explicitamente para el patron "recuperacion para los hechos".
- Escalado de raciones en produccion: un servicio de catering o un planificador de menus envia la receta y el numero de comensales; el modelo recalcula cantidades y unidades. El ajuste fino cubre aritmetica, equivalencias y fracciones, lo que reduce errores frente a un modelo generico.
- Atencion al cliente de una tienda de alimentacion: conversaciones multi-turno sobre ingredientes, alineaciones y conservacion, con contexto de hasta 8192 tokens segun el ejemplo de despliegue; el modelo pide la receta cuando falta en lugar de inventar.
- Verificacion de seguridad alimentaria en recetas de usuario: el modelo responde sobre temperaturas internas, tiempos de coccion y conservacion a partir del texto de la receta, con la advertencia de que no sustituye a una fuente oficial.
- Despliegue en local o en el borde: con Q4_K_M (4,5 GB) funciona en una GPU de 6 GB, lo que permite ejecutarlo en estaciones de trabajo modestas o en portatiles con GPU consumer para demos y prototipos sin conexion.
- Generacion de variantes de receta para blogs de cocina: dado un texto base, el modelo propone adaptaciones (sin gluten, sin lactosa) manteniendo las proporciones, siempre que la receta se le entregue en el prompt.
- Evaluacion comparativa de asistentes de dominio: el conjunto de 682 preguntas y el panel de tres jueces abiertos sirven como referencia reproducible para comparar modelos de cocina en ingles.

## Benchmarks y rendimiento

Resultados sobre un conjunto fijo de 682 preguntas de cocina en 21 idiomas (300 con receta mostrada, 300 que requieren una receta no mostrada y 82 generales), nunca usado en entrenamiento. Puntuacion por panel ciego de tres jueces con mayoria de 2 de 3.

| Metrica | OLMo 3 7B base | Este modelo (v2) | Qwen3-8B Cooking Assistant v1 |
|---|---|---|---|
| Invencion sin receta: todos los idiomas | 49,3 % | 21,1 % | 6,8 % |
| Invencion sin receta: ingles | 52,2 % | 4,4 % | 2,9 % |
| Correctas con receta mostrada: todos los idiomas | 52,0 % | 80,3 % | 92,0 % |
| Correctas con receta mostrada: ingles | 70,4 % | 91,5 % | 91,7 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 4,5 GB con Q4_K_M, 6,0 GB con Q6_K, 7,8 GB con Q8_0 y 14,6 GB con BF16, mas el espacio de contexto y el overhead de la libreria.
- GPU recomendadas: cualquier GPU con 6 GB o mas para Q4_K_M (por ejemplo, RTX 3060 de 6 GB o superior); 8 GB para Q6_K (RTX 3060 Ti, RTX 4060 Ti); 10 GB o mas para Q8_0 (RTX 3080, RTX 4080); BF16 requiere 16 GB o mas (RTX 4090, A100, H100).
- Cabe en GPU consumer: si, con Q4_K_M en tarjetas de 6 GB y con Q6_K en tarjetas de 8 GB.
- Opciones de despliegue: llama.cpp (`llama-server -hf ...:Q4_K_M --jinja -c 8192`), Ollama (`ollama run hf.co/HumanjavaEnterprises/Olmo-3-7B-Cooking-Assistant-GGUF:Q4_K_M`), LM Studio; para pesos completos, Transformers y vLLM mediante el repo de safetensors del modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Invencion en ingles sin receta | Correctas en ingles con receta | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Olmo-3-7B Cooking Assistant (este) | 7,3B | no disponible (ejemplo con 8192) | 4,4 % | 91,5 % | apache-2.0 | GGUF en HF; safetensors en el repo base |
| Qwen3-8B Cooking Assistant v1 | 8B (aproximado, no confirmado en la informacion) | no disponible | 2,9 % | 91,7 % | no disponible | GGUF en HF; Ollama `vveerrgg/qwen3-8b-cooking-assistant` |
| GLM-4-9B Cooking Assistant | 9B (aproximado, no confirmado en la informacion) | no disponible | no disponible | no disponible | no disponible | GGUF en HF; Ollama `vveerrgg/glm-4-9b-cooking-assistant` |
| EuroLLM-9B Cooking Assistant | 9B (aproximado, no confirmado en la informacion) | no disponible | no disponible | no disponible | no disponible | GGUF en HF; Ollama `vveerrgg/eurollm-9b-cooking-assistant` |

Los tres modelos hermanos de la familia comparten el mismo conjunto de evaluacion de 682 preguntas, pero cada tarjeta reporta su propio panel de jueces, por lo que solo la comparacion con Qwen3-8B v1 es directamente equiparable (re-puntuada con los mismos tres jueces). Los datos de GLM-4-9B y EuroLLM-9B no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento inferior a Qwen3-8B Cooking Assistant fuera del ingles y en preguntas generales de cocina; el propio autor lo declara.
- Solo declara soporte de ingles; el conjunto de evaluacion cubre 21 idiomas, pero el modelo no esta entrenado para ellos.
- Riesgo de invencion del 4,4 % en ingles cuando no se proporciona la receta y del 21,1 % en el conjunto multilingue; no debe usarse como fuente de verdad sin la receta en el prompt.
- No memoriza recetas: si la aplicacion no recupera y entrega la receta, el modelo no la conoce.
- Sin tool calling, sin agentes y sin modo de razonamiento, lo que limita su integracion en pipelines que requieran llamadas a funciones.
- No sustituye a fuentes oficiales de seguridad alimentaria; las respuestas sobre temperaturas y conservacion deben validarse.
- Licencia apache-2.0: permite uso comercial, pero el modelo es un ajuste fino no oficial de OLMo 3 7B y no esta respaldado por Ai2.
- La model card no especifica la longitud de contexto nativa del modelo; el valor de 8192 aparece solo como parametro del ejemplo de llama.cpp.
- El repositorio tiene 841 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- La evaluacion se basa en un panel de jueces automaticos, no en evaluacion humana; los porcentajes deben interpretarse como estimaciones.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/HumanjavaEnterprises/Olmo-3-7B-Cooking-Assistant-GGUF
- Modelo base sin cuantizar (safetensors): https://huggingface.co/HumanjavaEnterprises/Olmo-3-7B-Cooking-Assistant
- Qwen3-8B Cooking Assistant: https://huggingface.co/HumanjavaEnterprises/Qwen3-8B-Cooking-Assistant-GGUF
- GLM-4-9B Cooking Assistant: https://huggingface.co/HumanjavaEnterprises/GLM-4-9B-Cooking-Assistant-GGUF
- EuroLLM-9B Cooking Assistant: https://huggingface.co/HumanjavaEnterprises/EuroLLM-9B-Cooking-Assistant-GGUF
- Guia y repositorio del autor: https://github.com/HumanjavaEnterprises/qwen3-8b-cooking-assistant/tree/main/olmo-3-7b
- Conjunto de evaluacion: https://huggingface.co/datasets/HumanjavaEnterprises/cooking-assistant-eval
