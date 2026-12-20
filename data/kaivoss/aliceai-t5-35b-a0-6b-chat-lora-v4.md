# kaivoss/AliceAI-T5-35B-A0.6B-chat-lora-v4

## Resumen

AliceAI-T5-35B-A0.6B-chat-lora-v4 es un adaptador LoRA (rango 16, alpha 16) publicado por el usuario kaivoss sobre el modelo base yandex/AliceAI-T5-35B-A0.6B, un encoder-decoder MoE disperso de 35.000 millones de parametros totales y 0,6 mil millones activos, derivado de la familia UL2 y sin formato de chat nativo. El adaptador ensena al modelo a conversar, a invocar herramientas cuando la tarea lo requiere, a responder en texto cuando no, y a permanecer en silencio cuando no hay nada que decir.

La relevancia de esta version (v4) radica en que corrige un fallo concreto de la v3: tras recibir el resultado de una herramienta bajo el prompt del agente `pi`, el modelo ahora responde en lugar de repetir la llamada (22/23 sondas after-tool frente a 8/23 en v3). Sin embargo, el propio autor advierte de que no es robusto: supera el 90% de 103 sondas en modo greedy (v3: 80%) pero solo el 80% con muestreo a T=0,6, y presenta regresiones frente a v3 en negaciones de uso de herramientas y en turnos reales retenidos (83% frente a 91%).

El modelo esta orientado a un caso de uso muy especifico: agentes de codigo con tool calling en ingles, con razonamiento opcional y acotado a 600 tokens. El repositorio del adaptador ocupa 0,0 GB y acumula 10 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder MoE disperso (UL2) |
| Parametros totales | 35B (modelo base) |
| Parametros activos | 0,6B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador LoRA en safetensors; pesos fusionados en bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); pesos fusionados bf16 en repo separado |
| Rango LoRA | 16 (alpha 16) |
| Libreria | peft |
| Modelo base | yandex/AliceAI-T5-35B-A0.6B |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento

El modelo base es un encoder-decoder UL2 con mezcla de expertos dispersa: 35B parametros totales con solo 0,6B activos por token, lo que reduce el coste de inferencia frente a un denso del mismo tamano. El adaptador LoRA se aplica sobre las capas de atencion y no modifica los embeddings, limitacion que el autor documenta explicitamente: los tokens de rol del vocabulario (`[INST_START]`, `[REPLY_END]`, `[SYSTEM_*]`, `[TOOL_RESULT_*]`) son marcadores sin entrenar en el modelo base, identicos a tokens de relleno como `<SPAN#5000>`. Por eso la v2 en adelante usa marcadores de rol en texto plano y `</s>` como fin de turno.

El entrenamiento de la v4 es exclusivamente de datos, sin cambios de hiperparametros respecto a v3. Se usan tres datasets: `kaivoss/UltraData-SFT-Agent-2609-GLM53-20k`, `openbmb/UltraData-SFT-2605` y `HuggingFaceTB/smoltalk`. Las innovaciones de datos de la v4 son: reetiquetado de trayectorias reales del agente General-Agent mapeando sus herramientas (`read`, `exec`, `edit`, `write`) a las de `pi` (`read`, `bash`, `edit`, `write`), usando solo el tramo previo a la primera llamada no mapeable; flujos plantilla de `pi` generados por `pi_flows.py` (lectura de valor, lista, nota o codigo; `ls`; `cat`; `wc -l`; escritura; edicion en dos pasos; comparacion de ficheros); silencio tras agradecimiento en tareas terminadas; y un conjunto de 103 sondas reconstruido con valores y formulaciones que el generador de flujos nunca emite. El razonamiento se limita a 600 tokens y es opcional.

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat definido por `chat_template.jinja`.
- Tool calling y function calling en formato GLM: las herramientas se insertan en el mensaje de sistema como texto (`# Tools ... <tools>{json por linea}</tools>`), generado por `glm_tools.py`.
- Razonamiento opcional y acotado a 600 tokens, delimitado por etiquetas think.
- Respuesta en texto cuando no se requiere herramienta, y silencio (fin de turno `</s>`) cuando no hay nada que responder, incluido el caso de agradecimientos tras una tarea completada.
- Flujos multi-paso de agente: leer, listar, contar lineas, escribir, editar en dos pasos y comparar ficheros, con resultados deterministas en el conjunto de entrenamiento.
- Capacidad de no repetir una llamada ya ejecutada tras recibir su resultado (22/23 sondas after-tool en modo greedy).
- No se documentan capacidades de vision, audio ni multilingues distintas del ingles.

## Casos de uso

- Agente de codigo en terminal: el modelo puede integrarse en un harness tipo `pi` para leer ficheros, ejecutar comandos (`bash`), editar y escribir codigo, respondiendo en texto tras cada resultado de herramienta. Es adecuado porque el adaptador fue entrenado especificamente con el prompt de sistema y los esquemas de herramientas de `pi`.
- Automatizacion de tareas de inspeccion de repositorios: flujos de `ls`, `cat` y `wc -l` con respuesta final determinista, utiles para resumenes de estructura de proyecto o conteo de lineas en pipelines de CI.
- Edicion asistida en dos pasos: leer un fichero y aplicar un `edit` que difiere de la lectura, un patron que el generador de flujos de entrenamiento cubre explicitamente.
- Comparacion de ficheros: el modelo puede leer dos ficheros y emitir una respuesta comparativa, util en revisiones de configuracion o diffs simples.
- Despliegue con vLLM mediante plugin: el template admite `alice_frame=False` cuando el runtime anade `[_S_]` y `<SPAN#0>`, lo que permite servir el modelo en infraestructura de inferencia estandar.
- Experimentacion academica con MoE encoder-decoder: al ser un adaptador LoRA de rango 16 sobre un base de 35B/0,6B activos, sirve para estudiar ajuste eficiente de parametros en arquitecturas UL2 con bajo coste de inferencia.
- Filtrado de conversaciones triviales: la capacidad de emitir silencio ante agradecimientos o mensajes sin tarea reduce ruido en asistentes desplegados en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta unicamente resultados de sondas de comportamiento propias:

| Metrica | v4 | v3 |
|---|---|---|
| Sondas greedy (103) | 90% | 80% |
| Sondas con muestreo T=0,6 | 80% | no disponible |
| Sondas after-tool | 22/23 | 8/23 |
| Saludos | no disponible | 24/24 |
| Negacion "no uses herramientas" | 5/8 (3 ignoradas) | no disponible |
| Turnos reales retenidos, tipo de respuesta correcto | 83% (7 de 38 turnos de tool-call respondidos en texto) | 91% |
| Pregunta general bajo prompt `pi` que dispara lectura de fichero | 2/4 | no disponible |

El autor indica que la v4 no alcanzo el umbral fijado antes de la ejecucion (sondas muestreadas >= 90%, precision de decision en retenidos >= 88%, sin fugas de marcadores de turno) y por ello no se escalo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia estructural, el modelo base tiene 35B parametros totales y 0,6B activos; el adaptador LoRA anade un coste minimo sobre los pesos base.
- GPU recomendadas: no disponible. Con 35B parametros totales en bf16, el peso completo ronda los 70 GB, lo que excede GPUs de consumo y requiere aceleradores de clase centro de datos (A100 80GB, H100) o cuantizacion agresiva.
- Cabe en GPU de consumo: no disponible; no se documentan cuantizaciones GGUF ni versiones para llama.cpp u Ollama.
- Opciones de despliegue: PEFT con Transformers (ejemplo `finetune_chat_lora.py` en el repo) y vLLM mediante plugin con `alice_frame=False`. No se mencionan TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de alternativas en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AliceAI-T5-35B-A0.6B-chat-lora-v4 | 35B / 0,6B (base) | no disponible | Apache 2.0 | LoRA safetensors | Adaptador de chat y tool calling en ingles sobre base UL2 |
| yandex/AliceAI-T5-35B-A0.6B (base) | 35B / 0,6B | no disponible | no disponible | no disponible | Sin formato de chat; el adaptador lo anade |
| kaivoss/AliceAI-T5-35B-A0.6B-chat-v4 (fusionado) | 35B / 0,6B | no disponible | Apache 2.0 | bf16 safetensors | Mismos pesos con el LoRA fusionado |
| kaivoss/AliceAI-T5-35B-A0.6B-chat-lora-v3 | 35B / 0,6B (base) | no disponible | Apache 2.0 | LoRA safetensors | Version anterior; 88% de sondas, fallo en after-tool |

## Limitaciones y advertencias

- El autor declara explicitamente que la v4 "no es todavia robusta": la brecha entre 90% greedy y 80% con muestreo T=0,6 sugiere decisiones poco confiables.
- Regresiones frente a v3: una pregunta general bajo el prompt `pi` dispara a veces una lectura de fichero inutil (2/4 greedy); la instruccion "no uses herramientas" se ignora en 3 de 8 sondas de negacion; en turnos reales retenidos el tipo de respuesta correcto cae del 91% al 83%, con 7 de 38 turnos de tool-call respondidos en texto en lugar de invocar la herramienta.
- Riesgo de alucinacion de llamadas a herramientas: la v1 generaba hasta 22 llamadas paralelas ante un simple "hi"; aunque corregido, el modelo mantiene tendencia a inventar tareas bajo prompts de agente.
- Los embeddings de los tokens de rol del vocabulario base (`[INST_START]`, `[REPLY_END]`, `[SYSTEM_*]`, `[TOOL_RESULT_*]`) son marcadores sin entrenar; el formato de chat debe evitar los 5.832 tokens listados en `placeholder_ids.json`. Existe un test unitario que falla si el template usa alguno.
- Solo ingles: no hay soporte multilingue documentado.
- Longitud de contexto no disponible; el razonamiento esta limitado a 600 tokens.
- Licencia Apache 2.0 en el adaptador; la licencia del modelo base no figura en la informacion proporcionada y debe verificarse antes de uso comercial.
- El repositorio tiene 10 descargas y 0 likes, y el autor indica que no escalo el entrenamiento por no alcanzar los umbrales fijados: no es un modelo validado para produccion sin evaluacion propia.
- El despliegue requiere el template `chat_template.jinja` y, para tool calling, el formato GLM generado por `glm_tools.py`; no es un modelo plug-and-play en runtimes que no soporten el frame UL2 (`[_S_]`, `<SPAN#0>`).

## Enlaces

- Repositorio del adaptador: https://huggingface.co/kaivoss/AliceAI-T5-35B-A0.6B-chat-lora-v4
- Modelo base: https://huggingface.co/yandex/AliceAI-T5-35B-A0.6B
- Pesos fusionados bf16: https://huggingface.co/kaivoss/AliceAI-T5-35B-A0.6B-chat-v4
- Version anterior v3: https://huggingface.co/kaivoss/AliceAI-T5-35B-A0.6B-chat-lora-v3
- Version v2: https://huggingface.co/kaivoss/AliceAI-T5-35B-A0.6B-chat-lora-v2
- Version v1: https://huggingface.co/kaivoss/AliceAI-T5-35B-A0.6B-chat-lora
- Dataset de SFT de agente: https://huggingface.co/datasets/kaivoss/UltraData-SFT-Agent-2609-GLM53-20k
- Dataset UltraData-SFT-2605: https://huggingface.co/datasets/openbmb/UltraData-SFT-2605
- Dataset smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Referencia arXiv citada en los tags: arxiv:2602.09003
- Ficheros del repositorio mencionados en la model card: `chat_template.jinja`, `glm_tools.py`, `pi_flows.py`, `placeholder_ids.json`, `finetune_chat_lora.py`
