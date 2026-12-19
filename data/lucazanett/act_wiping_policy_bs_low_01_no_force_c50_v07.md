# lucazanett/act_wiping_policy_bs_low_01_no_force_c50_v07

## Resumen

`lucazanett/act_wiping_policy_bs_low_01_no_force_c50_v07` es una política de imitación para robótica entrenada con el método Action Chunking with Transformers (ACT), implementada sobre la librería LeRobot de Hugging Face. El modelo aprende a ejecutar la tarea "Wipe the white board clean." (limpiar una pizarra blanca) a partir de datos de teleoperación recogidos con un robot `hrii_panda` y dos cámaras RGB (`behind_rgb` y `wrist_rgb`).

El modelo tiene 51.627.658 parámetros y un tamaño de repositorio de 0,2 GB en formato safetensors. Consume observaciones de estado de 12 dimensiones y dos imágenes de 3x480x640, y produce acciones de 10 dimensiones. Se entrenó durante 400.000 pasos con batch size 8, optimizador AdamW y learning rate 1e-5 sobre un dataset de 100 episodios y 161.844 fotogramas a 50 FPS.

Su relevancia es acotada: es una política específica de una única tarea y un único robot, publicada sin resultados de evaluación ni licencia declarada, por lo que debe tratarse como un artefacto experimental reproducible con LeRobot más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer de imitación |
| Parametros totales | 51.627.658 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de robótica por horizonte de acción) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | robotics (LeRobot) |
| Robot objetivo | hrii_panda |
| Cámaras de entrada | behind_rgb, wrist_rgb (3x480x640 cada una) |
| Entrada de estado | observation.state, shape (12,) |
| Salida de acción | action, shape (10,) |
| Dataset de entrenamiento | lucazanett/wiping_policy_bs_low_01_no_force (100 episodios, 161.844 frames, 50 FPS) |
| Versión de LeRobot | 0.7.0 |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice bloques cortos de acciones (chunks) en lugar de un único paso, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. La política combina un codificador visual para las dos cámaras con un transformer que fusiona las observaciones (estado propioceptivo de 12 dimensiones más las dos imágenes) y genera el chunk de acciones de 10 dimensiones.

El entrenamiento se realizó con LeRobot 0.7.0 sobre el dataset `lucazanett/wiping_policy_bs_low_01_no_force`: 100 episodios teleoperados, 161.844 fotogramas a 50 FPS, tarea única "Wipe the white board clean.". Configuración: 400.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta en la información disponible si hubo aumentos de datos, regularización adicional ni fases de ajuste posteriores.

## Capacidades

- Generación de acciones robóticas en bloques (action chunking) para el robot `hrii_panda`.
- Control visuomotor a partir de dos cámaras RGB (vista trasera y vista de muñeca) más estado propioceptivo de 12 dimensiones.
- Ejecución de una única tarea de manipulación: limpiar una pizarra blanca.
- Aprendizaje por imitación a partir de datos de teleoperación; no requiere definición manual de recompensas.
- Integración nativa con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento: no es un modelo de lenguaje.

## Casos de uso

- Automatización de limpieza de pizarras en entornos de laboratorio: la política ejecuta la tarea entrenada sobre un `hrii_panda` con las dos cámaras configuradas, usando `lerobot-rollout` con `--task="Wipe the white board clean."`.
- Reproducción de experimentos de imitación: sirve como referencia reproducible de un entrenamiento ACT con hiperparámetros documentados (400.000 pasos, batch 8, lr 1e-5, semilla 1000) para comparar curvas y resultados frente a nuevas variantes.
- Punto de partida para fine-tuning en tareas de limpieza relacionadas: al estar en formato LeRobot y safetensors, puede reentrenarse con `lerobot-train --policy.type=act` sobre datasets propios de borrado o pulido.
- Validación de pipelines de datos teleoperados: el dataset asociado (100 episodios, 161.844 frames a 50 FPS) permite verificar la cadena de grabación, visualización y entrenamiento de LeRobot de extremo a extremo.
- Benchmark interno de infraestructura de inferencia robótica: con 51,6 M de parámetros y 0,2 GB de pesos, es adecuado para medir latencia de política en GPU consumer antes de escalar a modelos mayores.
- Docencia y formación en aprendizaje por imitación: el par política-dataset y los comandos de rollout y entrenamiento documentados facilitan prácticas guiadas sobre ACT sin necesidad de grabar datos nuevos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que todavía no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 M de parámetros y pesos safetensors de 0,2 GB, el modelo cabe holgadamente en cualquier GPU con 4 GB o más, incluidas GTX 1650, RTX 3050 y superiores.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; para entrenamiento se recomienda RTX 3090/4090 o superiores por el coste de 400.000 pasos con batch 8.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer con más de 4 GB de VRAM.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), con soporte de PyTorch/CUDA; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; dependen del hardware, de la resolución de las dos cámaras (3x480x640) y del bucle de control del robot.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lucazanett/act_wiping_policy_bs_low_01_no_force_c50_v07 | 51,6 M | Limpiar pizarra blanca (hrii_panda) | Chunking de acciones, no disponible el tamaño exacto | no disponible | Hugging Face (LeRobot) |
| Políticas ACT genéricas de LeRobot | variable | Múltiples tareas de manipulación | Chunking de acciones | según repositorio | Hugging Face (LeRobot) |
| Políticas Diffusion Policy | variable | Manipulación visuomotora | Horizonte de acción configurable | según repositorio | Hugging Face / repos académicos |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Política de tarea única: solo ha sido entrenada para "Wipe the white board clean." y no se espera que generalice a otras tareas sin reentrenamiento.
- Robot específico: entrenada para `hrii_panda`; usarla en otro robot requiere reentrenamiento o adaptación de las dimensiones de estado (12) y acción (10).
- Configuración de cámaras obligatoria: las claves de observación deben coincidir exactamente con `behind_rgb` y `wrist_rgb` y con la resolución 3x480x640; cualquier cambio invalida la política.
- Sin resultados de evaluación: la model card declara que no hay métricas de éxito en robot real, por lo que no se puede afirmar su fiabilidad en producción.
- Licencia no disponible: no se declara licencia, lo que impide confirmar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier despliegue.
- Riesgo de sobreajuste al dataset: 100 episodios de una única tarea y un único entorno; la generalización a posiciones nuevas, iluminación distinta o distractores no está verificada.
- Sin soporte de lenguaje ni de razonamiento simbólico: no es adecuada para tareas que requieran interpretación de instrucciones en lenguaje natural más allá de la cadena de tarea fija.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lucazanett/act_wiping_policy_bs_low_01_no_force_c50_v07
- Dataset de entrenamiento: https://huggingface.co/datasets/lucazanett/wiping_policy_bs_low_01_no_force
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=lucazanett/wiping_policy_bs_low_01_no_force
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
