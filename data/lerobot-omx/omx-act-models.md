# lerobot-omx/omx-act-models

## Resumen

`lerobot-omx/omx-act-models` es una colección de políticas de imitación para robótica manipulativa entrenadas con el algoritmo ACT (Action Chunking Transformer) sobre el framework LeRobot. El autor, `lerobot-omx`, publica varios checkpoints entrenados para el brazo robotizado Open Manipulator X (OMX) en una tarea concreta de pick-and-place: coger un muñeco naranja y depositarlo en un punto objetivo. El repositorio incluye los pesos en formato safetensors, los estados de entrenamiento y los vídeos de los rollouts de evaluación.

El interés del artefacto no reside en el modelo en sí, sino en la documentación del proceso experimental: el autor reporta tasas de éxito medidas en robot real (6/10 y 2/7), tiempos de ejecución, curvas de pérdida y, sobre todo, un análisis cualitativo de los modos de fallo. La comparación entre el modelo base entrenado con 50 episodios y el modelo afinado con un dataset segmentado por fases (v3) muestra cómo cambia el perfil de error aunque la tasa de éxito no mejore de forma concluyente.

Se trata de un modelo de robótica de pequeño tamaño (repo de 2,6 GB, pesos ACT estándar), sin capacidades de lenguaje ni de visión general, orientado exclusivamente a control de políticas visuomotoras. Es relevante como ejemplo reproducible de evaluación honesta en robótica de imitación, con intervalos de confianza explícitos y advertencias sobre el tamaño muestral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) sobre LeRobot |
| Parametros totales | no disponible (pesos ACT estándar, repo de 2,6 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política visomotora; ventana de observación definida por la config de LeRobot) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `pretrained_model/`), más `training_state/` y vídeos MP4 de rollouts |

## Arquitectura y entrenamiento

ACT es un transformer que predice secuencias de acciones (chunks) a partir de observaciones visuales y propioceptivas. La innovación central del algoritmo es la predicción de bloques de acciones futuras en una sola inferencia, lo que reduce el error de acumulación típico de las políticas paso a paso, a costa de introducir tramos en lazo abierto en los que no se incorporan nuevas observaciones. El repositorio contiene cuatro checkpoints derivados de dos datasets:

- `act_v1_50ep_50000steps`: entrenado desde cero sobre `omx_pick_place_orange_doll` (50 episodios, 25 445 fotogramas), 50 000 pasos, batch 8, 15,7 épocas, 6 h 32 min. Pérdida final 0,082 (L1 0,080).
- `act_v3_finetune_20000steps`: afinado desde el anterior sobre `omx_pick_place_orange_doll_v3` (20 episodios, 23 327 fotogramas con demostraciones segmentadas por fases), 20 000 pasos, 6,86 épocas, 2 h 34 min. Pérdida final 0,078.
- `act_v3_light_2000steps` y `act_v3_light_4000steps`: checkpoints intermedios del afinado (0,69 y 1,37 épocas; pérdidas 0,155 y 0,127) para estudiar el grado de adaptación; sin rollouts medidos.

La diferencia clave entre datasets es la estructura de las demostraciones: v1 registra movimientos continuos y solapados (traslación y giro de muñeca simultáneos), mientras que v3 descompone la tarea en fases discretas sin solapamiento. El autor documenta que el fallo de sobrecarga del gripper en v1 era un problema de configuración de hardware (ganancia de posición y corriente objetivo), no de la política, y lo resolvió ajustando dichos parámetros.

## Capacidades

- Control visomotor de pick-and-place sobre el robot Open Manipulator X para un objeto concreto (muñeco naranja).
- Predicción de chunks de acción multi-paso con una sola inferencia por bloque.
- Ejecución de trayectorias continuas con solapamiento de movimientos (modelo v1).
- Ejecución de secuencias segmentadas por fases (modelo v3).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso simbólico ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.
- Generalización a objetos no vistos: probada una sola vez y fallida, por lo que no puede considerarse una capacidad adquirida.

## Casos de uso

- Reproducción de la tarea pick-and-place en un OMX real: cargar `pretrained_model/` con `lerobot` y ejecutar la política sobre el robot con el mismo entorno, iluminación y fondo que en los datasets de entrenamiento. Adecuado para validar el pipeline completo de LeRobot.
- Estudio de modos de fallo en imitación: los vídeos de `rollouts/failure/` y `rollouts/generalization/` permiten analizar patrones como el bloqueo en transiciones de fase o el mode averaging, útiles para investigación sobre perceptual aliasing.
- Comparación de estrategias de recogida de datos: los datasets v1 (continuo) y v3 (segmentado) sirven como caso controlado para evaluar cómo la estructura de las demostraciones afecta al perfil de error de ACT.
- Base para fine-tuning en tareas similares: el checkpoint v1 puede usarse como inicialización (`--policy.path`) para nuevos datasets de manipulación con el mismo robot, reiniciando el entrenamiento con `training_state/`.
- Docencia y divulgación: ejemplo reproducible de evaluación con intervalos de confianza de Wilson (31–83 % y 8–64 %) y advertencia explícita sobre el tamaño muestral.
- Diagnóstico de hardware: junto con `lerobot-omx/omx-setup` y la herramienta `omx-doctor`, el repositorio documenta el procedimiento para resolver sobrecargas del gripper antes de atribuir fallos a la política.

## Benchmarks y rendimiento

Los únicos datos publicados son evaluaciones en robot real con protocolo propio (éxito si se completa en 120 s, un robot, un entorno, objeto de entrenamiento recolocado en cada intento).

| Modelo | Intentos | Éxitos | Tasa de éxito | IC 95 % | Tiempo medio en éxito |
|---|---|---|---|---|---|
| act_v1_50ep_50000steps | 10 | 6 | 60 % | 31–83 % | 64,5 s |
| act_v3_finetune_20000steps | 7 | 2 | 29 % | 8–64 % | 49 s |
| act_v3_light_2000steps | — | — | no medido | — | — |
| act_v3_light_4000steps | — | — | no medido | — | — |

El autor advierte explícitamente de que las tasas de éxito no deben usarse para comparar los modelos v1 y v3, porque los intervalos de confianza se solapan ampliamente. La comparación válida es la distribución de modos de fallo: v1 reparte sus fallos entre error de motor, desviación de posición, desviación de ángulo y agarre en vacío; v3 concentra 4 de 5 fallos en bloqueos en los puntos de transición entre fases. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros), que además no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo completo ocupa 2,6 GB, pero la inferencia solo requiere `pretrained_model/`, cuyo tamaño es una fracción de esa cifra. ACT es una política pequeña y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con soporte CUDA suficiente para LeRobot; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- GPU de consumo: previsiblemente compatible con RTX de gama media y superior, aunque el autor no publica requisitos mínimos.
- Despliegue: la única vía documentada es el ecosistema LeRobot (`lerobot-train`, `--policy.path`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput: no se publican métricas de inferencia; solo se reportan tiempos de tarea en robot real (64,5 s y 49 s de media en los éxitos).
- Notas de compatibilidad: en versiones antiguas de LeRobot hay que eliminar el campo `optimizer_fused` de `config.json`; `--policy.path` no expande el carácter tilde, por lo que debe usarse `$HOME` o una ruta absoluta.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| lerobot-omx/omx-act-models | ACT (LeRobot) | Pick-and-place OMX | no disponible | no aplica | Apache 2.0 | Hugging Face |
| Políticas ACT de referencia de LeRobot | ACT | Manipulación genérica | no disponible | no aplica | Apache 2.0 | Hugging Face / GitHub |
| Políticas Diffusion Policy (LeRobot) | Diffusion Policy | Manipulación genérica | no disponible | no aplica | Apache 2.0 | Hugging Face / GitHub |
| Políticas π0 / OpenVLA | VLA (vision-language-action) | Manipulación generalista | miles de millones | varios miles de tokens | variable | Hugging Face |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada: no hay evaluaciones cruzadas en el mismo entorno ni métricas comunes. Las alternativas mencionadas se incluyen por categoría (políticas de imitación para LeRobot y modelos VLA), no por resultados medidos.

## Limitaciones y advertencias

- Tamaño muestral muy reducido: 10 y 7 intentos, con intervalos de confianza que se solapan; no es posible afirmar superioridad de un checkpoint sobre otro.
- Un solo robot, un solo entorno y un solo objeto de entrenamiento; el autor indica que no registró las coordenadas del objeto, por lo que la evaluación no es reproducible en condiciones idénticas.
- Generalización a objetos no vistos: un único intento, fallido; no hay evidencia de capacidad de generalización.
- Modo de fallo dominante en v3: bloqueo en las transiciones entre fases por perceptual aliasing, mode averaging y tramos en lazo abierto propios de ACT.
- Riesgo de sobrecarga del gripper por configuración de hardware (ganancia de posición y corriente objetivo), no atribuible a la política.
- La pérdida de entrenamiento no correlaciona con el rendimiento en rollout: el modelo con menor loss (v3, 0,078) presenta el bloqueo en transiciones.
- Licencia Apache 2.0 permite uso comercial, pero el modelo está entrenado para un robot y una tarea concretos; su uso fuera de ese contexto carece de validación.
- El autor no completó los experimentos planificados (fusión de datasets, remuestreo con más intentos, reducción de `n_action_steps`, `temporal_ensemble_coeff`) por fin del curso y devolución del robot.
- No hay soporte multilingüe ni de texto: no debe evaluarse con benchmarks de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lerobot-omx/omx-act-models
- Guía de configuración y resolución de problemas: https://huggingface.co/lerobot-omx/omx-setup
- Herramienta CLI de diagnóstico: https://github.com/yanwoo8/omx-doctor
- Dataset v1: https://huggingface.co/datasets/YuminKim/omx_pick_place_orange_doll
- Dataset v3: https://huggingface.co/datasets/YuminKim/omx_pick_place_orange_doll_v3
- Copia pública del modelo v1: https://huggingface.co/yanwoo/omx_pick_place_act_train
- Copia pública del modelo v3: https://huggingface.co/yanwoo/omx_pick_place_act_v3
- Copia pública del checkpoint ligero: https://huggingface.co/yanwoo/omx_pick_place_act_v3_light
- Rollouts de éxito de v1: https://huggingface.co/lerobot-omx/omx-act-models/tree/main/act_v1_50ep_50000steps/rollouts/success
- Rollouts de fallo de v1: https://huggingface.co/lerobot-omx/omx-act-models/tree/main/act_v1_50ep_50000steps/rollouts/failure
- Rollouts de fallo de v3: https://huggingface.co/lerobot-omx/omx-act-models/tree/main/act_v3_finetune_20000steps/rollouts/failure
