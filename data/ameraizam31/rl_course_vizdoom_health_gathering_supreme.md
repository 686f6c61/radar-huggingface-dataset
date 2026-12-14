# ameraizam31/rl_course_vizdoom_health_gathering_supreme

## Resumen

Este repositorio contiene un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom. Lo publica el usuario ameraizam31 en Hugging Face como parte de un curso de aprendizaje por refuerzo, utilizando la libreria Sample-Factory 2.0. No es un modelo de lenguaje: es una politica neuronal entrenada para jugar a un escenario concreto de Doom en el que el agente debe recoger objetos de salud mientras esquiva o combate enemigos.

El interes de este artefacto es pedagogico y de reproducibilidad: sirve como ejemplo de extremo a extremo de como entrenar, empaquetar y distribuir un agente de RL mediante Sample-Factory y el Hub de Hugging Face. El repositorio incluye los pesos del agente y los registros de TensorBoard, lo que permite inspeccionar la curva de aprendizaje y reanudar el entrenamiento.

El rendimiento declarado es una recompensa media de 12,67 con una desviacion tipica de 4,66 en el entorno `doom_health_gathering_supreme`. El tamano del repositorio es de 0,3 GB y la licencia no esta especificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional y recurrente (politica APPO de Sample-Factory) para observaciones visuales |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el agente procesa observaciones por fotograma) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | pesos de Sample-Factory (checkpoint del framework); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El agente se entrena con APPO, una variante asincrona de PPO implementada en Sample-Factory que combina actores y aprendices en paralelo para mejorar el uso de CPU y GPU. La politica consume observaciones visuales del entorno ViZDoom (imagenes en primera persona) y produce acciones discretas. Sample-Factory emplea por defecto una red convolucional para extraer caracteristicas de la imagen seguida de una capa recurrente (LSTM) que integra informacion temporal, aunque la configuracion exacta de esta ejecucion no se detalla en la model card.

El entorno `doom_health_gathering_supreme` es el escenario mas dificil de la familia Health Gathering de ViZDoom: el agente debe recoger pociones de salud mientras los enemigos le disparan, con una recompensa que penaliza perder salud y muerte. El entrenamiento se realizo con Sample-Factory 2.0 y los registros de TensorBoard estan incluidos en el repositorio. No se especifican el numero de pasos de entorno, el tamano del batch ni hiperparametros concretos, mas alla de que el script de reanudacion sugiere entrenamientos del orden de miles de millones de pasos de entorno.

## Capacidades

- Control de agente en un entorno visual 3D de ViZDoom: percepcion de imagenes en primera persona y seleccion de acciones discretas.
- Navegacion y recogida de objetos (pociones de salud) en un escenario con enemigos.
- Aprendizaje por refuerzo con recompensa dispersa y penalizacion por dano.
- Reanudacion de entrenamiento desde el checkpoint guardado mediante el flag `--restart_behavior=resume`.
- Inspeccion del entrenamiento mediante los registros de TensorBoard incluidos.
- No soporta tool calling, function calling, agentes multi-paso fuera del entorno, ni capacidades multilingues.

## Casos de uso

- Docencia en cursos de aprendizaje por refuerzo: sirve como ejemplo reproducible de un agente APPO entrenado en ViZDoom, con pesos y logs listos para inspeccionar.
- Reproduccion de experimentos: cargar el checkpoint con `sample_factory.huggingface.load_from_hub` y ejecutar el script `enjoy` para verificar el rendimiento declarado.
- Punto de partida para fine-tuning: reanudar el entrenamiento con `--restart_behavior=resume` y ajustar hiperparametros para estudiar el efecto en la recompensa media.
- Comparacion de algoritmos de RL: usar este agente como linea base APPO frente a otros algoritmos (PPO, IMPALA) en el mismo entorno.
- Analisis de curvas de aprendizaje: los registros de TensorBoard permiten estudiar la estabilidad del entrenamiento y la varianza de la recompensa.
- Demostracion de distribucion de agentes de RL en el Hub: ilustra el flujo completo de entrenamiento, empaquetado y publicacion con Sample-Factory.
- Evaluacion de robustez visual: probar el agente en variantes del escenario o con perturbaciones de imagen para estudiar generalizacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Algoritmo | Entorno | Metrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 12,67 +/- 4,66 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser una politica convolucional pequena, la inferencia cabe holgadamente en cualquier GPU consumer, pero no se especifica el tamano exacto de la red.
- GPU recomendadas: no disponible; Sample-Factory puede entrenar en CPU y GPU, y para este entorno una GPU consumer (por ejemplo, RTX 3060 o superior) es suficiente para entrenamiento e inferencia.
- Cabe en GPU consumer: si, previsiblemente, dado el tamano del repositorio (0,3 GB) y la naturaleza del modelo.
- Opciones de despliegue: Sample-Factory (scripts `enjoy` y `train`); no es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ameraizam31/rl_course_vizdoom_health_gathering_supreme | doom_health_gathering_supreme | APPO | 12,67 +/- 4,66 | no disponible | Hugging Face |
| Agentes ViZDoom de referencia de Sample-Factory | doom_health_gathering_supreme | APPO | no disponible en esta ficha | MIT (Sample-Factory) | Repositorio de Sample-Factory |
| Agentes ViZDoom del tutorial de RL de Sample-Factory | doom_basic / doom_deathmatch | APPO | no disponible en esta ficha | MIT (Sample-Factory) | Documentacion de Sample-Factory |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Especifico de un unico entorno: el agente solo funciona en `doom_health_gathering_supreme` y no generaliza a otros escenarios sin reentrenamiento.
- Recompensa con alta varianza: la desviacion tipica (4,66) es elevada respecto a la media (12,67), lo que indica un comportamiento inestable entre episodios.
- Resultados no verificados: la metrica `mean_reward` figura como `verified: false` en el model-index.
- Licencia no especificada: no hay licencia declarada, por lo que el uso comercial queda sin autorizacion explicita; conviene contactar con el autor antes de reutilizarlo.
- Sin documentacion de hiperparametros ni de la arquitectura exacta de la red, lo que dificulta la reproducibilidad fina.
- No es un modelo de lenguaje: no procesa texto, no soporta instrucciones en lenguaje natural ni tool calling.
- Posible sobreajuste al escenario de entrenamiento; no se han publicado evaluaciones en variantes del entorno.
- Artefacto de curso: su calidad y mantenimiento no estan garantizados mas alla del contexto pedagogico para el que se creo.

## Enlaces

- Hugging Face: https://huggingface.co/ameraizam31/rl_course_vizdoom_health_gathering_supreme
- Repositorio de Sample-Factory: https://github.com/alex-petrenko/sample-factory
- Documentacion de Sample-Factory: https://www.samplefactory.dev/
- Guia de integracion con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
