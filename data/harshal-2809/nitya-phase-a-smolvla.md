# Harshal-2809/nitya-phase-a-smolvla

## Resumen

nitya-phase-a-smolvla es un modelo de tipo vision-language-action (VLA) para control robótico, desarrollado por el usuario Harshal-2809 y publicado en Hugging Face. Se trata de un fine-tuning del modelo base lerobot/smolvla_base, la implementación compacta de SmolVLA presentada en el paper arXiv:2506.01844, que combina percepción visual, comprensión del lenguaje y generación de acciones motoras en un único modelo desplegable en hardware de consumo.

El modelo está entrenado específicamente para una tarea de manipulación sobre un robot de tipo so_follower: recoger un artículo y mostrar su etiqueta a la cámara. Consume el estado articular de 6 dimensiones junto con tres flujos de imagen de 256x256 píxeles y produce un vector de acción de 6 dimensiones. Con 450 millones de parámetros y un tamaño de repositorio de 0,9 GB, es un modelo ligero pensado para inferencia en tiempo real a 30 FPS.

Su relevancia radica en que demuestra el flujo completo de fine-tuning de SmolVLA con LeRobot sobre un dataset propio de 25 episodios y 31.629 frames, lo que lo convierte en un ejemplo práctico de adaptación de políticas VLA a tareas concretas de manipulación doméstica con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA), basada en transformers con codificador visual y decodificador de acciones |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea se proporcionan en inglés en los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | LeRobot 0.7.1 |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | so_follower |
| Camaras | front, external (3 entradas visuales de 3x256x256) |
| Entrada de estado | observation.state (6,) |
| Salida de accion | action (6,) |
| Tamano del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA descrita en el paper arXiv:2506.01844: un modelo VLA compacto que integra un codificador visual, un codificador de lenguaje y un decodificador de acciones en un único transformer, diseñado para reducir el coste computacional frente a VLA de mayor tamaño y permitir su despliegue en hardware de consumo. Procesa tres cámaras simultáneamente (observation.images.camera1, camera2 y camera3) a resolución 256x256, junto con el estado articular de 6 dimensiones, y emite acciones de 6 dimensiones.

El fine-tuning se realizó sobre el dataset Harshal-2809/nitya-baby-laundry-phase-a, compuesto por 25 episodios y 31.629 frames grabados a 30 FPS, con la tarea "pick up the item and show the tag to the camera". La configuración de entrenamiento fue de 20.000 pasos, batch size 64, optimizador AdamW, learning rate 1e-4 y semilla 1000, usando LeRobot 0.7.1. No se especifica en la información disponible si hubo RLHF, DPO ni detalles sobre la composición del dataset más allá del número de episodios y frames.

## Capacidades

- Generación de acciones motoras de 6 dimensiones para control de un robot so_follower a partir de observaciones visuales y de estado.
- Percepción visual multi-cámara: procesa tres flujos de imagen de 256x256 píxeles de forma simultánea.
- Comprensión de instrucciones de tarea en lenguaje natural (por ejemplo, "pick up the item and show the tag to the camera").
- Ejecución de políticas de imitación entrenadas mediante aprendizaje por imitación supervisado.
- Inferencia en tiempo real a 30 FPS, coherente con la tasa de captura del dataset de entrenamiento.
- Despliegue en hardware de consumo según las características del modelo base SmolVLA.
- No dispone de tool calling, function calling, capacidades de agente multi-paso, visión general, audio ni modo de razonamiento extendido; su alcance es exclusivamente el control robótico de la tarea entrenada.

## Casos de uso

- Manipulación doméstica de ropa infantil: el modelo recoge una prenda y la presenta ante la cámara para mostrar su etiqueta, que es exactamente la tarea para la que fue entrenado, con 25 episodios de demostración como base.
- Automatización de inspección de etiquetas: en un pipeline de control de calidad textil, el robot puede levantar cada artículo y orientarlo hacia la cámara para que un sistema de OCR posterior lea la etiqueta, usando este modelo como etapa de manipulación.
- Base para fine-tuning en tareas de pick-and-place: al estar construido sobre lerobot/smolvla_base y usar LeRobot, sirve como punto de partida reproducible para adaptar la política a nuevas tareas de recogida y presentación de objetos.
- Investigación en aprendizaje por imitación: el repositorio documenta la configuración exacta de entrenamiento (20.000 pasos, batch 64, AdamW, lr 1e-4), lo que facilita experimentos de reproducibilidad y ablaciones sobre el número de episodios o la resolución de cámara.
- Prototipado de robots de bajo coste: con 450 millones de parámetros y 0,9 GB de pesos, el modelo puede ejecutarse en estaciones de trabajo con GPU de consumo, adecuado para laboratorios con presupuesto limitado que usen el robot so_follower de LeRobot.
- Demostraciones educativas de VLA: el flujo lerobot-rollout permite ejecutar la política durante una duración fija y grabar vídeo, útil para docencia y para validar la integración de cámaras y calibración del robot antes de entrenar políticas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política y deja una tabla de evaluación sin rellenar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros en safetensors, los pesos ocupan aproximadamente 0,9 GB en precisión de 16 bits, por lo que la VRAM necesaria para inferencia es modesta y dominada por los buffers de las tres cámaras de 256x256.
- GPU recomendadas: no disponible en la información proporcionada; el modelo base SmolVLA está diseñado para hardware de consumo según la model card.
- Cabe en GPU de consumo: sí, según la afirmación de la model card de que SmolVLA puede desplegarse en hardware de consumo; no se especifican modelos concretos.
- Opciones de despliegue: LeRobot (comando lerobot-rollout con --strategy.type=base), con soporte de dispositivo CUDA en entrenamiento (--policy.device=cuda); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles; el dataset se grabó a 30 FPS y el robot opera a esa cadencia, pero no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nitya-phase-a-smolvla | 450 M | no disponible | Manipulación robótica (mostrar etiqueta) | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA general para robótica | no disponible | Hugging Face |
| Políticas ACT de LeRobot | no disponible | no disponible | Imitación robótica | no disponible | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado para una única tarea ("pick up the item and show the tag to the camera") y un único tipo de robot (so_follower); no generaliza a otras tareas sin fine-tuning adicional.
- El dataset de entrenamiento es muy reducido (25 episodios, 31.629 frames), lo que aumenta el riesgo de sobreajuste y de baja robustez ante cambios de iluminación, posición de objetos o distracciones.
- No se han publicado resultados de evaluación en robot real, por lo que se desconoce la tasa de éxito de la política.
- Las cámaras deben coincidir con los nombres y la configuración de las observaciones de entrenamiento (front, external, tres flujos de 256x256); una configuración distinta puede degradar el rendimiento o impedir la ejecución.
- No se documentan sesgos conocidos ni riesgos de alucinación en el sentido de modelos de lenguaje, pero al ser un modelo de control físico existe riesgo de movimientos erráticos que requieren supervisión y parada de emergencia.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales sobre el dataset de entrenamiento ni sobre el modelo base.
- No se dispone de información sobre idiomas soportados; las instrucciones de tarea se proporcionan en inglés en los ejemplos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harshal-2809/nitya-phase-a-smolvla
- Dataset de entrenamiento: https://huggingface.co/datasets/Harshal-2809/nitya-baby-laundry-phase-a
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA de LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Harshal-2809/nitya-baby-laundry-phase-a
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
