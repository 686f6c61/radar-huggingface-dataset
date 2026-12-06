# Amirsammm/ppo-LunarLander-v2-from-scratch

## Resumen

PPO LunarLander-v2 From Scratch es una implementación propia del algoritmo Proximal Policy Optimization (PPO) desarrollada en PyTorch por el usuario Amirsammm como parte de la Unit 8 del curso Deep Reinforcement Learning de Hugging Face. No se trata de un modelo de lenguaje ni de una red neuronal preentrenada de propósito general, sino de una política entrenada mediante aprendizaje por refuerzo para resolver el entorno LunarLander de Gymnasium, en el que un agente debe controlar el descenso de un módulo lunar sobre una plataforma.

El agente emplea una arquitectura actor-critic con estimación de ventaja generalizada (GAE), normalización de ventajas, bonus de entropía y recorte del objetivo surrogate característico de PPO. El entrenamiento se realizó durante 1.000.000 de pasos sobre el entorno LunarLander-v3 (el v2 está deprecado en las versiones actuales de Gymnasium), con observaciones de dimensión 8 y un espacio de acciones discreto de 4 elementos.

Su relevancia es fundamentalmente educativa y de referencia: sirve como ejemplo reproducible de una implementación de PPO desde cero, con hiperparámetros documentados y una evaluación independiente de 100 episodios que reporta una recompensa media de 273,73. No debe confundirse con un modelo generativo ni utilizarse fuera del entorno LunarLander sin reentrenamiento.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor-critic (MLP) entrenada con PPO con objetivo surrogate recortado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno con observación de 8 dimensiones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best_model.pt`, `final_model.pt`) |

## Arquitectura y entrenamiento

La arquitectura es un agente actor-critic con dos cabezas (política y función de valor) sobre el vector de observación de 8 dimensiones del entorno LunarLander. El algoritmo PPO emplea objetivo surrogate recortado con coeficiente de clip 0,2, GAE con lambda 0,95, normalización de ventajas, bonus de entropía de 0,01, coeficiente de valor 0,5, recorte de gradiente con norma máxima 0,5 y optimizador Adam con tasa de aprendizaje 0,0003. El descuento gamma es 0,99 y la semilla fija es 42.

El entrenamiento se ejecutó durante 1.000.000 de timesteps con rollouts de 2048 pasos, 10 épocas PPO por actualización y minibatches de 64. Se utilizó una GPU NVIDIA GeForce RTX 5050 Laptop. El autor documenta que el entorno original del curso (LunarLander-v2) está deprecado en la versión instalada de Gymnasium, por lo que el entrenamiento y la evaluación se realizaron sobre LunarLander-v3, manteniendo la etiqueta v2 únicamente por trazabilidad del curso.

## Capacidades

- Control de política en el entorno LunarLander-v3: el agente aprende a encender los propulsores principales y laterales para aterrizar el módulo.
- Toma de decisiones secuenciales con observaciones continuas de 8 dimensiones y 4 acciones discretas.
- Implementación reproducible de PPO desde cero, útil como referencia didáctica.
- Evaluación independiente documentada mediante `evaluate.py` y `evaluation_results.json`.
- No soporta tool calling, function calling, agentes multi-paso fuera del entorno, ni capacidades multilingües.
- No dispone de modo de razonamiento extendido, visión, audio ni generación de texto.

## Casos de uso

- Docencia de aprendizaje por refuerzo: sirve como ejemplo completo y reproducible de PPO con hiperparámetros e implementación visibles, adecuado para cursos y tutoriales.
- Referencia de implementación: desarrolladores que quieran comparar su propia implementación de PPO con una versión funcional y documentada.
- Punto de partida para experimentación: la base de código (`train_ppo.py`, `evaluate.py`) permite modificar hiperparámetros y observar el impacto en la recompensa media.
- Validación de pipelines de RL: útil para comprobar que un entorno Gymnasium, una GPU y las dependencias de PyTorch funcionan correctamente antes de escalar a entornos más complejos.
- Estudio de estabilidad de PPO: el autor reporta media y desviación típica sobre 100 episodios, lo que permite analizar la varianza del aprendizaje con semilla fija.
- Reproducción de resultados del curso: permite verificar la certificación de la Unit 8 Part I del curso de Hugging Face manteniendo la etiqueta LunarLander-v2 por compatibilidad.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Tarea | Dataset/entorno | Metrica | Valor |
|---|---|---|---|
| Reinforcement Learning | LunarLander-v2 (etiqueta del curso; entrenamiento real en v3) | mean_reward | 273,73 +/- 32,16 |
| Reinforcement Learning | LunarLander-v2 (derivado) | mean - std | 241,58 |

La evaluación se realizó sobre 100 episodios independientes. No se aportan comparaciones con otros agentes PPO ni con líneas base adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; la red es una MLP pequeña y cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con soporte CUDA; el autor entrenó en una NVIDIA GeForce RTX 5050 Laptop. Para entrenamiento completo de 1M de timesteps conviene una GPU dedicada, aunque el coste es moderado.
- Cabe en GPU consumer: sí, en cualquier modelo reciente (RTX 30xx, 40xx, 50xx) e incluso en iGPU para inferencia.
- Opciones de despliegue: PyTorch nativo cargando `best_model.pt` o `final_model.pt`; no se documentan exportaciones a ONNX, TorchScript ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PPO LunarLander-v2 From Scratch (este) | PPO custom en PyTorch | LunarLander-v3 | 273,73 +/- 32,16 | no disponible | Hugging Face |
| Implementaciones de referencia de Stable-Baselines3 | PPO estándar | LunarLander-v2/v3 | no disponible en esta ficha | MIT (SB3) | PyPI / GitHub |
| CleanRL PPO | PPO de un solo archivo | LunarLander-v2 | no disponible en esta ficha | MIT (CleanRL) | GitHub |

No se dispone de datos comparativos verificados en la información proporcionada; las alternativas citadas se mencionan por categoría y no por resultados medidos en esta ficha.

## Limitaciones y advertencias

- El agente está entrenado específicamente para LunarLander-v3; no generaliza a otros entornos sin reentrenamiento.
- La etiqueta del benchmark indica LunarLander-v2 pero el entrenamiento real se hizo en v3, lo que puede introducir discrepancias menores en la comparación con resultados del curso.
- La licencia no está declarada, por lo que el uso comercial queda sin marco legal explícito.
- El resultado de recompensa media no está verificado de forma independiente (`verified: false` en el model-index).
- La desviación típica de 32,16 sobre una media de 273,73 indica una varianza considerable entre episodios.
- No es un modelo de lenguaje: no procesa texto, no tiene tokenizador, no soporta instrucciones ni conversación.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque no aplican a este tipo de artefacto.
- El repositorio ocupa 0,0 GB y no se especifican dependencias exactas ni versiones de Gymnasium/PyTorch para reproducir el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Amirsammm/ppo-LunarLander-v2-from-scratch
- Curso Deep Reinforcement Learning de Hugging Face (Unit 8, PPO): https://huggingface.co/learn/deep-rl-course
- Entorno LunarLander de Gymnasium: https://gymnasium.farama.org/environments/box2d/lunar_lander/
- Documentación de PyTorch: https://pytorch.org/docs/stable/index.html
- Repositorio de Gymnasium: https://github.com/Farama-Foundation/Gymnasium
