# janvi-ai/rl_course_vizdoom_health_gathering_supreme

## Resumen

`janvi-ai/rl_course_vizdoom_health_gathering_supreme` es una politica de refuerzo (RL) entrenada con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom, un escenario en primera persona donde el agente debe recoger botiquines mientras maximiza su recompensa acumulada. El modelo lo publica el usuario `janvi-ai` como parte de un curso de aprendizaje por refuerzo, utilizando la libreria Sample-Factory 2.0 de Alex Petrenko.

No se trata de un modelo de lenguaje sino de un agente de control visual para videojuegos: no tiene parametros de lenguaje, contexto textual ni capacidades de generacion, y su unico proposito es servir como ejemplo reproducible de entrenamiento RL y de publicacion de modelos en el Hub. Su relevancia es educativa y de referencia: permite descargar, evaluar y continuar el entrenamiento de una politica APPO sobre un entorno Doom estandarizado, con resultados declarados de recompensa media 10.04 +/- 4.75.

El repositorio ocupa 0.1 GB y se distribuye con la libreria `sample-factory`; la licencia y los idiomas no estan declarados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal de aprendizaje por refuerzo (algoritmo APPO, Sample-Factory 2.0); arquitectura de red no detallada en la informacion disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; observacion por fotogramas del entorno) |
| Tipos de cuantizacion | No disponible (pesos RL en el formato de Sample-Factory) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Pesos de Sample-Factory cargados con `sample_factory.huggingface.load_from_hub` (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es una politica APPO entrenada con Sample-Factory 2.0 sobre el entorno ViZDoom `doom_health_gathering_supreme`. APPO es un algoritmo on-policy asincrono que combina PPO con workers de entorno en paralelo para mejorar el throughput de muestras; el agente recibe observaciones visuales del entorno y emite acciones discretas. No se detalla en la informacion disponible el numero de capas, la forma de la red convolutional, el numero de pasos de entrenamiento ni la composicion exacta de las recompensas.

No hay datos sobre tecnicas adicionales como RLHF, DPO, decodificacion especulativa o atencion lineal, ya que no aplican a este tipo de modelo. El entrenamiento se puede reanudar mediante el script `train` con `--restart_behavior=resume` y un `--train_for_env_steps` ajustado al numero de pasos donde concluyo la ejecucion original.

## Capacidades

- Control de politicas en entornos ViZDoom: seleccion de acciones discretas a partir de observaciones visuales del juego.
- Ejecucion reproducible mediante el script `enjoy` de Sample-Factory sobre `doom_health_gathering_supreme`.
- Reanudacion de entrenamiento con `--restart_behavior=resume` para continuar la optimizacion.
- Carga y publicacion en Hugging Face Hub con `sample_factory.huggingface.load_from_hub` y el flag `--push_to_hub`.
- Registro de metricas con TensorBoard (tag `tensorboard`).
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, vision general fuera del entorno, tool calling, agentes multi-paso ni capacidades multilingues.

## Casos de uso

- Docencia en aprendizaje por refuerzo: usar el modelo como punto de partida para explicar APPO, el ciclo de entrenamiento y la evaluacion de politicas en un entorno ViZDoom estandarizado.
- Reproduccion de experimentos: descargar el checkpoint y ejecutar `enjoy` para verificar la recompensa media declarada de 10.04 +/- 4.75 y comparar con ejecuciones propias.
- Continuacion de entrenamiento: reanudar con `--restart_behavior=resume` para explorar curvas de aprendizaje y ajustes de hiperparametros sin partir de cero.
- Benchmarking de algoritmos RL: emplear el resultado APPO como linea base frente a otros algoritmos o variantes en el mismo entorno `doom_health_gathering_supreme`.
- Integracion en pipelines de investigacion: cargar la politica desde el Hub en scripts de Sample-Factory para experimentos reproducibles con versionado de checkpoints.
- Demostracion de publicacion de modelos RL en el Hub: servir de plantilla para que otros estudiantes publiquen sus propios agentes con `model-index` y metricas declaradas.
- Evaluacion de entornos ViZDoom: medir la sensibilidad de la politica a cambios en el escenario o en la configuracion de recompensas.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Algoritmo | Entorno / dataset | Metrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 10.04 +/- 4.75 |

No se han publicado en la informacion disponible otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.1 GB, por lo que la inferencia es ligera y cabe en GPU de consumo, aunque no se especifica el modelo de red.
- GPU recomendadas: no disponible; al tratarse de una politica visual RL de pequeno tamano, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) deberia ser suficiente para inferencia, pero no hay datos confirmados.
- Cabe en GPU consumer: si, segun el tamano del repo (0.1 GB), aunque sin confirmacion del autor.
- Opciones de despliegue: Sample-Factory 2.0 (`sample_factory.huggingface.load_from_hub`, scripts `enjoy` y `train`); no se indican vLLM, llama.cpp, Ollama ni TGI porque no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables de la misma categoria (politicas APPO sobre ViZDoom u otros entornos Sample-Factory).

## Limitaciones y advertencias

- Modelo especifico de un unico entorno (`doom_health_gathering_supreme`); no generaliza a otras tareas ni a otros juegos sin reentrenamiento.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes multi-paso ni capacidades multilingues.
- La metrica declarada (mean_reward 10.04 +/- 4.75) figura como `verified: false`, por lo que no esta verificada de forma independiente.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribucion.
- Idiomas no disponibles; no aplica en la practica, pero queda sin declarar.
- No se especifican sesgos, riesgos de alucinacion ni limitaciones de contexto porque no aplican al tipo de modelo; aun asi, la ausencia de documentacion tecnica detallada limita la reproducibilidad.
- El procedimiento de reanudacion requiere ajustar `--train_for_env_steps` a un valor suficientemente alto; de lo contrario el entrenamiento puede terminar de inmediato.

## Enlaces

- Hugging Face: https://huggingface.co/janvi-ai/rl_course_vizdoom_health_gathering_supreme
- Sample-Factory (GitHub): https://github.com/alex-petrenko/sample-factory
- Documentacion de Sample-Factory: https://www.samplefactory.dev/
- Documentacion de integracion con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
