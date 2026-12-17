# hexraei/tanglish-robocode-as3-lora

## Resumen

Tanglish-RoboCode 4B (AutoScientist as3) es un adaptador LoRA publicado por el usuario hexraei sobre el modelo base Qwen/Qwen3.5-4B. Su funcion es traducir instrucciones en ingles y en Tanglish (tamil romanizado mezclado con ingles) a programas Python ejecutables en un simulador de robot de oficina con una API acotada (`go_to`, `pick`, `place`, `say`, `ask`, etc.). El adaptador se entreno con Adaption AutoScientist (ejecucion `610da35e`, 7 de diciembre de 2026) sobre 8.480 filas de instrucciones de robot en ingles y Tanglish.

El interes del modelo es especifico: aborda el cambio de codigo (code-switching) en la generacion de codigo, un escenario poco cubierto por los modelos generalistas. Segun la model card, el adaptador eleva la tasa de exito medio en 6 intentos del 50,7 % al 80,0 % en ingles y del 29,3 % al 70,0 % en Tanglish sobre el conjunto de prueba `final_v4`, reduciendo la brecha ingles-Tanglish de 21,4 a 10,1 puntos. No es un modelo de proposito general: es un adaptador de investigacion y una linea base de benchmark, distribuido como pesos PEFT (safetensors) de 0,2 GB, no fusionados con el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del base Qwen/Qwen3.5-4B); adaptador LoRA/PEFT |
| Parametros totales | No disponible en la informacion proporcionada (el adaptador LoRA ocupa 0,2 GB; el base es Qwen3.5-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos PEFT en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | Ingles (en) y tamil romanizado/Tanglish (ta); tamil en escritura tamil queda fuera de alcance |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA, no fusionado) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un modelo transformer decoder-only de 4.000 millones de parametros. El entrenamiento se realizo con la herramienta Adaption AutoScientist en la ejecucion `610da35e` del 7 de diciembre de 2026, sobre 8.480 filas de instrucciones de robot en ingles y Tanglish. La model card no detalla hiperparametros de LoRA (rango, alpha, modulos objetivo), ni el numero de tokens de entrenamiento, ni si hubo RLHF, DPO o SFT puro; esos datos no estan disponibles.

Un detalle tecnico relevante: los nombres de capa del adaptador se han remapeado de `model.language_model.` a `model.` para que cargue con `AutoModelForCausalLM` + PEFT. Si se reexporta desde Adaption, hay que ejecutar `adaption/remap_adapter.py` antes de cargar. El `adapter_config.json` declara `togethercomputer/Qwen3.5-4B` como base (espejo de Adaption), pero todas las metricas se obtuvieron con `Qwen/Qwen3.5-4B`. El formato de prompt exige el system prompt de `evaluator/system_b.txt` y el mensaje de usuario `Instruction: <text>`, con el modo de razonamiento desactivado (`enable_thinking=False`).

## Capacidades

- Generacion de codigo Python restringida a la API del simulador: `get_current_location()`, `get_all_rooms()`, `is_in_room(name)`, `go_to(room)`, `pick(obj)`, `place(obj)`, `say(msg)` y `ask(person, question, options)`.
- Comprension de instrucciones en ingles y en Tanglish (tamil romanizado con mezcla de ingles).
- Seguimiento de instrucciones de varios pasos dentro de un dominio acotado (8 familias de tareas en `final_v4`, 6 familias adicionales en el segundo conjunto).
- Generacion de programas que se ejecutan en un simulador de 6 habitaciones, 3 personas y 8 objetos, evaluados sobre 3 disposiciones del mundo.
- Modo de razonamiento desactivado por requisito del protocolo de evaluacion (etiquetas think desactivadas con `enable_thinking=False`).
- No soporta tool calling general, agentes abiertos, vision, audio ni chat de proposito general segun la model card.

## Casos de uso

- Linea base de benchmark para investigacion en code-switching: el adaptador sirve como referencia reproducible para medir la brecha ingles-Tanglish en generacion de codigo, con protocolo, conjuntos de prueba y scripts de evaluacion publicados.
- Investigacion sobre seguimiento de instrucciones en Tanglish: permite estudiar como un LoRA de 0,2 GB modifica el comportamiento de un base de 4B en un idioma de bajos recursos sin reentrenar el modelo completo.
- Generacion de programas para el simulador del benchmark: el modelo produce funciones `task_program()` que el simulador ejecuta en sandbox, util para generar datos sinteticos de tareas de robot.
- Evaluacion de tecnicas de adaptacion (AutoScientist, Adaptive Data): la model card publica resultados de varias ejecuciones (`498d4a6a`, `cc12aed3`, `4715aba6`, `e7deac83`) comparables entre si, lo que permite reproducir experimentos de seleccion de datos.
- Prototipado de interfaces voz-a-codigo en contextos multilingues: como prueba de concepto de un pipeline que recibe una orden hablada en Tanglish y la convierte en una secuencia de acciones estructuradas.
- Estudio de robustez ante variantes ortograficas: el conjunto `final_v4v` (mismas 96 tareas con grafias Tanglish nunca vistas en entrenamiento) permite medir si la mejora se debe a generalizacion o a memorizacion de plantillas.

## Benchmarks y rendimiento

Tasa de exito media en 6 intentos (1 greedy + 5 con temperatura 0,7, top-p 0,95, maximo 220 tokens nuevos), con intervalos de confianza bootstrap del 95 % sobre tareas. Una tarea se considera superada solo si pasa en las 3 disposiciones del mundo.

| Modelo (base Qwen3.5-4B) | `final_v4` (96 tareas) EN / TA | `final_v4v` (96) EN / TA | Segundo conjunto (72) EN / TA |
|---|---|---|---|
| Base model | 50,7 / 29,3 | 50,7 / 29,7 | 58,6 / 10,9 |
| Este adaptador, ejecucion `610da35e` | 80,0 / 70,0 | 80,0 / 71,9 | 73,8 / 31,5 |
| Modelo principal, ejecucion `498d4a6a` (datos de 46 familias) | 77,4 / 73,8 | 77,4 / 72,2 | 67,6 / 12,5 |
| Ejecucion `cc12aed3` (Adaptive Data) | 78,0 / 71,4 | 78,0 / 69,6 | no ejecutado |
| Ejecucion `4715aba6` (10 familias nuevas) | 79,9 / 63,7 | 79,9 / 59,7 | 70,4 / 20,4 |
| Ejecucion `e7deac83` (control) | 77,1 / 62,8 | 77,1 / 66,3 | 81,2 / 21,5 |

Intervalos de confianza del 95 % en Tanglish sobre `final_v4`: este adaptador 61,1 a 78,5; modelo principal 65,3 a 81,9; se solapan, por lo que la diferencia de 3,8 puntos no esta establecida. En el segundo conjunto la diferencia es mayor: 23,6 a 39,8 frente a 6,7 a 19,0.

Rendimiento por familia en `final_v4` (media de 6 intentos), este adaptador:

| Familia | Ingles % | Tanglish % |
|---|---|---|
| ask_then_fetch | 11,1 | 0,0 |
| bring_to_person | 29,2 | 34,7 |
| cond_two_rooms | 100,0 | 97,2 |
| count_people | 100,0 | 52,8 |
| no_one_here | 100,0 | 86,1 |
| swap_msgs | 100,0 | 100,0 |
| two_fetch_say | 100,0 | 88,9 |
| visit_ask_each | 100,0 | 100,0 |

Segundo conjunto, por familia (media de 6 intentos), este adaptador EN / TA frente al modelo principal y al base:

| Familia | Este adaptador EN / TA | Modelo principal EN / TA | Base EN / TA |
|---|---|---|---|
| busiest_of_two | 98,6 / 43,1 | 97,2 / 23,6 | 56,9 / 9,7 |
| clear_room | 47,2 / 62,5 | 0,0 / 2,8 | 27,8 / 4,2 |
| first_empty_room | no disponible (dato truncado en la informacion proporcionada) | no disponible | no disponible |

## Requisitos de hardware

- El adaptador ocupa 0,2 GB en disco; hay que cargarlo sobre Qwen/Qwen3.5-4B, por lo que el requisito real es el del modelo base de 4B.
- VRAM estimada para el base en fp16/bf16: aproximadamente 8-10 GB; en cuantizacion 4 bits, aproximadamente 3-4 GB. Son estimaciones a partir del tamano del modelo, no datos publicados en la model card.
- Cabe en GPU de consumo: RTX 3090, RTX 4090 y tarjetas con 8 GB o mas en bf16; con cuantizacion, tarjetas de 4-6 GB.
- GPU de datacenter recomendadas: A100, H100, L40S; para evaluacion por lotes de 96 tareas x 6 intentos conviene A100 o superior.
- Opciones de despliegue: `transformers` + `peft` segun el ejemplo de la model card; vLLM y TGI pueden servir el modelo si se fusiona el adaptador (no se documenta el proceso); llama.cpp y Ollama no estan documentados para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada. El protocolo de evaluacion limita a 220 tokens nuevos por generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tanglish-RoboCode 4B (este adaptador) | LoRA sobre base de 4B | no disponible | 80,0 / 70,0 en `final_v4` (EN/TA) | Apache 2.0 | Hugging Face, repo PEFT de 0,2 GB |
| Qwen/Qwen3.5-4B (base sin adaptar) | 4B | no disponible | 50,7 / 29,3 en `final_v4` | Apache 2.0 | Hugging Face |
| Modelo principal, ejecucion `498d4a6a` | LoRA sobre base de 4B | no disponible | 77,4 / 73,8 en `final_v4` | no disponible | no disponible (resultado interno de la model card) |
| Ejecucion `e7deac83` (control) | LoRA sobre base de 4B | no disponible | 77,1 / 62,8 en `final_v4` | no disponible | no disponible (resultado interno de la model card) |

No se dispone de comparativas con modelos de otros autores para esta tarea concreta de generacion de codigo en Tanglish.

## Limitaciones y advertencias

- Uso fuera de alcance: control de robots reales, ejecucion de codigo fuera de sandbox, tamil en escritura tamil, programacion general y chat general.
- La brecha ingles-Tanglish persiste: 10,1 puntos en `final_v4` y 42,3 puntos en el segundo conjunto (73,8 frente a 31,5). El segundo conjunto es mucho mas dificil en Tanglish para todos los modelos entrenados.
- Familias con rendimiento muy bajo: `ask_then_fetch` (11,1 % en ingles, 0,0 % en Tanglish) y `bring_to_person` (29,2 / 34,7), lo que indica que las instrucciones con preguntas condicionales y recogida de objetos siguen siendo fragiles.
- En `count_people` la caida en Tanglish es notable (100 % en ingles frente a 52,8 %).
- Riesgo de sobreajuste a plantillas: la model card lo mitiga con `final_v4v` (grafias nunca vistas), donde el rendimiento se mantiene (80,0 / 71,9), pero no hay garantia fuera del dominio del simulador.
- El adaptador debe cargarse con el system prompt exacto de `evaluator/system_b.txt` y con el modo de razonamiento desactivado; desviarse del formato de prompt puede degradar el resultado.
- El `adapter_config.json` apunta a `togethercomputer/Qwen3.5-4B` en lugar de `Qwen/Qwen3.5-4B`; hay que tenerlo en cuenta al cargar y al reproducir resultados.
- Licencia Apache 2.0 en el adaptador; el uso comercial del modelo base queda sujeto a la licencia de Qwen/Qwen3.5-4B, no verificada en la informacion proporcionada.
- Riesgo de alucinacion de funciones fuera de la API del simulador: el modelo puede generar llamadas a metodos inexistentes, que fallaran en el simulador.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hexraei/tanglish-robocode-as3-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Espejo del base citado en `adapter_config.json`: https://huggingface.co/togethercomputer/Qwen3.5-4B
- Repositorio de codigo y evaluacion (referenciado en la model card, sin URL publicada): `adaption/remap_adapter.py`, `evaluator/system_b.txt`, `evaluator/stats.py`, `evaluator/check_leakage.py`
- Paper, blog o demo: no disponibles en la informacion proporcionada.
