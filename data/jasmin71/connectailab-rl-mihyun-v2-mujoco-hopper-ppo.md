# Jasmin71/connectailab-rl-mihyun-v2-mujoco-hopper-ppo

## Resumen

`connectailab-rl-mihyun-v2-mujoco-hopper-ppo` es un modelo de aprendizaje por refuerzo (RL) publicado en Hugging Face por el usuario Jasmin71, atribuido en la model card a Mihyun (이미현), investigador de AI CITY BUILDERS y CONNECT AI LAB. No es un modelo de lenguaje: es una política neuronal entrenada con PPO para control continuo en el entorno `Hopper-v5` de MuJoCo, un robot simulado de tres articulaciones (muslo, pierna y tobillo) que debe desplazarse a saltos sobre una sola extremidad.

El problema que resuelve es el control motor continuo de un sistema dinámico inestable: el agente recibe observaciones del estado físico y emite tres pares de torsión continuos por paso de simulación. Según la model card, la política alcanza una recompensa media de 3.500,40 puntos en 10 episodios (máximo 3.502,09) y recorre 20,00 m en 1.000 pasos sin caerse, lo que corresponde prácticamente al retorno máximo del entorno.

Su relevancia es acotada: se trata de un artefacto de práctica de un curso de RL (sexta lección de AI CITY BUILDERS, ejercicio de control físico con MuJoCo de CONNECT AI LAB), con cero descargas y cero likes en el momento de la consulta, repositorio de 0,0 GB y sin licencia declarada. Resulta útil como referencia reproducible de un pipeline PPO con `VecNormalize` en MuJoCo, no como componente de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control continuo (PPO, actor-crítico); topología de capas no disponible |
| Parametros totales | no disponible (el repositorio reporta 0,0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL; episodios de 1.000 pasos de simulación) |
| Tipos de cuantizacion | no disponible (no se documenta cuantización; pesos en PyTorch) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible; la librería declarada es `pytorch` y la model card menciona pesos de `VecNormalize` con folding de normalización integrado |

## Arquitectura y entrenamiento

La política se entrena con PPO para control continuo sobre `Hopper-v5` de MuJoCo 3.17.0, con un espacio de acciones de tres pares de torsión continuos correspondientes a muslo, pierna y tobillo. El pipeline incorpora `VecNormalize` para normalizar observaciones y recompensas, y según la model card los pesos de normalización se pliegan dentro del artefacto publicado, de modo que la inferencia no requiere recalcular estadísticas del entorno. La topología exacta de la red (número de capas, unidades ocultas, funciones de activación) no se detalla en la información disponible.

El entrenamiento se realizó en hardware Apple Silicon de la serie M con `SubprocVecEnv` y 8 entornos en paralelo, completándose en 144 segundos según la model card. No se documentan el número total de pasos de entrenamiento, los hiperparámetros de PPO (learning rate, clipping, número de épocas por actualización, tamaño de batch), la semilla ni el procedimiento de evaluación más allá del promedio de 10 episodios reportado. Tampoco se indica si hubo ajuste fino posterior ni currículo de tareas.

## Capacidades

- Control continuo de un robot simulado de tres articulaciones en `Hopper-v5`, emitiendo tres pares de torsión por paso.
- Locomoción mediante saltos sobre una sola extremidad, con desplazamiento hacia delante sostenido.
- Estabilidad durante episodios completos de 1.000 pasos según la model card (cero caídas reportadas).
- Integración de normalización de observaciones y recompensas dentro de los pesos publicados, lo que simplifica el despliegue en inferencia.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión, audio, tool calling, capacidades de agente ni multilingüismo.
- No se documenta soporte de etiquetas think ni modos de razonamiento extendido.

## Casos de uso

- Reproducción de un pipeline PPO completo en MuJoCo: sirve como referencia para verificar la integración de `VecNormalize` con el bucle de entrenamiento y con el guardado del artefacto final, útil en docencia de RL.
- Material de prácticas para cursos de control continuo: el modelo permite comparar el retorno obtenido por un alumno con el 3.500,40 reportado en el mismo entorno y presupuesto de episodios.
- Punto de partida para ajuste fino en variantes de `Hopper`: al ser una política ya convergida, puede inicializar experimentos con cambios de recompensa, fricción o parámetros físicos del simulador.
- Evaluación de infraestructura de simulación: útil para medir el rendimiento de `SubprocVecEnv` y de la vectorización de entornos en hardware Apple Silicon, dado el tiempo de 144 segundos documentado.
- Pruebas de robustez ante perturbaciones: la política permite estudiar la degradación del retorno al añadir ruido en observaciones o fuerzas externas, un escenario habitual en investigación de sim-to-real.
- Docencia sobre normalización en RL: el folding de los pesos de `VecNormalize` dentro del artefacto facilita explicar por qué la normalización debe viajar con la política y no recalcularse en inferencia.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son métricas del propio entorno, sin comparación con otras políticas:

| Metrica | Valor reportado |
|---|---|
| Recompensa media (10 episodios) | 3.500,40 |
| Recompensa máxima (10 episodios) | 3.502,09 |
| Pasos por episodio | 1.000 (episodio completo) |
| Distancia recorrida | 20,00 m |
| Caídas durante la evaluación | 0 |
| Entorno | MuJoCo 3.17.0, `Hopper-v5` |
| Entrenamiento | 8 entornos paralelos, 144 s en Apple Silicon M-series |

No se han publicado resultados de benchmarks comparativos (por ejemplo, frente a SAC, TD3 o políticas de referencia de la literatura) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio reporta 0,0 GB y la política es una red pequeña de control continuo, por lo que la huella debería ser de pocos megabytes, aunque no se confirma el tamaño real de los pesos.
- GPU recomendadas: no se especifican; el entrenamiento documentado se realizó en Apple Silicon M-series, no en GPU dedicada.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño declarado del repositorio, aunque no hay medición publicada.
- Opciones de despliegue: PyTorch en CPU o GPU; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo. El despliegue requiere el simulador MuJoCo 3.17.0 para generar observaciones.
- Latencia y throughput: no disponibles. El único dato temporal es el entrenamiento (144 s con 8 entornos en paralelo), que no equivale a latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Recompensa reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| connectailab-rl-mihyun-v2-mujoco-hopper-ppo | PPO, control continuo | `Hopper-v5` | 3.500,40 (media de 10 episodios) | no disponible | Hugging Face, 0 descargas |
| Políticas PPO de referencia (Stable-Baselines3) | PPO, control continuo | `Hopper-v5` | no disponible en la información proporcionada | MIT (según el proyecto, no verificado aquí) | Código y pesos de ejemplo en el repositorio de SB3 |
| Políticas SAC de referencia (Stable-Baselines3) | SAC, control continuo | `Hopper-v5` | no disponible en la información proporcionada | MIT (según el proyecto, no verificado aquí) | Código y pesos de ejemplo en el repositorio de SB3 |

No se dispone de datos verificados de rendimiento de las alternativas en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo multimodal: no admite prompts de texto, tool calling ni tareas generativas.
- La política está especializada en `Hopper-v5` con la configuración física y de recompensa por defecto; cambios en el simulador, en la versión de MuJoCo o en los parámetros del entorno pueden invalidar el comportamiento.
- El rendimiento reportado (3.500,40 de media) procede de la propia model card y no está verificado de forma independiente; no se detalla el protocolo de evaluación ni las semillas empleadas.
- No se documentan sesgos, pero al tratarse de una política entrenada en un simulador, no hay garantía de transferencia a hardware real (sim-to-real).
- La licencia no está declarada, lo que impide determinar si el uso comercial está permitido; debe considerarse no apto para producción hasta aclarar este punto.
- El repositorio tiene 0 descargas y 0 likes, sin mantenimiento ni issues documentados; la fecha de creación indicada (2026-11-03) resulta anómala y conviene tratarla con cautela.
- No se especifican hiperparámetros, semillas ni el número de pasos de entrenamiento, lo que dificulta la reproducibilidad exacta.
- El tamaño real de los pesos no se puede confirmar a partir del dato "0.0 GB" del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jasmin71/connectailab-rl-mihyun-v2-mujoco-hopper-ppo
- MuJoCo (documentación oficial): https://mujoco.readthedocs.io/
- Entorno `Hopper-v5` en Gymnasium: https://gymnasium.farama.org/environments/mujoco/hopper/
- Stable-Baselines3 (implementación de referencia de PPO): https://github.com/DLR-RM/stable-baselines3
- Repositorio del autor: no disponible
- Paper o blog del modelo: no disponible
- Demo adicional: no disponible (la model card referencia un `replay.mp4` dentro del propio repositorio)
