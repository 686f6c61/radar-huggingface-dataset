# Amirsammm/Pixelcopter-PLE-v0

## Resumen

Pixelcopter-PLE-v0 es un agente de aprendizaje por refuerzo entrenado con el algoritmo REINFORCE sobre el entorno Pixelcopter de la librería PLE (PyGame Learning Environment). Lo desarrolla el usuario Amirsammm como ejercicio practico de la unidad 4 del curso de Deep Reinforcement Learning de Hugging Face, y se publica en el Hub con el formato estandar de la libreria `reinforce`.

No es un modelo de lenguaje: se trata de una politica neuronal de muy pequeno tamano (9.090 parametros) que recibe el estado del entorno y emite una de dos acciones posibles. Su relevancia es principalmente didactica: sirve como referencia de como se estructura, entrena y publica un agente de policy gradient en el ecosistema de Hugging Face, y permite reproducir el pipeline de evaluacion del curso.

A diferencia de los modelos generativos, sus "capacidades" se limitan a jugar a Pixelcopter, un juego de scroll lateral en el que el agente debe mantener el helicoptero en vuelo evitando obstaculos. La model card declara una recompensa media de 26,333 con una desviacion tipica de 16,916 sobre 30 episodios de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron multicapa (MLP) 7 → 64 → 128 → 2, politica de REINFORCE |
| Parametros totales | 9.090 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | reinforce |
| Entorno | Pixelcopter-PLE-v0 (PyGame Learning Environment) |
| Algoritmo | REINFORCE (policy gradient) |
| Framework de entrenamiento | PyTorch |
| Espacio de acciones | 2 acciones discretas |
| Dimension de entrada | 7 |

## Arquitectura y entrenamiento

La politica es una red neuronal fully connected con dos capas ocultas de 64 y 128 neuronas respectivamente, que mapea un vector de estado de 7 dimensiones a una distribucion de probabilidad sobre 2 acciones discretas. Se entrena con el algoritmo REINFORCE clasico, es decir, policy gradient con retorno descontado y sin linea base explicita ni actor-critico, segun lo indicado en la model card.

Los hiperparametros declarados son: tasa de aprendizaje 0,0001, factor de descuento gamma 0,99 y 13.000 episodios de entrenamiento. No se especifica el numero de pasos totales, el tamano del batch de actualizacion, el uso de normalizacion de retornos ni la presencia de entropia bonus. Tampoco se documenta la composicion del dataset, ya que los datos se generan on-policy interactuando con el simulador.

No se declaran innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, RLHF/DPO u otras); se trata de una implementacion directa del algoritmo para fines formativos.

## Capacidades

- Control de politica en el entorno Pixelcopter-PLE-v0: selecciona entre dos acciones discretas a partir de un estado de 7 dimensiones.
- Aprendizaje por refuerzo on-policy: la politica se entrena exclusivamente con interacciones con el simulador.
- Inferencia ligera: 9.090 parametros permiten ejecucion en CPU sin requisitos apreciables.
- Serializacion en safetensors, compatible con el cargador de la libreria `reinforce`.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio, thinking mode ni capacidades multilingues.
- No procesa texto ni genera lenguaje natural.

## Casos de uso

- Reproduccion del curso de Deep RL de Hugging Face: cargar el agente con la libreria `reinforce` y verificar la recompensa media declarada en la unidad 4.
- Material didactico para policy gradient: usar la red 7 → 64 → 128 → 2 como ejemplo minimo de politica REINFORCE y comparar con variantes con baseline o actor-critico.
- Baseline en experimentos de RL: servir como referencia de rendimiento en Pixelcopter antes de introducir mejoras (ventaja, GAE, PPO).
- Pruebas de integracion del ecosistema `reinforce`: validar pipelines de carga, evaluacion y publicacion en el Hub con un modelo de peso reducido.
- Demostracion de entrenamiento on-policy en entornos PLE: ilustrar como se generan episodios y se actualiza la politica sin replay buffer.
- Docencia y talleres: ejemplo reproducible de como registrar un `model-index` con metricas de evaluacion en una model card.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| Entorno | Pixelcopter-PLE-v0 |
| Episodios de evaluacion | 30 |
| Recompensa media | 26,333 |
| Desviacion tipica | 16,916 |
| Recompensa media menos desviacion | 9,417 |
| Puntuacion requerida (curso) | 5 |
| Verificado | no |

No se han publicado resultados de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos (9.090 parametros en safetensors); el cuello de botella es el renderizado del entorno, no la red.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, GTX 1650 o superior) es mas que suficiente si se desea acelerar el simulador.
- Cabe en cualquier GPU consumer y en CPU sin problemas.
- Opciones de despliegue: libreria `reinforce` de Hugging Face con PyTorch; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; dependen del paso del simulador PLE y del hardware.

## Comparativa con modelos similares

| Modelo | Algoritmo | Parametros | Entorno | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pixelcopter-PLE-v0 (Amirsammm) | REINFORCE | 9.090 | Pixelcopter-PLE-v0 | no disponible | Hugging Face Hub |
| Agentes del curso Deep RL (otros usuarios) | REINFORCE / PPO | orden de 10^3–10^4 | Pixelcopter, CartPole, LunarLander | variable | Hugging Face Hub |
| Implementaciones de referencia PLE | REINFORCE / DQN | variable | Pixelcopter y otros juegos PLE | variable | Repositorios publicos |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Ambito muy restringido: la politica solo es valida para Pixelcopter-PLE-v0; no generaliza a otros entornos ni tareas.
- Varianza alta: la desviacion tipica (16,916) es del mismo orden que la media (26,333), lo que indica una politica inestable entre episodios.
- Metricas no verificadas: el `model-index` marca `verified: false`; los resultados proceden del propio autor.
- Sin licencia declarada: no se especifican condiciones de uso comercial; debe contactarse con el autor antes de cualquier uso en produccion.
- Sin documentacion sobre sesgos, alucinacion o limitaciones de idioma, ya que no es un modelo de lenguaje.
- Entrenamiento de caracter didactico: no se documentan semillas, numero de ejecuciones ni intervalos de confianza, lo que dificulta la reproducibilidad estricta.
- Entorno PLE con dependencias de PyGame: la evaluacion requiere instalar la libreria del entorno, lo que puede complicar el despliegue en entornos sin interfaz grafica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Amirsammm/Pixelcopter-PLE-v0
- Curso Deep RL, unidad 4 (hands-on): https://huggingface.co/learn/deep-rl-course/en/unit4/hands-on
