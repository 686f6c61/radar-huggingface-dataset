# Alvarome/rl_course_vizdoom_health_gathering_supreme_6M

## Resumen

El modelo `Alvarome/rl_course_vizdoom_health_gathering_supreme_6M` es un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom. Lo desarrolla el usuario Alvarome en el contexto de un curso de reinforcement learning, y se publica en Hugging Face Hub como artefacto reproducible de dicho curso. No es un modelo de lenguaje: es una política neuronal entrenada para jugar a un escenario concreto de Doom.

El entorno `health_gathering_supreme` es una tarea de control en primera persona en la que el agente debe recoger paquetes de salud mientras esquiva ataques, con recompensa escasa y horizonte exigente. El modelo se entrenó con Sample-Factory 2.0, framework de RL distribuido que implementa APPO y facilita el entrenamiento asíncrono con múltiples workers.

La relevancia es fundamentalmente didáctica y de reproducibilidad: permite cargar un agente entrenado (~6M de pasos de entorno) y ejecutarlo o continuar su entrenamiento con comandos estándar de Sample-Factory. No hay información sobre arquitectura de red, tamaño de parámetros ni licencia en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política/valor para RL (APPO); topología concreta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: observaciones del entorno ViZDoom) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (agente de RL, no modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | checkpoint de Sample-Factory (repo de 0.1 GB); formatos concretos no disponibles |

## Arquitectura y entrenamiento

El agente se entrena con APPO, una variante asíncrona de PPO implementada en Sample-Factory que desacopla la recolección de experiencias (workers de entorno) del cálculo de gradientes (learner), permitiendo throughput alto en CPU y GPU. La política consume observaciones del entorno ViZDoom `health_gathering_supreme` y produce acciones discretas de movimiento y disparo. La topología exacta de la red (capas convolucionales, tamaño de capa recurrente, etc.) no está detallada en la información disponible.

El experimento se denomina `..._6M`, lo que sugiere aproximadamente 6 millones de pasos de entorno de entrenamiento. No se especifican hiperparámetros, composición del dataset (en RL no aplica en el sentido supervisado), ni si hubo ajuste fino posterior. La model card únicamente documenta los comandos de descarga, ejecución y reanudación del entrenamiento mediante Sample-Factory.

## Capacidades

- Control de agente en el entorno ViZDoom `health_gathering_supreme`: navegación y recogida de paquetes de salud.
- Política entrenada para maximizar recompensa en un escenario concreto de FPS.
- Ejecución determinista o estocástica mediante el script `enjoy` de Sample-Factory.
- Reanudación del entrenamiento con `--restart_behavior=resume` para continuar el experimento.
- Carga desde Hugging Face Hub con `sample_factory.huggingface.load_from_hub`.
- No soporta tool calling, function calling, agentes multi-paso genéricos, capacidades multilingües ni modos de razonamiento tipo thinking.

## Casos de uso

- Reproducción de experimentos docentes: cargar el agente con `load_from_hub` y ejecutarlo con `enjoy` para verificar el comportamiento aprendido en el escenario, útil en cursos de RL.
- Comparación de algoritmos: usar este checkpoint APPO como línea base frente a PPO, IMPALA u otros algoritmos en el mismo entorno.
- Aprendizaje por refuerzo práctico: estudiar la integración entre Sample-Factory y Hugging Face Hub como flujo de publicación de políticas.
- Continuación de entrenamiento: reanudar con `--restart_behavior=resume` para explorar curvas de aprendizaje más largas o ajustar hiperparámetros.
- Evaluación de robustez: medir la varianza de recompensa (declarada como 9.39 ± 4.97) en distintas semillas para analizar estabilidad de la política.
- Base para experimentos de transferencia: partir de esta política y adaptarla a variantes del entorno ViZDoom con recompensas o mapas modificados.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Algoritmo | Entorno | Metrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 9.39 +/- 4.97 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repo ocupa 0.1 GB, lo que sugiere un modelo pequeño que probablemente quepa en GPU de consumo, pero no se confirma.
- GPU recomendadas: no disponibles. Sample-Factory puede ejecutarse en CPU para inferencia y en GPU para entrenamiento.
- Compatibilidad con GPU de consumo: probable por el tamaño del repo, pero no confirmada en la información disponible.
- Despliegue: Sample-Factory (`enjoy` para inferencia, `train` para entrenamiento); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de artefacto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alvarome/rl_course_vizdoom_health_gathering_supreme_6M | APPO | doom_health_gathering_supreme | no disponible | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros checkpoints comparables en la información proporcionada.

## Limitaciones y advertencias

- Específico de un único entorno: la política solo es válida para `doom_health_gathering_supreme`; no generaliza a otras tareas sin reentrenamiento.
- Varianza alta: la recompensa declarada (9.39 ± 4.97) indica desviación estándar considerable, con posible inestabilidad entre episodios.
- Licencia no especificada: no se puede confirmar el uso comercial; conviene contactar con el autor antes de reutilizarlo en producción.
- Resultados no verificados: el valor de `mean_reward` está marcado como `verified: false` en el model-index.
- Sin información sobre sesgos: al ser un agente de RL en un videojuego, no aplican sesgos lingüísticos, pero sí posibles sesgos de política derivados del entrenamiento.
- Riesgo de sobreajuste al escenario: 6M de pasos pueden ser insuficientes para converger en `health_gathering_supreme`, que es un entorno exigente.
- Sin documentación de hiperparámetros ni arquitectura: dificulta la reproducibilidad exacta del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Alvarome/rl_course_vizdoom_health_gathering_supreme_6M
- Sample-Factory (GitHub): https://github.com/alex-petrenko/sample-factory
- Documentación de Sample-Factory: https://www.samplefactory.dev/
- Guía de integración con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
