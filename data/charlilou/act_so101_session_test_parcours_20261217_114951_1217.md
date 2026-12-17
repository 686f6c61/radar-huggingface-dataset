# charlilou/act_so101_session_test_parcours_20261217_114951_1217

## Resumen

`charlilou/act_so101_session_test_parcours_20261217_114951_1217` es una política de robótica basada en Action Chunking with Transformers (ACT), un método de aprendizaje por imitación que predice bloques cortos de acciones en lugar de pasos individuales. El modelo ha sido entrenado y publicado en el Hub mediante LeRobot, la librería de Hugging Face para aprendizaje automático en robótica del mundo real, y está asociado al robot `so_follower` con dos cámaras (`top` y `wrist`).

La política toma como entrada el estado del robot (vector de 6 dimensiones) y dos imágenes RGB de 480x640 píxeles, y produce como salida un vector de acción de 6 dimensiones. El entrenamiento se realizó sobre un dataset propio del autor con solo 2 episodios y 493 fotogramas a 30 FPS, lo que indica que se trata de un experimento de validación de pipeline más que de un modelo listo para producción.

Con 51.668.614 parámetros y un tamaño de repositorio de 0,2 GB, este modelo es relevante como ejemplo reproducible del flujo completo de LeRobot (grabación de datos, entrenamiento y despliegue con `lerobot-rollout`) y como referencia del método ACT, citado en el paper arXiv:2304.13705.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de robótica, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Entradas | `observation.state` (6,), `observation.images.top` (3, 480, 640), `observation.images.wrist` (3, 480, 640) |
| Salidas | `action` (6,) |
| Tipo de robot | `so_follower` |
| Camaras | `top`, `wrist` |
| Libreria | lerobot |
| Pipeline | robotics |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un codificador visual y un transformer para predecir "chunks" de acciones (secuencias cortas de comandos) en lugar de una única acción por paso. Esta formulación reduce el error de acumulación típico de las políticas paso a paso y permite ejecutar movimientos más suaves y coherentes. La política consume el estado articular del robot y dos vistas de cámara (superior y de muñeca) y emite un vector de acción de 6 grados de libertad.

El entrenamiento se realizó con LeRobot 0.7.1 sobre el dataset `charlilou/so101_session_test_parcours_20261217_114951`, compuesto por 2 episodios y 493 fotogramas a 30 FPS, con la tarea "Test_mi_parcour". La configuración fue de 200 pasos de entrenamiento, batch size 16, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se especifica si hubo aumento de datos, regularización o fases de refinamiento adicionales.

## Capacidades

- Predicción de chunks de acciones para control robótico de un robot `so_follower` de 6 grados de libertad.
- Fusión de observaciones multimodales: estado articular (6,) y dos cámaras RGB de 480x640.
- Ejecución autónoma de la tarea "Test_mi_parcour" mediante `lerobot-rollout` con estrategia `base`.
- Aprendizaje por imitación a partir de datos de teleoperación.
- Integración nativa con el ecosistema LeRobot (entrenamiento, evaluación y despliegue).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es una política de control, no un modelo de lenguaje.

## Casos de uso

- Validación de pipeline de imitación en robótica: el modelo sirve para comprobar de extremo a extremo el flujo `lerobot-train` → Hub → `lerobot-rollout` antes de escalar a datasets mayores, gracias a su bajo coste de entrenamiento (200 pasos, 493 fotogramas).
- Reproducción de una trayectoria concreta ("Test_mi_parcour") en un robot `so_follower` equipado con cámara superior y de muñeca, usando el comando de rollout documentado en la model card.
- Punto de partida para fine-tuning con datos propios: al estar en formato LeRobot y safetensors, se puede reentrenar con `--policy.type=act` sobre un dataset nuevo sin reconfigurar la arquitectura.
- Docencia y experimentación en aprendizaje por imitación: el modelo ilustra el método ACT con un caso mínimo reproducible de 2 episodios y 30 FPS.
- Benchmark interno de infraestructura de inferencia robótica: permite medir latencia y throughput de `lerobot-rollout` en el hardware del usuario antes de desplegar políticas más grandes.
- Pruebas de integración de hardware: verificar puertos, índices de cámara y calibración del robot `so_follower` con una política conocida antes de entrenar tareas más complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors (0,2 GB de repo), la inferencia cabe holgadamente en cualquier GPU consumer moderna (por debajo de 2 GB en fp32, menos aún en fp16).
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; el cuello de botella real será el procesamiento de las dos cámaras de 480x640 a 30 FPS, no el modelo.
- Cabe en GPU consumer: sí, en cualquier RTX o equivalente; también es viable en CPU para pruebas.
- Opciones de despliegue: `lerobot-rollout` (estrategia `base`) es el método documentado; el resto del ecosistema LeRobot.
- Latencia y throughput estimados: no disponibles; dependen del robot, las cámaras y el hardware de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `charlilou/act_so101_session_test_parcours_20261217_114951_1217` | 51,7 M | no aplica (política) | sin evaluación publicada | no disponible | Hugging Face Hub |
| Políticas ACT de referencia en LeRobot | no disponible | no aplica | no disponible | no disponible | Hugging Face Hub / LeRobot |
| Políticas Diffusion Policy en LeRobot | no disponible | no aplica | no disponible | no disponible | Hugging Face Hub / LeRobot |

No se dispone de datos comparativos publicados en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Entrenado con solo 2 episodios y 493 fotogramas: la generalización a posiciones, iluminación o distractores distintos es muy limitada.
- Sin resultados de evaluación en robot real: no hay evidencia publicada de tasa de éxito.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- La tarea "Test_mi_parcour" es específica del montaje del autor; el modelo no es transferible sin reentrenamiento.
- Depende de la correspondencia exacta de nombres de cámara (`top`, `wrist`) y de la calibración del robot `so_follower`.
- Riesgo de sobreajuste alto dado el tamaño del dataset y el número de pasos de entrenamiento.
- No es un modelo de lenguaje: no admite prompts textuales, tool calling ni razonamiento; cualquier uso fuera del control robótico no está soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/charlilou/act_so101_session_test_parcours_20261217_114951_1217
- Dataset de entrenamiento: https://huggingface.co/datasets/charlilou/so101_session_test_parcours_20261217_114951
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=charlilou/so101_session_test_parcours_20261217_114951
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
