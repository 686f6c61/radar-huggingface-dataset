# brotherkiki/my_policy

## Resumen

`brotherkiki/my_policy` es una política de imitación robótica entrenada con el método ACT (Action Chunking with Transformers) y empaquetada con la librería LeRobot de Hugging Face. El modelo predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, una técnica que reduce el error de acumulación en tareas de manipulación aprendidas a partir de demostraciones teleoperadas. Lo publica el usuario `brotherkiki` en el Hub, en formato safetensors, con un total de 51.668.614 parámetros.

La política está especializada en una única tarea, "Grab the red cube", sobre un robot `so_follower` con dos cámaras (`wrist` y `top`). Consume el estado articular de 6 dimensiones y dos imágenes RGB de 480x640 píxeles, y produce un vector de acción de 6 dimensiones. Se entrenó con 50 episodios (44.746 fotogramas a 30 FPS) durante 100.000 pasos con batch size 8, optimizador AdamW y tasa de aprendizaje 1e-5.

Su relevancia es la de un caso de referencia para flujos de trabajo de robótica de código abierto: muestra el pipeline completo de LeRobot, desde la grabación de datos hasta el despliegue con `lerobot-rollout`. No obstante, el modelo es de uso experimental y no presenta resultados de evaluación, licencia declarada ni métricas de éxito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de imitación por ventana de observación, no modelo lingüístico) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo robótico multimodal visión-acción) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | LeRobot 0.7.2 |
| Robot objetivo | so_follower |
| Camaras | wrist, top |
| Entradas | observation.state (6,), observation.images.wrist (3, 480, 640), observation.images.top (3, 480, 640) |
| Salidas | action (6,) |
| Tarea entrenada | "Grab the red cube" |
| Tamano del repositorio | 0.2 GB |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que sustituye la predicción de una acción por paso de tiempo por la predicción de un fragmento de acciones simultáneo. El modelo emplea un transformer con un encoder visual que procesa las dos entradas de imagen (muñeca y vista superior) y un codificador del estado articular, más un decodificador que genera el chunk de acciones. Esta formulación mitiga el problema de distribución de estados compuestos y suele mejorar la tasa de éxito frente a políticas que predicen una única acción por inferencia.

El entrenamiento se realizó con LeRobot 0.7.2 sobre el dataset `brotherkiki/record-test_20261224_115238`, compuesto por 50 episodios y 44.746 fotogramas a 30 FPS, todos etiquetados con la tarea "Grab the red cube". La configuración usó 100.000 pasos, batch size 8, optimizador AdamW, tasa de aprendizaje 1e-5 y semilla 1000. No se documenta ningún tipo de ajuste por refuerzo (RLHF, DPO) ni datos adicionales externos al dataset de teleoperación.

## Capacidades

- Predicción de fragmentos de acción de 6 dimensiones a partir de observaciones multi-cámara y del estado articular.
- Fusión de dos vistas de cámara (muñeca y superior) de 480x640 píxeles a 30 FPS.
- Ejecución de una única tarea aprendida por imitación: "Grab the red cube".
- Integración directa con el entorno LeRobot: inferencia mediante `lerobot-rollout` y entrenamiento mediante `lerobot-train`.
- Despliegue sobre el robot `so_follower` con el cableado y calibración estándar de LeRobot.
- No dispone de generación de texto, razonamiento lingüístico, tool calling, agentes ni capacidades multilingües: es una política robótica, no un modelo de lenguaje.

## Casos de uso

- Automatización de picking en un banco de trabajo: el modelo puede ejecutar la tarea de agarrar un cubo rojo sobre un robot `so_follower`, usando la combinación de cámara de muñeca y vista cenital para localizar el objeto.
- Base para un pipeline de aprendizaje por imitación reproducible: sirve como punto de partida para que un equipo grabe su propio dataset con `record` de LeRobot, lo entrene con `lerobot-train` y compare el resultado contra esta política.
- Demostración docente de ACT: en un curso de robótica, este repositorio ilustra el flujo completo desde la teleoperación hasta el rollout, con 50 episodios como volumen de datos asequible.
- Validación de infraestructura de inferencia robótica: el modelo permite probar el cableado de cámaras, puertos y calibración del robot antes de lanzar entrenamientos más costosos.
- Recolección de datos de evaluación: al no tener métricas publicadas, un equipo puede usar esta política como caso de estudio para diseñar un protocolo de evaluación con trials repetidos por posición de objeto.
- Transferencia de tarea simple: permite analizar cuántos episodios y pasos (100.000 en este caso) son necesarios para que ACT aprenda una tarea de agarre con un único objeto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que todavía no se han aportado resultados de evaluación en robot real ("No evaluation results have been provided for this policy yet").

## Requisitos de hardware

- Inferencia: el modelo tiene 51,7 millones de parámetros y el repositorio ocupa 0,2 GB en safetensors; con FP32 cabría en aproximadamente 0,25 GB de VRAM, aunque el coste real lo dominan las dos cámaras RGB de 480x640 a 30 FPS y el encoder visual.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA, desde una RTX 3060 en adelante, es suficiente para la inferencia; para el entrenamiento con `--policy.device=cuda` a batch size 8 durante 100.000 pasos, una RTX 4090 o superior acelera significativamente el proceso.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM; no se dispone de datos oficiales de consumo exacto.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) sobre el robot `so_follower`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. La política está pensada para ejecutarse en bucle a 30 FPS según la velocidad de grabación del dataset, pero el repositorio no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|
| brotherkiki/my_policy (ACT) | 51,7 M | Visión (2 cámaras) + estado 6D, tarea única | no disponible | Hugging Face, LeRobot |
| ACT de referencia (Cadené et al., 2023) | no disponible | Visión + estado articular, tareas múltiples | no disponible | Paper arXiv:2304.13705 |
| Políticas de imitación en LeRobot | no disponible | Visión + estado articular | no disponible | Hub de LeRobot |

No se dispone de datos comparativos de benchmarks entre esta política y las alternativas de referencia, por lo que no es posible ofrecer una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia no declarada: el campo de licencia no está disponible en el Hub y la model card marca "More Information Needed", por lo que no hay autorización explícita para uso comercial ni redistribución.
- Sin evaluación: no existe ninguna métrica de tasa de éxito sobre robot real, lo que impide valorar su fiabilidad.
- Especialización extrema: solo se entrenó para "Grab the red cube" en 50 episodios; cualquier cambio de objeto, posición, iluminación o robot distinto del `so_follower` probablemente degradará el rendimiento.
- Dependencia del hardware de grabación: las cámaras deben coincidir en nombre e índice con las observaciones entrenadas (`wrist`, `top`) y operar a 30 FPS y 480x640 para que la precisión se mantenga.
- Sesgo desconocido: no se documenta la composición del dataset más allá del número de episodios y fotogramas, ni la diversidad de posiciones del cubo rojo.
- Riesgo de sobreajuste a la distribución de entrenamiento: con 100.000 pasos y solo 50 episodios, es razonable esperar poca generalización fuera de las condiciones grabadas.
- Riesgo de alucinación en el sentido robótico: la política puede generar acciones inconsistentes ante estados fuera de distribución; no se aporta ningún mecanismo de detección o parada de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/brotherkiki/my_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/brotherkiki/record-test_20261224_115238
- Vizualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=brotherkiki/record-test_20261224_115238
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout: https://huggingface.co/docs/lerobot/main/en/inference
