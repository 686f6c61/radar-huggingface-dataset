# mcemri/commenv-task-many

## Resumen

mcemri/commenv-task-many es un checkpoint de investigacion publicado por el autor mcemri (mert-cemri) que consiste en Qwen/Qwen3-4B ajustado mediante aprendizaje por refuerzo (GRPO) para funcionar como un equipo de tres agentes que colaboran sobre un tablero compartido. El modelo se entrena para responder preguntas de QAMPARI, un benchmark de preguntas con multiples respuestas validas (de 5 a 15), cada una enunciada en un pasaje distinto de Wikipedia. En cada episodio se entregan 108 pasajes repartidos en tres agentes (36 cada uno), que intercambian mensajes de hasta 96 tokens durante un maximo de seis turnos.

El modelo tiene 4.000 millones de parametros (variante 4B de Qwen3), licencia Apache 2.0 y un repositorio de 33 GB que contiene los pesos en safetensors. Su relevancia es exclusivamente de investigacion: sirve para estudiar sistemas multiagente con comunicacion estructurada y aprendizaje por refuerzo, y demuestra una mejora de 9,0 puntos de F1 (39,9 frente a 30,9 del modelo sin entrenar) en la tarea de recopilar listas de respuestas.

No es un producto listo para produccion: el propio autor lo describe como "checkpoints de investigacion" y su uso esta orientado a reproducir experimentos de coordinacion entre agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B) ajustado con RL (GRPO) para multiagente |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B; el checkpoint es el mismo tamano) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; la model card trabaja con ventanas acotadas por llamada (36 pasajes por agente, mensajes de tablero de hasta 96 tokens) |
| Tipos de cuantizacion | No disponible (el repo solo contiene safetensors en precision nativa, presumiblemente bfloat16; no se publican versiones GGUF) |
| Idiomas soportados | No disponible (el modelo base Qwen3-4B es multilingue, pero la ficha del autor no lo declara) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El punto de partida es Qwen/Qwen3-4B, un transformer decoder-only de 4B de parametros. Sobre el se aplica un ajuste fino con aprendizaje por refuerzo de politica proximal generalizado por grupo (GRPO) durante 30 pasos. La tarea entrenada es un entorno multiagente: tres copias identicas del modelo reciben cada una 36 pasajes de un conjunto de 108, se comunican mediante un tablero compartido con publicaciones de hasta 96 tokens y un maximo de seis turnos, y cada agente debe emitir su propia lista de respuestas. La recompensa es el F1 de la lista de cada agente (2 * precision * recall / (precision + recall)), donde un nombre cuenta como correcto si coincide con cualquiera de las respuestas aceptadas.

Los datos provienen del split de entrenamiento de QAMPARI (Amouyal et al., 2023). Cada pregunta tiene entre 5 y 15 respuestas correctas, cada una en un pasaje diferente de Wikipedia, y los 108 pasajes combinan los que contienen respuestas con los mejores resultados de una busqueda por palabras clave para la pregunta. El autor reporta que el entrenamiento como equipo eleva la metrica en 9,0 puntos de F1 (intervalo del 95 %: 7,6 a 10,3), que los agentes encuentran el 43,6 % de las respuestas (frente al 29,0 % sin entrenar) y que en el tablero se nombran el 57 % de las respuestas de cada pregunta (46 % sin entrenar), con un 66 % de adopcion de respuestas propuestas por otro agente (49 % sin entrenar). En evaluacion se reservan 800 preguntas (400 del split dev y 400 del test).

## Capacidades

- Generacion de texto en castellano/ingles (hereda las capacidades linguisticas de Qwen3-4B, no declaradas en la ficha).
- Extraccion de listas de entidades y respuestas a partir de conjuntos de pasajes de Wikipedia.
- Comunicacion coordinada entre tres instancias identicas mediante un tablero compartido con publicaciones cortas (hasta 96 tokens) y hasta seis turnos.
- Razonamiento multi-turno y multiagente con reparto de contexto (36 pasajes por agente).
- Relectura iterativa de un mismo conjunto de pasajes en varias llamadas para consolidar listas de respuestas.
- Uso como checkpoint de investigacion para reproducir experimentos de RL multiagente.
- No se declara soporte de tool calling, function calling, vision, audio ni modos especiales de razonamiento.

## Casos de uso

- Investigacion academica sobre sistemas multiagente: el modelo sirve como referencia para estudiar como se coordinan tres agentes a traves de un tablero compartido y como mejora la cobertura de respuestas con RL (GRPO), dado que el autor publica codigo y conversaciones puntuadas.
- Recuperacion de entidades y respuestas: se puede usar para extraer listas de elementos (por ejemplo, "que paises han ganado X") a partir de un conjunto de pasajes de Wikipedia, usando el modelo como uno de los agentes que proponen y consolidan nombres.
- Evaluacion de mecanismos de comunicacion: permite comparar variantes de tablero, limites de tokens por mensaje o numero de turnos frente a agentes aislados.
- Generacion de datos sinteticos etiquetados: las conversaciones con F1 calculado pueden servir para construir datasets de trazas de razonamiento multiagente.
- Pruebas de algoritmos de consenso: el checkpoint puede integrarse en frameworks de agentes (por ejemplo, LangGraph o AutoGen) como uno de los agentes que leen y escriben en un estado compartido.
- Estudio de latencia y coste: el autor documenta que una pregunta implica unos 14 llamadas al modelo y ~99.000 tokens leidos y escritos, lo que permite estudiar el coste de coordinacion frente a un agente unico (6 llamadas y ~35.000 tokens).
- Benchmarking de metodos RL: sirve como linea base para comparar GRPO frente a otros algoritmos de RL aplicados a tareas de extraccion multiagente.

## Benchmarks y rendimiento

Evaluacion en 800 preguntas reservadas (400 dev, 400 test), F1 sobre 100:

| Quien da la lista | Sin entrenar | Este modelo | Un agente entrenado solo (una llamada) |
|---|---|---|---|
| Un agente dentro del equipo de tres | 30,9 | 39,9 | 35,1 |
| Un agente que lee el monton por partes (un tercio por llamada, 6 llamadas) | 37,7 | 38,8 | 40,9 |
| Un agente con la parte del monton que cabe en una llamada (~56 pasajes) | 28,2 | 31,5 | 39,5 |
| Un agente al que se le dan los 108 pasajes | 26,6 | 31,2 | 44,8 |

El autor compara dos semillas del checkpoint: la segunda semilla (mcemri/commenv-task-many-seed2) alcanza F1 40,4; la media de ambas supera en +1,7 puntos (intervalo 0,5 a 2,9) al agente que lee por partes y en +0,6 (-0,9 a 2,1) al agente entrenado solo de una llamada, pero queda por detras (-4,7, intervalo -6,2 a -3,1) cuando ese agente recibe el conjunto completo de 108 pasajes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Para un modelo de 4B en bfloat16 se situa alrededor de 8-9 GB, y en cuantizacion de 8 bits sobre unos 4-5 GB y en 4 bits sobre unos 3-4 GB (estimacion orientativa; el repo no publica cuantizaciones probadas).
- GPU recomendadas: no disponibles en la ficha del autor. Cualquier GPU con >=16 GB (A100, H100, RTX 4090, L40S) permite ejecutar el checkpoint sin problemas; una RTX 3090/4080 en bf16 tambien cabe.
- Cabe en consumer GPU: si, con cuantizacion 8 bits o 4 bits en tarjetas de 8-16 GB (por ejemplo RTX 4070/4080/4090). No es una afirmacion del autor, sino estimacion por el tamano del modelo base.
- Opciones de despliegue: al ser un Qwen3-4B, es compatible con vLLM, TGI, llama.cpp, Ollama y transformers; sin embargo, el repo solo incluye safetensors y no publica versiones GGUF o cuantizadas.
- Latencia y throughput: no disponible en terminos de tokens por segundo. El unico dato de coste es que una pregunta completa del entorno supone ~14 llamadas y ~99.000 tokens procesados y generados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (800 preguntas, team) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mcemri/commenv-task-many (esta ficha) | 4B | No declarado | 39,9 | Apache 2.0 | Hugging Face |
| mcemri/commenv-task-many-seed2 | 4B | No declarado | 40,4 | Apache 2.0 (presumible) | Hugging Face |
| mcemri/commenv-task-many-alone | 4B | No declarado | 35,1 (un agente, una llamada) | Apache 2.0 (presumible) | Hugging Face |
| Qwen/Qwen3-4B sin ajustar | 4B | No declarado en la ficha | 30,9 (equipo), 37,7 (por partes) | Apache 2.0 | Hugging Face |

No hay datos en la informacion proporcionada para comparar frente a otros modelos fuera de la familia Qwen3.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor lo declara explicitamente; no es un modelo listo para produccion ni para uso comercial sin evaluacion propia.
- Entrenamiento muy corto: solo 30 pasos de GRPO, por lo que el modelo esta poco adaptado y su rendimiento depende del esquema de reparto de pasajes y del numero de turnos usado en entrenamiento.
- Dependencia del protocolo: el modelo esta ajustado para un tablero con mensajes de hasta 96 tokens y seis turnos; usarlo fuera de ese esquema puede degradar el rendimiento.
- Inferior a configuraciones alternativas en algunos casos: cuando un agente unico recibe los 108 pasajes, este checkpoint obtiene 31,2 frente a 44,8 del agente entrenado solo; la mejora del equipo solo aparece en el esquema multiagente.
- F1 bajo en terminos absolutos: 39,9 sobre 100 indica una cobertura limitada de respuestas; no es adecuado para tareas donde se exija alta precision.
- Sesgos de QAMPARI y Wikipedia: los sesgos y las lagunas del dataset (y de la seleccion de pasajes por busqueda de palabras clave) se trasladan al modelo.
- Riesgo de alucinacion: el modelo puede generar nombres de entidades plausibles que no aparecen en los pasajes; el propio entrenamiento penaliza listas incorrectas con el F1, pero no elimina el riesgo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-4B impone sus propias condiciones que deben revisarse.
- Sin datos declarados de idiomas ni de cuantizaciones soportadas; no se publican versiones GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcemri/commenv-task-many
- Segunda semilla: https://huggingface.co/mcemri/commenv-task-many-seed2
- Agente entrenado solo: https://huggingface.co/mcemri/commenv-task-many-alone
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio de codigo y resultados: https://github.com/mert-cemri/mas_research (carpeta `marl`)
- Benchmark QAMPARI: https://github.com/samsam3232/qampari
