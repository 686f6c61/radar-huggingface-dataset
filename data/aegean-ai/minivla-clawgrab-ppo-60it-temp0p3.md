# aegean-ai/minivla-clawgrab-ppo-60it-temp0p3

## Resumen

MiniVLA ClawGrab PPO (temp 0.3) es un modelo de politica visomotora (VLA, vision-language-action) desarrollado por aegean-ai como parte de material docente sobre aprendizaje por refuerzo aplicado a modelos VLA. Se trata de un ajuste fino mediante PPO (proximal policy optimization) del modelo base `aegean-ai/minivla-clawgrab-bc@v1`, que a su vez es una politica entrenada por imitacion (behavioral cloning) para una tarea concreta de manipulacion robotica: la recogida y entrega de un objeto ("clawgrab") con recompensa de entrega dispersa.

El modelo es deliberadamente pequeno: los pesos en safetensors suman 915.853 parametros, lo que lo situa en la categoria de modelos de juguete o didacticos, no de produccion. Su interes no reside en la escala sino en el procedimiento: muestra como aplicar PPO con recorte de ratio (clip 0.2), GAE (gamma 0.99, lambda 0.95) y control de divergencia KL (max_kl 0.01) sobre una politica inicial de cloning, con 128 entornos en paralelo, horizonte de 64 pasos y 60 iteraciones.

La relevancia actual es pedagogica y metodologica: sirve como referencia reproducible de un pipeline completo de RL sobre politicas VLA, con historial de metricas publico (rollout_delivery y greedy_delivery por iteracion) que permite estudiar la estabilidad del entrenamiento y la brecha entre politica estocastica y greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action); arquitectura interna no detallada en la model card |
| Parametros totales | 915.853 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (horizonte de episodio: 64 pasos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de una politica de behavioral cloning (`minivla-clawgrab-bc@v1`) y se ajusta con PPO durante 60 iteraciones. La configuracion de entrenamiento incluye: lr 3e-05, minibatch de 1024, 4 epochs por iteracion, n_envs 128, horizonte 64, clip 0.2, GAE con gamma 0.99 y lambda 0.95, critic warmup de 5 pasos con critic separado (detach_critic true), y un limite de KL aproximada de 0.01. La variante concreta usa temperatura 0.3 en el muestreo de acciones durante el rollout.

La recompensa es "sparse delivery": el agente solo recibe senal al completar la entrega del objeto, lo que hace el problema de asignacion de credito no trivial y justifica el uso de GAE y de un critic con warmup. El historial registra rollout_delivery, greedy_delivery y approx_kl cada 10 iteraciones, lo que permite auditar la evolucion del aprendizaje.

## Capacidades

- Control visomotor para una tarea de manipulacion robotica concreta (recogida y entrega de objeto, "clawgrab").
- Generacion de acciones a partir de observaciones visuales y contexto de la tarea, en el marco de una politica VLA.
- Muestreo estocastico de acciones con temperatura configurable (esta variante usa 0.3) y modo greedy para evaluacion determinista.
- Entrenamiento por refuerzo con recompensa dispersa, con senal de entrega como unico criterio de exito.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes multi-paso, capacidades multilingues, thinking mode, vision general, audio ni generacion de texto libre.

## Casos de uso

- Docencia e investigacion en RL para robotica: reproduce un pipeline PPO completo sobre una politica VLA con hiperparametros e historial de metricas publicos, util para cursos y tutoriales.
- Estudio de asignacion de credito con recompensa dispersa: el par rollout_delivery/greedy_delivery permite analizar como una politica de cloning mejora (o no) bajo PPO en una tarea de entrega.
- Analisis de estabilidad de PPO: el registro de approx_kl junto con max_kl 0.01 sirve para estudiar divergencias y ajustar el recorte de ratio en entornos con 128 workers.
- Baseline para ablaciones de temperatura: al ser la variante temp 0.3, permite comparar contra otras temperaturas del mismo ajuste y medir el efecto en la tasa de entrega.
- Prototipado de entornos de simulacion con multiples workers: la configuracion n_envs 128 y horizonte 64 es directamente reutilizable como plantilla en frameworks de RL.
- Evaluacion de politicas greedy frente a estocasticas: util para decidir el modo de despliegue en tareas donde la varianza de la politica importa.

## Benchmarks y rendimiento

Los unicos datos publicados son el historial de entrenamiento (tasa de entrega y KL aproximada por iteracion), no benchmarks estandar:

| Iteracion | rollout_delivery | greedy_delivery | approx_kl |
|---|---|---|---|
| 1 | 0.672 | 0.66 | 1.55e-08 |
| 10 | 0.739 | 0.728 | 0.0246 |
| 20 | 0.792 | 0.718 | 0.00677 |
| 30 | 0.745 | 0.72 | 0.00857 |
| 40 | 0.784 | 0.756 | 0.00596 |
| 50 | 0.764 | 0.78 | 0.0146 |
| 60 | 0.69 | 0.692 | 0.00685 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 915.853 parametros en precision completa el modelo ocupa unos pocos MB, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requiere GPU dedicada; cualquier GPU moderna (RTX 3060 o superior) es mas que suficiente. Para entrenamiento con 128 entornos en paralelo conviene una GPU con memoria suficiente para el simulador, no por el modelo.
- Cabe en GPU consumer: si, en practicamente todas.
- Opciones de despliegue: al ser una politica VLA de simulacion, el despliegue tipico es mediante el codigo de entrenamiento/evaluacion del autor o un bucle de inferencia propio; no hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a LLM, no a politicas de accion).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| aegean-ai/minivla-clawgrab-ppo-60it-temp0p3 | 915.853 | no disponible | VLA + PPO, tarea clawgrab | apache-2.0 |
| aegean-ai/minivla-clawgrab-bc@v1 | no disponible | no disponible | VLA por behavioral cloning (modelo base) | no disponible |
| Otras variantes MiniVLA de aegean-ai | no disponible | no disponible | VLA con distintas temperaturas/hiperparametros | no disponible |

No se dispone de datos de rendimiento comparables con otros modelos VLA de referencia (por ejemplo, OpenVLA o RT-2) en la informacion proporcionada; la comparacion directa no seria significativa dado el caracter didactico y el tamano del modelo.

## Limitaciones y advertencias

- Modelo de juguete: con 915.853 parametros no es adecuado para produccion ni para tareas generales.
- Especifico de una unica tarea ("clawgrab") y de un unico entorno de simulacion; no generaliza a otras tareas sin reentrenamiento.
- La recompensa es dispersa y el rendimiento final no es monotono: la tasa de entrega baja de 0.792 (iteracion 20) a 0.69 (iteracion 60), lo que sugiere inestabilidad o sobreajuste al final del entrenamiento.
- La variante concreta usa temperatura 0.3; el comportamiento puede diferir de otras variantes del mismo ajuste.
- No hay informacion sobre sesgos, idiomas ni comportamiento fuera del entorno de entrenamiento; no se puede asumir robustez ante distribuciones distintas.
- Licencia apache-2.0 permite uso comercial del codigo y pesos, pero el modelo base y el entorno de simulacion pueden tener sus propias condiciones; verificar antes de reutilizar.
- No se han publicado evaluaciones independientes ni benchmarks estandar; las metricas provienen del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo-60it-temp0p3
- Modelo base (behavioral cloning): https://huggingface.co/aegean-ai/minivla-clawgrab-bc
- Pagina del libro / leccion sobre PPO para VLA: https://aegean.ai/aiml-common/lectures/vla/ppo-vla
