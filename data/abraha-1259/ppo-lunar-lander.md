# abraha-1259/ppo-lunar-lander

## Resumen

`abraha-1259/ppo-lunar-lander` no es un modelo de lenguaje ni un modelo fundacional: es un agente de aprendizaje por refuerzo (RL) entrenado con Proximal Policy Optimization (PPO) para resolver el entorno `LunarLander-v3` de Gymnasium. Lo desarrolla Abraha Kiflegergis como proyecto formativo, siguiendo el enfoque conceptual de la unidad 8 del curso de Deep RL de Hugging Face y de CleanRL, con adaptaciones para la versión v3 del entorno.

El agente aprende una política que controla un módulo de aterrizaje lunar (8 dimensiones de observación, 4 acciones discretas) con el objetivo de posarse de forma segura en la plataforma. El repositorio contiene el código de entrenamiento, el checkpoint `results/model.pt`, resultados de evaluación en `results.json` y una demo en Gradio (`app.py`).

Es relevante únicamente como referencia educativa de una implementación PPO desde cero: no es un modelo generativo, no procesa lenguaje y no debe evaluarse con los criterios habituales de un LLM. La información disponible es escasa y proviene casi por completo de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política/valor para RL (MLP, detalles de capas no disponibles) sobre PPO |
| Parametros totales | no disponible (entrada 8, salida 4; tamaño exacto no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; observación de 8 dimensiones por paso) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `model.pt`) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`results/model.pt`) |

## Arquitectura y entrenamiento

El agente implementa PPO con PyTorch sobre `LunarLander-v3` de Gymnasium. El entrenamiento usa muestreo paralelo en 16 entornos, 1.024 pasos por entorno, factor de descuento γ = 0,999, coeficiente GAE λ = 0,98, 4 épocas PPO por actualización, clipping de 0,2 y learning rate 3e-4 con annealing. La configuración final entrena 1.500.000 timesteps en aproximadamente 7 minutos sobre una configuración de 2 CPU.

La innovación metodológica del proyecto es empírica: el autor compara tres configuraciones variando el número de minibatches (512, 64, 64) y el coeficiente de entropía (0,01, 0,01, 0,0), mostrando el impacto del ajuste de hiperparámetros en el rendimiento de la política. No se documentan detalles de la arquitectura de la red (número de capas, unidades ocultas, activaciones) ni el dataset de entrenamiento, porque en RL el "dataset" se genera por interacción con el entorno.

## Capacidades

- Control de un agente en el entorno `LunarLander-v3`: selección de 4 acciones discretas (no hacer nada, encender motor principal, encender motores laterales izquierdo/derecho) a partir de 8 observaciones continuas.
- Política entrenada con PPO con objetivo recortado y estimación de ventaja GAE.
- Evaluación en modo estocástico (sampled) y determinista (greedy).
- Demo interactiva mediante aplicación Gradio (`app.py`).
- Registro de entrenamiento y evaluación con TensorBoard y `results.json`.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües, visión, audio ni modo de razonamiento: no es un modelo de lenguaje.

## Casos de uso

- Docencia de RL: el repositorio sirve como ejemplo reproducible de PPO desde cero para estudiantes que quieran entender el bucle de entrenamiento, GAE y clipping.
- Reproducción de experimentos: la configuración final (`--total-timesteps 1500000 --num-minibatches 256 --ent-coef 0.0`) permite replicar el resultado de 228,7 de recompensa media en unos 7 minutos en 2 CPU.
- Estudio de ablaciones de hiperparámetros: la comparación de tres configuraciones ilustra cómo el coeficiente de entropía y el número de minibatches afectan a la política aprendida y a la evaluación greedy frente a la sampled.
- Base para transferir PPO a otros entornos de Gymnasium: el código de `ppo.py` puede adaptarse a entornos con espacios de observación y acción distintos, ajustando `Agent(8, 4)`.
- Demo educativa en Gradio: `app.py` permite visualizar el comportamiento del agente entrenado sin escribir código.
- Punto de partida para comparar con otras implementaciones (CleanRL, Stable-Baselines3) en el mismo entorno y presupuesto de timesteps.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 100 episodios de evaluación por configuración:

| Configuración | Minibatches | Coef. entropía | Media sampled | % sampled ≥200 | Media greedy | % greedy ≥200 |
|---|---:|---:|---:|---:|---:|---:|
| Primer intento | 512 | 0,01 | 121,5 | 7% | 138,8 | 8% |
| Segundo intento | 64 | 0,01 | 121,9 | 1% | 223,1 | 86% |
| Configuración final | 64 | 0,0 | 228,7 | 90% | 214,0 | 87% |

No se han publicado comparaciones con otros agentes (CleanRL, Stable-Baselines3) en la información disponible.

## Requisitos de hardware

- Entrenamiento: aproximadamente 7 minutos en una configuración de 2 CPU según el autor; no requiere GPU.
- Inferencia: el checkpoint `model.pt` es un MLP pequeño (entrada 8, salida 4), por lo que cabe en CPU sin problemas; VRAM estimada despreciable (no disponible el número exacto de parámetros).
- GPU recomendadas: no aplica; cualquier GPU consumer (RTX 3060 o superior) aceleraría el entrenamiento pero no es necesaria.
- Despliegue: ejecución local con PyTorch y `gymnasium[box2d]`; demo con Gradio (`app.py`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son aplicables).
- Latencia y throughput: no disponibles; al tratarse de un MLP diminuto, la latencia por paso es del orden de microsegundos en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Recompensa media publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `abraha-1259/ppo-lunar-lander` | PPO desde cero (PyTorch) | LunarLander-v3 | 228,7 (sampled) / 214,0 (greedy) | no disponible | Hugging Face |
| CleanRL PPO | PPO de referencia | LunarLander-v3 | no disponible en esta ficha | MIT (según CleanRL) | GitHub |
| Stable-Baselines3 PPO | PPO de referencia | LunarLander-v3 | no disponible en esta ficha | MIT (según SB3) | GitHub / PyPI |

No se dispone de datos de rendimiento de CleanRL ni de Stable-Baselines3 en la información proporcionada; la comparación es estructural, no numérica.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no responde preguntas ni procesa documentos.
- El alcance está limitado al entorno `LunarLander-v3`; no generaliza a otras tareas sin reentrenamiento.
- La licencia no está declarada en el repositorio, lo que impide confirmar si se permite uso comercial.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de validación por terceros.
- La arquitectura de la red no está documentada (capas, unidades, activaciones), lo que dificulta la reproducibilidad exacta.
- El rendimiento greedy (214,0) es inferior al sampled (228,7): la política determinista no es estrictamente mejor, algo relevante si se despliega en modo evaluación.
- Los resultados provienen de 100 episodios por configuración; no se reportan intervalos de confianza ni semillas múltiples.
- No hay información sobre sesgos, alucinación ni riesgos de producción porque no aplican al tipo de modelo.

## Enlaces

- Hugging Face: https://huggingface.co/abraha-1259/ppo-lunar-lander
- Perfil del autor en Hugging Face: https://huggingface.co/abraha_1295
- GitHub del autor: https://github.com/abrahakk
- Curso de Deep RL de Hugging Face: https://huggingface.co/learn/deep-rl-course
- CleanRL: https://github.com/vwxyzjn/cleanrl
- Documentación de Gymnasium: https://gymnasium.farama.org/
- Paper de PPO: https://arxiv.org/abs/1707.06347
