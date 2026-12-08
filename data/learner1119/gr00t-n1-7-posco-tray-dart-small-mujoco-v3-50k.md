# learner1119/gr00t-n1.7-posco-tray-dart-small-mujoco-v3-50k

## Resumen

El modelo `gr00t-n1.7-posco-tray-dart-small-mujoco-v3-50k` es un ajuste fino (fine-tuning) del modelo base de robótica GR00T N1.7 de NVIDIA, concretamente sobre la variante de 3B parámetros (`nvidia/GR00T-N1.7-3B`). Lo publica el usuario `learner1119` en Hugging Face y está especializado en una tarea de manipulación bimanual concreta: una tarea POSCO en la que la mano derecha coloca un saggar cuadrado en la bandeja derecha y la mano izquierda coloca un cilindro gris en la bandeja izquierda. El modelo se ha entrenado sobre el dataset `learner1119/posco_square_cylinder_tray_mp_dart_small_mujoco`, compuesto por 100 episodios de imágenes MuJoCo a 10 fps.

Se trata de un modelo de política visuomotora (vision-language-action, VLA) para control robótico, no de un modelo de lenguaje conversacional. La arquitectura subyacente es la de GR00T N1.7, que combina un backbone VLM (Cosmos-Reason2-2B) con un cabezal de acciones (action head) que genera trayectorias de control. El ajuste fino congela el VLM y el codificador de visión, y entrena únicamente el cabezal de acciones con 50.000 pasos sobre una única NVIDIA B200.

La relevancia de esta ficha es acotada: es un experimento de investigación de un autor individual, con 0 descargas y 1 like en el momento de la consulta, sin licencia declarada ni idiomas especificados. Resulta útil como referencia técnica de cómo se configura un fine-tuning de GR00T N1.7 para una tarea de manipulación bimanual concreta, pero no es un modelo listo para producción ni para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (VLM Cosmos-Reason2-2B congelado + cabezal de acciones entrenable) |
| Parametros totales | 3B (modelo base GR00T-N1.7-3B); parámetros entrenables no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (modelo de control robótico, no conversacional) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/GR00T-N1.7-3B`, un modelo VLA de robótica. Según la model card, durante el fine-tuning se congelan el VLM (Cosmos-Reason2-2B) y el codificador de visión, y solo se entrena el cabezal de acciones. La configuración de modalidad es `gr00t_ffw_sh5_posco_h30_config.py` y el `modality.json` debe colocarse en `meta/` del dataset. La entrada incluye estado y acción de ambos brazos y ambas manos (54 articulaciones, valores absolutos), un horizonte de acción de 30 y tres cámaras: `cam_head`, `cam_wrist_left` y `cam_wrist_right`.

El entrenamiento se realizó con semilla 42, 50.000 pasos con checkpoint cada 10.000 (`checkpoint-<step>/`), learning rate 1e-4, warmup 0.05, weight decay 1e-5, batch global 32 y etiqueta de embodiment `NEW_EMBODIMENT`. Se usó una única NVIDIA B200 con el código de la rama `n1.7-doyoung-h100` del repositorio `KimDoYoung1997/Isaac-GR00T`, con los mismos ajustes que las ejecuciones previas en H100. Los checkpoints son solo del modelo (sin estado del optimizador). El dataset de entrenamiento son 100 episodios de imágenes MuJoCo a 10 fps, con datos DART C (pequeños empujones frecuentes fuera de la trayectoria, simulando el salto de un nuevo chunk de acción). La versión v2.1 (2026-12-08 22:00) hace que los episodios terminen tras el Retreat con la palma hacia arriba, sin volver a la pose inicial, y que la mano izquierda cierre más fuerte sobre el cilindro.

## Capacidades

- Control robótico bimanual: genera acciones para ambos brazos y ambas manos (54 articulaciones) a partir de observaciones visuales de tres cámaras.
- Manipulación de objetos específica: colocar un saggar cuadrado en la bandeja derecha con la mano derecha y un cilindro gris en la bandeja izquierda con la mano izquierda.
- Política visuomotora condicionada por estado: usa estado y acción absolutos de las articulaciones como entrada.
- Horizonte de acción de 30 pasos: predice secuencias de acción en lugar de acciones individuales.
- Robustez ante perturbaciones: entrenado con datos DART C para tolerar pequeños empujones fuera de la trayectoria.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo ni modos de razonamiento; es un modelo de política, no un LLM conversacional.

## Casos de uso

- Investigación en manipulación bimanual: reproducir el ajuste fino de GR00T N1.7 sobre una tarea concreta para estudiar la transferencia de un VLA a un dominio simulado MuJoCo con 100 episodios.
- Evaluación de robustez con DART: usar los datos DART C para medir cómo responde la política ante pequeños empujones que simulan el salto de un nuevo chunk de acción.
- Benchmark de configuración de embodiment: servir como referencia de cómo se define un `NEW_EMBODIMENT` con 54 articulaciones y tres cámaras en el ecosistema Isaac-GR00T.
- Prototipado en simulación: validar la tarea POSCO de bandejas en MuJoCo antes de trasladar la política a un robot real, dado que la model card menciona comandos que sujetan el cilindro en el robot real.
- Estudio de congelación de VLM: analizar el efecto de congelar el backbone Cosmos-Reason2-2B y entrenar solo el cabezal de acciones con 50.000 pasos y batch 32.
- Reproducibilidad de entrenamiento: replicar el pipeline con semilla 42, checkpoints cada 10.000 pasos y los hiperparámetros documentados (lr 1e-4, warmup 0.05, weight decay 1e-5).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo base es de 3B parámetros; el repo ocupa 12,6 GB en safetensors, lo que sugiere pesos en precisión alta (probablemente fp32 o bf16 con varios checkpoints).
- Entrenamiento documentado en una única NVIDIA B200; las ejecuciones previas se hicieron en H100.
- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 3B en bf16 se puede estimar en torno a 6-8 GB de pesos, más overhead de activaciones y cámaras, pero no hay dato confirmado en la información.
- GPU recomendadas: B200 o H100 para entrenamiento; para inferencia no se especifica.
- Compatibilidad con GPU de consumo: no confirmada; un modelo de 3B podría caber en GPUs consumer de 16-24 GB, pero no hay dato en la información.
- Opciones de despliegue: el ecosistema Isaac-GR00T (repositorio `KimDoYoung1997/Isaac-GR00T`, rama `n1.7-doyoung-h100`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de política VLA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-tray-dart-small-mujoco-v3-50k | 3B (base) | no disponible | Manipulación bimanual POSCO en MuJoCo | no disponible | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | VLA general de robótica | no disponible en esta ficha | Hugging Face (modelo base) |
| Otros fine-tunes de GR00T N1.7 | no disponible | no disponible | Tareas específicas | variable | no disponible |

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado para una única tarea POSCO de bandejas; no generaliza a otras tareas sin reentrenamiento.
- Dataset muy pequeño: 100 episodios de imágenes MuJoCo a 10 fps, lo que limita la diversidad y la robustez fuera de la distribución simulada.
- Dominio simulado: los datos son de MuJoCo; el salto a robot real no está validado en la información disponible, aunque se mencionan comandos de sujeción reales.
- Licencia no declarada: no se especifica licencia, por lo que el uso comercial es incierto y requiere contactar con el autor.
- Sin benchmarks: no hay métricas publicadas de éxito, precisión ni robustez.
- Dependencia de rutas del servidor: `config.json` y `processor_config.json` nombran el backbone por una ruta de servidor; hay que cambiarla a `nvidia/Cosmos-Reason2-2B` o a una copia local para poder cargarlo.
- Riesgo de alucinación de acciones: como toda política generativa, puede producir trayectorias no válidas ante observaciones fuera de distribución.
- Sin información sobre sesgos, idiomas ni contexto: no aplica en el sentido de un LLM, pero implica ausencia de documentación de seguridad.
- Repo de 12,6 GB con múltiples checkpoints: requiere espacio de almacenamiento considerable y gestión manual de qué checkpoint usar.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-tray-dart-small-mujoco-v3-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/posco_square_cylinder_tray_mp_dart_small_mujoco
- Repositorio de código: https://github.com/KimDoYoung1997/Isaac-GR00T (rama `n1.7-doyoung-h100`)
- Backbone VLM: https://huggingface.co/nvidia/Cosmos-Reason2-2B
