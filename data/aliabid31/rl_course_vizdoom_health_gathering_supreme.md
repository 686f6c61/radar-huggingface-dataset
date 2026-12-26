# AliAbid31/rl_course_vizdoom_health_gathering_supreme

## Resumen

`AliAbid31/rl_course_vizdoom_health_gathering_supreme` es un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom, un escenario clasico de investigacion en el que el agente debe recoger objetos de salud en un mapa minimizando el dano recibido. Lo publica el usuario AliAbid31 en Hugging Face como material de un curso de RL, con el framework Sample-Factory 2.0 de alex-petrenko.

No es un modelo de lenguaje sino una politica neuronal para control de agente en un videojuego 3D de primera persona; el repositorio ocupa 0,2 GB e incluye pesos y artefactos de entrenamiento (logs de TensorBoard, configuracion de experimento). El autor declara un retorno medio de 10,27 +/- 4,17 en el entorno, sin verificar por terceros.

Su relevancia es practica como ejemplo reproducible de un pipeline completo de RL con Sample-Factory: descarga desde el Hub, evaluacion con el script `enjoy` y reanudacion del entrenamiento con `train`, lo que lo hace util para docencia y para benchmarking de algoritmos de RL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | politica neuronal de RL profundo entrenada con APPO (Sample-Factory); arquitectura concreta de la red no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; entorno ViZDoom con observaciones por frame) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | artefactos de Sample-Factory (checkpoints del framework); no se especifica safetensors ni GGUF |
| Algoritmo | APPO |
| Entorno de entrenamiento | doom_health_gathering_supreme (ViZDoom) |
| Framework | Sample-Factory 2.0 |
| Tamano del repositorio | 0,2 GB |
| Tarea (pipeline) | reinforcement-learning |

## Arquitectura y entrenamiento

El agente se entrena con APPO, la variante asincrona de PPO implementada en Sample-Factory, un framework de RL distribuido que separa workers de recoleccion de experiencia y de calculo de gradientes. La politica procesa observaciones del entorno ViZDoom (`doom_health_gathering_supreme`), un escenario de navegacion en primera persona donde la recompensa depende de recoger objetos de salud y evitar dano.

La model card no detalla el numero de pasos de entrenamiento, el tamano del dataset ni la composicion de la red (capas convolucionales, capas recurrentes, etc.); solo indica que el experimento se ejecuto con Sample-Factory 2.0 y que puede reanudarse con `--restart_behavior=resume`. No se menciona RLHF, DPO ni tecnicas de optimizacion adicionales, lo cual es coherente con el dominio de RL puro. El repositorio incluye tags de TensorBoard para inspeccionar curvas de entrenamiento.

## Capacidades

- Control de agente en el entorno ViZDoom `doom_health_gathering_supreme`: navegacion y recogida de objetos de salud.
- Politica de decision por frame en un entorno parcialmente observable de primera persona.
- Evaluacion reproducible mediante el script `enjoy` de Sample-Factory.
- Reanudacion del entrenamiento desde el checkpoint publicado (`--restart_behavior=resume`).
- Compatible con el ecosistema Sample-Factory: carga desde el Hub con `sample_factory.huggingface.load_from_hub` y subida con `--push_to_hub`.
- No soporta generacion de texto, codigo, matematicas, vision general ni tool calling: no es un modelo de lenguaje.

## Casos de uso

- Docencia en cursos de aprendizaje por refuerzo: el repositorio sirve como ejemplo ya entrenado para que el alumnado practique la carga desde el Hub, la evaluacion con `enjoy` y la inspeccion de curvas con TensorBoard sin tener que entrenar desde cero.
- Reproduccion de experimentos: permite verificar el resultado declarado (retorno medio 10,27 +/- 4,17) ejecutando el script de evaluacion sobre el entorno `doom_health_gathering_supreme`.
- Punto de partida para fine-tuning en RL: reanudar el entrenamiento con `--restart_behavior=resume --train_for_env_steps` para explorar ajustes de hiperparametros o continuar el aprendizaje en el mismo entorno.
- Comparativa de algoritmos: usar este agente APPO como linea base frente a otros algoritmos de Sample-Factory (por ejemplo PPO o IMPALA) en el mismo escenario de ViZDoom.
- Pruebas de infraestructura de RL distribuido: validar instalaciones de Sample-Factory, configuracion de workers y flujo de carga desde Hugging Face en un entorno pequeno (repo de 0,2 GB).
- Integracion en pipelines de investigacion sobre entornos ViZDoom: como referencia para construir agentes en escenarios derivados (por ejemplo, variantes de health gathering) reutilizando la configuracion del experimento.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Algoritmo | Tarea | Entorno | Metrica | Valor |
|---|---|---|---|---|
| APPO | reinforcement-learning | doom_health_gathering_supreme | mean_reward | 10,27 +/- 4,17 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros algoritmos o entornos) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; no se especifica el tamano de la red ni el formato de inferencia. El repositorio completo pesa 0,2 GB, por lo que la inferencia es viable en CPU y en cualquier GPU consumer.
- GPU recomendadas: no hay requisitos especificados; para entrenamiento distribuido con Sample-Factory se recomienda GPU con soporte CUDA, pero el autor no indica modelos concretos.
- Cabida en GPU consumer: previsiblemente si, dado el tamano del artefacto (0,2 GB); no se confirma con datos oficiales.
- Opciones de despliegue: scripts de Sample-Factory (`enjoy` para evaluacion, `train` para continuar entrenamiento) y carga desde el Hub con `python -m sample_factory.huggingface.load_from_hub -r AliAbid31/rl_course_vizdoom_health_gathering_supreme`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, otros modelos de Sample-Factory publicados en Hugging Face comparten el mismo formato de checkpoints y scripts de evaluacion, pero no se incluyen cifras de retorno ni specs para comparar.

| Modelo | Algoritmo | Entorno | mean_reward | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AliAbid31/rl_course_vizdoom_health_gathering_supreme | APPO | doom_health_gathering_supreme | 10,27 +/- 4,17 (no verificado) | no disponible | Hugging Face (0 descargas, 1 like) |
| Alternativas de Sample-Factory | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un agente de RL en un entorno concreto, su comportamiento esta limitado al escenario `doom_health_gathering_supreme`.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero la metrica declarada (10,27 +/- 4,17) no esta verificada y puede variar segun la configuracion de evaluacion.
- Limitaciones de contexto o idioma: no aplica; no es un modelo de lenguaje. El agente no generaliza a tareas fuera del entorno para el que fue entrenado.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede asumir uso comercial libre; conviene contactar con el autor antes de reutilizar el checkpoint en productos.
- Caveats para produccion: el modelo es material de curso, con 0 descargas y sin validacion externa; la reanudacion del entrenamiento requiere ajustar `--train_for_env_steps` al numero de pasos en que concluyo el experimento. No se documentan versiones de dependencias ni reproducibilidad exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AliAbid31/rl_course_vizdoom_health_gathering_supreme
- Repositorio Sample-Factory: https://github.com/alex-petrenko/sample-factory
- Documentacion de Sample-Factory: https://www.samplefactory.dev/
- Guia de integracion con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
