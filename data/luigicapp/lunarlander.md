# luigicapp/lunarLander

## Resumen

`luigicapp/lunarLander` es un agente de aprendizaje por refuerzo entrenado con el algoritmo PPO (Proximal Policy Optimization) sobre el entorno `LunarLander-v2` de Gymnasium, publicado en Hugging Face Hub por el usuario `luigicapp`. El artefacto se distribuye con la librería `stable-baselines3`, la implementación de referencia de algoritmos de RL en PyTorch mantenida por el DLR-RM, y sigue el formato habitual de los modelos subidos con el *tracker* de `stable-baselines3`.

No se trata de un modelo de lenguaje: es una política neuronal (policy network) que mapea el vector de observaciones del entorno (posición, velocidad, ángulo, contacto con las patas y estado de los propulsores) a una de las cuatro acciones discretas disponibles: no hacer nada, encender el motor principal o encender uno de los dos motores laterales. El objetivo del entorno es aterrizar una nave en una plataforma entre dos banderas minimizando el consumo de combustible y los impactos.

Su relevancia es limitada fuera del ámbito educativo y de experimentación en RL: el repositorio tiene 0 descargas y 0 likes, el tamaño del repo es de 0,0 GB y la model card está sin completar (el bloque de uso contiene un `TODO`). Sirve como ejemplo reproducible de un pipeline de entrenamiento PPO con Stable-Baselines3 y de cómo se registra un `model-index` con métricas de recompensa media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de PPO (Stable-Baselines3); capas y tamaños no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL con observación de 8 dimensiones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | artefacto de Stable-Baselines3 (`.zip`), según la librería declarada |

## Arquitectura y entrenamiento

El agente se entrena con PPO, un algoritmo *on-policy* de gradiente de política con recorte (*clipping*) de la ratio de probabilidades para limitar la magnitud de cada actualización. En Stable-Baselines3, la política por defecto para entornos con observaciones vectoriales y acciones discretas es una MLP con dos capas ocultas de 64 unidades y activación `tanh`, con cabezas separadas para la política y la función de valor; no obstante, la model card no confirma la configuración exacta utilizada en este entrenamiento.

El entorno `LunarLander-v2` es un problema de control clásico con recompensa densa: el agente recibe señal por acercarse a la plataforma, por reducir la velocidad y por mantener ambas patas apoyadas, y penalizaciones por encender motores y por estrellarse. La recompensa media declarada es de -170,32 con una desviación de 42,18, lo que indica que el agente completa episodios pero con un rendimiento por debajo del umbral típicamente considerado "resuelto" (200 puntos en la versión estándar del entorno). No se documentan hiperparámetros, número de pasos de entrenamiento, semillas ni proceso de evaluación.

## Capacidades

- Control de política en el entorno `LunarLander-v2`: selecciona acciones discretas (0 a 3) a partir de observaciones vectoriales de 8 dimensiones.
- Inferencia determinista o estocástica mediante `model.predict(obs, deterministic=True/False)`.
- Integración con el ecosistema Gymnasium y con `stable-baselines3` para carga desde el Hub mediante `huggingface_sb3.load_from_hub`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio ni tool calling.
- No soporta agentes multi-paso fuera del bucle de interacción propio del entorno de RL.
- No tiene capacidades multilingües ni modo de razonamiento explícito.

## Casos de uso

- Docencia y prácticas de RL: el modelo permite cargar una política ya entrenada y reproducir episodios de `LunarLander-v2` sin invertir tiempo de cómputo en el entrenamiento, útil en asignaturas introductorias de aprendizaje por refuerzo.
- Línea base (*baseline*) para comparación: sirve como referencia de rendimiento PPO con recompensa media de -170,32 frente a algoritmos alternativos como DQN, A2C o SAC en el mismo entorno.
- Depuración de pipelines de Stable-Baselines3: al ser un artefacto pequeño, se puede usar para validar la integración de `huggingface_sb3.load_from_hub` y el flujo de carga de políticas desde el Hub.
- Experimentos de currículo y *reward shaping*: la política entrenada puede servir de punto de partida para *fine-tuning* con recompensas modificadas y observar cómo cambia el comportamiento de aterrizaje.
- Evaluación de robustez: sometiendo al agente a perturbaciones en el entorno (viento, gravedad, ruido en observaciones) se puede medir la degradación de la recompensa media respecto al valor declarado.
- Generación de datos de demostración: los episodios ejecutados por la política pueden recolectarse para entrenar modelos de imitación o para análisis de trayectorias en estudios de control.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Algoritmo | Entorno | Metrica | Valor | Verificado |
|---|---|---|---|---|
| PPO | LunarLander-v2 | mean_reward | -170.32 +/- 42.18 | No |

No se han publicado resultados de benchmarks adicionales en la información disponible. El valor declarado está por debajo del umbral de 200 puntos que la comunidad suele usar como criterio de entorno resuelto en `LunarLander-v2`.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; la política es una MLP pequeña y el cuello de botella es la CPU, no la GPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1060 o superior) acelera el bucle de simulación si se ejecutan muchos entornos en paralelo.
- Cabe en cualquier GPU consumer y en equipos sin GPU dedicada.
- Opciones de despliegue: `stable-baselines3` en Python (carga con `PPO.load`), `huggingface_sb3` para descarga desde el Hub, y `gymnasium` para el entorno. No aplica `vLLM`, `llama.cpp`, `Ollama` ni `TGI`, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; dependen del bucle de simulación de Gymnasium y del número de entornos vectorizados, no del modelo.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| luigicapp/lunarLander | PPO | LunarLander-v2 | no disponible | no aplica | mean_reward -170.32 +/- 42.18 | no disponible | Hugging Face Hub |
| Agentes PPO de referencia de SB3 | PPO | LunarLander-v2 | no disponible | no aplica | no disponible | MIT (código SB3) | Repositorio DLR-RM/stable-baselines3 |
| Agentes RL Zoo | PPO, DQN, A2C | LunarLander-v2 | no disponible | no aplica | no disponible | MIT (código RL Baselines3 Zoo) | Repositorio DLR-RM/rl-baselines3-zoo |

La comparativa se limita a alternativas del mismo ecosistema, ya que no existen modelos comparables fuera de Stable-Baselines3 para este entorno concreto en la información disponible.

## Limitaciones y advertencias

- La model card está incompleta: el bloque de ejemplo de uso contiene un `TODO: Add your code`, por lo que no hay instrucciones oficiales de carga.
- La licencia no está declarada, lo que impide asumir permisos de uso comercial o redistribución.
- La métrica de recompensa media no está verificada (`verified: false`) y no se documenta el protocolo de evaluación (número de episodios, semillas, política determinista o estocástica).
- El rendimiento (-170,32) está por debajo del umbral de 200 puntos habitualmente considerado como resuelto en `LunarLander-v2`, por lo que el agente no es fiable para tareas de aterrizaje sin *fine-tuning* adicional.
- El repositorio tiene 0 descargas y 0 likes y no hay evidencia de mantenimiento ni de soporte por parte del autor.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de NLP ni desplegarse en pipelines de texto.
- El tamaño del repo es de 0,0 GB, lo que sugiere que los pesos pueden no estar presentes o son extremadamente pequeños; conviene verificar la integridad del artefacto antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luigicapp/lunarLander
- Stable-Baselines3: https://github.com/DLR-RM/stable-baselines3
- Hugging Face SB3 (utilidades de carga): https://github.com/huggingface/huggingface_sb3
- RL Baselines3 Zoo: https://github.com/DLR-RM/rl-baselines3-zoo
- Gymnasium (entorno LunarLander-v2): https://gymnasium.farama.org/environments/box2d/lunar_lander/
