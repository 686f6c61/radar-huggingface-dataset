# Ishaan-codes11/act_wristpol_only

## Resumen

`act_wristpol_only` es una política de imitación basada en Action Chunking with Transformers (ACT), publicada por el usuario Ishaan-codes11 en el Hub de Hugging Face y entrenada con la librería LeRobot. El modelo no es un modelo de lenguaje: es un controlador robótico que, a partir del estado articular y de dos cámaras (muñeca y polarización), predice un chunk de acciones de 6 dimensiones para un robot `so_follower` (tipo SO-100/SO-101). Resuelve una tarea concreta de manipulación: recoger una taza de cristal y colocarla en una zona roja.

La arquitectura corresponde al método ACT descrito en el paper arXiv:2304.13705, que combina un backbone transformer con un decodificador de chunks de acción y una cabeza de estilo CVAE para modelar la multimodalidad de las demostraciones. El checkpoint tiene 51.668.614 parámetros y ocupa aproximadamente 0,2 GB en el repositorio, en formato safetensors.

Su relevancia es acotada pero práctica: sirve como ejemplo reproducible de un pipeline completo de imitación con LeRobot (grabación de datos, entrenamiento con 30 000 pasos y despliegue con `lerobot-rollout`) para una tarea de pick-and-place con dos vistas, incluyendo una cámara de polarización que aporta información sobre reflexiones y transparencias del cristal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con cabeza CVAE para chunks de acción |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de imitación por observación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

El modelo implementa ACT, un método de aprendizaje por imitación que predice chunks de acciones de longitud fija en lugar de acciones individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. La entrada combina el estado propioceptivo (`observation.state`, vector de 6 componentes) con dos imágenes RGB de 480x640: `observation.images.wrist` (cámara en la muñeca) y `observation.images.polarization` (cámara con filtro de polarización). La salida es un vector de acción de 6 componentes compatible con el robot `so_follower`.

El entrenamiento se realizó con LeRobot 0.6.2 sobre el dataset `Ishaan-codes11/pick_place_glass_cup_combo11_wristpol_only_20261213`, compuesto por 50 episodios y 14 235 frames a 30 FPS de la tarea "Pick up the glass cup and place it in the red area". La configuración registrada es de 30 000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta el uso de RLHF, DPO ni datos externos al dataset citado.

## Capacidades

- Control robótico por imitación para una única tarea: recoger una taza de cristal y depositarla en una zona roja.
- Predicción de chunks de acción (no de pasos aislados), lo que aporta suavidad y consistencia temporal.
- Fusión de información visual de dos cámaras: vista de muñeca y vista con polarización, útil para objetos transparentes o reflectantes.
- Condicionamiento por instrucción textual de tarea (`--task`), aunque el modelo está entrenado para una sola frase.
- Integración nativa con el ecosistema LeRobot: `lerobot-rollout` para inferencia y `lerobot-train` para reentrenamiento.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Pick-and-place de laboratorio con robot SO-100/SO-101: el modelo ejecuta la secuencia completa de agarre y colocación sobre una zona marcada, aprovechando que el chunk de acciones reduce el jitter en el control articular.
- Manipulación de objetos transparentes: la cámara de polarización permite distinguir bordes y reflexiones de la taza de cristal, un escenario donde la visión RGB convencional suele fallar.
- Punto de partida para fine-tuning en tareas similares: el checkpoint sirve como inicialización para reentrenar con `lerobot-train` sobre nuevos datasets de pick-and-place con el mismo robot y configuración de cámaras.
- Validación de pipelines de imitación: útil como referencia reproducible para comparar hiperparámetros (pasos, batch, learning rate) en experimentos de ACT con LeRobot 0.6.2.
- Docencia y demostraciones de aprendizaje por imitación: el repositorio incluye comandos completos de rollout y entrenamiento, lo que facilita reproducir el flujo en cursos o talleres.
- Benchmark interno de hardware de bajo coste: al tener 51,7 M de parámetros y 0,2 GB de pesos, permite medir latencia de inferencia en GPUs consumer o incluso en CPU para políticas robóticas pequeñas.
- Recolección de datos asistida: combinado con el dataset de 50 episodios, sirve para estudiar cuánta demostración es necesaria para una tarea de precisión con objetos frágiles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa unos 0,2 GB en safetensors (51,7 M de parámetros en fp32); en la práctica la política cabe holgadamente en menos de 1 GB de VRAM, incluyendo buffers de las dos cámaras a 480x640.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; no se requiere A100 ni H100. Una RTX 3060, RTX 4060 o RTX 4090 funcionan sin problema.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en GPUs integradas con soporte CUDA.
- Opciones de despliegue: `lerobot-rollout` (flujo oficial documentado), con `--policy.path=Ishaan-codes11/act_wristpol_only`; el entrenamiento se hace con `lerobot-train` y `--policy.device=cuda`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El control opera a 30 FPS según el dataset, pero no se publican mediciones de latencia por chunk.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Ishaan-codes11/act_wristpol_only` | ACT (LeRobot) | 51,7 M | no aplica | apache-2.0 | Hugging Face Hub |
| Políticas ACT genéricas de LeRobot | ACT (LeRobot) | variable | no aplica | apache-2.0 (segun checkpoint) | Hugging Face Hub |
| Políticas Diffusion Policy (LeRobot) | Diffusion Policy | variable | no aplica | variable | Hugging Face Hub |
| Políticas pi0 / SmolVLA (LeRobot) | VLA | cientos de M a miles de M | texto + imagen | variable | Hugging Face Hub |

La comparación cuantitativa de rendimiento no está disponible porque este checkpoint no publica tasas de éxito. Frente a Diffusion Policy, ACT tiende a ser más ligero y rápido en inferencia al predecir chunks de una sola pasada; frente a VLA como pi0 o SmolVLA, este modelo es mucho más pequeño pero está especializado en una única tarea y no generaliza a instrucciones nuevas.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado con 50 episodios de una única tarea y un único robot (`so_follower`); se espera un rendimiento pobre fuera de esa distribución (posiciones, iluminación, objetos o robots distintos).
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero sí existe riesgo de acciones erróneas o inseguras cuando la observación se aleja de los datos de entrenamiento.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; la instrucción textual es fija ("Pick up the glass cup and place it in the red area") y no hay soporte multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo depende de LeRobot y del método ACT, cuyas citas se recomiendan en la model card.
- Caveats para producción: no hay tasas de éxito publicadas; las cámaras deben llamarse exactamente `wrist` y `polarization` y entregar imágenes de 480x640 a 30 FPS; el estado articular debe ser un vector de 6 componentes; no se documenta robustez ante cambios de cámara, calibración o robot.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ishaan-codes11/act_wristpol_only
- Dataset de entrenamiento: https://huggingface.co/datasets/Ishaan-codes11/pick_place_glass_cup_combo11_wristpol_only_20261213
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Ishaan-codes11/pick_place_glass_cup_combo11_wristpol_only_20261213
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
