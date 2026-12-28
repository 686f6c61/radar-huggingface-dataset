# Arnty/ppo-LunarLander-v2

## Resumen

Arnty/ppo-LunarLander-v2 es un agente de aprendizaje por refuerzo entrenado con el algoritmo PPO (Proximal Policy Optimization) sobre el entorno LunarLander-v2 de Gymnasium, publicado en Hugging Face por el usuario Arnty. No es un modelo de lenguaje ni una red neuronal de propósito general: es una política entrenada para controlar un módulo de aterrizaje lunar en un entorno de simulación 2D discreto, con el objetivo de aterrizar de forma segura entre dos banderas.

El modelo se ha creado con la librería stable-baselines3 y se distribuye en formato compatible con dicha librería y con el paquete huggingface_sb3 para su carga desde el Hub. El repositorio ocupa 0.0 GB, lo que indica que los pesos son muy ligeros, y la model card no incluye código de uso ni hiperparámetros de entrenamiento detallados.

Su relevancia es limitada fuera del ámbito educativo y de experimentación: sirve como ejemplo de referencia para demostrar el flujo de trabajo de entrenamiento, registro y publicación de agentes de refuerzo con stable-baselines3 en el Hub de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de red neuronal (MLP) entrenada con PPO mediante stable-baselines3 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entorno de observación continua de 8 dimensiones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | Pesos de stable-baselines3 (archivo .zip) |
| Algoritmo | PPO (Proximal Policy Optimization) |
| Entorno | LunarLander-v2 |
| Libreria | stable-baselines3 |

## Arquitectura y entrenamiento

El agente se ha entrenado con PPO, un algoritmo de gradiente de política con recorte de la función objetivo (clipped surrogate objective), implementado en stable-baselines3. La política es una red neuronal multicapa (MLP) que recibe el vector de observación del entorno LunarLander-v2 (8 variables continuas: posición, velocidad, ángulo, velocidad angular y contacto con las patas) y produce una acción discreta entre cuatro posibles (no hacer nada, encender motor principal, encender motor lateral izquierdo o derecho).

No se dispone de información sobre el número de pasos de entrenamiento, la arquitectura exacta de la red (capas y neuronas), los hiperparámetros de PPO (learning rate, gamma, clip range, entropía) ni la composición de los episodios utilizados. La model card no documenta el proceso de entrenamiento ni incluye código de reproducción. El resultado declarado por el autor es una recompensa media de 259.63 ± 20.10, que se encuentra por encima del umbral de 200 que se suele considerar resuelto en LunarLander-v2.

## Capacidades

- Control de un agente en el entorno LunarLander-v2: aterrizaje del módulo entre dos banderas minimizando el uso de combustible y evitando colisiones.
- Política discreta de 4 acciones sobre observaciones continuas de 8 dimensiones.
- Inferencia mediante stable-baselines3 (`model.predict(obs)`).
- Carga directa desde el Hub con `huggingface_sb3.load_from_hub`.
- No soporta tool calling, ni agentes multi-paso, ni capacidades multilingües, ni visión, ni audio, ni modo de razonamiento.

## Casos de uso

- Docencia y aprendizaje de RL: ejemplo reproducible para mostrar cómo entrenar y publicar un agente PPO con stable-baselines3 en el Hub de Hugging Face.
- Evaluación de entornos Gymnasium: agente de referencia para comparar el rendimiento de otros algoritmos (DQN, A2C, SAC) en LunarLander-v2.
- Pruebas de integración de pipelines de RL: validar el flujo de carga de pesos desde el Hub con `huggingface_sb3` en scripts de evaluación.
- Benchmarking interno de librerías: usar la recompensa declarada (259.63 ± 20.10) como línea base al reentrenar PPO con distintos hiperparámetros.
- Demostraciones interactivas: renderizar el agente en un entorno local para visualizar la política aprendida en charlas o talleres.
- Investigación de robustez: someter al agente a variaciones del entorno (ruido en observaciones, viento, gravedad) para estudiar la generalización de políticas PPO.

## Benchmarks y rendimiento

| Algoritmo | Entorno | Metrica | Valor | Verificado |
|---|---|---|---|---|
| PPO | LunarLander-v2 | mean_reward | 259.63 +/- 20.10 | No |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB; la política es una MLP pequeña y los pesos ocupan pocos kilobytes.
- GPU recomendadas: no requiere GPU; funciona en CPU sin problemas.
- Cabe en cualquier GPU consumer (RTX 3050, RTX 4090, etc.) y en equipos sin GPU.
- Opciones de despliegue: carga con stable-baselines3 (`PPO.load`) o mediante `huggingface_sb3.load_from_hub`; no es compatible con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; al tratarse de una MLP de tamaño reducido, la inferencia por paso es del orden de microsegundos a milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arnty/ppo-LunarLander-v2 | PPO | LunarLander-v2 | no disponible | no disponible | Hugging Face |
| sb3/ppo-LunarLander-v2 | PPO | LunarLander-v2 | no disponible | no disponible | Hugging Face (organizacion stable-baselines3) |
| sb3/dqn-LunarLander-v2 | DQN | LunarLander-v2 | no disponible | no disponible | Hugging Face (organizacion stable-baselines3) |

Los agentes de la organizacion `sb3` en Hugging Face son las alternativas de referencia más habituales para el mismo entorno; no se dispone de sus métricas en la información proporcionada para comparar rendimiento directamente.

## Limitaciones y advertencias

- Modelo específico para LunarLander-v2: no generaliza a otros entornos ni tareas.
- La recompensa declarada (259.63 ± 20.10) no está verificada (`verified: false`); conviene reproducir la evaluación antes de usarla como referencia.
- No se documentan hiperparámetros ni proceso de entrenamiento, lo que dificulta la reproducibilidad.
- La model card incluye una sección de uso con "TODO: Add your code" y un ejemplo incompleto, por lo que el código de carga debe escribirse manualmente.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Sin información sobre sesgos, robustez ante perturbaciones o comportamiento fuera de distribución.
- No es un modelo de lenguaje: no debe emplearse para tareas de generación de texto, código o razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Arnty/ppo-LunarLander-v2
- stable-baselines3: https://github.com/DLR-RM/stable-baselines3
- huggingface_sb3: https://github.com/huggingface/huggingface_sb3
- Entorno LunarLander-v2 (Gymnasium): https://gymnasium.farama.org/environments/box2d/lunar_lander/
