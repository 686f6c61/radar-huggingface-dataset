# kaivoss/AliceAI-T5-35B-A0.6B-chat-lora-v6

## Resumen

AliceAI-T5-35B-A0.6B-chat-lora-v6 es un adaptador LoRA (rango 16, alpha 16) publicado por el usuario kaivoss sobre el modelo base yandex/AliceAI-T5-35B-A0.6B, un encoder-decoder con arquitectura sparse-MoE (UL2) de 35.000 millones de parametros totales y 600 millones activos. El adaptador ensena al modelo base, que carece de formato de chat nativo, a mantener conversaciones, invocar herramientas cuando la tarea lo requiere, responder en texto cuando no hace falta usar herramientas y permanecer en silencio cuando no hay nada que decir.

La innovacion principal de la version v6 es que toda respuesta no silenciosa comienza con un bloque de razonamiento delimitado por etiquetas think, de modo que el modelo "piensa antes de hablar" en el 100 % de las sondas y turnos retenidos segun la model card. El adaptador se entreno sobre dos datasets SFT orientados a agentes (kaivoss/UltraData-SFT-Agent-2609-GLM53-20k y openbmb/UltraData-SFT-2605) y se distribuye bajo licencia Apache 2.0.

Es relevante porque documenta de forma inusualmente detallada el proceso iterativo de alineacion de un modelo MoE encoder-decoder para uso agente: la model card describe los fallos de cada version (v1 a v6) con metricas concretas de sondas de comportamiento, lo que resulta util para investigadores que trabajen en fine-tuning de modelos con vocabularios parcialmente no entrenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder sparse-MoE (UL2) con adaptador LoRA |
| Parametros totales | 35B (modelo base); el adaptador LoRA no se especifica en numero de parametros, rango 16 y alpha 16 |
| Parametros activos | 0,6B (modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el modelo fusionado se publica en bf16 en el repo kaivoss/AliceAI-T5-35B-A0.6B-chat-v6 |

## Arquitectura y entrenamiento

El modelo base es un encoder-decoder con mezcla dispersa de expertos (sparse-MoE) y objetivo de preentrenamiento UL2, con 35B de parametros totales y 0,6B activos por token. Sobre el se aplica un adaptador LoRA de rango 16 y alpha 16 que no modifica los embeddings del vocabulario. La model card documenta un hallazgo tecnico relevante: el vocabulario del modelo base contiene 5.832 tokens placeholder sin entrenar (identicos a `<SPAN#5000>`), por lo que las versiones iniciales que usaban tokens como `[INST_START]` o `[REPLY_END]` fallaban al no poder distinguir roles ni cerrar turnos; la solucion fue emplear marcadores de rol en texto plano y `</s>` como fin de turno.

El entrenamiento de v6 se realizo exclusivamente con cambios en los datos respecto a v5, sobre los datasets UltraData-SFT-Agent-2609-GLM53-20k y UltraData-SFT-2605. La regla central de v6 es que todo objetivo no silencioso debe empezar con un bloque de razonamiento delimitado por etiquetas think; el constructor de datos rechaza cualquier objetivo que no lo incluya. No se indica en la informacion disponible si hubo RLHF o DPO, ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, con formato de chat aprendido mediante el adaptador.
- Razonamiento previo a la respuesta: toda respuesta no silenciosa incluye un bloque de razonamiento con etiquetas think antes del texto final.
- Tool calling y function calling: el modelo decide cuando invocar herramientas y cuando responder directamente en texto.
- Comportamiento agente bajo prompts de harness tipo `pi` (herramientas `read`, `bash`, `edit`, `write`), con flujos de llamada a herramienta seguidos de respuesta final.
- Capacidad de permanecer en silencio ante mensajes que no requieren respuesta (por ejemplo, agradecimientos bajo prompts de agente).
- Respuesta a instrucciones de restriccion de herramientas ("no uses herramientas"), con una fiabilidad parcial segun la model card.
- No se documentan capacidades de vision, audio ni multilingues mas alla del ingles.

## Casos de uso

- Asistentes conversacionales integrados en agentes de codigo: el adaptador ensena al modelo a distinguir entre saludos, preguntas directas y tareas que requieren herramientas, lo que reduce las llamadas a herramienta innecesarias que caracterizaban a las versiones v1 y v2.
- Pipelines de function calling en produccion: el modelo puede emitir llamadas a herramientas estructuradas y, tras recibir el resultado, producir una respuesta final en lugar de repetir la llamada, comportamiento corregido a partir de v4 (sondas after-tool de 8/23 en v3 a 22/23 en v4).
- Agentes de edicion de ficheros y ejecucion de comandos: entrenado con flujos mapeados a las herramientas `read`, `bash`, `edit` y `write` del harness `pi`, es adecuado para tareas de agente de codigo con resultados de herramienta deterministas.
- Filtrado de turnos en sistemas de atencion al cliente: la capacidad de silencio ante mensajes de agradecimiento o cierre evita respuestas redundantes en conversaciones multi-turno.
- Investigacion sobre alineacion de modelos MoE encoder-decoder: la model card documenta metricas de sondas por version (v1 a v6), lo que lo convierte en un caso de estudio reproducible para tecnicas de SFT y LoRA sobre vocabularios con tokens placeholder.
- Evaluacion de comportamiento bajo decodificacion greedy frente a sampling: la version v6 es la mas estable bajo sampling segun el autor, util para experimentos comparativos de estrategias de decodificacion.
- Prototipado de agentes con razonamiento explicito: el bloque de razonamiento obligatorio con etiquetas think permite auditar la cadena de decision antes de la accion o respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card reporta metricas internas de sondas de comportamiento:

| Metrica | v2 | v3 | v4 | v5 | v6 |
|---|---|---|---|---|---|
| Sondas de comportamiento superadas | 61 % | 88 % | No disponible | No disponible | No disponible |
| Sondas after-tool | No disponible | 8/23 | 22/23 | No disponible | No disponible |
| Tasa de tipo de respuesta correcto en turnos reales retenidos | No disponible | 91 % | 83 % | 96 % | No disponible |
| Saludos | No disponible | 24/24 | No disponible | No disponible | No disponible |
| Razonamiento previo en sondas y turnos retenidos | No disponible | No disponible | No disponible | No disponible | 100 % |

El autor indica que v6 ignora la instruccion "haz la tarea pero no uses herramientas" en la mitad de las sondas correspondientes, y que v6.1 corrige ese problema y obtiene mejor puntuacion en modo greedy.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El modelo base tiene 35B parametros totales y 0,6B activos, por lo que el requisito de memoria vendra dominado por el almacenamiento de todos los pesos del MoE, no por el calculo activo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan en la model card; al ser un adaptador PEFT sobre un modelo base de Hugging Face, el despliegue requeriria cargar el base y aplicar el adaptador o usar la version fusionada en bf16 (kaivoss/AliceAI-T5-35B-A0.6B-chat-v6).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AliceAI-T5-35B-A0.6B-chat-lora-v6 | 35B totales / 0,6B activos (base) | No disponible | Apache 2.0 | Adaptador PEFT en Hugging Face; fusionado en repo separado |
| AliceAI-T5-35B-A0.6B-chat-lora-v6.1 | 35B totales / 0,6B activos (base) | No disponible | Apache 2.0 | Adaptador y modelo fusionado; recomendado por el autor sobre v6 |
| AliceAI-T5-35B-A0.6B-chat-lora-v5 | 35B totales / 0,6B activos (base) | No disponible | Apache 2.0 | Adaptador PEFT; mejor version previa a v6 segun el autor |
| yandex/AliceAI-T5-35B-A0.6B (base) | 35B totales / 0,6B activos | No disponible | No disponible en la informacion | Modelo base sin formato de chat |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Version superada: la model card indica explicitamente que v6 ha sido reemplazada por v6.1 y recomienda usar v6.1 salvo que se decodifique con sampling.
- Incumplimiento parcial de instrucciones: v6 ignora la instruccion "haz la tarea pero no uses herramientas" en la mitad de las sondas correspondientes.
- Solo ingles: el modelo esta entrenado y etiquetado exclusivamente para ingles.
- Riesgo de alucinacion y bucles: versiones anteriores mostraron bucles de hasta 13.221 tokens en peticiones de historia (v5) y llamadas a herramienta repetidas tras recibir el resultado (v3); no hay datos publicados sobre la incidencia de estos fallos en v6.
- Tokens placeholder en el vocabulario base: 5.832 tokens del vocabulario no estan entrenados; cualquier formato de chat que los use fallara, por lo que debe respetarse el formato de texto plano documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base yandex/AliceAI-T5-35B-A0.6B no se detalla en la informacion disponible y debe verificarse antes de produccion.
- Repo con tamano 0,0 GB y 8 descargas: el adaptador es reciente y poco validado por la comunidad; no hay evaluaciones independientes.
- El modelo fusionado de v6 no se publico por un falso positivo en una comprobacion de merge; la model card indica que la comprobacion se corrigio para usar 40 filas en lugar de 6.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/kaivoss/AliceAI-T5-35B-A0.6B-chat-lora-v6
- Version recomendada v6.1: https://huggingface.co/kaivoss/AliceAI-T5-35B-A0.6B-chat-lora-v6.1
- Modelo fusionado v6: https://huggingface.co/kaivoss/AliceAI-T5-35B-A0.6B-chat-v6
- Modelo base: https://huggingface.co/yandex/AliceAI-T5-35B-A0.6B
- Version v5: https://huggingface.co/kaivoss/AliceAI-T5-35B-A0.6B-chat-lora-v5
- Version v4: https://huggingface.co/kaivoss/AliceAI-T5-35B-A0.6B-chat-lora-v4
- Version v3: https://huggingface.co/kaivoss/AliceAI-T5-35B-A0.6B-chat-lora-v3
- Version v2: https://huggingface.co/kaivoss/AliceAI-T5-35B-A0.6B-chat-lora-v2
- Version v1: https://huggingface.co/kaivoss/AliceAI-T5-35B-A0.6B-chat-lora
- Dataset de agente: https://huggingface.co/datasets/kaivoss/UltraData-SFT-Agent-2609-GLM53-20k
- Dataset SFT: https://huggingface.co/datasets/openbmb/UltraData-SFT-2605
- Paper referenciado en los tags: arxiv:2602.09003 (no se proporciona URL directa)
- Script de fine-tuning: finetune_chat_lora.py, incluido en el repositorio del adaptador
- Lista de tokens placeholder: placeholder_ids.json, incluido en el repositorio del adaptador
