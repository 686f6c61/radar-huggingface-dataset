# Midnight-Morgan/Rocket-Landing-ML

## Resumen

Rocket-Landing-ML es un proyecto de aprendizaje por refuerzo (RL) que entrena un agente para pilotar un cohete bidimensional en su descenso controlado hasta una plataforma de aterrizaje fija. Lo desarrolla el usuario Midnight-Morgan y se publica en Hugging Face bajo la librería Stable-Baselines3. No es un modelo de lenguaje ni una red neuronal de gran escala: es una política PPO con arquitectura MLP que resuelve una tarea de control continuo en un entorno físico simulado construido con Gymnasium y renderizado con Pygame.

El interés del proyecto reside en su enfoque de entrenamiento en dos fases: primero un calentamiento por imitación (Behavior Cloning) con tres rondas de DAgger a partir de un controlador PD de guiado físico, seguido de un ajuste fino con PPO. Esta combinación permite alcanzar una tasa de aterrizajes seguros del 100% tanto en episodios de evaluación por defecto como en semillas no vistas, con una recompensa media de +252,22 y velocidades de contacto de 2,21 m/s verticales y 0,09 m/s horizontales.

El modelo es relevante como referencia reproducible y didáctica de un pipeline completo de RL: entorno propio, recompensa con modelado por shaping, calentamiento por imitación, ajuste con PPO, evaluación determinista y registro de vídeos. El repositorio ocupa 0,0 GB y está pensado para ejecutarse en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (MlpPolicy) entrenada con PPO de Stable-Baselines3 sobre un entorno Gymnasium 2D |
| Parametros totales | no disponible (red MLP pequeña; el numero exacto no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (modelo de RL en formato .zip de Stable-Baselines3; no se publican variantes GGUF ni ONNX) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | .zip de Stable-Baselines3 (ppo_rocket_final.zip) con checkpoints periódicos en models/checkpoints/ |

## Arquitectura y entrenamiento

La política es una MLP que recibe el estado del entorno (posición, velocidad, ángulo de inclinación, combustible y distancia a la plataforma, según la física implementada en rocket_physics.py) y emite dos acciones continuas: empuje del motor principal en el rango [0, 1] y empuje de los propulsores laterales en el rango [-1, 1]. El entrenamiento sigue tres etapas: (1) Behavior Cloning sobre trayectorias generadas por un controlador PD de guiado físico; (2) tres rondas de DAgger para corregir la distribución de estados visitados; (3) ajuste fino con PPO (con hiperparámetros como lr 3e-5, target_kl 0,008, log_std -2,0 y 250 000 pasos en la configuración de calentamiento). También se ofrece entrenamiento desde cero, currículum y reanudación desde checkpoint.

El sistema de recompensa combina shaping por progreso hacia la plataforma, penalizaciones por distancia al cuadrado, velocidad horizontal y vertical al cuadrado, inclinación al cuadrado, consumo de combustible y tiempo, más un terminal de +100 por aterrizaje seguro y -100 por choque, salida de zona o agotamiento de combustible. Todos los pesos y umbrales son configurables en config.yml. El proyecto incluye pruebas unitarias de física y entorno con pytest, registro en TensorBoard y exportación de curvas de entrenamiento con Matplotlib.

## Capacidades

- Control continuo de un cohete 2D: regulación de descenso vertical y deriva horizontal mediante dos acciones continuas.
- Aterrizaje seguro autónomo: cumple umbrales configurables de velocidad vertical, velocidad horizontal e inclinación antes de tocar la plataforma.
- Generalización a condiciones no vistas: 100/100 aterrizajes seguros en semillas no vistas (--seed 5000).
- Política determinista apta para evaluación reproducible y para registro de vídeos GIF/MP4.
- Entrenamiento configurable: PPO desde cero, calentamiento BC + DAgger, currículum, reanudación y ajuste de hiperparámetros.
- Integración con Gymnasium: el entorno RocketLandingEnv puede usarse de forma independiente para experimentos propios.
- No soporta tool calling, agentes multi-paso, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Docencia de aprendizaje por refuerzo: el repositorio sirve como ejemplo completo y ejecutable de un pipeline BC + DAgger + PPO, con notebooks de prueba de entorno, entrenamiento y evaluación que permiten seguir el flujo paso a paso en CPU.
- Investigación en control continuo: el entorno RocketLandingEnv y el sistema de recompensa configurable permiten experimentar con variantes de shaping, currículum y umbrales de aterrizaje sin reescribir la física.
- Benchmark de algoritmos de RL: al tener una métrica clara (tasa de aterrizajes seguros, recompensa media, velocidades de contacto), sirve para comparar PPO con SAC, TD3 o DQN en una tarea de control continuo con dinámica no trivial.
- Prototipado de pipelines de imitación: las rutinas de BC y DAgger (bc_warmstart.py) son reutilizables para inicializar políticas en otros entornos Gymnasium con controlador experto disponible.
- Demostraciones y material divulgativo: el renderizado con Pygame y la exportación de vídeos permiten generar clips de aterrizajes para presentaciones, clases o artículos técnicos.
- Validación de infraestructura de entrenamiento: el proyecto incluye TensorBoard, checkpoints periódicos, CSV de métricas y pruebas con pytest, lo que lo hace útil para probar flujos de experimentación y reproducibilidad en máquinas sin GPU.

## Benchmarks y rendimiento

Los datos publicados en la model card son los siguientes (política ppo_rocket_final.zip, evaluación determinista):

| Suite de evaluacion | Aterrizajes seguros | Choques / timeouts | Recompensa media | Vel. vertical media | Vel. horizontal media | Inclinacion media |
|---|---|---|---|---|---|---|
| Por defecto (50 episodios) | 50/50 (100,0%) | 0/0 | +252,22 +/- 7,49 | 2,21 m/s | 0,09 m/s | 0,18° |
| Semillas no vistas (100 episodios, --seed 5000) | 100/100 (100,0%) | 0/0 | +251,81 +/- 7,43 | 2,22 m/s | 0,07 m/s | 0,19° |

No se han publicado comparaciones con otros algoritmos ni resultados en benchmarks estándar de RL en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el proyecto está declarado como CPU-ready; una política MLP pequeña no requiere GPU.
- VRAM estimada: no aplica en la práctica; no se publica una cifra concreta.
- GPU recomendadas: no necesarias; cualquier GPU compatible con PyTorch puede acelerar el entrenamiento, pero no se especifican modelos concretos.
- Cabe en cualquier equipo de consumo: el repositorio ocupa 0,0 GB y las dependencias son Python 3.10+, Gymnasium, Stable-Baselines3, PyTorch, Pygame, NumPy, Matplotlib, TensorBoard, PyYAML y pytest.
- Opciones de despliegue: ejecución local con Python (evaluation/evaluate_agent.py), notebooks de Jupyter y renderizado con Pygame; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Algoritmo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rocket-Landing-ML | Politica RL (MLP) | Cohete 2D propio (Gymnasium) | BC + DAgger + PPO | MIT | Hugging Face, 47 descargas |
| Modelos de RL de Gymnasium (p. ej. LunarLander) | Politica RL | Entorno estandar de Gymnasium | PPO / DQN | MIT | Repositorios de ejemplo y tutoriales |
| Proyectos de RL para control de cohetes en 3D | Politica RL | Simuladores 3D | PPO / SAC | variable | Repositorios de investigacion |

No se dispone de datos de rendimiento comparables publicados para alternativas en la información proporcionada; la comparación se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- Ámbito muy restringido: resuelve un único entorno 2D con física simplificada; no generaliza a otros dominios sin reentrenamiento.
- Sin variabilidad ambiental: no incluye viento estocástico ni plataformas móviles (figuran como mejoras futuras), por lo que el 100% de aterrizajes refleja condiciones controladas.
- Sin datos de sesgo ni alucinación: no aplica al no ser un modelo generativo de lenguaje, pero tampoco se publican análisis de robustez ante perturbaciones.
- Licencia MIT: permite uso comercial y modificación con atribución; conviene conservar el aviso de copyright.
- Reproducibilidad dependiente de la configuración: los resultados dependen de config.yml y de las semillas; no se publican todos los hiperparámetros exactos del modelo final.
- Sin soporte multilingüe, tool calling ni agentes: no debe evaluarse como modelo de lenguaje.
- Documentación incompleta: el README se corta en la sección de mejoras futuras y no se publican el número de parámetros ni detalles completos del dataset de imitación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Midnight-Morgan/Rocket-Landing-ML
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
