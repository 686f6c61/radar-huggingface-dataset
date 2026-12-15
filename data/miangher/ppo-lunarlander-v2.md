# miangher/ppo-LunarLander-v2

## Resumen

`miangher/ppo-LunarLander-v2` es un agente de aprendizaje por refuerzo entrenado con el algoritmo PPO (Proximal Policy Optimization) sobre el entorno LunarLander-v2 de Gymnasium. Lo publica el usuario miangher como practica de la unidad 1 del curso de aprendizaje por refuerzo de Hugging Face, con entrenamiento y evaluacion automatizados localmente con asistencia de OpenAI Codex. Los pesos se entrenaron desde cero.

No es un modelo de lenguaje ni un modelo fundacional: es una politica neuronal pequena que mapea observaciones del simulador LunarLander a acciones discretas (no hacer nada, encender motor izquierdo, encender motor principal, encender motor derecho). Su relevancia es exclusivamente educativa y de referencia para validar pipelines de entrenamiento con Stable-Baselines3.

Tras 660.000 pasos de entrenamiento, el agente alcanza una recompensa media de 227,0960 con una desviacion estandar poblacional de 23,2606 en 50 episodios, superando el umbral de 200 que marca la practica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal MLP para PPO (Stable-Baselines3), no disponible el detalle de capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de refuerzo, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ZIP de Stable-Baselines3 (`model.zip`), cargable con `PPO.load` |

## Arquitectura y entrenamiento

El agente se entrena con PPO, un algoritmo de gradiente de politica con recorte de la funcion objetivo (clipped surrogate objective) y actualizaciones limitadas por episodio, implementado en Stable-Baselines3 2.4.1 sobre Gymnasium 0.29.1 con Box2D. La politica y la funcion de valor son redes neuronales pequenas, aunque la model card no detalla el numero de capas, unidades ni hiperparametros concretos.

El entrenamiento se ejecuto durante 660.000 pasos de entorno, partiendo de pesos inicializados aleatoriamente (entrenamiento desde cero). No se menciona uso de RLHF, DPO ni tecnicas de ajuste fino; tampoco se documenta composicion de datos porque el aprendizaje es puramente por interaccion con el simulador. La evaluacion se realizo sobre 50 episodios y los retornos individuales, junto con la suma SHA-256 de los pesos, se guardan en `eval.json` dentro del repositorio.

## Capacidades

- Control de un agente en el simulador LunarLander-v2 mediante observaciones continuas de 8 dimensiones y 4 acciones discretas.
- Inferencia determinista con `predict(obs, deterministic=True)` usando la libreria Stable-Baselines3.
- Ejecucion en CPU sin necesidad de GPU, dado el tamano reducido de la politica.
- Reproducibilidad parcial: la model card advierte que los resultados corresponden a esa ejecucion concreta y pueden variar con otras semillas.
- No soporta generacion de texto, razonamiento simbolico, codigo, vision, audio, tool calling ni agentes multi-paso fuera del entorno de simulacion.

## Casos de uso

- Docencia y practicas de aprendizaje por refuerzo: sirve como solucion de referencia para la unidad 1 del curso de RL de Hugging Face, permitiendo a estudiantes comparar sus propios entrenamientos PPO contra una politica que supera el umbral de 200 puntos.
- Validacion de pipelines de entrenamiento con Stable-Baselines3: al incluir `eval.json` con retornos individuales y hash de pesos, es util para verificar que un entorno de ejecucion (Gymnasium 0.29.1 + Box2D) reproduce los resultados esperados.
- Pruebas de integracion de entornos Gymnasium: permite comprobar que la instalacion de Box2D y las dependencias de Gymnasium funcionan correctamente antes de lanzar entrenamientos mas costosos.
- Benchmarking de infraestructura de RL: con 660.000 pasos y una politica pequena, sirve para medir throughput de simulacion en CPU y comparar configuraciones de maquina.
- Ejemplo de publicacion en Hugging Face Hub: demuestra el flujo completo de subir un modelo de Stable-Baselines3 con `model-index` y metadatos de evaluacion, util como plantilla para otros autores.
- Analisis de varianza entre semillas: al documentar la desviacion estandar poblacional (23,2606), permite estudiar la sensibilidad del algoritmo PPO a la inicializacion en este entorno concreto.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Entorno | Metrica | Valor |
|---|---|---|---|
| Reinforcement Learning | LunarLander-v2 | Mean reward | 227,0960 +/- 23,2606 |

La evaluacion se realizo sobre 50 episodios tras 660.000 pasos de entrenamiento. El umbral de la practica es 200, por lo que el agente lo supera con un margen de 27,0960 puntos en la media. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; la politica es pequena y se ejecuta en CPU.
- GPU recomendadas: ninguna en particular; el autor indica cargar el modelo con `device="cpu"`.
- Cabe en cualquier equipo consumer, incluso sin GPU dedicada.
- Opciones de despliegue: carga directa con `PPO.load("model.zip", device="cpu")` de Stable-Baselines3 2.4.1 sobre Gymnasium 0.29.1 con Box2D. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; dependen del entorno de simulacion y no se reportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| miangher/ppo-LunarLander-v2 | PPO (Stable-Baselines3) | LunarLander-v2 | 227,0960 +/- 23,2606 | no disponible | Hugging Face Hub |
| Alternativas PPO/DQN para LunarLander-v2 | PPO/DQN | LunarLander-v2 | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada. Cualquier agente PPO o DQN entrenado sobre LunarLander-v2 que supere el umbral de 200 seria directamente comparable en la metrica de recompensa media, pero no se han facilitado resultados de terceros.

## Limitaciones y advertencias

- Modelo educativo limitado al simulador LunarLander-v2; no generaliza a otros entornos ni tareas.
- Los resultados corresponden a una unica ejecucion y pueden variar con otras semillas, segun advierte el propio autor.
- La licencia no esta declarada, por lo que el uso comercial queda sin marco legal explicito y conviene contactar con el autor antes de reutilizarlo.
- No se incluyen los recursos del entorno; es necesario instalar Gymnasium 0.29.1 con Box2D y Stable-Baselines3 2.4.1 para reproducir la inferencia.
- No hay informacion sobre sesgos, alucinacion ni comportamiento fuera de distribucion porque el modelo no genera texto ni toma decisiones fuera del simulador.
- El `model-index` marca los resultados como no verificados (`verified: false`); la recompensa media es un dato declarado por el autor.
- El repositorio ocupa 0.0 GB segun los metadatos, lo que sugiere un paquete muy pequeno; no hay garantia de que incluya todos los artefactos auxiliares mencionados (`eval.json`) mas alla de lo indicado en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/miangher/ppo-LunarLander-v2
- Curso de aprendizaje por refuerzo de Hugging Face (unidad 1): https://huggingface.co/learn/deep-rl-course/en/unit0/introduction
