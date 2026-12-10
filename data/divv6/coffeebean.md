# divv6/coffeebean

## Resumen

coffeebean es un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo PPO (Proximal Policy Optimization) mediante la librería stable-baselines3, publicado por el usuario divv6 en Hugging Face. El modelo resuelve la tarea de control continuo del entorno LunarLander-v3 de Gymnasium, en el que un modulo de aterrizaje bidimensional debe posarse de forma estable sobre una plataforma entre dos banderas, controlando la orientacion y los propulsores principal y laterales.

No se trata de un modelo de lenguaje ni de una red generativa: es una politica neuronal que mapea observaciones de 8 dimensiones (posicion, velocidad, angulo, velocidad angular y estado de contacto de las patas) a acciones continuas de 2 dimensiones (valvula del motor principal y acelerador lateral). El autor declara una recompensa media de 269,56 +/- 20,01 en LunarLander-v3, un resultado que se situa en el rango de resolucion del entorno (200 puntos o mas de media en 100 episodios consecutivos).

El interes del modelo es acotado y fundamentalmente educativo o de referencia: sirve como ejemplo reproducible de un agente PPO entrenado con stable-baselines3 y empaquetado en el formato de Hugging Face Hub (huggingface_sb3), no como componente de produccion. El repositorio es de tamano practicamente nulo (0,0 GB reportados), lo que sugiere un artefacto ligero, y la model card esta incompleta (incluye un TODO en la seccion de uso).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica (MLP) entrenada con PPO sobre stable-baselines3; arquitectura exacta de capas no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de control con observaciones de 8 dimensiones) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato de pesos de stable-baselines3 (no cuantizado) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | pesos de stable-baselines3 (archivo .zip de politica PPO); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El agente sigue el esquema estandar de PPO en stable-baselines3: una politica actor-critico con red MLP que procesa el vector de observacion del entorno LunarLander-v3 y produce una distribucion gaussiana sobre las dos acciones continuas. El entrenamiento se realiza por interaccion con el simulador (on-policy, con recoleccion de rollouts y optimizacion de la funcion de ventaja recortada), sin datos supervisados ni RLHF. La model card no documenta hiperparametros (learning rate, numero de timesteps, tamano de red, coeficiente de entropia, clipping), composicion de episodios ni semillas utilizadas.

No se describe ninguna innovacion tecnica adicional: se trata de una aplicacion canonica de PPO a un entorno de Gymnasium. El unico dato de rendimiento declarado es la recompensa media de 269,56 +/- 20,01 en LunarLander-v3, marcada como no verificada (verified: false) en el model-index. La recompensa de LunarLander-v3 combina terminos de aterrizaje, distancia a la plataforma, velocidad, inclinacion y consumo de combustible, con penalizacion por estrellarse o salirse de la pantalla; superar 200 puntos de media se considera resolver el entorno.

## Capacidades

- Control continuo de un modulo de aterrizaje en un entorno fisico 2D simulado (LunarLander-v3).
- Politica determinista o estocastica segun el muestreo de la accion; compatible con `model.predict(obs, deterministic=True)`.
- Integracion con el ecosistema Gymnasium y stable-baselines3 para evaluacion y reentrenamiento.
- Carga desde el Hub mediante `huggingface_sb3.load_from_hub`.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbolico ni capacidades multilingues.
- No dispone de modo thinking, vision, audio ni generacion de texto.

## Casos de uso

- Docencia de aprendizaje por refuerzo: servir como ejemplo funcional de un agente PPO entrenado y publicado en el Hub, util para explicar el ciclo observacion-accion-recompensa en un curso introductorio.
- Reproduccion de experimentos: cargar el agente con `load_from_hub` y evaluar la recompensa media en LunarLander-v3 para contrastar con la cifra declarada por el autor.
- Punto de partida para fine-tuning: reutilizar los pesos como inicializacion en variantes del entorno (por ejemplo, cambios en gravedad o viento) y medir la transferencia.
- Baseline en comparativas de algoritmos: contrastar PPO con SAC, A2C o DQN sobre el mismo entorno usando este agente como referencia.
- Pruebas de infraestructura de RL: validar pipelines de entrenamiento, logging y evaluacion con un artefacto pequeno y de descarga rapida.
- Demostraciones interactivas: integrar el agente en una visualizacion del entorno (pygame) para mostrar el comportamiento aprendido en charlas o tutoriales.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Algoritmo | Entorno | Metrica | Valor |
|---|---|---|---|
| PPO | LunarLander-v3 | mean_reward | 269,56 +/- 20,01 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el artefacto es un MLP de pocas capas y el repositorio reporta 0,0 GB.
- GPU recomendadas: cualquiera con CUDA compatible; tambien funciona en CPU sin penalizacion apreciable por la baja dimensionalidad de la politica.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 3060, RTX 4090) e incluso en Raspberry Pi para inferencia.
- Opciones de despliegue: Python con stable-baselines3 y `huggingface_sb3`; no aplica vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles de forma oficial; por la arquitectura, la inferencia por paso es del orden de microsegundos a milisegundos en CPU, pero el cuello de botella real es la simulacion del entorno.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Recompensa declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divv6/coffeebean | PPO | LunarLander-v3 | 269,56 +/- 20,01 | MIT | Hugging Face |
| Agentes PPO de referencia de stable-baselines3 RL Zoo | PPO | LunarLander-v3 | no disponible en esta busqueda | MIT | GitHub (RL Zoo) |
| Agentes SAC de referencia para control continuo | SAC | LunarLander-v3 | no disponible en esta busqueda | MIT | GitHub (RL Zoo) |

No se dispone de comparativas verificadas con otros agentes publicados en el Hub para este mismo entorno en la informacion proporcionada.

## Limitaciones y advertencias

- La model card esta incompleta: la seccion de uso contiene un TODO y el codigo de ejemplo esta sin completar, por lo que la carga debe reconstruirse a partir de la documentacion de stable-baselines3 y huggingface_sb3.
- El resultado de recompensa esta marcado como no verificado (verified: false); no hay evidencia independiente de la cifra.
- No se documentan hiperparametros, semillas ni numero de timesteps, lo que dificulta la reproducibilidad exacta del entrenamiento.
- El agente esta especializado exclusivamente en LunarLander-v3; no generaliza a otros entornos ni a variaciones del simulador sin reentrenamiento.
- Riesgo de sobreajuste al entorno y a la distribucion de estados vista durante el entrenamiento; el rendimiento puede degradarse con cambios en la fisica o en la recompensa.
- No aplica sesgo linguistico ni alucinacion en el sentido de modelos generativos, pero si existe el riesgo clasico de politicas fragiles ante estados fuera de distribucion.
- Licencia MIT: permite uso comercial y modificacion con atribucion; aun asi, el valor practico del artefacto fuera de docencia o investigacion es muy limitado.
- No debe presentarse como modelo de lenguaje ni usarse en tareas de NLP.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divv6/coffeebean
- stable-baselines3: https://github.com/DLR-RM/stable-baselines3
- huggingface_sb3: https://github.com/huggingface/huggingface_sb3
- Entorno LunarLander-v3 (Gymnasium): https://gymnasium.farama.org/environments/box2d/lunar_lander/
- RL Zoo de stable-baselines3: https://github.com/DLR-RM/rl-baselines3-zoo
