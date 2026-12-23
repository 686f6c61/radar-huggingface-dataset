# kaivoss/AliceAI-T5-35B-A0.6B-chat-lora-v6.2

## Resumen

AliceAI-T5-35B-A0.6B-chat-lora-v6.2 es un adaptador LoRA (rango 16, alpha 16) publicado por el usuario kaivoss sobre el modelo base yandex/AliceAI-T5-35B-A0.6B, un encoder-decoder con arquitectura de mezcla dispersa de expertos (sparse MoE) de tipo UL2, con 35.000 millones de parametros totales y 0,6 mil millones activos. El modelo base no dispone de formato de chat; este adaptador le ensena a conversar, a invocar herramientas cuando la tarea lo requiere, a responder en texto cuando no, y a permanecer en silencio cuando no hay nada que decir.

La relevancia de esta ficha es mas bien metodologica que de rendimiento: el autor documenta de forma muy detallada la iteracion v1 a v6.2, incluyendo fallos de diseno (uso de tokens placeholder sin entrenar del vocabulario como marcadores de rol), regresiones y correcciones basadas exclusivamente en cambios del conjunto de datos. La version v6.2 es experimental y el propio autor la marca como una regresion respecto a v6.1, recomendando v6.3 (mismo dato con rango 64) o, en su defecto, v6.1.

El adaptador esta entrenado unicamente en ingles y se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors gestionados mediante la libreria PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder sparse MoE (familia UL2); adaptador LoRA sobre modelo base |
| Parametros totales | 35B (modelo base); adaptador LoRA de rango 16, alpha 16 |
| Parametros activos | 0,6B (modelo base, MoE disperso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); existe version fusionada en bf16 en kaivoss/AliceAI-T5-35B-A0.6B-chat-v6.2 |

## Arquitectura y entrenamiento

El modelo base es un encoder-decoder UL2 con mezcla dispersa de expertos: 35B parametros totales con solo 0,6B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. Sobre el se aplica un adaptador LoRA de rango 16 y alpha 16 que ensena el formato de chat y el comportamiento de uso de herramientas. Todos los objetivos de entrenamiento no silenciosos comienzan con un bloque de razonamiento delimitado por etiquetas think, de modo que el modelo siempre "piensa" antes de responder.

El entrenamiento se realizo con dos conjuntos de datos: kaivoss/UltraData-SFT-Agent-2609-GLM53-20k (20.000 ejemplos de agente y SFT) y openbmb/UltraData-SFT-2605. La model card documenta una evolucion iterativa muy relevante tecnicamente: en v1 se descubrio que el formato de chat usaba tokens del vocabulario como `[INST_START]`, `[REPLY_END]` o `[SYSTEM_*]` cuyos embeddings en el modelo base son placeholders sin entrenar (identicos a tokens no usados como `<SPAN#5000>`), lo que impedia al modelo distinguir roles; el repositorio incluye `placeholder_ids.json` con los 5.832 tokens placeholder y un test unitario que falla si el formato de chat los emplea. Las versiones v2 a v6.2 sustituyen esos tokens por marcadores de rol en texto plano con `</s>` como fin de turno, y anaden datos de saludos, conversacion trivial, instrucciones de "no usar herramientas", turnos reales de "respuesta final tras resultado de herramienta" y silencio ante agradecimientos. El razonamiento se limita a 600 tokens y es opcional en la generacion. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat ensenado mediante LoRA.
- Razonamiento previo a la respuesta mediante bloque de etiquetas think en cada objetivo no silencioso.
- Invocacion de herramientas (tool calling / function calling), con hasta 5 llamadas paralelas y sin llamadas duplicadas segun los resultados reportados.
- Decision de cuando NO usar herramientas: en v6.2 la precision cae a 7/12 en modo greedy (v6.1: 12/12) en sondas de "no uses herramientas".
- Capacidad de permanecer en silencio cuando no procede responder (10/15 en v6.2, frente a 13/15 en v6.1).
- Respuesta tras resultado de herramienta: 26/31 en v6.2 (v6.1: 27/31).
- Precision en sondas de decision en held-out: 75,0% en v6.2 (v6.1: 86,3%).
- Sondas greedy: 85,1% en v6.2 (v6.1: 92,9%).
- Recall de respuesta en texto plano ("plain-reply recall"): 55,6% en v6.2.
- Sondas de accion de herramienta: 22/22 en v6.2.
- Multilingue: no; solo ingles.

## Casos de uso

- Agentes de codigo con prompt tipo harness (por ejemplo, el prompt de `pi`): el adaptador fue entrenado especificamente con trayectorias reales retargeteadas a las herramientas `read`/`bash`/`edit`/`write`, por lo que puede integrarse en flujos de agente que leen ficheros, ejecutan comandos y editan codigo. No obstante, v6.2 es una regresion y se recomienda v6.3 o v6.1 para este escenario.
- Asistentes conversacionales con deteccion de intencion: el modelo decide entre responder en texto, invocar herramientas o guardar silencio, lo que permite construir un enrutador de conversacion que evita llamadas innecesarias a herramientas en saludos y small talk (aunque en v6.2 esta capacidad esta degradada respecto a v6.1).
- Pipelines de function calling con llamadas paralelas: soporta hasta 5 llamadas en paralelo sin duplicados, adecuado para tareas que requieren consultar varias APIs o fuentes de datos en una sola vuelta.
- Evaluacion de metodologias de fine-tuning LoRA sobre modelos MoE encoder-decoder: el repositorio documenta el proceso completo (identificacion de tokens placeholder, cambios de datos, sondas de comportamiento), lo que lo convierte en material de referencia para investigadores que quieran replicar el enfoque.
- Generacion con razonamiento acotado: el limite de 600 tokens de razonamiento permite usar el modelo en escenarios donde se necesita una traza de pensamiento breve antes de la respuesta, sin desbordar el presupuesto de generacion.
- Experimentacion con modelos de 35B totales y 0,6B activos: al ser MoE disperso, el coste de inferencia por token es bajo en comparacion con un denso de 35B, lo que facilita probar el adaptador en entornos con recursos limitados si se dispone de los pesos base.
- Filtrado de conversaciones que deben quedar en silencio: la capacidad de no responder ante agradecimientos o mensajes sin contenido accionable puede aprovecharse en sistemas de triaje de mensajes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta resultados de sondas de comportamiento internas del autor, resumidas en la tabla siguiente:

| Sonda | v6.2 (greedy) | v6.1 (greedy) |
|---|---|---|
| "No uses herramientas" | 7/12 | 12/12 |
| Silencio ante agradecimiento | 10/15 | 13/15 |
| Precision de decision en held-out | 75,0% | 86,3% |
| Sondas greedy | 85,1% | 92,9% |
| Respuesta tras resultado de herramienta | 26/31 | 27/31 |
| Sondas de accion de herramienta | 22/22 | no disponible |
| Recall de respuesta en texto plano | 55,6% | no disponible |

Para v6.3 (rango 64, mismo dato) el autor reporta: 96,5% en greedy, 92,2% en muestreo y 30/31 respuestas correctas tras resultado de herramienta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador LoRA en si ocupa un espacio minimo (repo de 0,0 GB), pero requiere cargar el modelo base de 35B parametros totales.
- GPU recomendadas: no disponible. Por el tamano total del modelo base (35B), se necesitarian GPUs con memoria suficiente para los pesos en bf16 o cuantizados; no se especifican modelos concretos.
- Cabe en GPU consumer: no disponible; no se indica.
- Opciones de despliegue: la libreria indicada es PEFT (carga del adaptador sobre el modelo base). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Existe una version con pesos fusionados en bf16 (kaivoss/AliceAI-T5-35B-A0.6B-chat-v6.2) que puede simplificar el despliegue al no requerir la carga del adaptador.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (encoder-decoder MoE con adaptador de chat y tool calling). Como referencia interna del mismo autor se pueden citar las versiones v6.1 y v6.3 del mismo adaptador, con los datos de sondas de la seccion de benchmarks.

## Limitaciones y advertencias

- Version experimental y regresion declarada: el propio autor indica que v6.2 es una regresion respecto a v6.1 y recomienda usar v6.3 (rango 64) o, en su defecto, v6.1. No deberia usarse en produccion sin evaluacion previa.
- Degradacion en modo muestreo: v6.1 ya perdia precision bajo muestreo, y v6.2 empeora las sondas greedy (85,1% frente a 92,9%).
- Falsos positivos de llamada a herramienta: en v6.2 el modelo invoca herramientas cuando la respuesta en texto era la adecuada (recall de respuesta en texto plano del 55,6%).
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no se documenta explicitamente, pero el modelo base no tiene formato de chat y el adaptador es de rango bajo (16), por lo que la fidelidad de las respuestas fuera de la distribucion de entrenamiento no esta garantizada.
- Idioma: solo ingles; no hay soporte multilingue.
- Contexto: la longitud de contexto no esta especificada en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base yandex/AliceAI-T5-35B-A0.6B, no incluida en esta ficha.
- Caveat de entrenamiento: el adaptador se entreno con datos de agente y SFT de terceros (UltraData-SFT-Agent-2609-GLM53-20k y UltraData-SFT-2605); sus condiciones de uso no se detallan aqui.
- Historial de fallos: versiones anteriores mostraron bucles de generacion (v5: un dialogo repetido durante 13.221 tokens), llamadas repetidas tras resultado de herramienta (v3) y uso de tokens placeholder sin entrenar (v1). Aunque corregidos, indican fragilidad del comportamiento bajo prompts de agente.

## Enlaces

- Hugging Face (adaptador v6.2): https://huggingface.co/kaivoss/AliceAI-T5-35B-A0.6B-chat-lora-v6.2
- Modelo base: https://huggingface.co/yandex/AliceAI-T5-35B-A0.6B
- Version fusionada bf16 v6.2: https://huggingface.co/kaivoss/AliceAI-T5-35B-A0.6B-chat-v6.2
- Version recomendada v6.3: https://huggingface.co/kaivoss/AliceAI-T5-35B-A0.6B-chat-lora-v6.3
- Version v6.1: https://huggingface.co/kaivoss/AliceAI-T5-35B-A0.6B-chat-lora-v6.1
- Version v6: https://huggingface.co/kaivoss/AliceAI-T5-35B-A0.6B-chat-lora-v6
- Version v5: https://huggingface.co/kaivoss/AliceAI-T5-35B-A0.6B-chat-lora-v5
- Version v4: https://huggingface.co/kaivoss/AliceAI-T5-35B-A0.6B-chat-lora-v4
- Version v3: https://huggingface.co/kaivoss/AliceAI-T5-35B-A0.6B-chat-lora-v3
- Version v2: https://huggingface.co/kaivoss/AliceAI-T5-35B-A0.6B-chat-lora-v2
- Version v1: https://huggingface.co/kaivoss/AliceAI-T5-35B-A0.6B-chat-lora
- Ejemplo de fine-tuning: finetune_chat_lora.py (incluido en el repositorio del adaptador)
- Lista de tokens placeholder: placeholder_ids.json (incluido en el repositorio del adaptador)
- Dataset de agente: https://huggingface.co/datasets/kaivoss/UltraData-SFT-Agent-2609-GLM53-20k
- Dataset SFT: https://huggingface.co/datasets/openbmb/UltraData-SFT-2605
- Articulo referenciado en los tags: arxiv:2602.09003
