# Chaenn/act_policy_so101_onecube_sim_drphys_high_450_real_50

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales, lo que reduce el error compuesto y mejora la estabilidad en tareas de manipulación robótica. Este repositorio concreto, publicado por el usuario Chaenn, contiene una política ACT entrenada con la librería LeRobot de Hugging Face para el robot SO-101 (configuración `so_follower`), una tarea única de pick-and-place sobre un cubo rojo.

El modelo es un transformer de aproximadamente 51,7 millones de parámetros que consume el estado articular de 6 dimensiones y dos cámaras RGB (muñeca y lateral, 480x640) para producir comandos de acción de 6 dimensiones a 30 FPS. Se entrenó sobre un dataset híbrido de 500 episodios y 218.333 fotogramas que combina simulación con dominio aleatorizado (450 episodios) y datos reales (50 episodios), una estrategia habitual para mejorar la transferencia sim-a-real.

Su relevancia es acotada y práctica: sirve como referencia reproducible de un pipeline completo de imitación end-to-end con LeRobot 0.6.2, útil para quien quiera replicar el flujo de entrenamiento y despliegue en un robot de bajo coste, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones con querying tipo CVAE |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación definida por la configuración de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (no procesa lenguaje natural; la instrucción de tarea es una cadena fija) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio de 0,2 GB) |

## Arquitectura y entrenamiento

ACT combina un backbone visual (ResNet preentrenado en ImageNet, según el paper original) que procesa las dos cámaras, un codificador de estado que proyecta la observación de 6 dimensiones, y un decodificador transformer que genera un chunk de acciones de forma autorregresiva. La variante CVAE del método modela la variabilidad de las demostraciones humanas mediante una variable latente de estilo, lo que permite capturar multimodalidad en las trayectorias. El modelo predice chunks de acciones (típicamente decenas de pasos) y los ejecuta en bucle abierto entre inferencias, lo que amortigua el coste computacional y reduce el jitter.

El entrenamiento usó 170.000 pasos con batch de 8, optimizador AdamW y learning rate 1e-5, semilla 1000, sobre LeRobot 0.6.2. El dataset contiene 500 episodios (218.333 fotogramas a 30 FPS) de la tarea "Pick up the red cube and place it inside the black boundary", con 450 episodios de simulación con dominio aleatorizado físico y 50 reales. No se documenta el uso de RLHF, DPO ni fine-tuning por refuerzo; es aprendizaje supervisado por imitación puro. No se especifican en la model card el número exacto de pasos por chunk, la resolución interna del backbone ni la composición detallada del dataset de simulación.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 6 dimensiones (típicamente 6 articulaciones del SO-101) a partir de estado y visión.
- Percepción visual multi-cámara: procesa simultáneamente las vistas `side` y `wrist` a 480x640.
- Ejecución de una tarea única de pick-and-place: "Pick up the red cube and place it inside the black boundary".
- Aprendizaje por imitación con chunking de acciones: predice secuencias cortas de acciones, lo que mejora la suavidad y la robustez frente a errores compuestos.
- Transferencia sim-a-real: entrenado con mezcla de datos simulados con dominio aleatorizado y datos reales.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No soporta visión general, audio ni modo thinking.

## Casos de uso

- Replicación de un pipeline de imitación end-to-end: sirve como ejemplo funcional de entrenamiento y despliegue con LeRobot 0.6.2 sobre un robot SO-101, útil para laboratorios que quieran montar su propio flujo sin partir de cero.
- Benchmark de transferencia sim-a-real: el dataset híbrido (450 sim + 50 real) permite estudiar cuánto aporta el dominio aleatorizado físico frente a datos reales en una tarea concreta de manipulación.
- Automatización de pick-and-place en entornos controlados: la política puede ejecutar la tarea de recoger un cubo rojo y depositarlo dentro de un límite negro en configuraciones de laboratorio con iluminación y posiciones similares a las de entrenamiento.
- Docencia y formación en robótica de imitación: el repositorio incluye comandos `lerobot-rollout` y `lerobot-train` listos para usar, lo que facilita demostraciones prácticas en cursos.
- Base para fine-tuning con datos propios: al ser apache-2.0 y estar en formato LeRobot, se puede reentrenar con un dataset propio del mismo robot y tarea para adaptar la política a nuevas posiciones u objetos.
- Evaluación de infraestructura de inferencia robótica: con 51,7 M de parámetros y 0,2 GB de pesos, es adecuado para medir latencia de política en GPUs de consumo o incluso CPU en el bucle de control a 30 FPS.
- Prueba de concepto de control visual multi-cámara: útil para validar la sincronización de dos cámaras OpenCV y el pipeline de observaciones en un robot de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de éxito en robot real, número de ensayos ni métricas de error de seguimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 51,7 M de parámetros (0,2 GB de pesos), más el coste del backbone visual y los buffers de las dos cámaras a 480x640; en la práctica, 2-4 GB de VRAM son suficientes.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. También es viable en CPU para inferencia a 30 FPS dado el reducido tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en placas integradas con suficiente memoria para el backbone visual.
- Opciones de despliegue: `lerobot-rollout` (CLI oficial de LeRobot), scripts Python con PyTorch, y exportación a ONNX o TensorRT para reducir latencia si se necesita. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El bucle de control opera a 30 FPS (33 ms por paso); el chunking de acciones reduce la frecuencia efectiva de inferencia, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observacion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT (este repo) | 51,7 M | Estado 6D + 2 camaras 480x640 | Pick-and-place cubo rojo en SO-101 | apache-2.0 | Hugging Face, LeRobot |
| Diffusion Policy (referencia) | no disponible | Estado + vision | Politicas de imitacion via difusion | no disponible | Repositorios de investigacion |
| VQ-BeT (referencia) | no disponible | Estado + vision | Imitacion con tokenizacion vectorial | no disponible | Repositorios de investigacion |
| Pi0 (referencia) | no disponible | Vision-lenguaje-accion | Politica generalista VLA | no disponible | Repositorios de investigacion |

No se dispone de datos comparativos de rendimiento (tasas de éxito, latencia) entre estos métodos en la información proporcionada. La comparación se limita a categoría y licencia.

## Limitaciones y advertencias

- Tarea única y estrecha: la política solo está entrenada para "Pick up the red cube and place it inside the black boundary"; no generaliza a otras tareas, objetos ni instrucciones.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que no se puede afirmar su fiabilidad en producción.
- Sensible al dominio: cambios en iluminación, posiciones de objetos, fondo, tipo de cámara o calibración del robot pueden degradar el rendimiento; el dominio aleatorizado de simulación ayuda pero no garantiza robustez.
- Dependencia de la configuración de hardware: requiere robot `so_follower`, dos cámaras con nombres `side` y `wrist`, y resolución 480x640; cualquier desviación invalida la política.
- Riesgo de alucinación en sentido figurado: como política de imitación, puede generar acciones fuera de distribución ante observaciones novedosas, sin mecanismo de seguridad intrínseco.
- Sin capacidades de lenguaje: no procesa instrucciones en lenguaje natural más allá de la cadena de tarea fija; no es multilingüe ni conversacional.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar la licencia del dataset asociado y del backbone visual preentrenado.
- Repositorio con muy poca tracción (31 descargas, 0 likes) y creado en 2026: no hay evidencia de validación por la comunidad.
- Caveat de producción: al ser un modelo de imitación de una sola tarea y sin métricas, no se recomienda desplegarlo en entornos reales sin una fase de validación propia con ensayos repetidos y medidas de seguridad en el robot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chaenn/act_policy_so101_onecube_sim_drphys_high_450_real_50
- Dataset de entrenamiento: https://huggingface.co/datasets/Chaenn/so101_onecube_sim_drphys_high_450_real_50
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Chaenn/so101_onecube_sim_drphys_high_450_real_50
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
