# elliemci/tqc-PandaPickAndPlace-v3

## Resumen

`elliemci/tqc-PandaPickAndPlace-v3` es un agente de aprendizaje por refuerzo profundo entrenado para resolver la tarea robótica `PandaPickAndPlace-v3` del entorno panda-gym 3 (Gymnasium). No es un modelo de lenguaje: se trata de una política neuronal que controla un brazo robótico Franka Panda para coger un cubo y colocarlo en un objetivo, a partir de observaciones multimodales (estado de las articulaciones, posición del objeto y del objetivo). Lo desarrolla la usuaria de Hugging Face `elliemci` como extensión del curso Deep RL de Hugging Face, y se publica como un ejercicio reproducible de referencia.

El agente combina el algoritmo TQC (Truncated Quantile Critics) con Hindsight Experience Replay (HER), una técnica clave para tareas con recompensa dispersa como esta. Se entrenó con Stable-Baselines3 y SB3-Contrib a través de RL-Zoo, siguiendo la configuración `her-defaults` registrada originalmente para `PandaPickAndPlace-v1`. El repositorio ocupa unos 0,1 GB y contiene los pesos en formato `.zip` propietario de Stable-Baselines3, junto con curvas de evaluación y scripts.

Su relevancia es fundamentalmente didáctica y de referencia: demuestra que TQC + HER aprende parcialmente una tarea que un agente A2C no resuelve en absoluto, pero el propio autor advierte que la tarea no está resuelta. Tras 2 millones de pasos, el agente acierta en el 44,2 % de los episodios, un resultado modesto que lo convierte en un punto de partida útil para experimentación, no en una política lista para producción robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal fully-connected (MLP) con política `MultiInputPolicy` de Stable-Baselines3; algoritmo TQC (actor-crítico con cuantiles truncados) + HER |
| Parametros totales | no disponible (capas `[512, 512, 512]`, 2 críticos; número exacto de pesos no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; observaciones por paso, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (no se documentan opciones de cuantización) |
| Idiomas soportados | no aplica (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | `.zip` de Stable-Baselines3 (`tqc-PandaPickAndPlace-v3.zip`) |

## Arquitectura y entrenamiento

El agente usa TQC, un algoritmo actor-crítico *off-policy* que modela la distribución del retorno mediante cuantiles y trunca los cuantiles más altos para reducir el sesgo de sobreestimación, con dos críticos y una red actor separada. La red tiene tres capas ocultas de 512 unidades. Sobre esta base se aplica Hindsight Experience Replay con estrategia de selección de objetivos `future` y `n_sampled_goal=4`, que reetiqueta trayectorias fallidas como si el objetivo alcanzado hubiera sido el deseado, algo esencial en tareas con recompensa dispersa donde casi todas las transiciones iniciales tienen recompensa cero.

Los hiperparámetros provienen de RL-Zoo (`tqc.yml`, entrada `her-defaults`): `MultiInputPolicy`, buffer de 1M transiciones, batch de 2048, gamma 0.95, learning rate 1e-3, tau 0.05, 2M pasos totales y sin normalización de observaciones. El entrenamiento se realizó con rl_zoo3 2.9.2, sb3-contrib 2.9.2, stable-baselines3 2.9.2, panda-gym 3.0.7 y gymnasium 1.0.0, con semilla de entrenamiento 0 y reanudaciones desde checkpoints en 0,9M, 1,0M y 1,8M pasos tras desconexiones. No se emplearon datos supervisados ni RLHF: el aprendizaje es puramente por interacción con el simulador.

## Capacidades

- Control robótico de un brazo Franka Panda en la tarea de coger y colocar (`PickAndPlace`) dentro del simulador panda-gym 3.
- Política determinista de acción continua: predice comandos de articulaciones a partir de observaciones multimodales (estado propioceptivo, posición del cubo y del objetivo).
- Aprendizaje con recompensa dispersa gracias a HER, que permite aprender de trayectorias fallidas.
- Evaluación reproducible con semilla fija y métrica `info["is_success"]` al final del episodio.
- Integración con Stable-Baselines3 y sb3-contrib para carga, predicción y reentrenamiento.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de vision por imagen: usa observaciones de estado del simulador, no píxeles.

## Casos de uso

- Docencia y formación en RL profundo: sirve como referencia reproducible para comparar A2C frente a TQC + HER en una tarea robótica con recompensa dispersa, con curvas de evaluación y scripts incluidos en el repositorio.
- Reproducción de experimentos: el código, la configuración y el cuaderno de Colab permiten repetir el entrenamiento y verificar la curva de éxito publicada.
- Punto de partida para investigación en manipulación robótica: el agente puede cargarse con `TQC.load` y utilizarse como línea base sobre la que aplicar mejoras (curriculum learning, reward shaping, mayor número de pasos).
- Benchmarking de algoritmos: la métrica de éxito y la recompensa media permiten comparar nuevas variantes de TQC, SAC o TD3 sobre `PandaPickAndPlace-v3`.
- Pruebas de infraestructura de RL: el modelo es ligero (0,1 GB) y puede ejecutarse en CPU para validar pipelines de entrenamiento y evaluación en entornos simulados.
- Estudio de Hindsight Experience Replay: permite analizar cómo la selección de objetivos `future` y el número de objetivos muestreados afectan al aprendizaje en tareas con recompensa escasa.
- Ejemplo educativo de despliegue en Hugging Face Hub: ilustra el flujo `package_to_hub` y la carga de pesos con `huggingface_sb3.load_from_hub`.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por Hugging Face; `verified: false`):

| Agente | Pasos | Episodios de evaluación | Tasa de éxito | Recompensa media ± desv. | Duración media del episodio |
|---|---|---|---|---|---|
| A2C (Unit 6) | ~1M | 100 | 3 % | -48,50 ± 8,53 | 48,5 |
| TQC + HER (checkpoint 1M) | 1M | 500 | 37,8 % | -34,06 ± 20,68 | 34,4 |
| TQC + HER (modelo publicado) | 2M | 500 | 44,2 % | -30,86 ± 21,70 | 31,3 |
| TQC + HER (modelo publicado) | 2M | 100 | 45 % | -30,41 ± 21,89 | 30,9 |

El intervalo de confianza al 95 % sobre la tasa de éxito de la evaluación de 500 episodios es de aproximadamente ±4,4 puntos. La mejora de 1M a 2M pasos es de unos 6 puntos, con un intervalo de tamaño similar, por lo que el autor la califica como «ligeramente mejor». Solo se usó una semilla de entrenamiento. Las medias por tramos de 500k pasos durante el entrenamiento fueron 17,5 %, 36,5 %, 41,5 % y 54 %; la evaluación final de 500 episodios (44,2 %) queda por debajo de la media del último tramo (54 %), algo que el autor no ha investigado.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; el modelo es una MLP de tres capas de 512 unidades y cabe holgadamente en cualquier GPU consumer. La inferencia puede ejecutarse en CPU sin problemas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para entrenamiento ligero; para entrenamiento completo de 2M pasos se recomienda una GPU de gama media (RTX 3060/4060 o superior) o una GPU de datacenter (A100, H100) si se busca mayor velocidad de simulación.
- Cabe en GPU consumer: sí, en cualquier modelo con suficiente memoria para el simulador y el buffer de replay (el buffer de 1M transiciones es el principal consumidor de RAM/VRAM).
- Opciones de despliegue: Stable-Baselines3 y sb3-contrib (carga con `TQC.load`), RL-Zoo para reentrenamiento, `huggingface_sb3.load_from_hub` para descarga de pesos y panda-gym 3.0.7 con Gymnasium 1.0.0 como entorno de ejecución.
- Latencia y throughput: no disponibles; no se publican mediciones de latencia ni de pasos por segundo.

## Comparativa con modelos similares

| Modelo | Algoritmo | Tarea | Pasos | Tasa de éxito | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `elliemci/tqc-PandaPickAndPlace-v3` (este) | TQC + HER | PandaPickAndPlace-v3 | 2M | 44,2 % (500 eps) | no disponible | Hugging Face Hub |
| `elliemci/a2c-PandaPickAndPlace-v3` | A2C | PandaPickAndPlace-v3 | ~1M | 3 % (100 eps) | no disponible | Hugging Face Hub |
| Modelos de RL-Zoo (referencia) | TQC + HER | PandaPickAndPlace-v1 | variable | no disponible | MIT (RL-Zoo) | GitHub DLR-RM |

La comparación directa con otros agentes publicados para `PandaPickAndPlace-v3` no está disponible en la información proporcionada. El propio autor solo compara contra su agente A2C previo y contra checkpoints intermedios del mismo entrenamiento.

## Limitaciones y advertencias

- La tarea no está resuelta: el agente falla en más de la mitad de los episodios (55,8 % de fallos en la evaluación de 500 episodios).
- Entrenado con una única semilla; la varianza entre semillas no se ha caracterizado, por lo que la generalización del resultado es incierta.
- La evaluación final (44,2 %) está por debajo de la media del último tramo de entrenamiento (54 %), discrepancia que el autor no ha investigado.
- No es un modelo de lenguaje: no procesa texto, no tiene capacidades multilingües ni de razonamiento simbólico, y no admite tool calling.
- No usa visión: depende de observaciones de estado del simulador panda-gym, no de imágenes reales; no se ha validado en un robot físico.
- Licencia no especificada: no se puede confirmar el uso comercial ni la redistribución de los pesos.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) y proceden únicamente del autor.
- El agente requiere `HerReplayBuffer` y un entorno en el momento de la carga (`TQC.load(path, env=env)`), lo que añade complejidad de integración.
- Riesgo de alucinación no aplica; el riesgo relevante es el sobreajuste al simulador y la fragilidad ante cambios en la distribución de estados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elliemci/tqc-PandaPickAndPlace-v3
- Agente A2C de referencia: https://huggingface.co/elliemci/a2c-PandaPickAndPlace-v3
- Repositorio GitHub con código, configuración y cuaderno: https://github.com/elliemci/deep-rl/tree/main/units/unit6-a2c-robotics
- Datos y scripts de resultados: https://github.com/elliemci/deep-rl/tree/main/units/unit6-a2c-robotics/results
- Paper TQC: https://arxiv.org/abs/2005.04269
- Paper Hindsight Experience Replay: https://arxiv.org/abs/1707.01495
- Documentación de panda-gym: https://panda-gym.readthedocs.io/
- SB3-Contrib: https://github.com/Stable-Baselines-Team/stable-baselines3-contrib
- RL-Zoo: https://github.com/DLR-RM/rl-baselines3-zoo
- Curso Deep RL de Hugging Face: https://huggingface.co/learn/deep-rl-course
