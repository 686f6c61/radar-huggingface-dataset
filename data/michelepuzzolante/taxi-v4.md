# MichelePuzzolante/Taxi-v4

## Resumen

Taxi-v4 es un agente de aprendizaje por refuerzo entrenado con el algoritmo Q-Learning tabular sobre el entorno Taxi-v4 de Gymnasium (OpenAI Gym). Lo publica el usuario MichelePuzzolante en Hugging Face como artefacto de un experimento de RL, no como un modelo de lenguaje. El agente aprende una tabla Q que mapea estados discretos del entorno a acciones (moverse en cuatro direcciones, recoger pasajero, dejar pasajero) con el objetivo de maximizar la recompensa acumulada en la tarea de transporte de pasajeros.

El entorno Taxi-v4 tiene un espacio de estados discreto de 500 estados y 6 acciones, con recompensas de -1 por paso, +20 por entrega correcta y -10 por recogida o entrega ilegal. El agente declarado alcanza una recompensa media de 7,56 ± 2,71 en la métrica `mean_reward` del model-index, un valor modesto que sugiere una política funcional pero no completamente óptima (el óptimo teórico ronda 8-9 de media con episodios de ~13-15 pasos).

El artefacto es relevante únicamente como ejemplo didáctico de integración con el ecosistema Hugging Face para RL (formato `q-learning.pkl`, carga con `load_from_hub`) y como referencia de hiperparámetros para quien replique el experimento. No es un modelo generativo, no procesa texto ni imágenes y no tiene aplicación en pipelines de NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla Q estado-accion) |
| Parametros totales | 500 estados × 6 acciones = 3000 valores Q (tabla discreta, no red neuronal) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno con 500 estados discretos, sin contexto secuencial) |
| Tipos de cuantizacion | no disponible (pesos en pickle, sin cuantizacion) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `q-learning.pkl` (pickle de Python) |

## Arquitectura y entrenamiento

El agente implementa Q-Learning clasico, un metodo de diferencias temporales off-policy que actualiza la tabla Q mediante la regla de Bellman: Q(s,a) ← Q(s,a) + α[r + γ·max_a' Q(s',a') − Q(s,a)]. La tabla cubre los 500 estados del entorno Taxi-v4 y las 6 acciones disponibles (sur, norte, este, oeste, recoger, dejar). No hay red neuronal, ni funcion de aproximacion, ni representacion vectorial: la politica es una tabla de consulta directa.

La model card no documenta hiperparametros de entrenamiento (tasa de aprendizaje α, factor de descuento γ, politica de exploracion epsilon-greedy, numero de episodios, semilla). Tampoco se especifica si se uso decaimiento de epsilon o un schedule concreto. La unica metrica declarada es la recompensa media de evaluacion, marcada como `verified: false`, lo que indica que el autor no ha validado el resultado con el sistema de verificacion de Hugging Face. El entrenamiento se realizo sobre el entorno Taxi-v4 de Gymnasium, sin modificaciones declaradas (la model card menciona la posibilidad de ajustar `is_slippery`, aunque en Taxi-v4 este parametro no existe; probablemente sea una plantilla generica reutilizada de otros entornos como FrozenLake).

## Capacidades

- Resolucion del entorno Taxi-v4: recoger un pasajero en una de las cuatro ubicaciones y dejarlo en el destino correcto dentro de una cuadricula de 5×5 con paredes.
- Politica determinista derivada de la tabla Q (accion con mayor valor para cada estado).
- Aprendizaje por refuerzo tabular: no generaliza a estados no vistos ni a variantes del entorno.
- No soporta tool calling ni function calling.
- No soporta agentes multi-paso fuera del bucle episodico del entorno Gymnasium.
- No tiene capacidades multilingues.
- No dispone de modo thinking, vision ni audio.
- Integracion con el ecosistema Hugging Face mediante `load_from_hub` y el formato pickle.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el agente como ejemplo resuelto de Q-Learning tabular para comparar con implementaciones propias sobre Taxi-v4 y analizar la convergencia de la tabla Q.
- Baseline en experimentos de RL: servir como referencia de recompensa media (7,56 ± 2,71) frente a variantes con Deep Q-Learning, SARSA o policy gradients sobre el mismo entorno.
- Pruebas de infraestructura de evaluacion: validar pipelines que cargan artefactos pickle desde el Hub y ejecutan episodios con `gym.make`, antes de escalar a entornos mas complejos.
- Reproduccion de experimentos: punto de partida para replicar el entrenamiento y ajustar hiperparametros (α, γ, epsilon) buscando mejorar la recompensa media.
- Analisis de robustez: estudiar como se comporta una politica tabular cuando se alteran recompensas o se anaden paredes, para ilustrar la falta de generalizacion del Q-Learning clasico.
- Integracion en tutoriales de RL con Hugging Face: demostrar el flujo completo de publicacion y carga de agentes RL en el Hub, con `model-index` incluido.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Entorno | Metrica | Valor | Verificado |
|---|---|---|---|
| Taxi-v4 | mean_reward | 7,56 ± 2,71 | No |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; la tabla Q ocupa unos pocos kilobytes en memoria RAM.
- GPU recomendadas: ninguna; la inferencia es una consulta a un diccionario en CPU.
- Cabe en cualquier hardware consumer, incluidos Raspberry Pi y microcontroladores con Python.
- Opciones de despliegue: script Python con `gymnasium` y `pickle`/`load_from_hub`; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia: microsegundos por paso (consulta de tabla); el cuello de botella es el renderizado del entorno, no el agente.
- Throughput: limitado por la velocidad de `env.step`, del orden de miles de pasos por segundo en CPU.

## Comparativa con modelos similares

| Agente | Algoritmo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MichelePuzzolante/Taxi-v4 | Q-Learning tabular | Taxi-v4 | 7,56 ± 2,71 | no disponible | Hugging Face |
| Agente Q-Learning optimo (referencia teorica) | Q-Learning tabular | Taxi-v4 | ~8-9 | no aplica | Implementacion propia |
| Agente DQN sobre Taxi-v4 | Deep Q-Network | Taxi-v4 | no disponible | no aplica | Implementacion propia |

No se dispone de otros agentes publicados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La recompensa media de 7,56 ± 2,71 esta marcada como no verificada y es inferior al optimo teorico del entorno, lo que indica una politica suboptima.
- La tabla Q solo es valida para Taxi-v4 con la configuracion exacta de entrenamiento; no generaliza a otros entornos ni a variantes con recompensas modificadas.
- La model card no documenta hiperparametros, semilla ni numero de episodios, lo que impide reproducir el entrenamiento con exactitud.
- La licencia no esta declarada, por lo que el uso comercial queda en un limbo legal.
- El formato pickle puede suponer un riesgo de seguridad al cargar artefactos de origen no confiable (ejecucion de codigo arbitrario).
- La model card contiene una plantilla generica que menciona `is_slippery`, parametro inexistente en Taxi-v4, lo que sugiere poca revision del contenido.
- No es un modelo de lenguaje: no debe evaluarse con metricas de NLP ni usarse en tareas de generacion de texto.

## Enlaces

- Hugging Face: https://huggingface.co/MichelePuzzolante/Taxi-v4
- Entorno Taxi-v4 (Gymnasium): https://gymnasium.farama.org/environments/toy_text/taxi/
- Documentacion de Hugging Face para RL: https://huggingface.co/docs/hub/models
