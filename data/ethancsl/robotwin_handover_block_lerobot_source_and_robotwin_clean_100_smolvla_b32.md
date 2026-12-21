# ethanCSL/robotwin_handover_block_lerobot_source_and_robotwin_clean_100_smolvla_b32

## Resumen
Este repositorio contiene una política de visión-lenguaje-acción (VLA) llamada SmolVLA, afinada por el usuario ethanCSL a partir del modelo base `lerobot/smolvla_base`. El modelo resuelve una tarea robótica concreta de manipulación bimanual: coger un bloque rojo con el brazo izquierdo, pasarlo al brazo derecho y depositarlo sobre una almohadilla azul. Está entrenado sobre el dataset `robotwin_handover_block_lerobot_source_and_robotwin_clean_100`, con 110 episodios y 31 153 fotogramas a 30 FPS.

SmolVLA se presenta en el paper asociado (arXiv:2506.01844) como un modelo VLA compacto y eficiente, con unos 450 millones de parámetros, pensado para despliegue en hardware de consumo. El repositorio ocupa 0,9 GB en formato safetensors y se distribuye con licencia Apache 2.0, lo que facilita su reutilización y adaptación.

Su relevancia radica en que demuestra el flujo completo de LeRobot: un modelo base pequeño, un dataset de demostraciones y un checkpoint listo para ejecutar en un robot ALOHA con tres cámaras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en SmolVLA, con backbone de visión y lenguaje y cabeza de acciones; detalles internos no disponibles |
| Parametros totales | 450.046.176 (≈450 M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de la tarea están en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura SmolVLA descrita en arXiv:2506.01844: un modelo de visión-lenguaje-acción compacto que combina percepción visual, comprensión del lenguaje y predicción de acciones. El checkpoint se ha afinado desde `lerobot/smolvla_base` mediante LeRobot, con la etiqueta `base_model:finetune:lerobot/smolvla_base`.

La entrada del modelo es multimodal: un vector de estado de 6 dimensiones (`observation.state`) y tres imágenes RGB de 256×256 píxeles procedentes de las cámaras `cam_high`, `cam_left_wrist` y `cam_right_wrist`. La salida es un vector de acción de 14 dimensiones (`action`), correspondiente a los grados de libertad de las dos manos del robot ALOHA.

El entrenamiento se realizó sobre 110 episodios (31 153 fotogramas a 30 FPS) del dataset indicado, con múltiples variantes de instrucción en inglés para la misma tarea de traspaso del bloque. No se dispone de información sobre el número total de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades
- Control robótico bimanual: genera acciones de 14 dimensiones para un robot ALOHA.
- Percepción visual multimodal: procesa tres vistas simultáneas (cámara alta y muñecas izquierda y derecha) a 256×256.
- Condicionamiento por lenguaje: acepta instrucciones textuales en inglés que describen la tarea de manipulación.
- Ejecución de una tarea específica: traspaso de un bloque rojo del brazo izquierdo al derecho y colocación sobre una almohadilla azul.
- Integración con LeRobot: compatible con el ecosistema de entrenamiento y despliegue de LeRobot.
- No dispone de tool calling, modo de razonamiento ni capacidades de audio según la información disponible.

## Casos de uso
- Automatización de tareas de pick-and-place en laboratorio: el modelo puede ejecutar el traspaso bimanual de un objeto entre dos brazos ALOHA usando las tres cámaras como entrada, lo que permite validar políticas VLA en entornos controlados.
- Investigación en aprendizaje por imitación: sirve como checkpoint de referencia para comparar métodos de afinado de SmolVLA sobre un dataset pequeño (110 episodios).
- Prototipado de robots de bajo coste: al ser un modelo de 450 M de parámetros y 0,9 GB, puede desplegarse en GPUs de consumo para pruebas de política en tiempo real.
- Generación de datos sintéticos y evaluación: puede usarse para reproducir la tarea de handover y medir tasas de éxito antes de escalar a tareas más complejas.
- Educación y demostraciones: permite ilustrar el pipeline completo de LeRobot (dataset, entrenamiento, inferencia) en cursos o talleres de robótica.
- Base para fine-tuning en tareas similares: al estar bajo Apache 2.0, se puede reentrenar con nuevos datasets de manipulación bimanual sin restricciones comerciales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 450 M de parámetros en safetensors (0,9 GB), la inferencia en precisión completa rondaría los 2-3 GB, y en cuantización de 8 o 4 bits podría bajar de 1-2 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño del checkpoint.
- Opciones de despliegue: LeRobot (librería nativa); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (SmolVLA afinado) | ≈450 M | no disponible | Handover bimanual ALOHA | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | ≈450 M (según modelo base) | no disponible | VLA general | Apache 2.0 | Hugging Face |
| Otros VLA (p. ej. OpenVLA, RT-2) | no disponible en la información | no disponible | Manipulación general | no disponible | no disponible |

La comparación con OpenVLA o RT-2 no puede cuantificarse porque la información proporcionada no incluye sus especificaciones; se indica como no disponible.

## Limitaciones y advertencias
- El modelo está especializado en una única tarea (handover de bloque rojo a almohadilla azul) y un único tipo de robot (ALOHA); no se espera generalización a otras tareas sin reentrenamiento.
- Las instrucciones de entrenamiento están en inglés; no hay evidencia de soporte multilingüe.
- No se han publicado métricas de éxito, benchmarks ni evaluación cuantitativa, por lo que el rendimiento real es desconocido.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; en políticas robóticas el riesgo se manifiesta como acciones erróneas o inseguras.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base y el dataset pueden tener sus propias condiciones que conviene revisar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- No se especifican requisitos de hardware ni latencias, por lo que el despliegue en producción requiere validación propia.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ethanCSL/robotwin_handover_block_lerobot_source_and_robotwin_clean_100_smolvla_b32
- Dataset: https://huggingface.co/datasets/ethanCSL/robotwin_handover_block_lerobot_source_and_robotwin_clean_100
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Guía LeRobot SmolVLA: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Resultado de búsqueda web no relacionado (bridges de 0x.org): https://0x.org/post/blockchain-bridges-explained
