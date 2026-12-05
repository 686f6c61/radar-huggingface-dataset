# agentic-robotics-group35/ex2-imitation-learning

## Resumen

`ex2-imitation-learning` es un repositorio de entregables academicos del Group 35 para la asignatura de robotica agentica (PA2), centrado en el entrenamiento de politicas de imitacion sobre un brazo robotico Magni. No se trata de un modelo de lenguaje fundacional ni de un modelo generativo de proposito general, sino de un conjunto de checkpoints de politicas de control entrenadas con aprendizaje por imitacion (imitation learning) a partir de demostraciones teleoperadas. El repositorio contiene el dataset LeRobot, los scripts de evaluacion y los pesos de dos familias de politicas: ACT (Action Chunking Transformer) para las tareas 1 a 3 y SmolVLA para la tarea 4.

La relevancia de este artefacto es acotada: sirve como material reproducible de un ejercicio docente de robotica, con resultados medidos en escenarios de validacion concretos (74,5 % en Kaggle y 78,7 % en Mac sobre 47 escenarios, 75,9 % sobre 83 escenarios para la mejor politica ACT). No hay informacion publica sobre arquitectura detallada, numero de parametros, licencia ni idiomas, mas alla de lo que se deduce de la model card.

El tamano del repositorio es de 0,4 GB, lo que es coherente con checkpoints de politicas ligeras (ResNet-18 congelado como encoder visual y cabezas de accion de baja dimension) y con un dataset de 587 episodios. No debe confundirse con un LLM ni con un modelo multimodal conversacional; sus entradas son observaciones visuales y su salida son acciones motoras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con encoder visual ResNet-18 congelado; SmolVLA para la tarea 4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.pt` (PyTorch) para ACT; checkpoint SmolVLA en formato no especificado |

## Arquitectura y entrenamiento

La politica principal es ACT (Action Chunking Transformer), un transformer que predice secuencias de acciones (chunks) en lugar de acciones individuales, lo que reduce el error de acumulacion y mejora la estabilidad del control. En este repositorio se exploran tres configuraciones de chunking: K = 40 (la mejor, con 74,5 % en Kaggle y 78,7 % en Mac sobre 47 escenarios), K = 20 (70,2 % sobre 47) y K = 1, es decir, sin chunking (0 % sobre 47). El encoder visual es un ResNet-18 preentrenado en ImageNet y congelado durante el entrenamiento, lo que limita el coste computacional y actua como regularizador.

El entrenamiento se realiza por imitacion supervisada sobre el dataset LeRobot `magni_demos_v3`, compuesto por 587 episodios que incluyen tareas con una y varias banderas (single- and multi-flag), con un `splits.json` que define la particion entrenamiento/validacion. Existe ademas un split alternativo (`splits_backup_only.json`) que entrena solo con episodios de indice mayor o igual a 285 (grabaciones de respaldo) manteniendo los mismos episodios de validacion, pensado para experimentos de robustez. No se documenta el numero de tokens ni el uso de RLHF/DPO, ya que no es un modelo de lenguaje. La tarea 4 emplea SmolVLA, un modelo vision-language-action de la familia SmolVLA, del que no se detallan hiperparametros en la informacion disponible.

## Capacidades

- Control robotico por imitacion: genera secuencias de acciones (action chunks) a partir de observaciones visuales para el brazo Magni.
- Manipulacion de tareas con una y varias banderas (single- and multi-flag) segun el dataset de demostraciones.
- Action chunking configurable (K = 40, K = 20 o K = 1), lo que permite ajustar el horizonte de prediccion y el compromiso entre suavidad y reactividad.
- Evaluacion reproducible mediante `scripts/eval_policy.py`, con soporte de variantes adicionales (`--extra-variants`).
- Politica vision-language-action (SmolVLA) en la tarea 4, que combina percepcion visual con instrucciones en lenguaje natural para generar acciones.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingues en el sentido de un LLM.

## Casos de uso

- Reproduccion de resultados academicos: ejecutar `eval_policy.py` con el checkpoint `task3_act/k40_freeze_v3/best.pt` sobre `dataset/magni_demos_v3` para verificar el 74,5 % reportado en Kaggle y el 78,7 % en Mac sobre 47 escenarios.
- Estudio comparativo de action chunking: entrenar y evaluar las variantes K = 40, K = 20 y K = 1 para analizar el impacto del horizonte de prediccion en la tasa de exito (74,5 %, 70,2 % y 0 % respectivamente sobre 47 escenarios).
- Analisis de robustez ante datos de grabacion: usar `splits_backup_only.json` para entrenar solo con episodios de respaldo y medir la degradacion o mejora frente al split completo, manteniendo la misma validacion.
- Docencia en robotica agentica: servir como plantilla de pipeline completo (dataset LeRobot, entrenamiento ACT, evaluacion con escenarios) para cursos de aprendizaje por imitacion.
- Prototipado de politicas de manipulacion con varias banderas: reutilizar el checkpoint K = 40 como linea base para experimentos de generalizacion a nuevas configuraciones de la tarea.
- Evaluacion de politicas vision-language-action: emplear el checkpoint de SmolVLA de la tarea 4 como punto de partida para comparar politicas puramente visuales (ACT) frente a politicas condicionadas por lenguaje.
- Validacion cruzada de entornos: comparar el rendimiento en Kaggle (74,5 %) y en Mac (78,7 %) para estudiar la sensibilidad de la politica a diferencias de hardware y de simulador/entorno de ejecucion.

## Benchmarks y rendimiento

Los unicos resultados publicados en la model card son tasas de exito en escenarios de validacion del propio dataset, sin comparacion con modelos externos:

| Configuracion | Chunking | Escenarios | Tasa de exito |
|---|---|---|---|
| `task3_act/k40_freeze_v3` (Task 3 final) | K = 40 | 47 (Kaggle) | 74,5 % |
| `task3_act/k40_freeze_v3` (Task 3 final) | K = 40 | 47 (Mac) | 78,7 % |
| `task3_act/k40_freeze_v3` (Task 3 final) | K = 40 | 83 | 75,9 % |
| `task3_act/k20_freeze_v3` | K = 20 | 47 | 70,2 % |
| `task3_act/k1_freeze_v3` | K = 1 | 47 | 0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (0,4 GB) y el uso de ResNet-18 congelado, es plausible que quepa en GPUs consumer de 8 GB o menos, aunque no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponibles. El autor reporta evaluacion en Kaggle (GPU no especificada) y en Mac (probablemente Apple Silicon con MPS), lo que sugiere que la inferencia es viable en hardware modesto.
- Cabe en GPU consumer: probablemente si, dado el tamano del checkpoint, pero no confirmado.
- Opciones de despliegue: el repositorio proporciona `scripts/eval_policy.py` como unico mecanismo de evaluacion documentado; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una politica de control.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `ex2-imitation-learning` (ACT K = 40) | Politica de imitacion ACT | no disponible | no aplica | 74,5-78,7 % en 47 escenarios | no disponible | Hugging Face |
| ACT original (Zhao et al., 2023) | Politica de imitacion ACT | no disponible en esta ficha | no aplica | no disponible | codigo abierto (ALOHA) | repositorio publico |
| SmolVLA (Hugging Face) | Vision-language-action | no disponible en esta ficha | no aplica | no disponible | no disponible en esta ficha | Hugging Face |
| Diffusion Policy (Chi et al., 2023) | Politica de imitacion por difusion | no disponible en esta ficha | no aplica | no disponible | codigo abierto | repositorio publico |

La comparacion cuantitativa no es posible con la informacion disponible, ya que los benchmarks de este repositorio son especificos del dataset `magni_demos_v3` y no se reportan resultados de los modelos alternativos sobre el mismo conjunto.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento multi-paso; su unica funcion es generar acciones motoras.
- Los resultados (74,5-78,7 %) son especificos del dataset y de los escenarios de validacion del autor; no hay evidencia de generalizacion a otros robots, tareas o entornos.
- La variante sin chunking (K = 1) obtiene 0 % de exito, lo que indica una fuerte dependencia del action chunking y una fragilidad del enfoque ante configuraciones inadecuadas.
- La diferencia entre Kaggle (74,5 %) y Mac (78,7 %) sugiere sensibilidad al entorno de ejecucion; conviene validar en el hardware objetivo antes de cualquier uso.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribucion de los pesos o del dataset.
- El dataset contiene solo 587 episodios de un unico robot (Magni), lo que limita la diversidad y aumenta el riesgo de sobreajuste a las condiciones de grabacion.
- No se documentan sesgos, pero al ser una politica entrenada por imitacion hereda los sesgos de las demostraciones humanas (estrategias, velocidades y trayectorias del teleoperador).
- Riesgo de alucinacion no aplica en el sentido de LLM, pero si existe riesgo de acciones erroneas o inseguras fuera de la distribucion de entrenamiento.
- El repositorio parece un entregable academico sin mantenimiento garantizado; la fecha de actualizacion (2026-12-05) y la ausencia de descargas o likes indican escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/agentic-robotics-group35/ex2-imitation-learning
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales asociados a este modelo.
