# eorikun/ppo-LunarLander-v2-cleanrl

## Resumen

Este repositorio contiene un agente de aprendizaje por refuerzo entrenado con el algoritmo Proximal Policy Optimization (PPO) para resolver el entorno LunarLander-v3 de Gymnasium (anteriormente conocido como LunarLander-v2). El modelo ha sido desarrollado por el usuario eorikun como parte de la Unidad 8 del Deep RL Course, implementando PPO desde cero siguiendo el estilo de CleanRL, una de las referencias mas habituales para implementaciones educativas y reproducibles de algoritmos de RL profundo.

No se trata de un modelo de lenguaje ni de un modelo generativo: es una politica neuronal que mapea observaciones del entorno (estado de la nave lunar: posicion, velocidad, angulo, contacto con el suelo) a acciones discretas (no hacer nada, encender motor izquierdo, motor principal o motor derecho). El objetivo es aterrizar la nave de forma segura en la plataforma de aterrizaje entre dos banderas, penalizando el uso excesivo de combustible y los accidentes.

La relevancia de este modelo es fundamentalmente didactica y de referencia: demuestra una implementacion funcional de PPO con hiperparametros bien documentados (4 millones de timesteps, 16 entornos paralelos, GAE con lambda 0.98, clipping de 0.2) y un resultado de recompensa media de 247.13 ± 31.99 sobre 20 episodios evaluados de forma greedy, lo que supera el umbral de 200 considerado habitualmente como "resuelto" para este entorno. El tamano del repositorio es de 0.0 GB, lo que sugiere pesos muy ligeros (tipicamente una MLP de dos capas ocultas de 64 unidades).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal fully-connected (MLP) como politica actor-critica para PPO |
| Parametros totales | no disponible (tipicamente ~10-20K para MLP 64x64 en LunarLander) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL, observacion de 8 dimensiones) |
| Tipos de cuantizacion | no disponible (no aplica a este tipo de modelo) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 0.0 GB; presumiblemente checkpoint PyTorch) |

## Arquitectura y entrenamiento

El agente emplea PPO, un algoritmo de gradiente de politica con region de confianza aproximada mediante clipping de la ratio de probabilidades. La implementacion sigue el estilo CleanRL: un unico fichero con la logica de entrenamiento, sin abstracciones de frameworks como Stable Baselines3, lo que facilita la lectura y reproduccion. La politica y la funcion de valor se implementan como redes separadas o compartidas (no se especifica en la model card) con dos capas ocultas de 64 unidades, la arquitectura canonica para LunarLander.

Los hiperparametros documentados incluyen: learning rate 2.5e-4 con annealing, 16 entornos paralelos, 512 pasos por entorno por rollout (batch de 8192), 32 minibatches de 256, 4 epocas de actualizacion por rollout, coeficiente de entropia 0.01, coeficiente de value function 0.5, clipping de 0.2, GAE con gamma 0.999 y lambda 0.98, normalizacion de ventajas y clipping de la loss de valor. El entrenamiento se ejecuto durante 4.000.000 de timesteps totales con semilla 1 y modo determinista de PyTorch. No se menciona uso de RLHF, DPO ni tecnicas de alineacion, ya que no aplican a este dominio.

## Capacidades

- Control de politica discreta en el entorno LunarLander-v3: selecciona entre 4 acciones (nada, motor izquierdo, motor principal, motor derecho) a partir de observaciones de 8 dimensiones.
- Aprendizaje por refuerzo con PPO: politica entrenada con GAE, clipping y normalizacion de ventajas.
- Evaluacion greedy: el agente puede desplegarse en modo determinista (argmax de la politica) para evaluacion reproducible.
- Reproducibilidad: semilla fija, modo determinista de PyTorch y configuracion completa de hiperparametros documentada.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingues, vision, audio ni modos de razonamiento extendido, al no ser un modelo de lenguaje.
- Compatible con el ecosistema Gymnasium y con el wrapper de evaluacion de CleanRL.

## Casos de uso

- Docencia y aprendizaje de RL profundo: sirve como ejemplo funcional y reproducible de PPO desde cero, util para estudiantes que cursan la Unidad 8 del Deep RL Course o equivalentes.
- Baseline para experimentacion con PPO: punto de partida para comparar variantes (diferentes coeficientes de entropia, clipping, numero de entornos) sobre LunarLander-v3.
- Verificacion de pipelines de entrenamiento: al estar implementado en estilo CleanRL, es util para validar que un entorno, un wrapper o una configuracion de logging funcionan correctamente antes de escalar a entornos mas complejos.
- Investigacion en reproducibilidad: la semilla fija y la configuracion completa permiten replicar el resultado de 247.13 ± 31.99 y estudiar la varianza entre ejecuciones.
- Demostracion de agentes en entornos de control continuo-discreto: util en charlas, tutoriales o notebooks para ilustrar como una politica neuronal resuelve una tarea de control.
- Benchmark interno de algoritmos de RL: comparar PPO con SAC, A2C o DQN sobre el mismo entorno usando este agente como referencia de rendimiento.
- Integracion en cursos o talleres de RL: el checkpoint puede cargarse rapidamente y evaluarse en CPU (la configuracion indica cuda: False), lo que facilita su uso en entornos docentes sin GPU.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Algoritmo | Entorno | Metrica | Valor |
|---|---|---|---|
| PPO | LunarLander-v3 | mean_reward (20 episodios, greedy) | 247.13 ± 31.99 |

El umbral habitual para considerar LunarLander "resuelto" es una recompensa media de 200 sobre 100 episodios consecutivos; el resultado declarado supera ese umbral, aunque la evaluacion se realizo sobre 20 episodios y no esta verificada de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; la politica es una MLP de pocos miles de parametros.
- GPU recomendadas: no requiere GPU; el propio autor entreno con cuda: False (CPU).
- Cabe en cualquier GPU consumer (RTX 3050, RTX 4090, etc.) e incluso en CPU sin problemas de latencia.
- Opciones de despliegue: carga directa del checkpoint PyTorch, integracion con Gymnasium para evaluacion, o exportacion a ONNX si se necesita servir la politica en produccion.
- Latencia y throughput: no disponibles de forma oficial; para una MLP de este tamano la inferencia por paso es del orden de microsegundos en CPU moderna.
- Almacenamiento: el repositorio ocupa 0.0 GB, por lo que el checkpoint es muy ligero.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eorikun/ppo-LunarLander-v2-cleanrl | PPO (CleanRL) | LunarLander-v3 | 247.13 ± 31.99 | no disponible | Hugging Face |
| ThomasSimonini/ppo-LunarLander-v2 | PPO (Stable Baselines3) | LunarLander-v2 | no disponible en esta busqueda | no disponible | Hugging Face |
| sb3/ppo-LunarLander-v2 (referencia SB3) | PPO (SB3) | LunarLander-v2 | no disponible en esta busqueda | MIT (SB3) | Hugging Face / RL Zoo |

La comparativa se limita a alternativas conocidas del ecosistema; no se dispone de resultados numericos verificados de los competidores en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- Modelo altamente especifico: solo funciona en LunarLander-v3 (y presumiblemente v2), no es transferible a otros entornos sin reentrenamiento.
- Resultado no verificado: el model-index marca verified: false, por lo que la recompensa de 247.13 ± 31.99 no ha sido validada de forma independiente.
- Evaluacion limitada: solo 20 episodios greedy; la varianza (± 31.99) es considerable y el resultado podria no mantenerse en evaluaciones mas largas.
- Licencia no disponible: no se especifica licencia, lo que impide determinar si el uso comercial esta permitido; se recomienda contactar con el autor antes de cualquier uso productivo.
- Sin documentacion de sesgos ni de robustez: al ser un agente de RL en un entorno simulado, no aplican sesgos sociales, pero tampoco se documenta robustez frente a perturbaciones del entorno.
- Riesgo de sobreajuste a la semilla: al usar semilla fija y modo determinista, el agente podria estar optimizado para una unica trayectoria de entrenamiento; no se reportan resultados multi-semilla.
- No apto para produccion en dominios reales: el entorno es un simulador 2D simplificado; no debe extrapolarse a control de drones o aeronaves reales sin validacion adicional.
- Repositorio vacio o casi vacio (0.0 GB): conviene verificar que el checkpoint este efectivamente subido antes de intentar cargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eorikun/ppo-LunarLander-v2-cleanrl
- CleanRL (implementacion de referencia): https://github.com/vwxyzjn/cleanrl
- Deep RL Course (Unidad 8, PPO): https://huggingface.co/learn/deep-rl-course/unit8/introduction
- Entorno LunarLander-v3 (Gymnasium): https://gymnasium.farama.org/environments/box2d/lunar_lander/
- Paper original de PPO: https://arxiv.org/abs/1707.06347
- Stable Baselines3 (alternativa de implementacion): https://github.com/DLR-RM/stable-baselines3
