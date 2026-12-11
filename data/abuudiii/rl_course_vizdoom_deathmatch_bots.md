# Abuudiii/rl_course_vizdoom_deathmatch_bots

## Resumen

`Abuudiii/rl_course_vizdoom_deathmatch_bots` es un checkpoint de agente de aprendizaje por refuerzo profundo entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_deathmatch_bots` de ViZDoom, el escenario de deathmatch contra bots en el motor Doom. Lo publica el usuario Abuudiii en Hugging Face como material de un curso de reinforcement learning, y no es un modelo de lenguaje: es una política neuronal que controla un agente en un videojuego en primera persona a partir de observaciones visuales y estado del juego.

El modelo se ha entrenado con Sample-Factory 2.0, el framework de RL asíncrono distribuido de Alex Petrenko, y el repositorio incluye los pesos de la política junto con los checkpoints y logs de TensorBoard (0,3 GB en total). Su interés es fundamentalmente didáctico: sirve como ejemplo reproducible de un pipeline completo de entrenamiento APPO en un entorno visual de alta dimensionalidad, y como punto de partida para continuar el entrenamiento o para comparar hiperparámetros en cursos y prácticas.

No dispone de model card descriptiva más allá de las instrucciones de descarga, ejecución y reanudación del entrenamiento, ni de licencia declarada, ni de idiomas (no aplica). El rendimiento declarado por el autor es un `mean_reward` de 73,00 ± 0,00 sobre el dataset `doom_deathmatch_bots`, sin verificación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional + capas densas (política y crítica) entrenada con APPO; no es un transformer |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en formato nativo de Sample-Factory) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | checkpoints nativos de Sample-Factory (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El agente sigue el esquema estándar de Sample-Factory para entornos visuales: un encoder convolucional que procesa los frames del juego, combinado con las observaciones de estado (variables del motor Doom) y una cabeza de política con distribución categórica sobre el espacio de acciones discreto. El algoritmo de entrenamiento es APPO, una variante asíncrona de PPO con workers de inferencia y de entrenamiento desacoplados, pensada para escalar en clústeres de CPU y GPU. El entrenamiento se realizó con Sample-Factory 2.0 sobre el entorno `doom_deathmatch_bots` de ViZDoom.

No se dispone de información sobre el número total de pasos de entorno, la composición del currículo, el uso de recompensas conformadas ni de técnicas adicionales (por ejemplo, aumentación de observaciones o normalización de recompensas). La model card solo documenta los comandos para descargar el checkpoint, ejecutar la política con el script `enjoy` y reanudar el entrenamiento con `--restart_behavior=resume` y `--train_for_env_steps`. El repositorio incluye logs de TensorBoard, lo que permite inspeccionar curvas de recompensa y pérdidas, pero esos datos no están transcritos en la información disponible.

## Capacidades

- Control de un agente en el entorno ViZDoom `doom_deathmatch_bots`: selección de acciones discretas (movimiento, giro, disparo) a partir de observaciones visuales y de estado.
- Aprendizaje por refuerzo visual de extremo a extremo con APPO, adecuado para entornos con observaciones de alta dimensionalidad.
- Reanudación del entrenamiento desde el checkpoint publicado, lo que permite fine-tuning o continuación con hiperparámetros modificados.
- Evaluación reproducible mediante el script `enjoy` de Sample-Factory.
- No soporta tool calling, function calling, agentes multi-paso en el sentido de LLM, ni capacidades multilingües.
- No dispone de modo de razonamiento explícito, visión general (solo frames del juego), audio ni generación de texto.

## Casos de uso

- Prácticas de curso de reinforcement learning: el checkpoint sirve como estado inicial para que los alumnos continúen el entrenamiento y comparen curvas de recompensa con distintas semillas o hiperparámetros.
- Reproducción de experimentos APPO: ejecutar el script `enjoy` para verificar que la política alcanza la recompensa declarada y usar los logs de TensorBoard como referencia de convergencia.
- Estudio de entornos visuales de alta dimensionalidad: analizar cómo el encoder convolucional procesa frames de Doom y cómo afecta al aprendizaje la combinación de observaciones visuales y de estado.
- Base para ablaciones de hiperparámetros: partir de este checkpoint y modificar la tasa de aprendizaje, el número de workers o el tamaño del batch para medir el impacto en la recompensa media.
- Docencia sobre despliegue de agentes de RL: mostrar el flujo completo de carga desde Hugging Face con `sample_factory.huggingface.load_from_hub` y ejecución local.
- Punto de partida para transferencia a otros escenarios de ViZDoom: reutilizar el encoder entrenado como inicialización en entornos relacionados (por ejemplo, `doom_deathmatch_bots` con distintas configuraciones de mapa o bots).
- Referencia para comparar frameworks de RL asíncrono: contrastar APPO de Sample-Factory con implementaciones propias de PPO síncrono sobre el mismo entorno.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Algoritmo | Entorno | Metrica | Valor |
|---|---|---|---|
| APPO | doom_deathmatch_bots | mean_reward | 73,00 +/- 0,00 |

No se han publicado en la información disponible resultados comparativos con otros algoritmos, semillas o checkpoints sobre el mismo entorno.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (0,3 GB) incluye checkpoints y logs, por lo que los pesos de la política ocupan una fracción de esa cifra y caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA de gama media o superior (por ejemplo, RTX 3060, RTX 4090, A100, H100); el cuello de botella en inferencia suele ser la CPU por la simulación de ViZDoom, no la GPU.
- Cabe en GPU consumer: sí, con margen amplio, dado el reducido tamaño de la política.
- Opciones de despliegue: Sample-Factory 2.0 (scripts `enjoy` y `train`), con soporte para ejecución local y distribuida; no aplica vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; dependen del número de entornos paralelos, de la velocidad de la simulación de ViZDoom y del hardware de CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Recompensa declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Abuudiii/rl_course_vizdoom_deathmatch_bots | APPO (Sample-Factory) | doom_deathmatch_bots | 73,00 +/- 0,00 | no disponible | Hugging Face |
| Checkpoints APPO de referencia de Sample-Factory para ViZDoom | APPO (Sample-Factory) | escenarios ViZDoom | no disponible en la información proporcionada | no disponible | repositorios de Sample-Factory |
| Implementaciones PPO síncrono sobre ViZDoom | PPO | escenarios ViZDoom | no disponible en la información proporcionada | variable según repositorio | GitHub / papers |

No se dispone de datos de rendimiento de alternativas comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- El resultado de recompensa (73,00 ± 0,00) está declarado por el autor y marcado como no verificado; la desviación típica nula sugiere una única evaluación o un número muy reducido de episodios, lo que limita su fiabilidad estadística.
- No hay licencia declarada: no se puede asumir permiso para uso comercial ni para redistribución; conviene contactar con el autor antes de cualquier uso fuera del ámbito docente.
- El modelo está especializado en un único entorno (`doom_deathmatch_bots`); no generaliza a otros juegos, tareas o dominios sin reentrenamiento.
- No es un modelo de lenguaje: no genera texto, no responde a prompts y no soporta tool calling ni razonamiento multi-paso en el sentido de los LLM.
- Riesgo de sobreajuste a la configuración concreta del entorno (mapa, número de bots, semilla) usada durante el entrenamiento; el comportamiento puede degradarse con cambios en la configuración.
- La model card no documenta sesgos, datos de entrenamiento ni procedimiento de evaluación, lo que dificulta la auditoría del comportamiento del agente.
- El repositorio incluye logs y checkpoints intermedios; conviene verificar qué fichero corresponde a la política final antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Abuudiii/rl_course_vizdoom_deathmatch_bots
- Sample-Factory (GitHub): https://github.com/alex-petrenko/sample-factory
- Documentación de Sample-Factory: https://www.samplefactory.dev/
- Guía de integración con Hugging Face de Sample-Factory: https://www.samplefactory.dev/10-huggingface/huggingface/
- ViZDoom (entorno `doom_deathmatch_bots`): no disponible en la información proporcionada
