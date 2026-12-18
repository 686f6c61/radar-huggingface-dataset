# MintIce/act_cup_v4_te

## Resumen

`MintIce/act_cup_v4_te` es una politica de referencia basada en ACT (Action Chunking with Transformers) para una tarea de apilado de vasos (cup-stacking) sobre un brazo robotico Franka Panda simulado en Isaac Sim. Lo publica el usuario MintIce como parte de un proyecto de curso de IA fisica, y se distribuye en formato LeRobot con pesos safetensors de 51.673.736 parametros (unos 51,7 M).

No es un modelo de lenguaje: es un modelo de imitacion (behavior cloning) que predice secuencias de acciones a partir de observaciones visuales y de estado del robot. Su interes practico esta en que incluye temporal ensembling en inferencia (`temporal_ensemble_coeff=0.01`, `n_action_steps=1`, `chunk_size=100`), una tecnica que promedia predicciones solapadas de varios chunks para reducir el ruido de la politica y mejorar la tasa de exito.

El modelo se entreno durante 40.000 pasos con batch 16 y semilla 1000 sobre el dataset `MintIce/cup_v4` (170 episodios). Segun la model card, alcanza 80/100, 79/100 y 76/100 de exito en tres semillas de evaluacion (31, 7 y 2026). Es una version intermedia de una serie: la politica final es `act_cup_v9_te` y la de la ronda 4 es `act_cup_v8_te`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: politica de robot) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria LeRobot) |
| Tamano del repositorio | 0,2 GB |
| Dataset de entrenamiento | MintIce/cup_v4 (170 episodios) |
| Pasos de entrenamiento | 40.000 (batch 16, semilla 1000) |
| Inferencia | temporal ensembling, coeff 0.01, n_action_steps 1, chunk_size 100 |
| Entorno | Franka Panda en Isaac Sim |

## Arquitectura y entrenamiento

ACT es una arquitectura de transformer encoder-decoder disenada para imitacion robotica: el encoder procesa observaciones (imagenes de camaras y estado de las articulaciones) y el decoder genera un chunk de acciones futuras de forma condicional. La prediccion por chunks reduce el error de acumulacion tipico de las politicas paso a paso y permite ejecutar acciones de forma mas estable. En esta version se anade temporal ensembling: en cada paso se combinan las predicciones de varios chunks solapados con un coeficiente exponencial (`temporal_ensemble_coeff=0.01`), lo que suaviza la trayectoria y reduce la varianza.

El entrenamiento es de tipo behavior cloning supervisado sobre 170 episodios de demostracion del dataset `MintIce/cup_v4`, durante 40.000 pasos con batch 16 y semilla 1000. No se indica en la informacion disponible si hubo aumento de datos, RLHF, DPO ni otras tecnicas de refinamiento. El modelo esta pensado como politica de referencia para una tarea concreta (apilar vasos) en un entorno simulado, no como modelo generalista.

## Capacidades

- Prediccion de secuencias de acciones (chunks de 100 pasos) para el brazo Franka Panda en Isaac Sim.
- Control visuomotor a partir de observaciones de camara y estado del robot.
- Ejecucion de la tarea de apilado de vasos con temporal ensembling activado en inferencia.
- Integracion con la libreria LeRobot para carga, evaluacion y despliegue.
- No soporta generacion de texto, codigo, matematicas, vision general, tool calling, agentes ni capacidades multilingues: es una politica de robot especializada.
- No dispone de modo de razonamiento (thinking) ni de otras capacidades especiales declaradas.

## Casos de uso

- Referencia para proyectos de aprendizaje por imitacion: sirve como linea base reproducible (pasos, batch, semilla y configuracion de inferencia documentados) para comparar nuevas politicas en la misma tarea de apilado de vasos.
- Evaluacion de tecnicas de inferencia: permite medir el efecto del temporal ensembling frente a la ejecucion directa de chunks en un entorno Isaac Sim controlado.
- Prototipado de pipelines LeRobot: util para validar el flujo completo de carga de safetensors, construccion del entorno y ejecucion de rollouts antes de pasar a politicas finales como `act_cup_v9_te`.
- Docencia y practicas de IA fisica: el modelo y su dataset asociado (170 episodios) permiten reproducir el entrenamiento en un curso con recursos limitados, dado el tamano reducido (0,2 GB) y los 51,7 M de parametros.
- Comparacion entre rondas de entrenamiento: al existir versiones v8 y v9, se puede analizar la evolucion de la tasa de exito (76-80 % en v4) y el impacto de cambios en datos o hiperparametros.
- Simulacion de politicas antes de transferencia a robot real: aunque entrenado en Isaac Sim, el formato y la arquitectura son compatibles con flujos de evaluacion en simulacion previos a un posible despliegue fisico.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Exito con temporal ensembling (semilla 31) | 80/100 |
| Exito con temporal ensembling (semilla 7) | 79/100 |
| Exito con temporal ensembling (semilla 2026) | 76/100 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros): no aplican a una politica de robot. Tampoco se detalla la tasa de exito sin temporal ensembling ni el numero de rollouts por semilla mas alla de los 100 indicados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 51,7 M de parametros en safetensors (0,2 GB de repo), la huella de pesos es pequena; el consumo real dependera de las imagenes de entrada y del entorno de simulacion.
- GPU recomendadas: no disponible. La evaluacion se realiza en Isaac Sim, que tipicamente requiere GPU con soporte RTX; no se especifica modelo concreto.
- Cabe en GPU de consumo: previsiblemente si por tamano de pesos, pero no hay confirmacion en la informacion disponible.
- Opciones de despliegue: libreria LeRobot (formato nativo); no se indican vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Exito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MintIce/act_cup_v4_te | 51,7 M | Apilado de vasos (Franka Panda, Isaac Sim) | 76-80/100 | no disponible | Hugging Face |
| MintIce/act_cup_v8_te | no disponible | Apilado de vasos (ronda 4) | no disponible | no disponible | Hugging Face |
| MintIce/act_cup_v9_te | no disponible | Apilado de vasos (politica final) | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables fuera de la serie del mismo autor. Las versiones v8 y v9 se mencionan en la model card como rondas posteriores, pero no se detallan sus especificaciones ni resultados en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: solo resuelve la tarea de apilado de vasos en el entorno y configuracion para los que fue entrenado; no generaliza a otras tareas ni a otros robots sin reentrenamiento.
- Entrenado en simulacion (Isaac Sim): el rendimiento en un robot fisico no esta validado en la informacion disponible.
- Dataset pequeno (170 episodios): riesgo de sobreajuste a las condiciones de las demostraciones (posiciones, iluminacion, variaciones de los vasos).
- Tasa de exito no perfecta: entre 76 y 80 sobre 100 segun semilla, con variabilidad apreciable entre semillas de evaluacion.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Sin documentacion de sesgos, limites de contexto ni idioma porque no aplican a una politica de robot, pero tampoco se documentan riesgos de seguridad fisica ni protocolos de parada.
- Version intermedia: la propia model card indica que la politica final es `act_cup_v9_te`, por lo que v4 no deberia usarse como referencia definitiva.
- Repositorio con pocas descargas (21) y sin likes: ecosistema de validacion limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MintIce/act_cup_v4_te
- Dataset: https://huggingface.co/datasets/MintIce/cup_v4
- Politica final: https://huggingface.co/MintIce/act_cup_v9_te
- Politica ronda 4: https://huggingface.co/MintIce/act_cup_v8_te
- Codigo fuente del proyecto: https://github.com/SoWiEee/physical-ai26-course-project
