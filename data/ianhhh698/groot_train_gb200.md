# IanHHH698/groot_train_gb200

## Resumen

`IanHHH698/groot_train_gb200` es una política de robótica entrenada con LeRobot sobre la arquitectura GR00T N1.7 de NVIDIA, un modelo fundacional abierto y cross-embodiment diseñado para razonamiento y habilidades en robots humanoides. El modelo combina un backbone Cosmos-Reason2/Qwen3-VL con un transformer de acciones basado en flow matching, y predice acciones condicionadas por visión, lenguaje y propiocepción. Este repositorio concreto contiene un checkpoint especializado para la tarea "close_drawer" sobre un robot Franka Panda.

La relevancia de esta ficha es doble: por un lado documenta el uso práctico del stack GR00T dentro del ecosistema LeRobot, y por otro sirve como ejemplo de política de imitación entrenada con un dataset pequeño (100 episodios, 13.976 frames a 15 FPS). El checkpoint tiene 3.144.016.000 parámetros (dato real extraído de los safetensors) y un tamaño de repositorio de 12,6 GB.

Se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y sin resultados de evaluación publicados. Su interés es principalmente técnico y demostrativo, no de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7: backbone Cosmos-Reason2/Qwen3-VL + transformer de acciones con flow matching |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el condicionamiento lingüístico depende del backbone Qwen3-VL) |
| Licencia | no disponible (la model card indica "[More Information Needed]") |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GR00T N1.7 de NVIDIA: un backbone vision-language Cosmos-Reason2/Qwen3-VL que procesa las observaciones visuales y las instrucciones en lenguaje natural, acoplado a un transformer de acciones entrenado con flow matching que genera trayectorias de acción condicionadas por visión, lenguaje y propiocepción. La política consume dos cámaras (`primary` y `wrist`, cada una con entrada `(3, 256, 256)`), estado cartesiano `(6,)`, apertura de pinza `(1,)`, articulaciones `(7,)` y objetivo `(6,)`, con un vector de estado agregado de `(20,)`, y produce una acción de `(7,)`.

El entrenamiento se realizó con LeRobot 0.7.0 sobre el dataset `IanHHH698/ian_telop_helloworld_v2` (100 episodios, 13.976 frames, 15 FPS), con 20.000 pasos, batch size 32, optimizador AdamW, learning rate 1e-4 y semilla 1000. La tarea única es "close_drawer" sobre un robot tipo `panda`. No se documenta composición del dataset más allá del número de episodios ni si hubo etapas de RLHF/DPO; se trata de aprendizaje por imitación supervisado.

## Capacidades

- Generación de acciones robóticas de 7 dimensiones condicionadas por visión, lenguaje y propiocepción.
- Control de un robot Franka Panda con dos cámaras (vista primaria y de muñeca).
- Ejecución de la tarea de imitación específica "close_drawer" (cerrar un cajón).
- Condicionamiento por instrucción en lenguaje natural a través del backbone Qwen3-VL.
- Integración nativa con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- Soporte de despliegue en GPU CUDA mediante `--policy.device=cuda`.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Automatización de cierre de cajones en entornos de laboratorio: la política se ejecuta con `lerobot-rollout` sobre un Panda y reproduce la tarea aprendida durante 60 segundos por invocación.
- Base para fine-tuning en tareas de manipulación similares: sirve como punto de partida para entrenar políticas con `lerobot-train --policy.type=groot` sobre nuevos datasets de imitación.
- Validación de pipelines de entrenamiento GR00T en LeRobot: útil para comprobar la integración entre el backbone Qwen3-VL, el transformer de acciones y el formato de observaciones.
- Reproducción de experimentos de imitación con datasets pequeños: con 100 episodios y 20.000 pasos, es un caso de referencia para estudiar el sobreajuste en políticas robóticas.
- Docencia y demostración de robótica de imitación: el flujo completo (grabación, entrenamiento, rollout) está documentado y es replicable.
- Pruebas de despliegue en hardware GB200: el nombre del repositorio sugiere entrenamiento o ejecución en GPUs Blackwell, útil para benchmarking de infraestructura.
- Evaluación comparativa de backbones VLA: permite contrastar el rendimiento de GR00T N1.7 frente a otras políticas LeRobot en una tarea concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 3.144.016.000 parámetros en fp16 se requieren aproximadamente 6,3 GB solo para pesos, más overhead del backbone y buffers de activación.
- GPU recomendadas: no especificadas por el autor; el nombre del repositorio (`gb200`) sugiere entrenamiento en NVIDIA GB200. Para inferencia se indica `--policy.device=cuda`.
- Compatibilidad con GPU de consumo: no confirmada; en fp16 podría caber en GPUs con 12-16 GB de VRAM, pero no hay datos oficiales.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de CUDA. No se documenta vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política robótica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `IanHHH698/groot_train_gb200` | 3.144.016.000 | no disponible | Política robótica (close_drawer) | no disponible | Hugging Face |
| GR00T N1.7 (NVIDIA, base) | no disponible | no disponible | Modelo fundacional VLA cross-embodiment | abierta según NVIDIA | GitHub NVIDIA/Isaac-GR00T |
| Otras políticas LeRobot (p. ej. ACT, Diffusion Policy) | del orden de decenas de millones | no aplica | Imitación robótica | Apache-2.0 en la mayoría | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: entrenada únicamente para la tarea "close_drawer"; no generaliza a otras tareas sin reentrenamiento.
- Dataset muy pequeño (100 episodios, 13.976 frames), lo que aumenta el riesgo de sobreajuste y baja robustez ante cambios de posición, iluminación o distractores.
- Sin resultados de evaluación: no hay tasas de éxito publicadas, por lo que se desconoce su fiabilidad real.
- Licencia no declarada: no es posible determinar si el uso comercial está permitido; la model card indica "[More Information Needed]".
- Dependencia de hardware específico: requiere un robot Panda y dos cámaras configuradas con los nombres exactos de las claves de observación.
- Sin información sobre sesgos: no se documentan sesgos conocidos, pero al ser un modelo visual hereda los del backbone Qwen3-VL y del dataset de captura.
- Riesgo de alucinación de acciones: como política de imitación, puede generar trayectorias no válidas fuera de la distribución de entrenamiento.
- Sin soporte multilingüe documentado ni idiomas declarados.
- Cero descargas y cero likes: no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IanHHH698/groot_train_gb200
- Dataset de entrenamiento: https://huggingface.co/datasets/IanHHH698/ian_telop_helloworld_v2
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=IanHHH698/ian_telop_helloworld_v2
- Repositorio GR00T de NVIDIA: https://github.com/NVIDIA/Isaac-GR00T
- Guía LeRobot GR00T: https://huggingface.co/docs/lerobot/main/en/groot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
