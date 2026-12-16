# aryanraj1092/autoshift-judge-mmbert-small

## Resumen

autoshift-judge-mmbert-small es un clasificador de texto en formato ONNX int8 que predice el nivel de esfuerzo de razonamiento (`low`, `medium`, `high`, `xhigh`, `max`) que requiere un prompt destinado a un agente de programación, a partir del siguiente mensaje del usuario y del contexto reciente de la conversación. Lo desarrolla el usuario aryanraj1092 y actúa como el juez local del proyecto autoshift, que cambia automáticamente el nivel de `/effort` en Claude Code.

El modelo parte de `jhu-clsp/mmBERT-small` y se ha afinado con una cabeza de regresión ordinal sobre aproximadamente 30.000 prompts sintéticos etiquetados por modelos maestros de mayor tamaño. El resultado se ha exportado a ONNX con cuantización int8, de modo que la inferencia se ejecuta íntegramente en CPU con una latencia p95 de 18 ms, lo que permite tomar decisiones de enrutamiento sin llamar a ningún servicio externo.

Su relevancia radica en que reduce el coste y la latencia de los agentes de código: en lugar de fijar un nivel de esfuerzo constante o recurrir a un modelo grande para decidir, un clasificador de 0,2 GB decide en milisegundos. La métrica principal que reporta el autor es que el 95,8 % de las predicciones caen a un nivel o menos del valor real en un conjunto de test de 3.016 filas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (mmBERT-small) con cabeza de regresion ordinal |
| Parametros totales | no disponible (modelo base mmBERT-small; el repo ocupa 0,2 GB en int8) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la configuracion del juez incluye `max length`, pero no se publica el valor) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | no disponible (la mayoria de prompts de entrenamiento son sinteticos y en ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx` int8), `tokenizer.json`, `judge.json`, `train_config.json` |

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en `jhu-clsp/mmBERT-small` al que se ha sustituido la cabeza de clasificacion habitual por una cabeza de regresion ordinal con cinco niveles (`low`, `medium`, `high`, `xhigh`, `max`). La entrada combina el siguiente mensaje del usuario con el contexto reciente de la conversacion, de forma que el juez puede valorar la dificultad de la tarea en funcion del hilo previo y no solo del ultimo turno.

El entrenamiento se realizo sobre aproximadamente 30.000 prompts sinteticos etiquetados por modelos maestros mas grandes, por lo que el modelo aprende el criterio de esos maestros y no el de anotadores humanos. Tras el ajuste se exporto a ONNX con cuantizacion int8 para ejecucion en CPU. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de prompts de agentes de programacion en cinco niveles ordinales de esfuerzo de razonamiento.
- Regresion ordinal: la salida respeta el orden de los niveles, de modo que un error de un nivel es menos grave que un error de dos o mas.
- Uso de contexto conversacional: incorpora el mensaje siguiente del usuario junto con la conversacion reciente.
- Inferencia local en CPU con latencia p95 de 18 ms, sin dependencia de API externa.
- Integracion con el ecosistema autoshift y con Claude Code para ajustar `/effort` de forma automatica.
- No se documentan capacidades de generacion de texto, tool calling, vision, audio ni modo de razonamiento extendido; es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento automatico de esfuerzo en agentes de codigo: el modelo decide si un prompt requiere `low` o `max` y el cliente ajusta el nivel de `/effort` en consecuencia, evitando gastar presupuesto de razonamiento en tareas triviales.
- Control de costes en pipelines de CI/CD: al clasificar prompts antes de enviarlos a un modelo grande, se puede reservar el nivel alto solo para tareas complejas y reducir el gasto por ejecucion.
- Asistentes de programacion en IDE: el juez se ejecuta en CPU en 18 ms, por lo que puede invocarse en cada turno del chat sin anadir latencia perceptible al usuario.
- Sistemas con restricciones de privacidad: al ser un modelo ONNX local de 0,2 GB, la clasificacion del prompt no requiere enviar texto a un servicio externo.
- Filtrado previo de peticiones en plataformas multiagente: un orquestador puede usar el nivel predicho para asignar la peticion a un modelo pequeno o grande segun la dificultad estimada.
- Monitorizacion y analitica de uso: registrar la distribucion de niveles predichos por repositorio o por usuario permite detectar que tipo de tareas consume mas esfuerzo de razonamiento.
- Evaluacion de prompts sinteticos: el modelo puede servir como juez rapido para etiquetar nuevos prompts en ingles con un coste computacional minimo.

## Benchmarks y rendimiento

Conjunto de test reservado de 3.016 filas, segun la model card:

| Juez | Dentro de un nivel | Exacto | Dos o mas niveles por debajo | Latencia p95 (CPU) |
|---|---|---|---|---|
| Este modelo | 0,958 | 0,717 | 0,018 | 18 ms |
| Baseline de reglas por palabras clave | 0,831 | 0,573 | 0,069 | <0,1 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta pensado para ejecutarse en CPU y el repositorio ocupa 0,2 GB en int8.
- GPU recomendadas: no disponible; no se requiere GPU.
- Cabe en GPU consumer: si, en cualquier GPU con al menos unos pocos cientos de MB libres, aunque el caso de uso previsto es CPU.
- Opciones de despliegue: ONNX Runtime (libreria declarada `onnxruntime`), integracion mediante `autoshift-judge install-model` y el servicio `autoshift-judge`.
- Latencia y throughput: latencia p95 de 18 ms en CPU segun la model card; el throughput no se reporta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| autoshift-judge-mmbert-small | no disponible (base mmBERT-small, repo 0,2 GB int8) | no disponible | 0,958 dentro de un nivel / 0,717 exacto en test propio | MIT | Hugging Face, ONNX |
| Baseline de reglas por palabras clave | no aplica | no aplica | 0,831 dentro de un nivel / 0,573 exacto | no disponible | incluido en el proyecto autoshift |
| jhu-clsp/mmBERT-small (modelo base) | no disponible | no disponible | no disponible para esta tarea | no disponible | Hugging Face |

No se dispone de datos de otros clasificadores de esfuerzo de razonamiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las etiquetas provienen de modelos maestros y no de personas: el modelo reproduce el criterio de esos maestros, con los sesgos que ello implica.
- La mayoria de los prompts de entrenamiento son sinteticos y en ingles, por lo que el rendimiento en otros idiomas o en prompts reales de produccion puede degradarse.
- La salida debe tratarse como una sugerencia de nivel de esfuerzo, no como una garantia; un 1,8 % de los casos se queda dos o mas niveles por debajo del valor real.
- No se documenta la longitud maxima de contexto efectiva ni el comportamiento con conversaciones muy largas.
- No hay informacion sobre sesgos demograficos, de dominio o de estilo de prompt.
- La licencia MIT permite uso comercial, pero el modelo base `jhu-clsp/mmBERT-small` tiene su propia licencia, que no se detalla en la informacion disponible y conviene verificar antes de desplegar.
- El modelo no genera texto ni ejecuta herramientas: cualquier uso fuera de la clasificacion de esfuerzo requiere otro componente.

## Enlaces

- Hugging Face: https://huggingface.co/aryanraj1092/autoshift-judge-mmbert-small
- Repositorio autoshift: https://github.com/Aryan1092raj/Autoshift
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
