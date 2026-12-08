# appssy3/connectailab-rl-solo-build-h-v3-link01

## Resumen

connectailab-rl-solo-build-h-v3-link01 es un adaptador LoRA entrenado mediante aprendizaje por refuerzo (PPO) sobre el modelo base Qwen/Qwen3.5-0.8B. Lo desarrolla el autor appssy3 en el marco del proyecto CONNECT AI LAB × AI CITY BUILDERS, y su proposito es actuar como "cerebro de decision" para el robot simulado LINK-01 en la tarea de esquivar obstaculos. El modelo no es un LLM de proposito general: recibe una descripcion textual del estado del robot (distancia al objetivo, direccion, sensores de distancia, velocidad y eleccion previa) y devuelve una unica letra correspondiente a la siguiente accion de caminata para los proximos 0,5 segundos.

El planteamiento es inusual: primero se entrena una politica PPO en un simulador web de caminata (brain.json), despues se genera un conjunto de preguntas a partir de las observaciones de esa politica y, finalmente, se ajusta el modelo Qwen3.5-0.8B con LoRA para imitar y luego superar a la politica original mediante RL con restriccion KL. El resultado es un adaptador pequeno (repo de 0,0 GB, pesos safetensors) que se carga con PEFT sobre el modelo base.

Es relevante como ejemplo de destilacion de politicas de RL en modelos de lenguaje pequenos y de evaluacion end-to-end en simulacion. Su alcance es acotado: un unico dominio (avoid_obstacles), un unico idioma declarado (coreano) y un uso previsto de investigacion y docencia en simulador, no en robotica real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3.5-0.8B |
| Parametros totales | No disponible (repo de 0,0 GB; el adaptador LoRA es un subconjunto del modelo base de 0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-0.8B, sin dato explicito en la informacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Coreano (ko) declarado; las instrucciones de sistema se proporcionan en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA), cargado via libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parametros. Sobre el se entrena un LoRA en dos fases. La primera es una fase de aprendizaje supervisado en la que el modelo aprende a reproducir las respuestas de la politica PPO (el "cerebro" entrenado en el simulador web). La segunda es una fase de RL con PPO en la que, para cada opcion de accion, se estima la recompensa que se habria obtenido si el resto de la trayectoria la hubiera completado el cerebro original; las opciones mejores que la del cerebro se refuerzan y las peores se penalizan, con una restriccion KL para mantener el modelo cerca de la distribucion de referencia.

Los datos de entrenamiento son preguntas generadas automaticamente: 1315 de entrenamiento, 314 de validacion y 277 de test. Cada pregunta textualiza una observacion del robot y la respuesta correcta es la accion elegida por el cerebro, con un 20 % de ejemplos en los que se introduce una accion alternativa para cubrir situaciones fuera de la trayectoria. La tasa de coincidencia entre la representacion textual y la respuesta del cerebro se reporta como 100 %, lo que fija el techo de acierto de la tarea. No se documentan el numero de tokens de entrenamiento, la composicion del dataset ni detalles de la configuracion PPO (learning rate, coeficiente KL, numero de pasos).

## Capacidades

- Toma de decisiones discretas en un unico dominio: seleccionar una letra de accion entre las opciones listadas para la tarea avoid_obstacles.
- Interpretacion de estado textual estructurado (situacion, pregunta y opciones) generado por el modulo `connect_tycoon.link01.questions`.
- Salida restringida a una sola letra, sin explicacion, segun la instruccion de sistema indicada en la model card.
- Robustez frente a instrucciones embebidas en el estado: el prompt de sistema indica tratar el texto dentro de `state` como datos, no como instrucciones.
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling, agentes multi-paso ni modo de razonamiento extendido.
- Capacidad multilingue limitada al coreano declarado en la model card, con prompts de sistema en ingles.

## Casos de uso

- Investigacion en destilacion de politicas RL: usar el adaptador como caso de estudio de como una politica PPO de simulador se transfiere a un LLM pequeno mediante SFT + PPO, comparando las metricas de acierto y de exito en episodios.
- Docencia en cursos de reinforcement learning: el repositorio CONNECT TYCOON y el notebook de Colab permiten reproducir el pipeline completo (entrenamiento del cerebro, generacion de preguntas, LoRA y evaluacion) en un entorno controlado.
- Evaluacion de modelos pequenos en tareas de decision restringida: medir la tasa de coincidencia con la politica maestra sobre el split de test de 277 preguntas y analizar los errores por tipo de situacion.
- Prototipado de agentes de simulacion: integrar el adaptador como modulo de decision en un bucle de simulacion 2D, sustituyendo la politica PPO por el LLM cuando se quiera una interfaz en lenguaje natural.
- Benchmarking de adaptadores LoRA: comparar el rendimiento de SFT frente a SFT + PPO en un dominio con recompensa bien definida y conjunto de opciones cerrado.
- Generacion de datos sinteticos de decision: emplear las salidas del modelo como etiquetas auxiliares para ampliar el conjunto de preguntas de entrenamiento en variantes de la tarea avoid_obstacles.

## Benchmarks y rendimiento

Resultados reportados en la model card (tarea avoid_obstacles, 20 episodios con semillas 91001-91020, caminata aproximada en 2D):

| Modelo | Acierto en test (coincidencia con el cerebro) | Exito en 20 episodios | Episodios con colision | Tiempo medio de exito |
|---|---|---|---|---|
| Cerebro (profesor PPO) | 100,0 % | 40 % | 75 % | 23,4 s |
| Sin entrenar | 40,4 % | 0 % | 10 % | — |
| SFT (LoRA supervisado) | 61,7 % | 25 % | 90 % | 24,4 s |
| RL (este adaptador) | 43,7 % | 40 % | 45 % | 35,4 s |

Lectura de los datos: el adaptador RL iguala la tasa de exito del cerebro (40 %) y reduce las colisiones de 75 % a 45 %, pero su acierto de imitacion baja a 43,7 % frente al 61,7 % del SFT, y sus episodios exitosos tardan mas (35,4 s frente a 23,4 s). La evaluacion de caminata usa una tabla de velocidades aproximada, no el simulador MuJoCo completo, por lo que los resultados pueden diferir de la simulacion web.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es de 0,0 GB; el modelo base Qwen3.5-0.8B en fp16 ocupa aproximadamente 1,6 GB de pesos, mas overhead de activaciones y cache KV. En cuantizacion de 4 bits cabria en torno a 0,5-0,7 GB, aunque no se documentan cuantizaciones oficiales del adaptador.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente para el modelo base de 0,8B en fp16; para entrenamiento del LoRA se recomienda al menos 8-12 GB.
- Cabe en GPU consumer: si, con margen amplio, dado el tamano del modelo base.
- Opciones de despliegue: transformers + peft (ruta documentada en la model card); llama.cpp y Ollama requeririan fusionar el adaptador con el modelo base y convertirlo a GGUF, paso no documentado por el autor. vLLM y TGI admiten LoRA, pero no hay configuracion publicada para este adaptador.
- Latencia y throughput: no disponibles. Al tratarse de una tarea de eleccion unica entre opciones cortas, la generacion es de pocos tokens por decision.

## Comparativa con modelos similares

No se dispone de modelos directamente comparables en la informacion proporcionada: el adaptador esta especializado en una unica tarea de decision para el robot LINK-01 y no existen referencias a otros adaptadores del mismo proyecto ni a modelos publicos con el mismo pipeline SFT + PPO sobre Qwen3.5-0.8B. La comparacion mas cercana es interna al propio proyecto (cerebro PPO, modelo sin entrenar y SFT), recogida en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Acierto test | Exito 20 episodios | Licencia |
|---|---|---|---|---|---|
| Este adaptador (RL) | LoRA sobre 0,8B | no disponible | 43,7 % | 40 % | Apache 2.0 |
| SFT del mismo proyecto | LoRA sobre 0,8B | no disponible | 61,7 % | 25 % | Apache 2.0 |
| Cerebro PPO (profesor) | politica no neuronal documentada | no aplica | 100,0 % | 40 % | no disponible |

## Limitaciones y advertencias

- Dominio unico: solo resuelve la tarea avoid_obstacles con el conjunto de opciones definido por el proyecto; no es un LLM de proposito general.
- Acierto de imitacion bajo: 43,7 % en test, por debajo del SFT (61,7 %) y muy lejos del techo del 100 % que fija el cerebro.
- Tiempo de exito mayor: 35,4 s frente a 23,4 s del cerebro y 24,4 s del SFT, lo que sugiere trayectorias mas largas o menos eficientes.
- Evaluacion aproximada: la caminata se puntua con una tabla de velocidades 2D derivada de MuJoCo, no con el simulador completo; los resultados pueden no trasladarse a la simulacion web ni a robotica real.
- Idioma: la model card declara solo coreano; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion: el modelo puede devolver una letra no listada o texto adicional si el prompt se desvia del formato esperado; la instruccion de sistema exige exactamente una letra.
- Uso previsto: investigacion y educacion en simulador. El autor advierte explicitamente de que debe revalidarse en el robot y el espacio reales antes de cualquier uso fisico.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene sus propias condiciones, que deben verificarse por separado.
- Sin datos publicados sobre sesgos, cuantizaciones oficiales ni configuracion de despliegue en vLLM, llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/appssy3/connectailab-rl-solo-build-h-v3-link01
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de codigo CONNECT TYCOON: https://github.com/wonseokjung/connect-tycoon
- Notebook de Colab del modelo de decision: https://colab.research.google.com/github/wonseokjung/connect-tycoon/blob/main/notebooks/link01_decision_model_colab.ipynb
- Simulador web de entrenamiento del robot: https://www.ezerai.xyz/robot-lab/world/
- Hub de desarrollador SOLO BUILD-H: https://appssy3-art.github.io/solo-build-studio/
- Canal de YouTube CONNECT AI LAB: https://www.youtube.com/@CONNECT-AI-LAB
- Canal de YouTube SOLO BUILD: https://www.youtube.com/@solobuild.studio
- AI CITY BUILDERS: https://www.aicitybuilders.com
- Curso de RL de AI CITY BUILDERS: https://www.aicitybuilders.com/robot
