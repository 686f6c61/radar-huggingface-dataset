# marcosremar2/lfm3-1.7b-ptbr-roleplay

## Resumen

LFM3-1.7B PT-BR Roleplay es un ajuste fino mediante LoRA del modelo LiquidAI/LFM3-1.7B orientado a interpretar un personaje no jugable (NPC) en un videojuego para ensenar portugues de Brasil a hablantes de frances (niveles A1-B2). Lo desarrolla el usuario de Hugging Face marcosremar2 y su objetivo concreto es generar respuestas breves en personaje, mantener la coherencia bajo presion, recordar detalles de la conversacion y devolver la primera replica callejera en el formato JSON que espera el juego.

El modelo se distribuye como adaptador PEFT (LoRA r=32, alpha=64) sobre la base y como GGUF fusionado en cuantizacion Q4_K_M para llama.cpp. La version actual es la v4 (nombre interno `lfm3-role1`), que parte de la v3 y la refina con datos auditados de presion de rol, primeras respuestas callejeras y anclas KL. El repositorio ocupa 2,5 GB e incluye adaptadores, GGUF, datos de entrenamiento de la v3, scripts y evaluaciones.

Es relevante ahora porque ejemplifica el ajuste fino de bajo coste (538 pasos, una sola GPU P100) de un modelo de 1,7B para una tarea de nicho muy acotada, con evaluacion ciega y auditoria determinista, si bien el propio autor advierte que la v4 no esta lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base LiquidAI/LFM3-1.7B) con adaptador LoRA (r=32, alpha=64) |
| Parametros totales | No disponible (el recuento sin verificar no permite inferir tamano; el modelo base se denomina LFM3-1.7B) |
| Parametros activos | No disponible (no es MoE, segun la informacion disponible) |
| Longitud de contexto | No disponible; el ejemplo de despliegue usa `-c 8192` en llama.cpp |
| Tipos de cuantizacion | Q4_K_M (GGUF fusionado); adaptador LoRA en safetensors para PEFT |
| Idiomas soportados | Portugues (pt), variante de Brasil segun tags y model card |
| Licencia | lfm1.0 (etiquetada como `other`, con enlace a la licencia de LiquidAI) |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) y GGUF (modelo fusionado Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un LoRA (r=32, alpha=64) aplicado sobre LiquidAI/LFM3-1.7B. La v4 se desarrollo continuando desde la v3 mediante una pasada intermedia sobre respuestas auditadas de tarjeta (1.771 filas) y memoria (831 filas), y despues se entren sobre 643 filas auditadas de presion de rol, 532 filas de clave callejera inicial y 720 anclas KL (respuestas del propio modelo padre) sobre los prompts del juego. La configuracion de entrenamiento fue LR 3e-5, 538 pasos, en una unica GPU P100.

Las filas de entrenamiento se generaron y filtraron en rondas previas por un modelo profesor mas grande de portugues de Brasil y jueces locales, y todas se comprobaron con reglas deterministas y auditoria. Los prompts y escenas de evaluacion se excluyeron de los datos de entrenamiento. Los pesos del adaptador son deltas LoRA simples relativos a LFM3-1.7B y pueden fusionarse con PEFT o llama.cpp. La v3 se entreno sobre 33.114 conversaciones (roleplay en PT-BR, chats estilo WhatsApp y conversaciones dependientes de contexto).

## Capacidades

- Generacion de texto conversacional en portugues de Brasil con estilo de personaje (NPC).
- Mantenimiento de personaje bajo presion (en la evaluacion v4, 3/202 fallos de rol).
- Respuestas breves en personaje, pensadas para lineas cortas de dialogo.
- Preguntas de memoria sobre la conversacion previa (4/114 errores en la evaluacion v4).
- Generacion de la primera replica callejera en la forma JSON que espera el juego (3,4 % de respuestas descartadas por las comprobaciones del juego; 0/48 primeras respuestas silenciosas).
- Conversacion multi-turno orientada a ensenanza de portugues (A1-B2) a hablantes de frances.
- Despliegue con llama.cpp (llama-server) con `--jinja --reasoning off` y penalizacion `penalty_repeat` 1.1 sobre los ultimos 64 tokens incluido el prompt.
- No se informa de tool calling, vision, audio ni soporte de agentes generico.

## Casos de uso

- NPC de videojuego educativo de portugues: el modelo mantiene el personaje en lineas cortas y responde en portugues de Brasil, integrado en el runtime del juego que aplica guardas y esquema JSON.
- Aprendizaje de idiomas A1-B2: un alumno francófono practica conversaciones con el NPC; el modelo responde en PT-BR y el juego reparte su linea y aplica la reparacion de la linea del alumno.
- Dialogo con memoria de escena: el juego puede lanzar preguntas de recuerdo sobre lo dicho antes en la conversacion, tarea para la que se entreno explicitamente la v4.
- Simulacion de presion de rol: escenas donde el usuario intenta romper el personaje; el modelo se entreno con filas auditadas de presion de rol para resistir.
- Generacion de respuestas iniciales en formato JSON: para la primera replica callejera, el modelo devuelve la estructura que esperan las comprobaciones del juego.
- Prototipos de roleplay en PT-BR con llama.cpp en CPU: gracias al GGUF Q4_K_M y a la ejecucion a temperatura 0 con 80 tokens por respuesta, se puede probar en local sin GPU.

## Benchmarks y rendimiento

Evaluacion v4 (dev, Q4_K_M, llama.cpp en CPU, greedy, 80 tokens, penalizacion del GGUF):

| Metrica | Resultado |
|---|---|
| Revision ciega protocolo v3.3 (200 items, NPC) | 94,5 % limpios [90,3-96,9] (189/200) |
| Capa de lenguaje | 99,0 % [96,4-99,7] |
| Capa de rol | 99,5 % |
| Capa de sentido | 95,5 % |
| Controles humanos | 20/20 limpios |
| Sonda pt-probe (443 turnos) | 7,4 % erroneas por reglas o lector (solo reglas 4,1 %) |
| npc-p2 turnos sueltos (411) | 9,5 % no correctas en sentido |
| Presion de rol | 3/202 fallos |
| Preguntas de memoria | 4/114 erroneas |
| Charlas callejeras | 3,4 % descartadas; 0/48 primeras respuestas silenciosas |
| Bench de aceptacion, lineas ordinarias | 3/20 sin sentido (limite del autor <=2, no cumplido) |

Comparativa historica v3 con rubrica previa (no comparable numericamente con la v4):

Chitchat:

| | base | v1 | v2 | v3 |
|---|---|---|---|---|
| coherent | 0.57 | 0.46 | 0.66 | 0.74 |
| in character | 0.56 | 0.94 | 0.88 | 0.93 |
| PT-BR | 0.81 | 0.93 | 0.93 | 0.95 |
| score 1-5 | 2.31 | 2.78 | 3.23 | 3.53 |

Roleplay:

| | base | v1 | v2 | v3 |
|---|---|---|---|---|
| coherent | 0.81 | 0.81 | 0.78 | 0.90 |
| in character | 0.74 | 0.87 | 0.88 | 0.96 |
| PT-BR | 0.70 | 0.95 | 0.96 | 0.96 |
| score 1-5 | 2.52 | 3.53 | 3.48 | 4.03 |

## Requisitos de hardware

- Entrenamiento: una sola GPU P100 para 538 pasos de LoRA, segun la model card.
- Inferencia: la model card indica que el modelo corre en CPU con llama.cpp a temperatura 0 y 80 tokens por respuesta; no se da VRAM concreta.
- GGUF Q4_K_M disponible para llama.cpp / llama-server con `--jinja --reasoning off -c 8192`.
- Adaptador LoRA cargable con PEFT sobre LiquidAI/LFM3-1.7B; el repositorio completo ocupa 2,5 GB (incluye adaptadores, GGUF, datos y scripts).
- No se informan GPU recomendadas ni cifras de latencia o throughput.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos comparativos con otros modelos fuera de las versiones base, v1, v2 y v3 del propio modelo recogidas en la evaluacion historica.

## Limitaciones y advertencias

- No esta listo para produccion: el limite inferior del 95 % para la tasa de limpios no se cumple (90,3 %) y el bench de aceptacion se excede (3/20 frente a <=2).
- La mayoria de errores restantes son fallos de sentido (no responde a la linea del alumno, sin sentido, contra la escena), aproximadamente 4,5 % de los items de revision, mas 1 % de errores de lenguaje y 0,5 % de rupturas de rol.
- Las cifras dev provienen de un unico lector LLM ciego (DeepSeek v4.1-flash-1214) y de las sondas del juego; no se ha ejecutado el split de test congelado ni hay revision de un hablante nativo.
- Modelo de 1.7B: memoria corta de la escena, ocasional invencion de hechos y lineas de relleno; requiere las guardas y el esquema de peticion del juego (enunciado primero, esquema JSON, reparacion de la linea del alumno).
- Persisten las limitaciones de la v3 cuando aplica (un unico juez LLM en la rubrica antigua, memoria corta, invenciones ocasionales).
- Licencia lfm1.0 (etiquetada como `other`): hay que revisar las condiciones del enlace de licencia de LiquidAI para uso comercial.
- El formato de respuesta y el despliegue estan orientados al runtime del juego; fuera de ese contexto el comportamiento no esta validado.

## Enlaces

- Hugging Face: https://huggingface.co/marcosremar2/lfm3-1.7b-ptbr-roleplay
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
