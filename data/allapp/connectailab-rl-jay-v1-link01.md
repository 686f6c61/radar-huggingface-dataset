# allapp/connectailab-rl-jay-v1-link01

## Resumen

ConnectAI Lab RL Jay v1 Link01 es un adaptador LoRA de aprendizaje por refuerzo construido sobre el modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario allapp bajo licencia Apache 2.0. No se trata de un modelo de lenguaje de propósito general, sino de un "cerebro de decisión" especializado para el robot simulado LINK-01 en la tarea de esquivar obstáculos (`avoid_obstacles`). El modelo recibe una descripción textual del estado del robot (distancia al objetivo, dirección, sensores de distancia, velocidad y acción anterior) y devuelve una única letra que corresponde a la siguiente acción de caminata durante los próximos 0,5 segundos.

La metodología combina tres fases: primero se entrena una política PPO en un simulador web (el "profesor" o brain.json); después se destila esa política en el modelo de lenguaje mediante aprendizaje supervisado con LoRA; y finalmente se aplica un ajuste por refuerzo con PPO sobre las opciones de respuesta, usando una recompensa estimada por el profesor y una penalización KL para mantener el adaptador cerca de la política supervisada. El resultado es un adaptador de unos 0,1 GB que mejora la tasa de acierto frente al profesor del 42,3 % (antes del entrenamiento) al 71,9 %.

Es relevante como ejemplo práctico de destilación de políticas de RL en modelos de lenguaje pequeños para robótica y toma de decisiones, y como caso de estudio de alineación de un LM con una política experta en un dominio muy restringido. No obstante, su alcance es limitado: solo coreano, una única tarea y validación exclusivamente en simulación 2D aproximada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3.5-0.8B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-0.8B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; admite las cuantizaciones del modelo base) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parámetros, mediante LoRA. El entrenamiento se realizó en cuatro etapas documentadas por el autor: (1) entrenamiento de una política PPO en el simulador web para la tarea `avoid_obstacles` (contrato `link01-decision/avoid_obstacles/obs21-act5/walker51-14/v1`, curso `random`, 90 % de éxito en la prueba oficial); (2) generación de un dataset de preguntas y respuestas a partir de las observaciones del profesor cada 0,5 segundos, incluyendo un 20 % de ejemplos con acciones alternativas que desviaban al robot; (3) aprendizaje supervisado del LM sobre esas respuestas; y (4) ajuste por refuerzo con PPO donde la recompensa de cada opción se estima como el retorno que habría obtenido el profesor si el LM hubiera elegido esa opción y el profesor hubiera continuado, con una penalización KL para evitar el colapso.

El dataset contiene 1.095 ejemplos de entrenamiento, 207 de validación y 281 de prueba. La tasa de coincidencia entre la respuesta textual y la del profesor (techo de acierto) es del 100 %, lo que indica que la representación textual del estado es fiel a la observación original. La evaluación de la caminata se hizo con una aproximación 2D basada en una tabla de velocidades por comando extraída del simulador web MuJoCo, no con el simulador completo, por lo que los resultados de éxito y colisiones son aproximados.

## Capacidades

- Toma de decisiones discretas: selecciona exactamente una letra entre las opciones presentadas para la siguiente acción de caminata.
- Comprensión de estado textual del robot: distancia al objetivo, dirección, lecturas de sensores de distancia, velocidad y acción previa.
- Salida restringida: responde solo con la letra de la opción, sin explicación, siguiendo una instrucción de sistema específica.
- Robustez ante instrucciones inyectadas: el prompt de sistema indica tratar el contenido de `state` como datos, no como instrucciones.
- Especialización en una única tarea (`avoid_obstacles`) y un único entorno (`random`).
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al coreano para la formulación de preguntas y opciones.

## Casos de uso

- Investigación en destilación de políticas RL: usar el adaptador como referencia para estudiar cómo un LM pequeño imita a una política PPO experta y cómo el ajuste por refuerzo corrige desviaciones del aprendizaje supervisado.
- Educación en aprendizaje por refuerzo: el notebook de Colab y el repositorio Connect Tycoon permiten reproducir el pipeline completo (PPO, destilación, RL) en un entorno controlado.
- Evaluación de robustez de LMs en dominios restringidos: comparar la tasa de acierto del adaptador frente al profesor bajo perturbaciones en la representación textual del estado.
- Prototipado de controladores basados en lenguaje para robótica simulada: sustituir la política PPO por el LM en el bucle de decisión y medir la degradación en éxito y colisiones.
- Benchmark de alineación con recompensa estimada: analizar el efecto de la penalización KL y del estimador de retorno del profesor sobre la política final.
- Docencia sobre seguridad en prompts: el diseño con instrucción de sistema que trata el estado como datos sirve como ejemplo de mitigación de inyección de instrucciones en un canal de observación.

## Benchmarks y rendimiento

| Modelo | Acierto en test (misma respuesta que el profesor) | Éxito en 20 episodios | Episodios con colisión | Tiempo medio de éxito |
|---|---|---|---|---|
| Profesor (PPO) | 100,0 % | 95 % | 10 % | 21,3 s |
| Antes del entrenamiento | 42,3 % | 0 % | 10 % | — |
| Aprendizaje supervisado | 69,0 % | 75 % | 45 % | 24,6 s |
| Ajuste por refuerzo (este modelo) | 71,9 % | 90 % | 35 % | 26,1 s |

La evaluación de caminata usa una aproximación 2D con tabla de velocidades por comando, no el simulador MuJoCo completo; los resultados pueden diferir de los del simulador web. No se han publicado resultados en benchmarks estándar de LM (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2 GB en fp16 para el modelo base de 0,8B más el adaptador LoRA; menos de 1 GB con cuantización de 4 bits.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente; A100/H100 no son necesarias.
- Cabe en GPU consumer y en CPU con llama.cpp u Ollama, aunque el adaptador PEFT requiere cargarlo junto al modelo base.
- Opciones de despliegue: transformers + PEFT (flujo documentado por el autor), vLLM con soporte LoRA, TGI con adaptadores, llama.cpp tras fusionar el adaptador.
- Latencia y throughput: no disponibles. La tarea requiere una decisión cada 0,5 segundos, por lo que la latencia debe ser inferior a ese umbral en el bucle de control.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConnectAI Lab RL Jay v1 Link01 | 0,8B (base) + LoRA | No disponible | Decisión `avoid_obstacles` en LINK-01 | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | 0,8B | No disponible | LM generalista | Apache 2.0 | Hugging Face |
| Política PPO del profesor (brain.json) | No aplica (tabla de política) | No aplica | Misma tarea, sin LM | No disponible | Repositorio Connect Tycoon |

No se dispone de otros adaptadores RL comparables en la información proporcionada. La comparación más directa es con el propio profesor PPO, que supera al adaptador en éxito (95 % frente a 90 %) y tiempo medio (21,3 s frente a 26,1 s).

## Limitaciones y advertencias

- Especialización extrema: solo resuelve la tarea `avoid_obstacles` en el curso `random`; no generaliza a otras tareas ni entornos sin reentrenamiento.
- Idioma: el modelo está entrenado y etiquetado solo para coreano; las preguntas y opciones deben formularse en ese idioma.
- Validación en simulación aproximada: la evaluación de caminata usa una tabla de velocidades 2D, no el simulador MuJoCo completo, y el autor advierte que los resultados pueden diferir.
- Brecha frente al profesor: el adaptador acierta el 71,9 % de las respuestas del profesor y logra un 90 % de éxito frente al 95 % del profesor, con un 35 % de episodios con colisión frente al 10 % del profesor.
- Riesgo de alucinación de opción: al ser un LM, puede devolver una letra no incluida entre las opciones o texto adicional si el prompt no se respeta; el prompt de sistema lo restringe, pero no lo garantiza.
- Sesgos: no documentados por el autor; al entrenarse sobre una única política y un único curso, hereda los sesgos de esa política.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el autor indica que es un modelo de investigación y educación en simulación y recomienda revalidar en el robot y el espacio reales antes de cualquier uso físico.
- Fecha de creación posterior a la actual (2026-10-31): conviene verificar la vigencia del repositorio y del modelo base Qwen3.5-0.8B antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/allapp/connectailab-rl-jay-v1-link01
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de código: https://github.com/wonseokjung/connect-tycoon
- Notebook de Colab: https://colab.research.google.com/github/wonseokjung/connect-tycoon/blob/main/notebooks/link01_decision_model_colab.ipynb
- Simulador web de aprendizaje: https://www.ezerai.xyz/robot-lab/world/
- Canal de YouTube: https://www.youtube.com/@CONNECT-AI-LAB
- AI CITY BUILDERS: https://www.aicitybuilders.com
- Curso de RL: https://www.aicitybuilders.com/robot
