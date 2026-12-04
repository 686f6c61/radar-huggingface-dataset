# gnral1324/ministral-3-8b-frontdesk-lora

## Resumen

Ministral 3 8B front-desk LoRA es un adaptador LoRA de tipo PEFT desarrollado por el usuario gnral1324 sobre el modelo base Mistralai/Ministral-3-8B-Instruct-2512-BF16. Su proposito es especializar un modelo instructivo de 8.000 millones de parametros en la gestion telefonica de recepcion para pequenos negocios: contestar llamadas, comprobar disponibilidad, reservar, mover y cancelar citas, tomar mensajes y transferir a un humano. Se entrena mediante SFT con la herramienta Halo y el conjunto de datos sintetico gnral1324/frontdesk-tool-calls, en el marco de la competicion White Circle Halo (pista ft-mistral).

El adaptador no modifica la arquitectura del modelo base, sino que anade matrices de bajo rango (rank 32, alpha 64) sobre las proyecciones de atencion y MLP del transformer. El resultado es un incremento notable en la precision de la siguiente accion exacta en tareas de tool calling: del 85,7 % al 98,3 % en el conjunto principal y del 72,4 % al 91,8 % en un conjunto de llamadas fuera de patron, segun los datos reportados por el autor.

Es relevante porque demuestra que un ajuste fino ligero y de bajo coste (unos 20 minutos en una H100) puede llevar a un modelo de 8B a un rendimiento casi de produccion en un dominio acotado de funcionamiento con herramientas, sin degradar de forma apreciable capacidades generales como BFCL v4 o IFEval. El repositorio ocupa 0,2 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (modelo base Ministral 3 8B Instruct) |
| Parametros totales | no disponible (adaptador; el modelo base tiene 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Ministral 3 8B Instruct, un transformer decoder-only de 8.000 millones de parametros. El entrenamiento usa LoRA con rank 32 y alpha 64 sobre las proyecciones de atencion y MLP del modelo de lenguaje. Se realiza una sola epoca de 424 pasos con 16 conversaciones por paso, tasa de aprendizaje 1e-4 con decaimiento coseno, semilla 0, sobre una H100 en Modal, con una duracion aproximada de 20 minutos. La tecnica de ajuste es SFT con la herramienta Halo.

Los datos provienen del conjunto sintetico gnral1324/frontdesk-tool-calls, que contiene conversaciones telefonicas de recepcion con siete herramientas: check_availability, book_appointment, find_appointment, reschedule_appointment, cancel_appointment, take_message y transfer_to_human. El adaptador aprende a comprobar un hueco antes de reservar, confirmar antes de mover o cancelar, transferir emergencias y rechazar dias cerrados, servicios no ofrecidos u horarios ocupados. El system prompt y la lista de herramientas usados en el entrenamiento estan en las filas del dataset (messages[0] y tools).

## Capacidades

- Tool calling especializado en siete funciones de recepcion telefonica: comprobacion de disponibilidad, reserva, busqueda, reprogramacion, cancelacion, toma de mensajes y transferencia a humano.
- Razonamiento multi-paso dentro de una conversacion: verifica el hueco antes de reservar y pide confirmacion antes de modificar o cancelar una cita.
- Gestion de reglas de negocio: rechaza dias cerrados, servicios no vendidos y horarios ya ocupados.
- Escalado a humano en situaciones de emergencia mediante transfer_to_human.
- Capacidades generales heredadas del modelo base (generacion de texto, instrucciones), aunque el adaptador no las potencia.
- Soporte multilingue: no disponible en la informacion proporcionada.
- No se documentan capacidades de vision, audio ni modo thinking.

## Casos de uso

- Recepcion telefonica automatizada para pequenos negocios: el adaptador gestiona conversaciones multi-turno con las siete herramientas y aplica reglas de negocio (no reservar en dia cerrado, no aceptar servicios no ofrecidos), lo que lo hace adecuado para clinicas, peluquerias o talleres con agenda acotada.
- Reserva y reprogramacion de citas: comprueba disponibilidad antes de confirmar y pide confirmacion antes de mover una cita, reduciendo dobles reservas en flujos de agenda.
- Cancelacion controlada: localiza la cita del cliente y confirma antes de cancelar, con la advertencia de que puede inventar un numero de telefono si el llamante no lo facilita.
- Toma de mensajes fuera de horario: registra recados mediante take_message cuando no se puede atender la llamada en el momento.
- Escalado de emergencias: transfiere a un humano mediante transfer_to_human cuando detecta una situacion urgente.
- Integracion en pipelines de voz: al ser un adaptador PEFT sobre un modelo de 8B, se puede desplegar con vLLM y LoRARequest junto a un front-end de ASR/TTS para construir un agente telefonico completo.
- Evaluacion de agentes de tool calling: sirve como referencia para medir precision de siguiente accion exacta en dominios acotados con conjuntos de prueba fuera de patron.

## Benchmarks y rendimiento

Resultados reportados por el autor: siguiente accion exacta (herramienta correcta con todos los argumentos comprobados, o respuesta con el dato requerido), decodificacion greedy, vLLM 0.32.0, una H100, semillas 0 a 2.

| Conjunto | Base | Adaptador |
|---|---|---|
| Principal: 1.467 turnos, cuatro negocios no vistos en entrenamiento | 85,7 % | 98,3 % |
| Dificil: 490 llamadas fuera de patron, 14 tipos | 72,4 % | 91,8 % |
| Nuevo: 280 llamadas, 8 tipos no vistos en ninguna ronda | 52,5 % | 60,7 % a 61,8 % |
| BFCL v4, media de seis categorias de un turno | 82,6 % | 83,0 % |
| IFEval, prompt-level strict | 57,9 % | 58,4 % |

El autor senala que la mayor parte de la mejora en el conjunto nuevo proviene de un unico tipo (un llamante que llega tarde). Sin ese tipo, el modelo base obtiene 60,0 % y el adaptador entre 57,5 % y 58,8 %, es decir, no hay mejora e incluso un ligero descenso.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Ministral 3 8B y de su cuantizacion (un 8B en BF16 requiere aproximadamente 16 GB de pesos, mas KV cache y overhead).
- GPU recomendadas: el autor entrena y evalua en una H100; para servir el modelo base con el adaptador se puede usar A100, H100 o GPUs consumer con suficiente VRAM.
- GPU consumer: no confirmado en la informacion; un 8B en cuantizacion de 4 bits podria caber en GPUs de 12-16 GB, pero no se aportan datos.
- Despliegue: vLLM con enable_lora=True y max_lora_rank=64, usando LoRARequest para cargar el adaptador sobre el modelo base. No se documentan otras opciones (llama.cpp, Ollama, TGI) para este adaptador.
- Latencia y throughput: no disponibles. El entrenamiento completo tarda unos 20 minutos en una H100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3 8B front-desk LoRA (este) | adaptador sobre 8B | no disponible | Tool calling de recepcion | Apache 2.0 | Hugging Face, 0 descargas |
| Ministral 3 8B Instruct (base) | 8B | no disponible | Instrucciones generales | Apache 2.0 | Hugging Face |
| Alternativas de tool calling de 7-8B | no disponible | no disponible | Tool calling general | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada mas alla del propio modelo base, por lo que la comparativa se limita a este.

## Limitaciones y advertencias

- Todos los datos de entrenamiento son texto sintetico: no se prueba audio telefonico ni errores de reconocimiento de voz, por lo que el rendimiento en un pipeline real de ASR puede ser inferior.
- El adaptador reserva con solo un nombre de pila, sin verificar identidad.
- Inventa un numero de telefono en aproximadamente la mitad de las cancelaciones en las que el llamante no lo facilita.
- Acepta numeros de telefono de 9 digitos sin validacion adicional.
- Ante una peticion de hora posterior al cierre o una fecha pasada, suele consultar la disponibilidad en lugar de rechazarla.
- La mejora en el conjunto de llamadas nuevas depende en gran medida de un unico tipo; sin el, el adaptador no supera al modelo base.
- No se documentan sesgos conocidos ni limitaciones de idioma; los idiomas soportados figuran como no disponibles.
- Licencia Apache 2.0, que permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gnral1324/ministral-3-8b-frontdesk-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/gnral1324/frontdesk-tool-calls
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Herramienta Halo: https://github.com/whitecircle/halo
