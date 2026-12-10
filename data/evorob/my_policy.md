# eVorob/my_policy

## Resumen

`eVorob/my_policy` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicado por Zhao et al. en 2023 (arXiv:2304.13705). El modelo aprende a predecir trozos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. Ha sido entrenado y publicado con LeRobot, la librería de Hugging Face para aprendizaje automático en robótica real.

Se trata de un modelo pequeño, de 51.668.614 parámetros (unos 51,7 M), orientado a una única tarea concreta: "Grab the black cube" (coger el cubo negro). Consume el estado del robot (vector de 6 dimensiones) y una imagen de una cámara de muñeca (3x360x640) y produce un vector de acción de 6 dimensiones. No es un modelo de lenguaje: es un controlador visomotor especializado.

Su relevancia es práctica para quien trabaje con el robot SO-100/SO-101 (tipo `so_follower`) y quiera replicar el flujo completo de LeRobot: grabar datos con teleoperación, entrenar una política ACT y desplegarla. El repositorio ocupa 0,4 GB y la licencia declarada en los metadatos es Apache 2.0, aunque la model card indica que la licencia está pendiente de concretar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada fija de observación por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 (metadatos); la model card indica "More Information Needed" |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para imitación visomotora. Combina un codificador visual (procesa la imagen de la cámara de muñeca a 3x360x640), un codificador del estado propioceptivo (vector de 6 dimensiones) y un decodificador que genera un chunk de acciones futuras de forma autorregresiva. La predicción por chunks, en lugar de paso a paso, es la innovación clave del método: reduce el horizonte efectivo de decisión y mitiga el error compounding típico de las políticas de imitación.

El entrenamiento se realizó sobre el dataset `eVorob/record-test_20261105_203910`, con solo 5 episodios y 3523 frames a 30 FPS, para la tarea "Grab the black cube". La configuración fue de 20000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5, semilla 1000 y LeRobot 0.7.0. No se documenta el uso de RLHF, DPO ni refuerzo; es imitación supervisada pura. El robot objetivo es `so_follower` con una única cámara `wrist`.

## Capacidades

- Control visomotor de manipulación robótica: genera acciones de 6 dimensiones a partir de estado propioceptivo e imagen de muñeca.
- Predicción de chunks de acción, lo que aporta estabilidad en la ejecución.
- Ejecución de una tarea concreta de agarre ("Grab the black cube") sobre el robot SO follower.
- Integración nativa con el ecosistema LeRobot (entrenamiento, rollout y evaluación).
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking mode), visión general, audio ni otras modalidades fuera de la imagen de muñeca.

## Casos de uso

- Replicación de experimentos de imitación con LeRobot: sirve como referencia de una política ACT entrenada de principio a fin, útil para validar la instalación, el pipeline de datos y el rollout antes de escalar a tareas propias.
- Agarre de objetos en laboratorio: el modelo ejecuta la tarea "Grab the black cube" sobre un SO follower; se usaría con `lerobot-rollout` para comprobar el comportamiento en un banco de pruebas.
- Base para fine-tuning con datos propios: al ser un checkpoint ACT pequeño y con licencia permisiva, se puede reentrenar con un dataset mayor para nuevas tareas de manipulación.
- Docencia y formación en robótica de imitación: permite mostrar el ciclo completo teleoperación-dataset-entrenamiento-despliegue con hardware asequible (SO follower y una cámara).
- Pruebas de integración de hardware: útil para verificar cámaras, puertos y calibración del robot antes de invertir en datasets más grandes.
- Benchmark interno de latencia y throughput: al ser un modelo de 51,7 M de parámetros, sirve para medir el rendimiento del stack LeRobot en la máquina objetivo antes de pasar a políticas mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño (51,7 M de parámetros en safetensors, repo de 0,4 GB) es esperable que quepa holgadamente en GPUs de consumo, aunque no se publican cifras.
- GPU recomendadas: no disponibles; el comando de entrenamiento de la model card usa `--policy.device=cuda`, lo que sugiere una GPU NVIDIA. Para inferencia en robot, una GPU de gama media o incluso CPU podría ser suficiente, pero no está documentado.
- ¿Cabe en GPU de consumo? Muy probablemente sí, dado el tamaño, pero no hay confirmación oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para entrenamiento). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eVorob/my_policy (ACT) | 51,7 M | no aplica | Agarre "black cube" en SO follower | apache-2.0 (metadatos) | Hugging Face, LeRobot |
| Políticas ACT de referencia en LeRobot | no disponible | no aplica | Manipulación genérica | no disponible | Hugging Face, LeRobot |
| Políticas Diffusion Policy (LeRobot) | no disponible | no aplica | Manipulación visomotora | no disponible | Hugging Face, LeRobot |
| Políticas pi0 / VLA de gran escala | no disponible | no aplica | Manipulación generalista | no disponible | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Entrenada con solo 5 episodios y 3523 frames: la generalización es muy limitada y probablemente frágil ante cambios de posición, iluminación o distractores.
- Una única tarea ("Grab the black cube") y un único tipo de robot (`so_follower`): no es una política generalista.
- Sin resultados de evaluación en robot real: no hay evidencia publicada de tasa de éxito.
- Dependencia de la cámara `wrist` y de la configuración exacta de observación (estado de 6 dimensiones, imagen 3x360x640): cualquier cambio en la disposición de sensores invalida el modelo.
- Riesgo de sobreajuste a las condiciones del dataset de grabación.
- La licencia declarada en metadatos es Apache 2.0, pero la model card indica "More Information Needed": conviene confirmar con el autor antes de uso comercial.
- No es un modelo de lenguaje: no debe evaluarse con criterios de MMLU, HumanEval o similares.
- No se documentan sesgos, pero al ser un modelo entrenado con datos de un único operador y entorno, puede reproducir sesgos de esa demostración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eVorob/my_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/eVorob/record-test_20261105_203910
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=eVorob/record-test_20261105_203910
- Paper ACT: https://huggingface.co/papers/2304.13705
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot: https://github.com/huggingface/lerobot
