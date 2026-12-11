# Garaii/rl_course_vizdoom_health_gathering_supreme

## Resumen

`Garaii/rl_course_vizdoom_health_gathering_supreme` es un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom. No es un modelo de lenguaje: es una política neuronal que juega a un escenario de Doom en primera persona cuyo objetivo es recoger botiquines mientras esquiva ataques, y se publica como artefacto reproducible de un curso de RL.

El modelo lo desarrolla el usuario Garaii y se ha entrenado con Sample-Factory 2.0, el framework de RL asíncrono distribuido de Alex Petrenko. El repositorio ocupa 0,3 GB e incluye los pesos y el estado del entrenamiento en el formato propio de Sample-Factory, con integración directa en el Hub de Hugging Face mediante el cargador `load_from_hub`.

Su relevancia es fundamentalmente didáctica: sirve como referencia para reproducir un pipeline completo de RL (entrenamiento, evaluación con `enjoy`, reanudación con `train` y publicación en el Hub). El autor declara una recompensa media de 12,60 ± 4,96 en el entorno, un resultado modesto que invita a continuar el entrenamiento con más pasos de entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de política y valor (actor-crítico) entrenada con APPO sobre observaciones visuales de ViZDoom |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL con observaciones por frame) |
| Tipos de cuantizacion | no disponible (formato nativo de Sample-Factory, sin cuantización publicada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | formato nativo de Sample-Factory (checkpoint con pesos y estado del entrenador); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El agente sigue el paradigma actor-crítico de APPO, la variante asíncrona de PPO implementada en Sample-Factory. La política procesa observaciones visuales del entorno ViZDoom (frames renderizados del escenario) mediante capas convolucionales y produce acciones discretas de movimiento y disparo. El entrenamiento es distribuido: múltiples workers de entorno generan experiencia en paralelo y un learner central actualiza los pesos, lo que permite escalar el número de pasos de entorno por segundo.

No se dispone de información sobre el número de pasos de entrenamiento, la composición del dataset (en RL no hay dataset supervisado, sino experiencia generada por interacción), hiperparámetros concretos ni si se aplicaron técnicas adicionales de estabilización. El entorno `doom_health_gathering_supreme` es una tarea de ViZDoom en la que el agente debe recoger botiquines mientras recibe daño de proyectiles enemigos, y la recompensa declarada (12,60 ± 4,96) sugiere un agente que completa parte del escenario pero no lo domina.

## Capacidades

- Control de un agente en un entorno visual 3D de ViZDoom (`doom_health_gathering_supreme`) mediante acciones discretas.
- Política entrenada con APPO para maximizar recompensa acumulada en el escenario.
- Reproducibilidad: permite cargar el checkpoint, evaluarlo con el script `enjoy` y reanudar el entrenamiento con `train --restart_behavior=resume`.
- Integración con el Hub de Hugging Face a través de `sample_factory.huggingface.load_from_hub`.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento: no es un modelo generativo.
- No tiene capacidades de visión general más allá de procesar las observaciones del propio entorno de ViZDoom.

## Casos de uso

- Docencia y cursos de RL: sirve como ejemplo reproducible de un pipeline completo de entrenamiento con Sample-Factory, desde la configuración del entorno hasta la publicación del checkpoint.
- Reproducción de experimentos: permite a investigadores cargar el checkpoint y comparar curvas de recompensa frente a sus propias ejecuciones de APPO en el mismo entorno.
- Punto de partida para fine-tuning: reanudar el entrenamiento con `--restart_behavior=resume` y `--train_for_env_steps` elevado para mejorar la recompensa media declarada.
- Evaluación de infraestructura de RL distribuido: útil para medir throughput de workers de entorno y del learner en APPO con observaciones visuales.
- Pruebas de integración con el Hub: valida el flujo `load_from_hub` / `push_to_hub` de Sample-Factory en un caso real.
- Benchmark de referencia para ViZDoom: comparar la recompensa de agentes propios contra el 12,60 ± 4,96 declarado en `doom_health_gathering_supreme`.

## Benchmarks y rendimiento

| Algoritmo | Entorno | Métrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 12,60 +/- 4,96 (no verificado) |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio (0,3 GB) incluye checkpoint y estado del entrenador, pero no se especifica el tamaño exacto de la red.
- GPU recomendadas: no disponibles en la información proporcionada; al ser una política convolucional pequeña para ViZDoom, es probable que quepa en GPUs de consumo, pero no hay datos que lo confirmen.
- ¿Cabe en GPU de consumo? No confirmado por el autor.
- Opciones de despliegue: Sample-Factory 2.0 (scripts `enjoy` y `train`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints comparables de APPO sobre `doom_health_gathering_supreme` ni métricas de referencia de la literatura para este entorno.

## Limitaciones y advertencias

- Es un agente específico de un único entorno de ViZDoom; no generaliza a otras tareas ni a otros escenarios.
- La recompensa media declarada (12,60 ± 4,96) es modesta y no está verificada (`verified: false`); puede no ser suficiente para un uso práctico sin entrenamiento adicional.
- No se especifica la licencia, por lo que el uso comercial queda sin marco legal claro.
- No hay información sobre sesgos, alucinaciones ni limitaciones idiomáticas porque no es un modelo de lenguaje.
- El checkpoint está en formato nativo de Sample-Factory; no hay conversión a safetensors ni GGUF, lo que limita su uso fuera de ese ecosistema.
- La fecha de creación (2026-11-04) y actualización (2026-11-10) son posteriores a la fecha actual, lo que conviene verificar antes de usarlo en producción.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Garaii/rl_course_vizdoom_health_gathering_supreme
- Sample-Factory (repositorio): https://github.com/alex-petrenko/sample-factory
- Documentación de Sample-Factory: https://www.samplefactory.dev/
- Documentación de integración con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
