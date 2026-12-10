# minjunglee27/connectailab-rl-highj-v1-lunarlander

## Resumen

connectailab-rl-highj-lunarlander-v1 es un agente de aprendizaje por refuerzo profundo basado en Deep Q-Network (DQN) entrenado sobre el entorno Gymnasium LunarLander-v2. Lo desarrolla Minjung Lee (Highj) en el marco del programa conjunto CONNECT AI LAB y AI CITY BUILDERS, y corresponde a la primera etapa de una serie de experimentos de reward shaping centrados en la estabilizacion de la actitud del modulo de aterrizaje (angulo de cabeceo y velocidad angular).

No es un modelo de lenguaje: se trata de una politica neuronal de muy pequeno tamano, un perceptron multicapa con entrada de 8 dimensiones (estado del entorno), dos capas ocultas de 128 neuronas y 4 salidas (acciones discretas). El problema que resuelve es el control de un aterrizador lunar simulado, y su relevancia es didactica: documenta de forma reproducible como una modificacion del sistema de recompensas mejora la puntuacion media hasta 267,9 puntos en una evaluacion con 5 semillas, superando el umbral de 200 que se considera exito en este entorno.

El interes practico para desarrolladores e investigadores es acotado pero claro: sirve como referencia de implementacion DQN con replay buffer y red objetivo, como caso de estudio de reward shaping y como punto de partida para pipelines de RL en entornos de control continuo discretizado. El repositorio es de 0,0 GB y acumula 9 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptron multicapa) como aproximador de la funcion Q; DQN con replay buffer y target network |
| Parametros totales | no disponible (capas 8→128→128→4; el autor no declara el recuento exacto) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (entorno de decision secuencial; episodios de LunarLander-v2) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (agente de control, sin capacidades linguisticas) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`, cargado con `torch.load`) |
| Entorno de entrenamiento | Gymnasium LunarLander-v2 |
| Espacio de estados / acciones | 8 entradas continuas / 4 acciones discretas |
| Framework | PyTorch |

## Arquitectura y entrenamiento

La politica es una red neuronal densa de tres capas lineales con activaciones ReLU: 8 neuronas de entrada, dos capas ocultas de 128 y 4 salidas correspondientes a las acciones discretas del entorno (no hacer nada, encender motor principal, encender motor de orientacion izquierdo y encender motor de orientacion derecho). El aprendizaje sigue el esquema DQN clasico, con replay buffer para romper la correlacion temporal de las muestras y una target network para estabilizar el objetivo de la perdida.

El entrenamiento se realizo durante 200.000 pasos con tasa de aprendizaje 0,0005, factor de descuento gamma de 0,99 y una fase de exploracion de 0,3. La innovacion declarada por el autor es un reward shaping de primera etapa que introduce penalizaciones sobre el angulo de cabeceo y la velocidad angular del modulo, con el objetivo de suprimir giros y rotaciones innecesarias en el aire y forzar un contacto suave con el suelo. El autor documenta como limitacion de esta version la ausencia de una penalizacion sobre la velocidad horizontal (vx), lo que provoca que el agente derive y aterrice de forma sesgada hacia la bandera derecha (x ≈ +0,4); este problema se aborda en la version v2 de la serie.

## Capacidades

- Control de aterrizaje en el entorno LunarLander-v2 mediante politica greedy sobre los valores Q aprendidos.
- Estabilizacion de actitud: supresion de rotaciones y giros en vuelo gracias al shaping de cabeceo y velocidad angular.
- Aterrizaje suave con puntuacion media de 267,9 en evaluacion de 5 semillas, por encima del umbral de exito de 200.
- Aprendizaje por refuerzo off-policy con replay buffer y target network, reproducible con los hiperparametros documentados.
- Inferencia en CPU: el modelo es lo bastante pequeno para ejecutarse sin GPU.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, vision, audio, tool calling ni soporte multilingue.
- No implementa modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Docencia de aprendizaje por refuerzo: el modelo y sus hiperparametros permiten reproducir un pipeline DQN completo en un entorno de control clasico, util en cursos introductorios de RL.
- Estudio de reward shaping: sirve como caso comparativo para analizar como las penalizaciones sobre actitud modifican la politica resultante y la distribucion de aterrizajes.
- Baseline en investigacion de control: punto de partida para experimentar con variantes como Double DQN, Dueling DQN o PER sobre el mismo entorno.
- Pruebas de infraestructura de RL: al ser un artefacto de 0,0 GB en PyTorch, es adecuado para validar pipelines de entrenamiento, evaluacion multi-semilla y registro de metricas sin coste de computo relevante.
- Demostracion educativa en video: el autor publica una grabacion de la politica en accion, util para material divulgativo sobre agentes autonomos en simulacion.
- Referencia para el desarrollo de la serie v2: permite comparar el efecto de anadir penalizacion de velocidad horizontal y medir la mejora en precision de aterrizaje.
- Prototipado de agentes para entornos con espacio de acciones discreto y estado continuo de baja dimension, como simuladores de robotica simple.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Metrica | Dataset | Valor | Nota |
|---|---|---|---|
| mean_reward | LunarLander-v2 | 267,9 | Media de evaluacion con 5 semillas; umbral de exito en 200 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros), que ademas no aplican a un agente de RL.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; la red tiene tres capas lineales y puede ejecutarse integramente en CPU.
- GPU recomendadas: no se requiere GPU. Cualquier GPU con soporte CUDA (por ejemplo, RTX 3060 o superior) acelera el reentrenamiento, pero no es necesaria para la inferencia.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: PyTorch nativo mediante `torch.load` y `hf_hub_download`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponibles; por el tamano de la red, la inferencia por paso es del orden de microsegundos en CPU, aunque el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Parametros | Puntuacion | Licencia |
|---|---|---|---|---|---|
| connectailab-rl-highj-lunarlander-v1 | DQN + reward shaping de actitud | LunarLander-v2 | no disponible (MLP 8-128-128-4) | 267,9 (5 semillas) | no disponible |
| connectailab-rl-highj-lunarlander-v2 | DQN + shaping de actitud y frenado horizontal | LunarLander-v2 | no disponible | 270+ (segun el autor) | no disponible |
| connectailab-rl-highj-cartpole-lite-v1 | RL con red reducida un 92,6 % | CartPole | no disponible | 500 (maximo) | no disponible |
| connectailab-rl-highj-cartpole-center-v2 | RL con bloqueo de centrado | CartPole | no disponible | 500 (maximo) | no disponible |

Las alternativas de la misma serie pertenecen al mismo autor y al mismo programa; no se dispone de datos sobre implementaciones DQN de terceros en LunarLander-v2 con los que comparar de forma verificable.

## Limitaciones y advertencias

- El modelo solo opera en LunarLander-v2; no es transferible a otros entornos sin reentrenamiento.
- No incluye penalizacion de velocidad horizontal, lo que provoca un sesgo de aterrizaje hacia la bandera derecha (x ≈ +0,4), reconocido por el autor.
- La puntuacion de 267,9 procede de una evaluacion con 5 semillas declarada por el autor y marcada como no verificada; no hay validacion independiente.
- La licencia no esta disponible, por lo que no puede confirmarse el uso comercial del artefacto.
- El repositorio tiene un tamano de 0,0 GB y 9 descargas, lo que sugiere una validacion externa muy limitada.
- No se documentan sesgos en el sentido de modelos de lenguaje, pero la politica puede presentar comportamientos indeseados fuera de la distribucion de estados vista durante el entrenamiento.
- No apto para produccion en tareas de lenguaje, vision o agentes conversacionales; su uso previsto es experimental y educativo.
- La model card esta redactada principalmente en coreano e ingles, lo que puede dificultar la revision por parte de equipos hispanohablantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minjunglee27/connectailab-rl-highj-lunarlander
- Version v2 de la serie: https://huggingface.co/minjunglee27/connectailab-rl-highj-lunarlander-v2
- Modelo CartPole lite v1: https://huggingface.co/minjunglee27/connectailab-rl-highj-cartpole-lite-v1
- Modelo CartPole center v2: https://huggingface.co/minjunglee27/connectailab-rl-highj-cartpole-center-v2
- Canal de YouTube de CONNECT AI LAB: https://www.youtube.com/@CONNECT-AI-LAB
- Programa de reinforcement learning de AI CITY BUILDERS: https://www.aicitybuilders.com/robot
- Video de la politica en accion: https://huggingface.co/minjunglee27/connectailab-rl-highj-lunarlander-v1/resolve/main/replay.mp4
