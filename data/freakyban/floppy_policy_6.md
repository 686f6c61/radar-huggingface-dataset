# Freakyban/Floppy_policy_6

## Resumen

Floppy_policy_6 es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT) y publicada en el Hub de Hugging Face por el usuario Freakyban dentro del ecosistema LeRobot. El modelo predice fragmentos cortos de acciones (chunks) en lugar de pasos individuales, una formulación que reduce el error de acumulación y suele lograr tasas de éxito altas en tareas de manipulación aprendidas de datos teleoperados.

La política está especializada en una única tarea: "put the cube in the box green" (introducir un cubo en una caja verde). Consume el estado articular del robot (vector de 6 dimensiones) y dos cámaras (vista superior y vista de muñeca, 3x480x640 cada una), y produce un vector de acción de 6 dimensiones. Se entrenó sobre 50 episodios y 17.612 fotogramas a 30 FPS con el robot `so_follower`, lo que la convierte en un ejemplo típico de política de imitación de propósito muy acotado.

Su relevancia es práctica: sirve como referencia reproducible de un pipeline completo de LeRobot (grabación de datos, entrenamiento ACT y despliegue con `lerobot-rollout`) para quien quiera validar hardware SO-100/SO-101 y el flujo de trabajo de imitación antes de escalar a tareas más complejas. No es un modelo de lenguaje ni un modelo fundacional multimodal: es un controlador visual-motor específico de tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de chunks de acción |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación por fotograma) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Tipo de robot | so_follower |
| Camaras | top, wrist (3x480x640 cada una) |
| Entrada de estado | observation.state, shape (6,) |
| Salida de accion | action, shape (6,) |
| Tamano del repositorio | 0,2 GB |
| Dataset de entrenamiento | Freakyban/Floppy_Woopy_cube_20261217_130218 (50 episodios, 17.612 fotogramas, 30 FPS) |
| Tarea | "put the cube in the box green" |
| Pasos de entrenamiento | 100.000 |
| Batch size | 8 |
| Optimizador | AdamW |
| Learning rate | 1e-05 |
| Semilla | 1000 |
| Version de LeRobot | 0.7.2 |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-17 |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers), descrito en el paper arXiv:2304.13705, es un método de aprendizaje por imitación que combina un codificador visual (procesa las imágenes de las cámaras `top` y `wrist`) con un transformer que actúa como decodificador de una secuencia de acciones. En lugar de predecir una sola acción por paso, el modelo genera un chunk de K acciones futuras, lo que mitiga el problema de compounding error típico de las políticas paso a paso y permite ejecutar movimientos más suaves. El modelo tiene 51.668.614 parámetros en total y se distribuye en safetensors dentro de un repositorio de 0,2 GB.

El entrenamiento se realizó con LeRobot 0.7.2 sobre el dataset `Freakyban/Floppy_Woopy_cube_20261217_130218`, compuesto por 50 episodios teleoperados, 17.612 fotogramas a 30 FPS y una única instrucción de tarea. La configuración registrada es de 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta el uso de RLHF, DPO ni fine-tuning posterior; se trata de imitación supervisada pura sobre demostraciones. Tampoco se especifican aumentos de datos, número de tokens (no aplica) ni detalles del backbone visual empleado.

## Capacidades

- Control robótico por imitación para una tarea de manipulación concreta: introducir un cubo en una caja verde.
- Predicción de chunks de acción (no de pasos aislados), lo que aporta trayectorias más coherentes.
- Fusión de dos vistas visuales (`top` y `wrist`) con el estado articular del robot (6 dimensiones).
- Salida de acciones de 6 dimensiones compatible con el robot `so_follower`.
- Ejecución en bucle con `lerobot-rollout` mediante `--strategy.type=base`.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües.
- No dispone de modo de pensamiento (thinking), visión general, audio ni generación de texto.

## Casos de uso

- Validación de un pipeline completo de LeRobot: grabar 50 episodios con el robot SO follower, entrenar ACT con `lerobot-train` y desplegar con `lerobot-rollout` para comprobar que el flujo funciona de extremo a extremo antes de escalar a tareas más difíciles.
- Demostración reproducible de manipulación pick-and-place: la política ejecuta la tarea "put the cube in the box green" con dos cámaras y estado articular, útil como ejemplo didáctico en talleres de robótica de imitación.
- Punto de partida para fine-tuning: reentrenar el modelo con más episodios o con variaciones de posición del cubo y de la caja para estudiar cómo escala la tasa de éxito con el número de demostraciones.
- Benchmark interno de hardware: medir latencia de inferencia y throughput en GPU consumer con un modelo de 51,7 M de parámetros y dos streams de vídeo a 30 FPS, para dimensionar la viabilidad de despliegues en robots de bajo coste.
- Estudio de robustez visual: evaluar cómo afectan cambios de iluminación, distractores o posiciones nuevas del cubo a una política ACT entrenada con solo 50 episodios, comparando resultados con la variante de chunk size o con un baseline de política por pasos.
- Integración en laboratorios de investigación educativa: usar el repositorio como referencia de configuración (batch 8, lr 1e-05, 100.000 pasos, semilla 1000) para reproducir experimentos de imitación con el robot `so_follower`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet", por lo que no consta tasa de éxito en robot real, ni número de ensayos, ni comparación con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros en safetensors (0,2 GB de repositorio) la inferencia en fp32 ocupa aproximadamente 0,2 GB de pesos, más el coste de procesar dos imágenes de 3x480x640 por paso, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100); el cuello de botella real es la latencia de captura de las cámaras a 30 FPS, no la memoria.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna; también es viable en CPU para pruebas, aunque con mayor latencia.
- Opciones de despliegue: `lerobot-rollout` (estrategia `base`) es el método documentado; LeRobot carga el checkpoint desde el Hub con `--policy.path=Freakyban/Floppy_policy_6`. No se documentan exportaciones a ONNX, TensorRT, vLLM ni llama.cpp.
- Latencia y throughput estimados: no disponibles; la model card no reporta tiempos de inferencia ni FPS efectivos en robot real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observacion | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Freakyban/Floppy_policy_6 | 51.668.614 | Estado (6,) + 2 imagenes 3x480x640 | No disponible | No disponible | Hugging Face (0 descargas) |
| Otras politicas ACT en LeRobot Hub | Variable (tipicamente decenas de millones) | Estado + 1-2 camaras | Variable segun tarea; no disponible para este modelo | Variable | Hugging Face |
| Politicas Diffusion Policy (LeRobot) | Variable | Estado + camaras | No disponible en esta busqueda | Variable | Hugging Face |
| Politicas pi0 / SmolVLA (LeRobot) | Mayores (modelos fundacionales) | Estado + camaras + instruccion textual | No disponible en esta busqueda | Variable | Hugging Face |

No se dispone de datos comparativos de rendimiento en la informacion proporcionada; la comparativa se limita a categoria, tamano y disponibilidad.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica si se permite uso comercial; hay que contactar con el autor antes de cualquier despliegue productivo.
- Entrenada para una unica tarea ("put the cube in the box green") y un unico tipo de robot (`so_follower`); no generaliza a otras tareas ni a otros robots sin reentrenamiento.
- Dataset muy pequeno (50 episodios, 17.612 fotogramas): alta probabilidad de sobreajuste a posiciones, iluminacion y condiciones concretas de la escena de grabacion.
- Sin resultados de evaluacion publicados: no hay evidencia reportada de tasa de éxito en robot real, por lo que el rendimiento real es desconocido.
- Sin cuantizaciones publicadas ni exportaciones a formatos alternativos (ONNX, TensorRT, GGUF): el despliegue queda ligado a LeRobot.
- Depende de que los nombres de camara (`top`, `wrist`) y el orden del vector de estado coincidan exactamente con los de entrenamiento; un desajuste en la configuracion de `lerobot-rollout` invalida la politica.
- Sin capacidades linguisticas, de razonamiento ni de vision general: no debe usarse como modelo multimodal ni como asistente.
- Riesgo de alucinacion en el sentido robótico: la política puede ejecutar acciones plausibles pero incorrectas si la escena difiere de la distribucion de entrenamiento; no hay mecanismo de deteccion de fallo documentado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay comunidad que haya validado su funcionamiento.
- El identificador del dataset y las fechas (2026-12-17) sugieren un experimento reciente y no consolidado; conviene verificar la reproducibilidad antes de citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Freakyban/Floppy_policy_6
- Dataset de entrenamiento: https://huggingface.co/datasets/Freakyban/Floppy_Woopy_cube_20261217_130218
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Freakyban/Floppy_Woopy_cube_20261217_130218
- Paper ACT (Action Chunking with Transformers): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia / rollout: https://huggingface.co/docs/lerobot/main/en/inference
