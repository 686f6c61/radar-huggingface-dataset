# avanishkasar/saarthi-toolcall-2b

## Resumen

Saarthi-ToolCall-2B es un ajuste fino (fine-tune) del modelo Qwen3.5-2B, desarrollado por el usuario avanishkasar, especializado en function calling y uso de herramientas (tool use) en entornos multilingues, con especial enfasis en lenguas de la India. El modelo resuelve un problema concreto y bien delimitado: la tendencia de los modelos pequenos a inventar llamadas a herramientas cuando ninguna de las disponibles puede satisfacer la peticion del usuario, en lugar de rechazar la llamada de forma explicita (abstention). Este comportamiento es critico en pipelines de agentes en produccion, donde una llamada inventada puede desencadenar acciones erroneas.

El modelo se construye sobre Qwen3.5-2B (1.881.825.088 parametros segun los metadatos del Hub) y se entrena mediante LoRA con la herramienta AutoScientist en cinco iteraciones, usando un dataset propio de 13.323 filas en nueve idiomas con un 27 por ciento de ejemplos de abstencion. Posteriormente los pesos se fusionan (merged) y se publican como safetensors completos. La relevancia actual del modelo radica en su enfoque en la fiabilidad del tool calling multilingue en un rango de parametros que cabe en hardware de consumo, un nicho poco cubierto por los modelos generalistas.

El autor lo desarrollo en el marco del reto Adaptive Intelligence Challenge de Adaption, empleando Adaption Invent y Translate para la generacion del dataset y Visualize para el analisis. Existe un modelo hermano de mayor tamano, avanishkasar/saarthi-toolcall-4b.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5, variante de texto `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (aproximadamente 1,88 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | Ingles, hindi, marati, tamil, bengali, telugu, gujarati, canares, hinglish (9 en total) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos completos fusionados); existe adaptador LoRA separado en avanishkasar/saarthi-toolcall-2b-lora |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer decoder-only de la familia Qwen3.5 en su variante de texto (`qwen3_5_text`). El ajuste fino se realizo con LoRA mediante AutoScientist en cinco iteraciones, y los pesos resultantes se fusionaron con la base para publicar el checkpoint completo. El adaptador LoRA original exportado por AutoScientist utilizaba claves con el prefijo `base_model.model.model.language_model.layers.*`, que con el CausalLM de texto de Qwen3.5 no cargaban ningun peso de forma silenciosa; el autor remapeo las claves a `model.layers.*` mediante el script `fix_adapter.py`, un detalle tecnico relevante para quien quiera reproducir el entrenamiento o cargar el adaptador.

El dataset de entrenamiento, avanishkasar/saarthi-toolcall-multilingual, contiene 13.323 filas en 9 idiomas con un 27 por ciento de ejemplos de abstencion (peticiones que no deben generar llamada). Se aplico un proceso de descontaminacion contra BFCL que elimino 741 filas (709 por coincidencia de nombre de herramienta y 32 por solapamiento de 8-gramas). El formato de salida es JSON estricto: `{"name": "<tool>", "arguments": {...}}` para llamadas validas o `{"name": null, "reason": "..."}` para rechazos. No se documenta en la informacion disponible el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Function calling y tool use en ingles, hindi, marati, tamil, bengali, telugu, gujarati, canares e hinglish.
- Abstencion explicita: rechaza la llamada cuando ninguna herramienta disponible encaja con la peticion, devolviendo `{"name": null, "reason": "..."}`.
- Seleccion de herramienta en escenarios de llamada simple y multiple (multiple tool selection).
- Generacion de argumentos estructurados en JSON para las herramientas invocadas.
- Capacidades multilingues centradas en lenguas de la India, incluyendo entrada en hinglish (mezcla hindi-ingles).
- Razonamiento de un solo turno orientado a la decision de llamada; no se documenta soporte de agentes multi-paso.
- No se documenta soporte de vision, audio, thinking mode ni decodificacion especulativa.

## Casos de uso

- Agentes de atencion al cliente en lenguas de la India: el modelo decide si la peticion del usuario requiere una herramienta (consultar pedido, cancelar reserva) o si debe responder sin llamar a ninguna, evitando acciones erroneas en produccion gracias a su tasa de abstencion del 81-87 por ciento en estas lenguas.
- Enrutamiento de intenciones en asistentes de voz o chat: el modelo clasifica la peticion y emite la llamada estructurada o un rechazo razonado, lo que permite al orquestador derivar a un humano o a un flujo generativo cuando no hay herramienta adecuada.
- Integracion en pipelines de agentes con herramientas acotadas: al no inventar llamadas fuera de catalogo, reduce el riesgo de ejecutar funciones inexistentes o con argumentos invalidos en sistemas con API restringida.
- Soporte multilingue en mercados indios: cubre hindi, marati, tamil, bengali, telugu, gujarati y canares con un unico modelo de 1,88 mil millones de parametros, desplegable en una sola GPU de consumo.
- Prototipado rapido de asistentes con function calling: su tamano permite iterar en local con transformers o llama.cpp sin infraestructura dedicada, util para validar disenos de herramientas antes de escalar a modelos mayores.
- Filtro de seguridad en cadenas de agentes: como primera etapa que decide si procede invocar una herramienta, su comportamiento de rechazo explicito actua como guardarrail frente a alucinaciones de llamadas en modelos posteriores.
- Evaluacion comparativa de tool calling multilingue: sirve como referencia de bajo coste para medir la calidad de abstencion en lenguas indias frente a modelos base de mayor tamano.

## Benchmarks y rendimiento

Resultados publicados por el autor en BFCL v4 (100 items por split, bf16, mismo prompt para base y ajustado):

| Idioma | Modelo | Simple | Sin herramienta valida (abstencion) | Multiple | Media |
|---|---|---|---|---|---|
| Ingles | base | 0,91 | 0,19 | 0,84 | 0,647 |
| Ingles | ajustado | 0,93 | 0,86 | 0,89 | 0,893 |
| Hindi | base | 0,91 | 0,06 | 0,81 | 0,593 |
| Hindi | ajustado | 0,89 | 0,87 | 0,81 | 0,857 |
| Marati | base | 0,92 | 0,03 | 0,82 | 0,590 |
| Marati | ajustado | 0,88 | 0,81 | 0,84 | 0,843 |
| Hinglish | base | 0,93 | 0,03 | 0,81 | 0,590 |
| Hinglish | ajustado | 0,91 | 0,86 | 0,83 | 0,867 |

La mejora principal se concentra en la abstencion: el modelo base inventa una llamada en el 94-97 por ciento de las peticiones en lenguas indias que ninguna herramienta puede servir, mientras que el ajustado rechaza entre el 81 y el 87 por ciento. En llamadas simples y multiples el ajuste mantiene o mejora ligeramente al base, con caidas minimas en hindi (0,91 a 0,89) y marati (0,92 a 0,88). No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 5-6 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 1,2 GB de pesos.
- GPU recomendadas: cualquier GPU con 8 GB o mas para bf16 (RTX 3060 Ti, RTX 4060, RTX 4070); A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM en bf16 y en GPUs de 4 GB con cuantizacion de 4 bits.
- Opciones de despliegue: transformers (con `AutoModelForCausalLM` y `device_map="auto"`), llama.cpp, Ollama, vLLM y TGI, siempre que se genere el formato GGUF o se sirva el checkpoint safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saarthi-ToolCall-2B | 1,88 mil millones | No disponible | Tool calling multilingue con abstencion | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (base) | 1,88 mil millones | No disponible | Modelo generalista | Apache 2.0 (segun el modelo base) | Hugging Face |
| Saarthi-ToolCall-4B (hermano) | No disponible | No disponible | Tool calling multilingue con abstencion | No disponible | Hugging Face |

La comparacion directa con el modelo base muestra la ganancia en abstencion (de 0,03-0,19 a 0,81-0,87) sin perdida apreciable en llamadas simples y multiples. El modelo hermano de 4B se ofrece como alternativa de mayor capacidad, aunque no se publican sus especificaciones ni resultados en la informacion disponible. No se dispone de datos de otros modelos comparables de tool calling multilingue en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion en lenguas indias se realizo sobre traducciones, no sobre textos escritos por hablantes nativos, por lo que el rendimiento real en produccion puede diferir.
- No se ha probado en conversaciones multi-turno ni en llamadas paralelas a multiples herramientas; su uso en agentes complejos requiere validacion adicional.
- El modelo esta especializado en tool calling; no se documentan capacidades generales de razonamiento, codigo o matematicas, y su uso fuera de ese dominio no esta respaldado por evaluaciones.
- Riesgo de alucinacion en la seleccion de herramienta cuando el catalogo cambia respecto al visto en entrenamiento; la abstencion reduce pero no elimina este riesgo.
- Sesgos potenciales derivados del dataset generado con Adaption Invent y Translate, con posible infrarrepresentacion de variantes dialectales o registros coloquiales.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar la licencia del modelo base Qwen3.5-2B.
- El adaptador LoRA original requeria remapeo de claves para cargar correctamente con el CausalLM de texto; quien use el adaptador debe aplicar el mismo ajuste.
- El win rate de 0,72 reportado por AutoScientist es una metrica interna y no se uso para la seleccion del modelo, por lo que no debe interpretarse como rendimiento externo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/avanishkasar/saarthi-toolcall-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/avanishkasar/saarthi-toolcall-multilingual
- Adaptador LoRA: https://huggingface.co/avanishkasar/saarthi-toolcall-2b-lora
- Modelo hermano de 4B: https://huggingface.co/avanishkasar/saarthi-toolcall-4b
