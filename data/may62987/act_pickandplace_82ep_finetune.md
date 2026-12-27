# May62987/act_pickandplace_82ep_finetune

## Resumen

`May62987/act_pickandplace_82ep_finetune` es una política de imitación robótica basada en ACT (Action Chunking with Transformers), publicada en el Hub de Hugging Face mediante la librería LeRobot. El modelo ha sido ajustado (fine-tuning) a partir de la política `May62987/act_pickandplace_20261217_183237_360p` y está entrenado para ejecutar la tarea de recoger un cojín negro y depositarlo en una caja, sobre un robot de tipo `so_follower` (SO-100/SO-101 seguidor) equipado con dos cámaras (`TopView` y `Claw`).

ACT es un método de imitation learning que, en lugar de predecir una acción por paso, predice fragmentos de acciones ("action chunks") para reducir el horizonte efectivo de predicción y mitigar el error acumulado en tareas de manipulación de precisión. El modelo consume el estado del robot (6 dimensiones) y dos flujos de imagen (360×640 y 480×640 RGB) y produce un vector de acción de 6 dimensiones a 30 FPS.

La relevancia de esta ficha es acotada: se trata de un experimento personal con 0 descargas, licencia no declarada y sin resultados de evaluación publicados. Su interés reside en ser un ejemplo reproducible de flujo de trabajo completo en LeRobot (registro de datos, entrenamiento con 40.000 pasos y despliegue con `lerobot-rollout`) sobre hardware de bajo coste tipo SO follower.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de chunks de acción |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control por chunk; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de robótica, sin entrada/salida de texto libre más allá de la instrucción de tarea) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0.2 GB, librería lerobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT descrita en el artículo arXiv:2304.13705. Un codificador visual procesa dos cámaras (vista superior y cámara en la pinza) y fusiona las características con el estado propioceptivo de 6 dimensiones mediante un transformer con tokens de consulta (*query tokens*) que predicen un chunk de acciones. El entrenamiento es de imitación supervisada (behavior cloning) sobre episodios teleoperados.

Los datos provienen del dataset `May62987/pickandplace_20261217_150915`: 82 episodios, 56.562 fotogramas a 30 FPS, con instrucciones de tarea "Pick up the black cushion and place it into box" (y su variante con artículo "the box"). La configuración documentada de fine-tuning es: 40.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5, semilla 1000, LeRobot 0.7.2. No se documenta uso de RLHF, DPO ni datos sintéticos.

## Capacidades

- Control robótico de manipulación: predicción de chunks de acciones de 6 dimensiones a partir de estado propioceptivo e imágenes.
- Percepción visual multimodal: dos entradas de imagen (`TopView` 360×640 y `Claw` 480×640, RGB de 3 canales).
- Ejecución condicionada por instrucción: acepta una cadena de tarea (`--task`) que debe coincidir con las usadas en entrenamiento.
- Imitación de demostraciones teleoperadas (behavior cloning) con horizonte de predicción por chunk.
- Sin soporte de tool calling, agentes de texto, razonamiento simbólico ni capacidades multilingües entendidas como generación de lenguaje.
- Sin modo "thinking" ni salida de texto libre; la salida es numérica (acciones).

## Casos de uso

- Automatización de una celda de pick-and-place con SO follower: el modelo toma el estado de 6 articulaciones y la imagen superior para decidir la trayectoria de aproximación al cojín, integrándose en un bucle de control a 30 FPS.
- Prototipado rápido de flujos de imitation learning en LeRobot: sirve como referencia reproducible de extremo a extremo (dataset → `lerobot-train` → `lerobot-rollout`) para validar la instalación antes de entrenar tareas propias.
- Investigación sobre fine-tuning incremental: el modelo base `May62987/act_pickandplace_20261217_183237_360p` y este ajuste permiten medir el impacto de añadir 82 episodios y 40.000 pasos adicionales.
- Benchmarking interno de políticas ACT: comparar este checkpoint con otras políticas ACT del repositorio (misma arquitectura, distintos datasets) para evaluar sensibilidad a la composición del dataset.
- Docencia y formación en robótica de manipulación: ejemplo didáctico de modelo que consume dos cámaras y produce acciones de 6 dims, con instrucciones de despliegue documentadas en la model card.
- Punto de partida para reentrenar en una tarea de manipulación de objetos similares: mediante `lerobot-train --policy.path=...` sobre el modelo base, se puede adaptar a objetos o cajas distintas con nuevas demos.
- Integración en un pipeline de pruebas con `--strategy.type=base` para validar calibración de cámaras y robot sin grabar episodios (se indica en la model card que este modo no registra episodios).

## Benchmarks y rendimiento

"No se han publicado resultados de benchmarks en la informacion disponible."

La model card indica explícitamente que la política no tiene resultados de evaluación en robot real (sección *Evaluation* vacía). No hay datos de tasas de éxito, latencia ni comparativas frente a otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 51,7 M de parámetros en FP32, lo que ronda ~207 MB de pesos; con activaciones y dos flujos de imagen a 30 FPS, el pico razonable es de 1–2 GB de VRAM. Si se ejecuta en FP16/BF16, los pesos bajan a ~103 MB.
- GPU recomendadas: cualquier GPU con ≥4 GB (RTX 3050/3060, GTX 1660, RTX 2060, RTX 4060, RTX 4090, A100/H100). El cuello de botella real suele ser el control del robot y la captura de cámara a 30 FPS, no el cómputo del modelo.
- Cabe en GPU de consumo (por ejemplo, RTX 3060 12 GB, RTX 4060 8 GB) y en laptop con GPU dedicada económica; también es viable en iGPU moderna si la latencia de control lo permite.
- Opciones de despliegue: `lerobot-rollout` (strategy `base`) documentado en la model card; el resto del stack (vLLM, llama.cpp, Ollama, TGI) no aplica a un modelo de acción robótica.
- Latencia y throughput: no disponibles. La model card no reporta mediciones; la ejecución se describe a 30 FPS (frecuencia del dataset de entrenamiento) con `--duration=60` como ejemplo de rollout.
- Entrenamiento: el ejemplo de `lerobot-train` recomienda `--policy.device=cuda`, con batch 8 y 40.000 pasos; no se documenta tiempo de entrenamiento ni requisitos de memoria para training.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `May62987/act_pickandplace_82ep_finetune` (este) | 51,7 M | no aplica (control robótico) | sin evaluación publicada | no disponible | publicado, 0 descargas |
| `May62987/act_pickandplace_20261217_183237_360p` (modelo base) | no disponible | no aplica | sin evaluación publicada | no disponible | publicado, en Hub |
| Otras políticas ACT en LeRobot | variable (≈ 50 M típicamente) | no aplica | dependen del dataset | según repo (MIT en LeRobot upstream) | en Hub |
| Rotaciones de políticas de imitación equivalentes (p. ej. Diffusion Policy, VQ-BeT) | no disponible | no aplica | no disponible | según implementación | parcialmente disponibles en LeRobot |

Nota: no se han encontrado en la información proporcionada comparativas numéricas entre este modelo y alternativas; las filas anteriores son informativas.

## Limitaciones y advertencias

- Licencia no declarada: no consta permiso explícito de uso comercial ni de redistribución; debe contactarse al autor antes de producción.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que el rendimiento es desconocido más allá de que la model card indica que alcanzó el objetivo de entrenamiento (no cuantificado).
- Especialización muy estrecha: el modelo solo ha visto 82 episodios de "recoger cojín negro y poner en caja" con un robot `so_follower` y dos cámaras concretas; el rendimiento fuera de esa configuración (otro robot, otros objetos, iluminación distinta) no está garantizado.
- Sensibilidad a la instrucción de tarea: la model card indica que `--task` debe coincidir con las instrucciones vistas (existen dos variantes muy parecidas); diferencias de formato pueden degradar el comportamiento.
- Cámaras y claves de observación rígidas: las claves `observation.images.TopView` y `observation.images.Claw` y las resoluciones 360×640 y 480×640 deben respetarse; usar otras resoluciones o nombres requiere reentrenar.
- Riesgo de sobreajuste al dataset pequeño: 40.000 pasos sobre 82 episodios y batch 8 con LR 1e-5 sugiere riesgo de sobreajuste; sin evaluación no se puede descartar.
- No aplica a tareas de lenguaje: no es un LLM ni un VLM conversacional; no admite tool calling ni razonamiento textual.
- 0 descargas y 0 likes: no ha sido validado por terceros; debe tratarse como un experimento personal.
- Sin cuantizaciones ni formato GGUF documentados: el despliegue está acoplado a `lerobot` y a safetensors.
- Posible sesgo por la escena de captura: si los datos se grabaron siempre en la misma ubicación, iluminación y con el mismo operador, el modelo puede fallar ante variaciones reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/May62987/act_pickandplace_82ep_finetune
- Modelo base (fine-tuned from): https://huggingface.co/May62987/act_pickandplace_20261217_183237_360p
- Dataset de entrenamiento: https://huggingface.co/datasets/May62987/pickandplace_20261217_150915
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=May62987/pickandplace_20261217_150915
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot (índice): https://huggingface.co/docs/lerobot/index
- Guía de instalación LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
