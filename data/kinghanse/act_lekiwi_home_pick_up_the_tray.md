# kinghanse/act_lekiwi_home_pick_up_the_tray

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de composición acumulado en tareas de manipulación robótica. Este repositorio concreto, publicado por el usuario kinghanse, contiene una política ACT entrenada con LeRobot sobre el robot lekiwi_client para la tarea "Take the tray from the home.".

El modelo es una política de robótica orientada a control visuomotor: consume el estado de las articulaciones (9 dimensiones) y dos flujos de imagen (cámara frontal y de muñeca, 480x640) y produce un vector de acción de 9 dimensiones. No es un modelo de lenguaje: es un transformer pequeño (51,7 millones de parámetros) especializado en una única tarea doméstica, entrenado a partir de 21 episodios de teleoperación (10.615 frames a 30 FPS).

Su relevancia es la de un ejemplo reproducible del flujo de trabajo de imitación end-to-end con LeRobot: dataset público, configuración de entrenamiento documentada y política ejecutable con el comando `lerobot-rollout`. Es un artefacto de investigación y demostración, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.674.761 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación definida por el chunking de acciones) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (modelo visuomotor, sin interfaz de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | lekiwi_client |
| Camaras | front, wrist (3, 480, 640) cada una |
| Entrada observation.state | (9,) |
| Salida action | (9,) |
| Tamano del repo | 0,2 GB |
| Libreria | lerobot 0.6.0 |

## Arquitectura y entrenamiento

ACT combina un backbone visual (codificador de imágenes por cada cámara) con un transformer que modela la secuencia de observaciones y genera un chunk de acciones futuras de una sola pasada. La predicción por chunks mitiga el problema de acumulación de errores típico de las políticas paso a paso y permite un control más suave. La política recibe `observation.state` (9 valores) y dos imágenes de 3x480x640 (cámaras frontal y de muñeca) y emite un vector de acción de 9 dimensiones.

El entrenamiento se realizó con LeRobot 0.6.0 sobre el dataset `kinghanse/lekiwi_home_pick_up_the_tray`: 21 episodios, 10.615 frames a 30 FPS, tarea única "Take the tray from the home.". Configuración: 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta en la model card el uso de RLHF, DPO ni aumentos de datos; se trata de aprendizaje por imitación supervisado a partir de demostraciones teleoperadas.

## Capacidades

- Control visuomotor de manipulación: genera comandos de 9 dimensiones para el robot lekiwi_client a partir de estado y dos cámaras.
- Aprendizaje por imitación de una tarea concreta: recoger la bandeja del hogar ("Take the tray from the home.").
- Predicción de chunks de acciones para movimiento más estable que el control paso a paso.
- Percepción multimodal limitada a dos flujos RGB (frontal y muñeca).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades de lenguaje, generación de texto, código ni matemáticas.
- No dispone de modo thinking, visión general, audio ni otras modalidades.

## Casos de uso

- Reproducción de la política en hardware real: ejecutar `lerobot-rollout` con `--policy.path=kinghanse/act_lekiwi_home_pick_up_the_tray` sobre un lekiwi_client para recoger una bandeja, usando las cámaras front y wrist configuradas a 640x480 y 30 FPS.
- Base para fine-tuning en tareas domésticas similares: reentrenar con `lerobot-train --policy.type=act` sobre nuevos datasets de teleoperación para adaptar la política a otras bandejas u objetos.
- Referencia docente de imitación end-to-end: usar el par dataset-política como ejemplo completo del pipeline de LeRobot (grabación, entrenamiento, despliegue) en cursos o talleres de robótica.
- Evaluación de infraestructura de robótica: probar la cadena de inferencia (cámaras OpenCV, puerto del robot, latencia) antes de invertir en datasets mayores.
- Benchmark interno de políticas ACT: comparar éxito y suavidad de trayectorias frente a políticas entrenadas con más episodios o distintas configuraciones.
- Prototipado de asistentes domésticos de recogida: integrar la política como componente de un sistema mayor que orqueste varias tareas de manipulación sobre el mismo robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que aún no se han aportado resultados de evaluación en robot real (tabla de trials/successes vacía).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,7 millones de parámetros y pesos safetensors, el modelo cabe holgadamente en menos de 1 GB en FP32 y en torno a unos cientos de MB en FP16.
- GPU recomendadas: cualquier GPU con CUDA, incluidas RTX 3060, RTX 4090, A100 o H100; el cuello de botella es la captura de vídeo y el control del robot, no el modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso podría ejecutarse en CPU para pruebas.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para entrenamiento), con soporte de `--policy.device=cuda`.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware, de las cámaras y del robot.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_lekiwi_home_pick_up_the_tray (este) | 51,7 M | ACT / imitación | Recoger bandeja (lekiwi_client) | apache-2.0 | Hugging Face, 23 descargas |
| Otras políticas ACT en LeRobot Hub | variable | ACT / imitación | Tareas diversas | generalmente apache-2.0 | Hugging Face |
| Políticas Diffusion Policy en LeRobot | variable | difusión / imitación | Manipulación | variable | Hugging Face |
| Políticas VLA (p. ej. familias vision-language-action) | cientos de M a miles de M | VLA | Manipulación generalista | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 21 episodios y una única tarea; la generalización a otras posiciones, iluminaciones, objetos o robots del mismo tipo es muy limitada.
- Sin resultados de evaluación publicados: se desconoce la tasa de éxito real en robot.
- Depende de la configuración exacta de cámaras (nombres `front` y `wrist`, resolución 640x480, 30 FPS) y del robot lekiwi_client; cambios en el montaje degradan el rendimiento.
- No es un modelo de lenguaje: no admite instrucciones en lenguaje natural más allá de la etiqueta de tarea fija.
- Riesgo de sobreajuste al dataset de demostración y de fallos ante distracciones visuales o cambios de iluminación.
- Licencia apache-2.0 permite uso comercial, pero la responsabilidad sobre seguridad física del robot recae en el integrador; no hay garantías de comportamiento seguro.
- Sin información sobre sesgos demográficos o de otro tipo; al ser un modelo visuomotor, los sesgos relevantes son de distribución visual y de entorno.
- El repositorio tiene muy poca tracción (23 descargas, 0 likes) y no está validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kinghanse/act_lekiwi_home_pick_up_the_tray
- Dataset de entrenamiento: https://huggingface.co/datasets/kinghanse/lekiwi_home_pick_up_the_tray
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=kinghanse/lekiwi_home_pick_up_the_tray
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
