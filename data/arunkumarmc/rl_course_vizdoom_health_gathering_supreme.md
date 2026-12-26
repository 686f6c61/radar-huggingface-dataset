# arunkumarmc/rl_course_vizdoom_health_gathering_supreme

## Resumen

`arunkumarmc/rl_course_vizdoom_health_gathering_supreme` es un agente de aprendizaje por refuerzo (RL) entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom, un escenario de disparo en primera persona en el que el agente aprende a recoger botellas de salud maximizando su recompensa. Lo publica el usuario `arunkumarmc` como artefacto de un curso de RL, entrenado con la libreria Sample-Factory 2.0 de Alex Petrenko.

El modelo no es un modelo de lenguaje ni un transformer generativo: es una politica neuronal (red convolucional y recurrente) que mapea observaciones de píxeles del juego a acciones discretas. Su relevancia es formativa y de investigacion: sirve como ejemplo reproducible de un pipeline completo de entrenamiento RL con Sample-Factory, incluyendo carga desde Hugging Face Hub, evaluacion con el script `enjoy` y reanudacion del entrenamiento.

El repositorio ocupa 0,4 GB y no declara licencia, idiomas ni tamano de parametros. El autor reporta una recompensa media de 11,52 +/- 5,57 en el entorno, sin verificacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica para RL (CNN + capa recurrente LSTM en Sample-Factory APPO); no es un transformer |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (agente por pasos sobre observaciones visuales del entorno) |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos cuantizados; el checkpoint se carga con Sample-Factory) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | Checkpoint nativo de Sample-Factory (formato Torch, `model_*` y `state_*`), gestionado via `sample_factory.huggingface.load_from_hub` |

## Arquitectura y entrenamiento

El agente se entrena con APPO, una variante asincrona de PPO implementada en Sample-Factory 2.0. La politica procesa observaciones visuales del entorno ViZDoom (`doom_health_gathering_supreme`) mediante una red convolucional seguida de una capa recurrente (LSTM por defecto en Sample-Factory), y produce acciones discretas del juego. El entrenamiento se realiza sobre el entorno `doom_health_gathering_supreme` y el autor indica que el experimento se puede reanudar con `--restart_behavior=resume` y `--train_for_env_steps=10000000000`.

Los datos de entrenamiento no son un corpus de texto, sino interacciones generadas por el propio entorno simulado: el agente recolecta transiciones y optimiza la recompensa mediante APPO. No hay informacion sobre numero total de pasos de entorno completados, hiperparametros concretos, composicion de episodios ni uso de tecnicas como RLHF o DPO (no aplicables aqui). Tampoco se documenta ninguna innovacion tecnica adicional mas alla del propio algoritmo APPO.

## Capacidades

- Control de un agente en el entorno ViZDoom `doom_health_gathering_supreme` a partir de observaciones visuales.
- Toma de decisiones secuenciales con memoria recurrente (politica LSTM).
- Reanudacion de entrenamiento desde el checkpoint publicado.
- Evaluacion mediante el script `enjoy` de Sample-Factory.
- Carga directa desde Hugging Face Hub con `load_from_hub`.
- No soporta generacion de texto, codigo, matematicas, vision general ni tool calling.
- No soporta agentes conversacionales ni razonamiento multi-paso fuera del bucle del entorno.
- No dispone de capacidades multilingues.

## Casos de uso

- Docencia y formacion en RL: el checkpoint permite a estudiantes cargar un agente ya entrenado y reproducir la evaluacion con el script `enjoy`, evitando entrenar desde cero.
- Linea base para comparativas: sirve como referencia de recompensa (11,52 +/- 5,57) frente a nuevas configuraciones o hiperparametros sobre el mismo entorno.
- Reanudacion de experimentos: el autor documenta `--restart_behavior=resume` para continuar el entrenamiento hasta 1e10 pasos, util en laboratorios con presupuesto de computo limitado.
- Aprendizaje por curricula: el agente puede integrarse como punto de partida para escenarios ViZDoom mas complejos o variantes de `health_gathering`.
- Reproducibilidad de pipelines: al cargarse con `load_from_hub`, encaja en flujos automatizados de CI que validan que un checkpoint de Sample-Factory es portable y ejecutable.
- Investigacion sobre memoria recurrente: permite estudiar el efecto de la LSTM en tareas parcialmente observables de recoleccion de objetos en primera persona.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (metrica `mean_reward`, sin verificacion independiente):

| Algoritmo | Entorno / dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 11,52 +/- 5,57 | No |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion; el repo ocupa 0,4 GB, lo que da una cota superior aproximada del checkpoint en disco.
- GPU recomendadas: no disponibles; al ser una CNN + LSTM pequena, cabe previsiblemente en GPUs de consumo, aunque el fabricante no lo confirma.
- Cabe en GPU consumer: probablemente si (RTX 3060/4090 o similar), sin cifras oficiales.
- Opciones de despliegue: Sample-Factory (`sample_factory.huggingface.load_from_hub`, scripts `enjoy` y `train`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Metrica reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arunkumarmc/rl_course_vizdoom_health_gathering_supreme` | APPO (Sample-Factory) | doom_health_gathering_supreme | mean_reward 11,52 +/- 5,57 | no disponible | Hugging Face Hub |
| Otros checkpoints APPO de Sample-Factory en doom_health_gathering_supreme | APPO | doom_health_gathering_supreme | no disponible | variable | Hugging Face Hub |
| Alternativas PPO/IMPALA en ViZDoom | RL | ViZDoom | no disponible | variable | repos academicos |

No se dispone de datos comparativos verificados de modelos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en el entorno `doom_health_gathering_supreme`; no generaliza a otras tareas ni a otros entornos sin reentrenamiento.
- La recompensa reportada (11,52 +/- 5,57) tiene una desviacion elevada y no ha sido verificada de forma independiente.
- No se declara licencia, por lo que el uso comercial o la redistribucion tienen riesgo legal y requieren contacto con el autor.
- No es un modelo de lenguaje: no procesa texto, no tiene ventana de contexto ni soporte multilingue.
- No se documentan sesgos, pero al entrenarse en un simulador de disparos en primera persona hereda las limitaciones del entorno.
- El checkpoint depende de la version de Sample-Factory 2.0; cambios de version pueden romper la carga.
- No se documentan hiperparametros, pasos de entrenamiento ni semillas, lo que dificulta la reproducibilidad exacta.

## Enlaces

- Hugging Face: https://huggingface.co/arunkumarmc/rl_course_vizdoom_health_gathering_supreme
- Sample-Factory (repositorio): https://github.com/alex-petrenko/sample-factory
- Documentacion de Sample-Factory: https://www.samplefactory.dev/
- Guia de integracion con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
