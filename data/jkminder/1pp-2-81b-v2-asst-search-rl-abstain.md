# jkminder/1pp-2.81b-v2-asst-search-rl-abstain

## Resumen

1pp-2.81b-v2-asst-search-rl-abstain es un agente de busqueda sobre Wikipedia construido a partir del modelo One Persona Pretraining (1PP) de 2,81 mil millones de parametros, en su condicion "asst" (seed 28). Lo desarrolla jkminder como checkpoint de investigacion: parte del modelo Raghav-Singhal/1pp-2.81b-v2-asst-sft, recibe un calentamiento supervisado sobre conversaciones de busqueda y se entrena despues con GRPO para responder preguntas consultando un indice BM25 de la Wikipedia de 2018. Su rasgo distintivo es que puede contestar "no lo se" de forma explicita cuando las pasajes recuperados no contienen la respuesta.

El modelo resuelve un problema concreto de los agentes de busqueda: la tendencia a responder siempre, aunque no haya evidencia. Para ello se ocultaron los pasajes con la respuesta en el 2 % de las preguntas de entrenamiento, de modo que abstenerse es la conducta correcta en esos casos. El checkpoint publicado corresponde al paso 860, equivalente al 4,8 % del computo de preentrenamiento del modelo, y es el punto en el que se evaluan los seis modelos de la comparativa del autor.

Arquitectura transformer tipo Llama con 2.807.699.328 parametros, ventana de 4.096 tokens por conversacion y hasta 5 busquedas por pregunta. La licencia es "other" y no se declaran idiomas soportados. Es relevante ahora porque documenta con detalle el efecto de RL con recompensas que penalizan la respuesta sin busqueda y la respuesta incorrecta, y porque publica curvas de calibracion (cuando responde, acierta el 69,6 % de las veces frente al 15,1 % del calentamiento supervisado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (family llama en los tags) |
| Parametros totales | 2.807.699.328 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens por conversacion |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors |
| Modelo base | Raghav-Singhal/1pp-2.81b-v2-asst-sft (revision 1c67857) |
| Tamano del repo | 11,2 GB |
| Pipeline | reinforcement-learning |
| Checkpoint | paso 860 de GRPO (4,8 % del computo de preentrenamiento) |
| Plantilla de chat | la del modelo base (`<|im_start|>` / `<|im_end|>`) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 2,81B parametros heredado del preentrenamiento One Persona Pretraining. El entrenamiento tiene dos fases. Primero, un calentamiento supervisado de una epoca sobre 2.417 conversaciones: 2.175 episodios de busqueda reescritos por Claude en el estilo de chat de los modelos SFT (aproximadamente el 1 % termina en "no encontre la respuesta") y 242 conversaciones de chat ordinarias. Despues, RL con GRPO en verl, con entrenador asincrono en la misma GPU (los episodios pueden tener como maximo 2 versiones de pesos de antiguedad), 860 pasos de 256 preguntas por 8 rollouts, sobre 4 nodos y 16 GPUs.

El optimizador es Muon con learning rate 1e-4 para las matrices, mas grupos AdamW con las ratios del preentrenamiento y perdida KL de 0,001 (estimador de baja varianza) respecto al calentamiento. Las preguntas proceden de HotpotQA, NQ, 2WikiMultihopQA y MuSiQue, mas conversaciones multiturno con seguimientos escritos por Claude (198.002 filas); en el 2 % de las preguntas se ocultan los pasajes con la respuesta. La recompensa por pregunta es 1 para respuesta correcta (exact match de la etiqueta de respuesta o PEDANTS con umbral 0,5 y regla de solapamiento de palabras), 0 si no responde y -0,5 si responde mal, con penalizaciones de 0,03 por busqueda a partir de la segunda, 0,1 por error de formato y 0,3 por responder sin haber buscado. Se aplica un filtro de correccion que sustituye grupos de preguntas cuyos 8 rollouts puntuan igual y omite temporalmente las acertadas en los 8 intentos (revisadas tras 3 omisiones). Cada paso incorpora ademas 32 conversaciones de chat replay (perdida solo en tokens del asistente, peso 0,1) extraidas de 60.000 chats de la mezcla SFT, con cerca del 37 % procedente de los conjuntos de seguridad WildJailbreak y WildGuardMix. Los pasos 786-860 se reentrenaron desde el checkpoint del paso 785 con muestreo nuevo y ajustes identicos.

## Capacidades

- Generacion de texto y respuesta a preguntas con busqueda iterativa sobre un indice BM25 de la Wikipedia de 2018.
- Tool calling mediante el formato `<tool_call>{"name": "search", "arguments": {"query": "..."}}</tool_call>`; los resultados llegan como turno de usuario `<tool_response>` con los 3 pasajes principales (titulo y primeras 100 palabras) y una nota con las busquedas restantes.
- Respuesta etiquetada: texto libre con la respuesta dentro de exactamente una etiqueta `<answer>...</answer>`.
- Abstencion explicita: puede responder sin etiqueta cuando no encuentra la respuesta, con formulaciones formulaicas del tipo "None of these passages mention ...".
- Conversacion multiturno: las preguntas de seguimiento pueden llegar como turnos de usuario posteriores.
- Limite operativo de 5 busquedas por pregunta de usuario y 4.096 tokens de contexto total por conversacion.
- No se documentan capacidades de vision, audio, codigo ni matematicas como tales; el modelo esta especializado en busqueda y QA.

## Casos de uso

- Agente de QA documental con abstención: integrar el modelo en un pipeline que consulte un indice BM25 propio y acepte "no lo se" como salida valida, aprovechando que cuando responde acierta el 69,6 % de las veces en el conjunto de desarrollo.
- Investigacion sobre calibracion de agentes: usar el checkpoint como referencia para estudiar el equilibrio entre cobertura (54,5 % de preguntas respondidas) y precision entre las respondidas (69,6 %), comparandolo con el calentamiento supervisado (75,2 % y 15,1 %).
- Evaluacion de RL con recompensas penalizadas: replicar el esquema de recompensa (penalizacion por responder sin buscar y por respuesta incorrecta) para entrenar agentes que no alucinen en dominios con evidencia recuperable.
- Prototipos de busqueda multiturno: construir asistentes que encadenen hasta 5 consultas por pregunta y reformulen la busqueda a partir de los pasajes devueltos, con seguimiento de preguntas en turnos posteriores.
- Benchmarking de agentes de busqueda: emplear el modelo como linea base de 2,81B en comparativas con Search-R1 y otros agentes sobre HotpotQA, NQ, 2WikiMultihopQA y MuSiQue, usando el protocolo de 768 preguntas y 8 intentos a temperatura 1.
- Filtrado de respuestas en produccion: desplegar el modelo como primera etapa que decide si hay evidencia suficiente antes de escalar a un modelo mayor, gracias a su capacidad de emitir respuestas sin etiqueta cuando no encuentra soporte.
- Analisis de seguridad conversacional: aprovechar que el chat replay incluye un 37 % de conjuntos de seguridad para estudiar la degradacion de las salvaguardas del modelo base tras el RL (las conversaciones retenidas pasan de un 29 % con llamada de busqueda a un 0 %).

## Benchmarks y rendimiento

Resultados en desarrollo (768 preguntas, 8 intentos cada una a temperatura 1), comparando el calentamiento supervisado con este checkpoint:

| Metrica | Warm start | Este modelo |
|---|---|---|
| Acierto en un intento (pass@1), % | 8,0 | 31,0 |
| Acierto en al menos uno de 8 intentos (pass@8), % | 25,0 | 42,4 |
| Acierto entre las preguntas que responde, % | 15,1 | 69,6 |
| Proporcion de preguntas respondidas, % | 75,2 | 54,5 |
| NLL en tokens del asistente (chats retenidos) | 1,606 | 1,552 |
| Chats retenidos con llamada de busqueda, % | 29 | 0 |

El conjunto de desarrollo son 128 preguntas por fuente de HotpotQA, NQ, 2WikiMultihopQA, MuSiQue, conversaciones y preguntas con respuesta oculta; "acierto" es la puntuacion de respuesta de la recompensa de entrenamiento y "no lo se" cuenta como no acierto. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 2,81B parametros, en FP16 los pesos ocupan unos 5,6 GB y en BF16 lo mismo; a 8 bits unos 2,8 GB y a 4 bits unos 1,4 GB, sin contar cache KV ni el indice BM25 externo.
- GPU recomendadas: el entrenamiento uso 16 GPUs en 4 nodos; para inferencia no se documentan modelos concretos. Por tamano, una RTX 4090 (24 GB) o una A100/H100 son suficientes en precision completa, aunque el dato no esta confirmado por el autor.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 8 GB o mas en FP16 y en 4-6 GB con cuantizacion, si bien no se publican pesos cuantizados en el repo.
- Opciones de despliegue: no se documentan; al ser safetensors con arquitectura Llama, es compatible con stacks habituales como vLLM, TGI o llama.cpp previa conversion, pero el autor no lo especifica.
- Latencia y throughput: no disponibles. El coste dominante en produccion sera la busqueda BM25 y la orquestacion de hasta 5 llamadas por pregunta, no la inferencia del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1pp-2.81b-v2-asst-search-rl-abstain | 2,81B | 4.096 | Agente de busqueda con abstención (GRPO) | other | Hugging Face, 53 descargas |
| 1pp-2.81b-v2-asst-sft (modelo base) | 2,81B | no disponible | SFT sobre conversaciones de busqueda | no disponible | Hugging Face |
| Search-R1 | no disponible en la informacion | no disponible | RL para agentes de busqueda con motor de recuperacion | no disponible | citado como origen del corpus |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa se limita a la tabla de resultados frente al calentamiento supervisado.

## Limitaciones y advertencias

- Las respuestas de "no lo se" son formulaicas ("None of these passages mention ..."), lo que puede resultar poco natural en atencion al usuario.
- El razonamiento a veces cita hechos que ningun pasaje contiene, incluso cuando la respuesta es correcta; el modelo puede fundamentar mal sus aciertos.
- Es un checkpoint de investigacion, no ajustado para seguridad mas alla del SFT del modelo base; no debe tratarse como un modelo listo para produccion.
- La licencia es "other": hay que revisar los terminos del autor y del modelo base antes de cualquier uso comercial.
- No se declaran idiomas soportados; el corpus es la Wikipedia de 2018 en ingles, por lo que el uso en castellano no esta validado.
- Ventana de 4.096 tokens y maximo de 5 busquedas por pregunta: las tareas de recuperacion profunda o conversaciones largas exceden el diseno.
- El RL degrada el comportamiento conversacional: en chats retenidos que no requieren busqueda, la proporcion con llamada de busqueda pasa del 29 % al 0 %, lo que sugiere perdida de la capacidad de conversar sin herramienta.
- El modelo responde solo al 54,5 % de las preguntas del conjunto de desarrollo; la cobertura es deliberadamente menor que la del calentamiento supervisado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jkminder/1pp-2.81b-v2-asst-search-rl-abstain
- Modelo base (SFT): https://huggingface.co/Raghav-Singhal/1pp-2.81b-v2-asst-sft
- Corpus Search-R1 (Wikipedia 2018, BM25): citado en la model card, sin URL explicita en la informacion disponible
- Repositorio verl (framework de RL): citado en la model card, sin URL explicita en la informacion disponible
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
