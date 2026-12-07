# agentic-robotics-group-15/magni-il-ex2

## Resumen

Magni-il-ex2 es un repositorio de investigación que contiene los conjuntos de datos y los checkpoints entrenados para el ejercicio 2 (aprendizaje por imitación para navegación de robots móviles) del curso Agentic Robotics de la Universidad de Stuttgart, desarrollado por el grupo 15. No se trata de un modelo de lenguaje generativo, sino de una colección de políticas de control robótico entrenadas mediante imitación para un robot diferencial Magni simulado en MuJoCo, que debe navegar hasta una bandera de color esquivando obstáculos estáticos.

El repositorio incluye dos políticas finales: una basada en ACT (Action Chunking with Transformers) con chunk size K=20 y ensemble temporal, y otra basada en SmolVLA (variante C, que combina cámara frontal y 24 valores de LiDAR en el estado). Ambas se entrenaron sobre un dataset propio de 246 episodios y 56 942 fotogramas a 20 fps (47,5 minutos), con instrucciones en lenguaje natural del tipo "go to the red flag".

Su relevancia es fundamentalmente docente y de investigación: sirve como referencia reproducible de un pipeline completo de aprendizaje por imitación (LeRobotDataset v3.0, entrenamiento, evaluación con intervalos de Wilson y comparación de variantes de entrada). No es un modelo para producción general, sino un artefacto académico con métricas de éxito publicadas y código asociado en un repositorio de grupo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) y SmolVLA (vision-language-action) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control por pasos) |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch, sin cuantizaciones publicadas) |
| Idiomas soportados | instrucciones en ingles ("go to the red flag"); conjunto de idiomas no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors y checkpoints PyTorch (`best.pt`, `pretrained_model/`), libreria LeRobot |

## Arquitectura y entrenamiento

La política ACT emplea un transformer con chunking de acciones (K=20) y ensemble temporal (m=0.01), entrenada 15 000 pasos sobre las demostraciones. La política SmolVLA, en su variante C, combina la cámara RGB frontal con 24 valores de LiDAR en el estado, se entrenó 20 000 pasos con `n_action_steps` de 10 y utiliza un modelo visión-lenguaje-acción preentrenado como base. El repositorio incluye además variantes comparativas: ACT con K=1 (sin chunking) y SmolVLA A (solo cámara) y B (cámara más imagen LiDAR en vista de pájaro).

Los datos de entrenamiento provienen de `dataset/magni_demos/`, un LeRobotDataset v3.0 con 246 episodios y 56 942 fotogramas a 20 fps: 122 episodios `train` con un objetivo, 123 episodios `train_multi` con 2-3 objetivos y 1 episodio `stopped`. El robot es un Magni de tracción diferencial simulado en MuJoCo, con cámara RGB frontal, LiDAR planar de 360 grados y 72 haces, y velocidades de rueda como observaciones. No se documentan detalles de RLHF/DPO ni de composición del dataset más allá de lo indicado.

## Capacidades

- Navegación reactiva de un robot diferencial hacia una bandera de color en un entorno simulado con obstáculos estáticos.
- Seguimiento de instrucciones en lenguaje natural sencillas ("go to the red flag").
- Fusión multimodal de cámara RGB frontal, LiDAR planar de 72 haces y velocidades de rueda.
- Control de acciones con chunking temporal (ACT, K=20) y ensemble de predicciones.
- Política visión-lenguaje-acción (SmolVLA) con entrada de estado aumentada con 24 valores de LiDAR.
- Evaluación reproducible mediante `eval_policy.py` y visualización en vivo con `visualize_policy.py`.
- Soporte de escenas con uno o varios objetivos (hasta 2-3 banderas).
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento.

## Casos de uso

- Docencia y reproducción de pipelines de aprendizaje por imitación: el repositorio permite ejecutar el entrenamiento y la evaluación completos con LeRobot y MuJoCo, sirviendo como material de referencia para cursos de robótica.
- Comparación de arquitecturas de políticas: ACT frente a SmolVLA con las mismas demostraciones permite estudiar el impacto del chunking de acciones y de la fusión LiDAR-cámara en la tasa de éxito.
- Estudio de variantes de representación de entrada: las variantes A (solo cámara), B (cámara más imagen LiDAR) y C (cámara más valores LiDAR) permiten analizar qué modalidad aporta más información para la navegación.
- Prototipado de navegación en simulación: el checkpoint ACT con 91,7 % de éxito puede usarse como línea base para experimentos de navegación con obstáculos en MuJoCo antes de transferir a hardware.
- Investigación en instrucciones en lenguaje natural para control robótico: el dataset con instrucciones de objetivo coloreado sirve para estudiar el alineamiento entre lenguaje y acción en políticas VLA.
- Evaluación estadística de políticas: los intervalos de Wilson publicados y los scripts de evaluación con `--extra-variants` ofrecen un ejemplo práctico de cómo reportar tasas de éxito con incertidumbre en robótica.
- Análisis de modos de ejecución: los resultados de los tres modos de ejecución de ACT permiten estudiar el compromiso entre replanificación y estabilidad del control.

## Benchmarks y rendimiento

| Tarea / configuracion | Checkpoint | Episodios | Tasa de exito | Intervalo de Wilson 95 % |
|---|---|---|---|---|
| Task 3 – ACT (K=20, ensemble m=0.01, 15 000 pasos) | `task3_act/best.pt` | 36 | 91,7 % | [78,2; 97,1] |
| Task 4 – SmolVLA variante C (camara + 24 LiDAR, 20 000 pasos, n_action_steps 10) | `smolvla/C/pretrained_model` | 74 | 71,6 % | [60,5; 80,6] |

Nota: ACT se valida sobre los 9 layouts de validación de un solo objetivo y SmolVLA sobre los 18 layouts de validación (incluidos los de múltiples objetivos), por lo que las dos cifras no son directamente comparables. No se publican resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 3,1 GB e incluye checkpoints y datasets.
- GPU recomendadas: no disponibles; el tamaño de las políticas ACT y SmolVLA es reducido y es plausible que quepan en GPU de consumo, pero no se confirma en la documentación.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el flujo de evaluación se ejecuta con scripts de Python sobre MuJoCo y LeRobot.
- Opciones de despliegue: librería LeRobot con los scripts `eval_policy.py` y `visualize_policy.py`; en macOS el visor en vivo requiere `mjpython`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entradas | Tasa de exito publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT (este repo, Task 3) | Transformer con action chunking K=20 | Camara RGB, LiDAR, velocidades, instruccion | 91,7 % (36 episodios) | no disponible | Hugging Face |
| SmolVLA variante C (este repo, Task 4) | Vision-language-action | Camara RGB, 24 valores LiDAR, velocidades, instruccion | 71,6 % (74 episodios) | no disponible | Hugging Face |
| ACT K=1 (este repo, comparacion) | Transformer sin chunking | Camara RGB, LiDAR, velocidades, instruccion | no disponible en la informacion | no disponible | Hugging Face |
| SmolVLA variantes A y B (este repo) | Vision-language-action | Camara sola / camara + imagen LiDAR | no disponible en la informacion | no disponible | Hugging Face |

No se dispone de datos de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo académico de alcance muy limitado: diseñado para un robot Magni en MuJoCo con obstáculos estáticos y banderas de color; no se ha validado en hardware real ni en entornos dinámicos.
- Las tasas de éxito de ACT y SmolVLA no son comparables directamente por diferencias en los conjuntos de validación (9 frente a 18 layouts).
- Dependencia del simulador y de la versión de MuJoCo/LeRobot; la reproducibilidad puede verse afectada por cambios de versión.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución de los checkpoints o del dataset.
- Idiomas: las instrucciones documentadas están en inglés; no se especifica soporte multilingüe.
- Riesgo de sobreajuste a los layouts de entrenamiento y a la apariencia de las banderas y obstáculos del simulador.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para generación de contenido.
- El visor en vivo requiere `mjpython` en macOS, lo que añade fricción al despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/agentic-robotics-group-15/magni-il-ex2
- Checkpoint ACT: https://huggingface.co/agentic-robotics-group-15/magni-il-ex2/tree/main/task3_act
- Checkpoint SmolVLA variante C: https://huggingface.co/agentic-robotics-group-15/magni-il-ex2/tree/main/smolvla/C/pretrained_model
- Dataset de demostraciones: https://huggingface.co/agentic-robotics-group-15/magni-il-ex2/tree/main/dataset/magni_demos
- Notas de diseño y tablas completas: `ex2_imitation_learning/design_notes.md` en el repositorio de grupo del curso (no se proporciona URL directa).
