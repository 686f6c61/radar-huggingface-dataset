# aliderakhshandeh/q-Taxi-v3

## Resumen
q-Taxi-v3 es un agente de aprendizaje por refuerzo que implementa Q-learning tabular sobre el entorno Taxi-v3 de Gymnasium. Lo publica el usuario aliderakhshandeh en Hugging Face como artefacto de la Unidad 2 del curso de Deep Reinforcement Learning de Hugging Face. No es un modelo de lenguaje ni una red neuronal: es una tabla de valores Q serializada en un fichero pickle que mapea los 500 estados discretos de Taxi-v3 a las 6 acciones disponibles.

El problema que resuelve es el clásico control por política óptima en un MDP de espacio de estados finito: el agente debe recoger a un pasajero en una de 4 localizaciones y dejarlo en otra, con 25 casillas de aparcamiento (5x5), gestionando el estado de pasajero y destino. Es relevante como referencia docente y como ejemplo canónico de Q-learning convergido para reproducir resultados y comparar hiperparámetros en entornos tabulares.

El autor declara un reward medio de 8,18 +/- 2,26 sobre 100 episodios de evaluación, lo que indica una política que resuelve la tarea de forma consistente, aunque con variabilidad derivada de la posición inicial aleatoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (tabla de valores Q, sin red neuronal) |
| Parametros totales | 3.000 entradas como maximo (500 estados x 6 acciones); no disponible el numero exacto de entradas inicializadas |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo autorregresivo); horizonte maximo de 99 pasos por episodio |
| Tipos de cuantizacion | no aplica; los valores Q se almacenan como enteros/flotantes en un fichero pickle |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pickle (`q-learning.pkl`) |

## Arquitectura y entrenamiento
El agente usa Q-learning tabular clásico, del tipo off-policy con actualizacion de Bellman: `Q[s,a] = Q[s,a] + alpha * (r + gamma * max Q[s',a'] - Q[s,a])`. El espacio de estados de Taxi-v3 tiene 500 estados (25 posiciones del taxi x 5 posiciones del pasajero, incluyendo "en taxi" x 4 destinos) y 6 acciones (norte, sur, este, oeste, recoger, dejar). La política de comportamiento es epsilon-greedy con decaimiento multiplicativo.

Los hiperparámetros declarados en la model card son: 25.000 episodios de entrenamiento, learning rate (alpha) 0,7, gamma 0,95, epsilon inicial 1,0, epsilon minimo 0,05, decay rate 0,0005 y max steps por episodio 99. El entrenamiento se realiza con el bucle estándar de la Unidad 2 del curso de Hugging Face y no se reportan técnicas adicionales como double Q-learning, SARSA o experience replay, porque no son necesarias en un MDP tabular de este tamaño.

## Capacidades
- Resolución del entorno Taxi-v3 mediante política greedy sobre la tabla Q.
- Evaluación reproducible con 100 episodios, reward medio 8,18 +/- 2,26 y score (media - desviación) de 5,92.
- Carga directa con `pickle`, `gymnasium` y `huggingface_hub`.
- Compatibilidad con `Taxi-v4` como fallback si `gym.make` lanza `DeprecatedEnv`.
- No soporta tool calling, function calling ni agentes multi-paso fuera del propio entorno.
- No tiene capacidades multilingües ni multimodalidad.
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso
- Docencia de aprendizaje por refuerzo: usar el agente como solución de referencia del Unit 2 del curso de Hugging Face para ilustrar convergencia de Q-learning en un MDP tabular.
- Reproducción de resultados: cargar `q-learning.pkl` y reevaluar 100 episodios para comparar con `mean_reward` declarado (8,18 +/- 2,26).
- Línea base para experimentos: emplear la tabla Q como baseline de comparación frente a DQN o variantes con redes neuronales en entornos discretos.
- Análisis de hiperparámetros: modificar `learning_rate`, `gamma` y `decay_rate` para estudiar su efecto sobre el número de episodios hasta convergencia en Taxi-v3.
- Análisis de robustez de políticas: medir la varianza de recompensa entre episodios y evaluar el impacto de posiciones iniciales aleatorias.
- Integración en pipelines de Gymnasium: usar el agente junto con `gymnasium` en scripts de evaluación offline sin necesidad de GPU.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Verificado |
|---|---|---|---|
| mean_reward | 8,18 +/- 2,26 | Taxi-v3 | no |
| score (mean - std) | 5,92 | Taxi-v3 | no |

Los datos proceden del `model-index` de la model card y no han sido verificados por Hugging Face ni por terceros. No se han publicado resultados adicionales tipo MMLU, HumanEval o GSM8K porque el modelo no es un LLM.

## Requisitos de hardware
- No requiere GPU; el fichero `q-learning.pkl` ocupa prácticamente 0 GB.
- Ejecución en cualquier CPU y en entornos como Raspberry Pi o contenedores ligeros.
- Despliegue mediante Python 3 con `gymnasium`, `numpy`, `pickle` y `huggingface_hub`.
- No aplica a vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia por decisión en el orden de microsegundos (indexación de la tabla Q); el throughput depende de la velocidad del entorno Gymnasium.
- Entrenamiento original: 25.000 episodios con `max_steps` 99, factible en minutos en CPU.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Parametros | Licencia |
|---|---|---|---|---|
| aliderakhshandeh/q-Taxi-v3 | Q-learning tabular | Taxi-v3 | hasta 3.000 entradas Q | no disponible |
| Otros agentes Q-learning para Taxi-v3 publicados en HF (curso DRL Unit 2) | Q-learning tabular | Taxi-v3 | hasta 3.000 entradas Q | habitualmente no disponible |
| DQN sobre Taxi-v3 (agentes de la comunidad) | Deep Q-Network | Taxi-v3 | red neuronal de cientos a miles de parámetros | variable |
| SARSA tabular sobre Taxi-v3 | SARSA | Taxi-v3 | hasta 3.000 entradas Q | variable |

La comparativa con DQN y SARSA es cualitativa: no se dispone de resultados de benchmarks de terceros en la información proporcionada.

## Limitaciones y advertencias
- Solo es válido para el entorno Taxi-v3 (o Taxi-v4 como compatible estructural); no generaliza a otros MDPs.
- Licencia no disponible: no se puede usar en producción comercial sin aclaración previa del autor.
- Al ser una tabla pickle, requiere `pickle` en Python; no es portable a otros tiempos de ejecución sin reserialización.
- Riesgo de fallo si se modifica `max_steps` original (99) o la configuración de Taxi-v3, porque la política solo cubre los estados observados durante el entrenamiento.
- No es un modelo de lenguaje: no responde a prompts en lenguaje natural ni tiene conocimiento general.
- Los resultados declarados (`verified: false`) han sido reportados por el autor y no están auditados.
- La recompensa media 8,18 indica resolución mayoritaria pero no perfecta: persiste una desviación de 2,26 en recompensa entre episodios.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/aliderakhshandeh/q-Taxi-v3
- Curso de Deep Reinforcement Learning de Hugging Face (Unidad 2): https://huggingface.co/learn/deep-rl-course/unit2/introduction
- Documentación de Gymnasium Taxi-v3: https://gymnasium.farama.org/environments/toy_text/taxi/
- Repositorio oficial de Gymnasium: https://github.com/Farama-Foundation/Gymnasium
