# kaikytoledo/rl_course_vizdoom_health_gathering_supreme

## Resumen

`kaikytoledo/rl_course_vizdoom_health_gathering_supreme` es un checkpoint de agente de aprendizaje por refuerzo profundo (deep RL) entrenado con el algoritmo APPO sobre el entorno `doom_health_gathering_supreme` de ViZDoom, el popular escenario de benchmark de FPS en primera persona usado en investigacion de RL. Lo publica el usuario `kaikytoledo` en Hugging Face como parte de un curso de refuerzo, y se distribuye en formato nativo de Sample-Factory 2.0.

No es un modelo de lenguaje: no genera texto ni codigo, no tiene parametros de transformer ni ventana de contexto en el sentido habitual. Su proposito es servir como politica entrenada (observacion visual -> accion discreta) para el escenario mencionado, y como punto de partida para reanudar entrenamiento o evaluar el rendimiento de APPO en ese entorno. El repo ocupa 0,1 GB y el autor declara un `mean_reward` de 12,69 +/- 5,12 en la metrica de `model-index`.

Su relevancia es acotada: es material didactico y reproducible de un pipeline completo de RL (entrenamiento, carga desde el Hub, evaluacion con `enjoy` y reanudacion con `resume`) usando Sample-Factory, mas que un artefacto de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de deep RL (red neuronal convolucional/recurrente segun configuracion de Sample-Factory) entrenada con APPO (Asynchronous Proximal Policy Optimization) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | no disponible |
| Formato de pesos | Checkpoint nativo de Sample-Factory (carpeta de experimento con pesos y configuracion; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un agente de RL entrenado con APPO, el algoritmo de Sample-Factory que combina PPO con workers asincronos y una cola de experiencias desacoplada, pensado para entornos con alto coste de simulacion como ViZDoom. La politica consume observaciones visuales del entorno `doom_health_gathering_supreme` (escenario de Doom en primera persona donde el agente debe recoger botiquines mientras sobrevive) y produce acciones discretas. La arquitectura concreta (capas convolucionales, dimension del estado recurrente, tamano del embedding de acciones) no se detalla en la model card y dependeria de la configuracion de entrenamiento incluida en el checkpoint.

No se documentan en la informacion disponible el numero de pasos de entrenamiento, la composicion del dataset (en RL, generado por interaccion con el entorno), ni si hubo tecnicas adicionales como curiosidad, recompensas conformadas o ajuste de hiperparametros. La model card indica unicamente que se entreno con Sample-Factory 2.0 y que puede reanudarse con `--restart_behavior=resume`.

## Capacidades

- Control de politica en el entorno `doom_health_gathering_supreme` de ViZDoom mediante observaciones visuales.
- Evaluacion reproducible con el script `enjoy` de Sample-Factory.
- Reanudacion de entrenamiento con el script `train` y `--restart_behavior=resume`.
- Carga desde Hugging Face Hub con `python -m sample_factory.huggingface.load_from_hub`.
- Registro de metricas en TensorBoard (tag `tensorboard`).
- No dispone de generacion de texto, razonamiento simbolico, codigo, tool calling, agentes multi-paso ni capacidades multilingues.

## Casos de uso

- Docencia y practicas de RL: el checkpoint permite a estudiantes cargar un agente ya entrenado y ejecutarlo con `enjoy` para observar el comportamiento de APPO en ViZDoom sin repetir el coste de entrenamiento.
- Reproducibilidad de experimentos: sirve como referencia para comparar curvas de recompensa propias frente al `mean_reward` declarado (12,69 +/- 5,12) en el mismo entorno.
- Reanudacion de entrenamiento: con `--restart_behavior=resume` y `--train_for_env_steps` elevado se puede continuar el entrenamiento desde el checkpoint para explorar ajustes de hiperparametros.
- Integracion en pipelines de evaluacion automatica: el script `enjoy` puede lanzarse en CI para comprobar que el agente alcanza una recompensa minima tras cambios en el codigo del entorno o de la politica.
- Baseline para investigacion en ViZDoom: punto de partida para comparar variantes de algoritmo (PPO, APPO con distintas configuraciones) en `health_gathering_supreme`.
- Demostracion de flujo Hugging Face + Sample-Factory: ejemplo completo de publicacion, descarga y carga de checkpoints de RL en el Hub, util para equipos que quieran replicar el pipeline con otros entornos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Algoritmo | Entorno | Metrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 12,69 +/- 5,12 |

No se han publicado en la informacion disponible resultados adicionales ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible; el repo ocupa 0,1 GB, por lo que el checkpoint cabe holgadamente en cualquier GPU consumer, pero el consumo real depende de la arquitectura de la politica y del renderizado de ViZDoom.
- GPU recomendadas: no disponible. Para entrenamiento con Sample-Factory se recomienda GPU con CUDA; para inferencia en ViZDoom, cualquier GPU moderna es suficiente.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con soporte CUDA (el cuello de botella suele ser el simulador ViZDoom, no la red).
- Opciones de despliegue: Sample-Factory (`enjoy`, `train`, `load_from_hub`); no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada otros checkpoints comparables de APPO sobre `doom_health_gathering_supreme` ni datos de referencia de ViZDoom para contrastar.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como tal.
- La recompensa declarada (12,69 +/- 5,12) no esta verificada (`verified: false`) y la desviacion estandar es alta, lo que sugiere varianza considerable entre episodios.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- El checkpoint esta atado a una version concreta de Sample-Factory 2.0 y a la configuracion del entorno `doom_health_gathering_supreme`; cambios en el entorno o en la libreria pueden romper la carga.
- La model card no documenta hiperparametros, numero de pasos ni detalles de la arquitectura, lo que limita la reproducibilidad exacta.
- Al reanudar entrenamiento, la card advierte de que hay que ajustar `--train_for_env_steps` a un valor suficientemente alto.
- Riesgo de sobreajuste al escenario concreto: la politica no generaliza a otros mapas o tareas de ViZDoom sin reentrenamiento.
- No hay informacion sobre sesgos, alucinacion ni comportamiento fuera de distribucion porque el modelo no genera contenido linguistico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaikytoledo/rl_course_vizdoom_health_gathering_supreme
- Sample-Factory (repositorio): https://github.com/alex-petrenko/sample-factory
- Documentacion de Sample-Factory: https://www.samplefactory.dev/
- Documentacion de integracion con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
