# elliemci/ppo-LunarLander-v2

## Resumen

`elliemci/ppo-LunarLander-v2` no es un modelo de lenguaje, sino un agente de aprendizaje por refuerzo profundo entrenado con Proximal Policy Optimization (PPO) para resolver el entorno `LunarLander-v3` de Gymnasium (acciones discretas). El objetivo del entorno es controlar el módulo lunar y aterrizarlo suavemente entre dos banderas, gestionando empuje principal, propulsores laterales y consumo de combustible. Lo publica el usuario elliemci como parte del Unit 1 del curso Deep RL de Hugging Face.

El agente utiliza la implementación PPO de Stable-Baselines3 con una política `MlpPolicy` (perceptrón multicapa), entrenada durante aproximadamente 1.015.808 pasos sobre 16 entornos paralelos. El repositorio tiene un tamaño de 0,0 GB (los pesos son un fichero zip de Stable-Baselines3 de pocos megabytes), lo que refleja la escala reducida del problema.

Su relevancia es fundamentalmente didáctica y de referencia: sirve como ejemplo reproducible de un pipeline completo de RL (entrenamiento, evaluación y publicación en el Hub) y como punto de partida para comparar hiperparámetros o algoritmos en un entorno de control continuo-discreto. No es un modelo generativo ni tiene capacidades de lenguaje, visión o razonamiento simbólico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptrón multicapa (MlpPolicy) entrenado con PPO; agente de RL, no transformer |
| Parametros totales | no disponible (pesos de una MLP pequeña; el repo pesa 0,0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (observación de 8 dimensiones por paso en LunarLander-v3) |
| Tipos de cuantizacion | no disponible (no aplica a este tipo de modelo) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | fichero zip de Stable-Baselines3 (`ppo-LunarLander-v2.zip`) |
| Entorno | LunarLander-v3 (Gymnasium, acciones discretas) |
| Algoritmo | PPO (Stable-Baselines3 2.7.0) |
| Espacio de acciones | discreto (4 acciones: nada, izquierda, principal, derecha) |
| Espacio de observaciones | 8 dimensiones continuas |
| Timesteps de entrenamiento | 1.015.808 (1.000.000 solicitados) |
| Entornos paralelos | 16 |

## Arquitectura y entrenamiento

El agente es una política neuronal `MlpPolicy` entrenada con PPO, el algoritmo de gradiente de política con recorte (clip range 0,2) de Stable-Baselines3. La red toma las 8 dimensiones de observación del entorno LunarLander-v3 (posición, velocidad, ángulo, velocidad angular, contacto con el suelo y estado de las patas) y produce una distribución sobre las 4 acciones discretas. No hay innovaciones arquitectónicas destacables: es una MLP estándar con función de valor y política compartidas o separadas según la configuración por defecto de Stable-Baselines3.

El entrenamiento se realizó durante 1.015.808 timesteps con 16 entornos paralelos, rollouts de 1024 pasos, batch size 64 y 4 épocas por actualización. Hiperparámetros clave: learning rate 3e-4, gamma 0,999, GAE lambda 0,98, coeficiente de entropía 0,01, coeficiente de valor 0,5 y norma máxima de gradiente 0,5. Se usaron Stable-Baselines3 2.7.0, Gymnasium 1.2.1, PyTorch 2.8.0 y Python 3.12.12. No se indica uso de RLHF, DPO ni decodificación especulativa (no aplica).

## Capacidades

- Control de un módulo lunar en el entorno LunarLander-v3: aterrizaje suave entre banderas con acciones discretas.
- Política determinista evaluable con `evaluate_policy` de Stable-Baselines3.
- Reproducibilidad: incluye `results.json`, `data`, `system_info.txt` y un notebook de entrenamiento.
- Integración con `huggingface_sb3` para cargar pesos desde el Hub.
- No soporta tool calling, function calling, agentes multi-paso generales, capacidades multilingües, visión, audio ni modo de razonamiento.
- No es un modelo de lenguaje: no genera texto ni código.

## Casos de uso

- Docencia y aprendizaje de RL: el agente sirve como ejemplo completo de entrenamiento PPO en un entorno clásico, con notebook e hiperparámetros documentados, ideal para el Unit 1 del curso Deep RL de Hugging Face.
- Reproducción de experimentos: permite comparar variaciones de hiperparámetros (learning rate, gamma, entropía) manteniendo el resto fijo, gracias a que los ajustes están registrados en la model card.
- Evaluación de algoritmos de RL: se puede usar como baseline PPO frente a otros algoritmos (A2C, DQN, SAC) en LunarLander-v3 para medir diferencias de recompensa media.
- Pruebas de infraestructura de RL: sirve para validar pipelines de entrenamiento paralelo (16 entornos), logging y publicación en el Hub antes de escalar a entornos más complejos.
- Demostración de despliegue de agentes en el Hub: el código de carga con `huggingface_sb3` y `PPO.load` es un ejemplo práctico de distribución de políticas entrenadas.
- Benchmark de entornos Gymnasium: útil para verificar la integración de `gymnasium[box2d]` y la compatibilidad de versiones (Gymnasium 1.2.1, PyTorch 2.8.0).
- Referencia para comparar entornos v2 vs v3: la model card aclara que el nombre del repo menciona "v2" pero el entorno real es v3, lo que ayuda a evitar confusiones en experimentos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados, `verified: false`):

| Algoritmo | Entorno | Metrica | Valor |
|---|---|---|---|
| PPO | LunarLander-v3 | mean_reward (10 episodios, determinista) | 273,36 ± 16,71 |

No se han publicado otros resultados de benchmarks en la información disponible. No se dispone de comparación con otros agentes en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es una MLP pequeña y cabe holgadamente en cualquier GPU consumer, e incluso puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch (por ejemplo, RTX 3060 o superior) es más que suficiente. Para entrenamiento, una GPU consumer basta.
- Cabe en GPU consumer: sí, sin restricciones prácticas.
- Opciones de despliegue: Stable-Baselines3 (carga con `PPO.load`), `huggingface_sb3` para descarga desde el Hub, Gymnasium con `box2d` para el entorno.
- Latencia y throughput: no disponibles; al ser un entorno de control paso a paso, la latencia depende del bucle de simulación, no del modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elliemci/ppo-LunarLander-v2 | PPO + MLP | LunarLander-v3 | 273,36 ± 16,71 | no disponible | Hugging Face Hub |
| Otros agentes PPO en LunarLander | PPO + MLP | LunarLander-v2/v3 | no disponible | variable | Hugging Face Hub |
| Algoritmos alternativos (A2C, DQN) | RL | LunarLander | no disponible | variable | Stable-Baselines3 |

No se dispone de datos comparativos publicados en la información proporcionada para establecer una comparación cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Específico de un único entorno: solo funciona en LunarLander-v3; no generaliza a otras tareas.
- No es un modelo de lenguaje: no procesa texto, no responde preguntas ni genera código.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de reutilizarlo en producción.
- Resultados no verificados: el benchmark tiene `verified: false` y se basa en solo 10 episodios, por lo que la varianza puede ser alta.
- Nomenclatura confusa: el repo se llama "v2" pero el entorno es "v3"; hay que asegurarse de usar Gymnasium con la versión correcta.
- Dependencias frágiles: requiere versiones concretas de Stable-Baselines3, Gymnasium y PyTorch; cambios de versión pueden alterar la reproducibilidad.
- Sin información sobre sesgos ni alucinaciones: no aplica en el sentido habitual, pero el agente puede fallar en estados no vistos durante el entrenamiento.
- Sin garantías de robustez fuera de la distribución de entrenamiento; el rendimiento puede degradarse con perturbaciones del entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elliemci/ppo-LunarLander-v2
- Replay completo: https://huggingface.co/elliemci/ppo-LunarLander-v2/blob/main/replay.mp4
- Resultados: https://huggingface.co/elliemci/ppo-LunarLander-v2/blob/main/results.json
- Notebook de entrenamiento: https://github.com/elliemci/deep-rl/blob/main/units/unit1-ppo-lunarlander/lunarlander.ipynb
- Código del proyecto: https://github.com/elliemci/deep-rl/tree/main/units/unit1-ppo-lunarlander
- Curso Deep RL (Unit 1): https://huggingface.co/learn/deep-rl-course/unit1/introduction
