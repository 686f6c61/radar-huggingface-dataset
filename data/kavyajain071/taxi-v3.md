# kavyaJain071/Taxi-v3

## Resumen

Este repositorio contiene un agente de aprendizaje por refuerzo entrenado con el algoritmo Q-Learning tabular para resolver el entorno **Taxi-v3** de Gymnasium. No se trata de un modelo de lenguaje ni de una red neuronal profunda: es una implementación personalizada ("custom-implementation") del clásico agente Q-Learning serializado como un diccionario de Python (fichero `q-learning.pkl`) que mapea pares estado-acción a valores Q. El autor del repositorio es el usuario de Hugging Face `kavyaJain071`.

Taxi-v3 es un entorno de juguete con un espacio de estados discreto de 500 estados y 6 acciones posibles, en el que un taxi debe recoger y dejar pasajeros en cuatro ubicaciones de una cuadrícula. Es un problema de referencia habitual para validar implementaciones de Q-Learning, SARSA o Deep Q-Networks, no para aplicaciones de producción. La relevancia de este repositorio es, por tanto, didáctica: sirve como ejemplo reproducible de un agente entrenado y como verificación de que una implementación propia de Q-Learning converge en un entorno discreto.

El modelo no incluye arquitectura neuronal, parámetros entrenables en el sentido habitual ni ventana de contexto. Su "rendimiento" se mide por la recompensa media obtenida en el entorno, que el autor declara en 7.54 +/- 2.71. El repositorio tiene un tamaño de 0.0 GB (solo el fichero pickle del agente) y no cuenta con descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla Q estado-accion), sin red neuronal |
| Parametros totales | no disponible (tabla Q de 500 estados x 6 acciones como maximo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno episodico de Taxi-v3) |
| Tipos de cuantizacion | no aplica (valores Q en punto flotante dentro de un pickle) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `q-learning.pkl` (pickle de Python con diccionario de agente) |

## Arquitectura y entrenamiento

El agente implementa Q-Learning tabular clásico. La política se representa mediante una tabla Q que asigna un valor a cada par (estado, acción) del entorno Taxi-v3, que tiene 500 estados discretos y 6 acciones (moverse norte, sur, este, oeste, recoger pasajero y dejar pasajero). La actualización sigue la regla de Bellman: Q(s,a) ← Q(s,a) + α [r + γ max_a' Q(s',a') − Q(s,a)], con exploración epsilon-greedy durante el entrenamiento. El autor no documenta en la model card los hiperparámetros concretos (tasa de aprendizaje α, factor de descuento γ, política de decaimiento de epsilon, número de episodios), por lo que estos datos no están disponibles.

No hay datos de entrenamiento en el sentido de un corpus: el agente se entrena interactuando con el simulador de Taxi-v3. No se aplican técnicas de RLHF, DPO ni ajuste fino supervisado. La model card únicamente indica que se trata de una implementación personalizada y muestra el código de carga mediante `load_from_hub`, advirtiendo que pueden ser necesarios atributos adicionales del entorno (por ejemplo `is_slippery=False`). No se documenta ninguna innovación técnica destacable más allá de la implementación estándar del algoritmo.

## Capacidades

- Resolución del entorno Taxi-v3: el agente selecciona acciones para recoger y dejar pasajeros maximizando la recompensa acumulada.
- Aprendizaje por refuerzo tabular: la política es una tabla Q consultable, sin generalización a estados no vistos.
- Carga reproducible: el agente se puede cargar desde Hugging Face con `load_from_hub` y evaluar con Gymnasium.
- No soporta tool calling ni function calling.
- No soporta agentes multi-paso fuera del propio episodio del entorno.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Docencia y material didáctico: sirve como ejemplo funcional de Q-Learning tabular para cursos de aprendizaje por refuerzo, ya que el agente entrenado se carga en pocas líneas y se evalúa sobre un entorno de referencia bien conocido.
- Validación de implementaciones propias: un desarrollador que escriba su propio Q-Learning puede comparar la recompensa media obtenida (7.54 +/- 2.71) con la de este agente como línea base.
- Pruebas de pipelines de RL: útil para verificar que un entorno de ejecución (Gymnasium, dependencias, serialización de pickles) funciona correctamente antes de escalar a entornos más complejos.
- Reproducción de experimentos: permite reproducir el resultado declarado por el autor y comprobar la variabilidad entre episodios gracias a la desviación típica reportada.
- Punto de partida para extensiones: se puede usar como base para experimentar con SARSA, Double Q-Learning o Deep Q-Networks sobre el mismo entorno y comparar curvas de aprendizaje.
- Demostraciones interactivas: al ser un agente ligero y sin dependencias de GPU, se puede integrar en notebooks o demos web que muestren la política del taxi paso a paso.

## Benchmarks y rendimiento

Los únicos datos disponibles son los declarados por el autor en el `model-index` de la model card (no verificados):

| Entorno | Tarea | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Taxi-v3 | reinforcement-learning | mean_reward | 7.54 +/- 2.71 | No |

No se han publicado otros resultados de benchmarks en la información disponible. No se dispone de comparaciones con otros agentes Q-Learning sobre el mismo entorno.

## Requisitos de hardware

- VRAM estimada: 0 GB (el agente es una tabla Q serializada en un pickle; no requiere GPU).
- GPU recomendadas: no aplica; la inferencia se ejecuta en CPU.
- Cabe en cualquier equipo consumer: basta con Python y las dependencias de Gymnasium.
- Opciones de despliegue: scripts de Python con Gymnasium y la función `load_from_hub` de Hugging Face; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma oficial; al tratarse de una consulta a un diccionario en memoria, la latencia por paso es del orden de microsegundos en CPU.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kavyaJain071/Taxi-v3 | Q-Learning tabular | Taxi-v3 | Tabla Q (500x6) | no disponible | Hugging Face |
| Agentes Q-Learning de referencia (p. ej. los generados por el `rl-baselines3-zoo` o el `deep-rl-class` de Hugging Face) | Q-Learning / DQN | Taxi-v3 y otros | Variable | según repositorio | Hugging Face / GitHub |
| Implementaciones de Stable-Baselines3 | DQN, PPO, A2C | Taxi-v3 y otros | Redes pequeñas | MIT | PyPI / GitHub |

No se dispone de datos de rendimiento comparables publicados en la información proporcionada para establecer una comparación cuantitativa con estas alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no debe evaluarse con métricas de NLP.
- La política es una tabla Q específica de Taxi-v3; no generaliza a otros entornos ni a variantes del entorno con distinta configuración.
- El resultado declarado (7.54 +/- 2.71) no está verificado y no se documentan los hiperparámetros ni el número de episodios de evaluación, por lo que su reproducibilidad es limitada.
- La licencia no está disponible, lo que impide confirmar si se permite el uso comercial; conviene contactar con el autor antes de reutilizarlo.
- El formato de pesos es un pickle de Python, lo que implica riesgos de seguridad al deserializar ficheros de origen no confiable.
- La model card advierte de que pueden ser necesarios atributos adicionales del entorno (por ejemplo `is_slippery=False`), lo que puede provocar errores si se carga sin revisar la configuración.
- No hay información sobre sesgos, alucinaciones ni limitaciones idiomáticas porque el modelo no procesa lenguaje natural.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kavyaJain071/Taxi-v3
- Entorno Taxi-v3 en Gymnasium: https://gymnasium.farama.org/environments/toy_text/taxi/
- Documentación de `load_from_hub` (Hugging Face Hub): https://huggingface.co/docs/huggingface_hub
- Referencia sobre Q-Learning (Sutton y Barto, Reinforcement Learning: An Introduction): http://incompleteideas.net/book/the-book.html
