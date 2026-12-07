# Isics/rl_course_vizdoom_health_gathering_supreme

## Resumen

Este repositorio contiene un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom. Lo publica el usuario Isics en Hugging Face como parte de un curso de reinforcement learning, y se apoya en Sample-Factory 2.0, la libreria de referencia para entrenamiento asincrono de agentes en entornos complejos.

No se trata de un modelo de lenguaje: es una politica neuronal (un checkpoint de agente) que juega a un escenario concreto de Doom en el que el objetivo es recoger botiquines para mantener la salud mientras se esquiva a los enemigos. El interes practico es acotado: sirve como material docente y como punto de partida reproducible para experimentar con APPO, no como componente de produccion.

La relevancia es, por tanto, didactica y de investigacion en RL. El autor declara una recompensa media de 3,97 +/- 0,29 en el entorno de evaluacion, un resultado modesto que refleja un entrenamiento de curso y no un estado del arte. El repositorio ocupa 0,0 GB y no incluye informacion sobre licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal entrenada con APPO (Sample-Factory 2.0); no disponible el detalle de capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint de Sample-Factory (cargable con `sample_factory.huggingface.load_from_hub`) |

## Arquitectura y entrenamiento

El agente se entrena con APPO, una variante asincrona de PPO implementada en Sample-Factory que desacopla los workers de recogida de experiencia de los de calculo de gradientes mediante una cola de politicas. La politica procesa observaciones visuales del entorno ViZDoom (`doom_health_gathering_supreme`), un escenario de primera persona con recompensa escasa y horizonte episodico, y produce acciones discretas de movimiento y disparo.

No se dispone de informacion sobre el numero de pasos de entrenamiento, la composicion del dataset (aqui la "experiencia" se genera por interaccion con el simulador), el tamano de la red ni si se aplicaron tecnicas adicionales como reward shaping o curriculum. La model card solo documenta los comandos de descarga, evaluacion (`enjoy`) y reanudacion del entrenamiento (`train` con `--restart_behavior=resume`), lo que sugiere que el autor pretende que el checkpoint se pueda continuar afinando.

## Capacidades

- Control de agente en el entorno `doom_health_gathering_supreme` de ViZDoom: navegacion, recogida de botiquines y evasion de enemigos.
- Politica entrenada con APPO asincrono, apta para reanudar entrenamiento desde el checkpoint.
- Integracion con el ecosistema Sample-Factory: carga desde Hugging Face, evaluacion con el script `enjoy` y subida con `--push_to_hub`.
- No soporta generacion de texto, codigo, vision general, tool calling, agentes multi-paso ni capacidades multilingues.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Docencia de reinforcement learning: usar el checkpoint como ejemplo reproducible de un agente APPO entrenado en un entorno visual, para que el alumnado inspeccione la politica y compare curvas de recompensa.
- Punto de partida para fine-tuning: reanudar el entrenamiento con `--restart_behavior=resume` y `--train_for_env_steps` elevado para estudiar como mejora o se degrada la recompensa media.
- Experimentacion con hiperparametros de APPO: variar learning rate, numero de workers o tamano de rollout y medir el impacto sobre la recompensa en `doom_health_gathering_supreme`.
- Benchmark interno de infraestructura: ejecutar el script `enjoy` en distintas GPUs para medir throughput de inferencia de la politica en un entorno ViZDoom.
- Comparacion de algoritmos: entrenar el mismo entorno con PPO sincrono u otros algoritmos de Sample-Factory y contrastar la recompensa media frente al 3,97 +/- 0,29 declarado.
- Reproducibilidad de articulos o practicas: citar el checkpoint como referencia concreta en materiales de curso o cuadernos de practicas sobre RL asincrono.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Algoritmo | Entorno | Metrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 3,97 +/- 0,29 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de una politica para ViZDoom, el consumo es bajo y probablemente cabe en cualquier GPU consumer, pero el dato no esta documentado.
- GPU recomendadas: no disponible. Para entrenamiento APPO, Sample-Factory recomienda GPUs con suficiente memoria para multiples workers; no se especifica un modelo concreto.
- Compatibilidad con GPU consumer: probable, pero no confirmada en la informacion disponible.
- Opciones de despliegue: Sample-Factory 2.0 (scripts `enjoy` y `train`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Isics/rl_course_vizdoom_health_gathering_supreme | doom_health_gathering_supreme | APPO | 3,97 +/- 0,29 | no disponible | Hugging Face |
| Otros checkpoints APPO de Sample-Factory en ViZDoom | doom_health_gathering_supreme | APPO | no disponible | no disponible | no disponible |
| Politicas PPO sincronas en ViZDoom | doom_health_gathering_supreme | PPO | no disponible | no disponible | no disponible |

No se dispone de datos comparativos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un agente de RL en un simulador, los sesgos se manifiestan como comportamientos degenerados en el entorno, no como sesgos sociales.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero la politica puede colapsar a estrategias suboptimas fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje.
- Restricciones de licencia: la licencia no esta declarada, por lo que no se puede asumir uso comercial sin consultar al autor.
- Caveat para produccion: es un checkpoint de curso con recompensa media baja (3,97 +/- 0,29) y sin verificacion externa; no esta pensado para despliegues reales.
- El repositorio ocupa 0,0 GB y no incluye documentacion sobre el proceso de entrenamiento ni sobre la red neuronal utilizada.

## Enlaces

- Hugging Face: https://huggingface.co/Isics/rl_course_vizdoom_health_gathering_supreme
- Sample-Factory (repositorio): https://github.com/alex-petrenko/sample-factory
- Documentacion de Sample-Factory: https://www.samplefactory.dev/
- Guia de Hugging Face en Sample-Factory: https://www.samplefactory.dev/10-huggingface/huggingface/
