# Ishaan-codes11/pi0_combo11_pol

## Resumen

pi0_combo11_pol es un fine-tuning de política robótica basado en π₀ (Pi0), el modelo fundacional de visión-lenguaje-acción (VLA) desarrollado por Physical Intelligence. Lo publica el usuario Ishaan-codes11 en Hugging Face mediante la librería LeRobot de Hugging Face, que adapta la implementación original del repositorio OpenPI. El modelo parte de lerobot/pi0_base y se ha especializado en una única tarea de manipulación: coger una taza de cristal y colocarla en una zona roja.

La relevancia de esta ficha es acotada: no se trata de un modelo generalista nuevo, sino de un checkpoint de imitación entrenado sobre un dataset propio de 50 episodios (14.235 fotogramas a 30 FPS) para un robot de tipo `so_follower` con tres cámaras (frontal, muñeca y polarización). Tiene 4.028.019.472 parámetros y un tamaño de repositorio de 8,9 GB en formato safetensors.

Al ser un derivado de π₀, hereda la arquitectura VLA del modelo base, pero su utilidad práctica está limitada al dominio concreto de la tarea y del hardware con el que se recogieron los datos. Es un ejemplo típico de flujo LeRobot de aprendizaje por imitación de extremo a extremo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) derivada de π₀, implementación LeRobot/OpenPI |
| Parámetros totales | 4.028.019.472 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea se proporcionan en lenguaje natural, pero no se declaran idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de lerobot/pi0_base, la implementación en LeRobot del π₀ de Physical Intelligence. π₀ es una política generalista visión-lenguaje-acción que combina percepción visual, interpretación de instrucciones en lenguaje natural y generación de acciones motoras. La model card no detalla la arquitectura interna (número de capas, mecanismo de atención, uso de flow matching u otras técnicas de difusión de acciones) más allá de su naturaleza VLA.

El entrenamiento se realizó por imitación supervisada sobre el dataset Ishaan-codes11/pick_place_glass_cup_combo11_20261207_20261208_224323: 50 episodios, 14.235 fotogramas a 30 FPS, con la tarea "Pick up the glass cup and place it in the red area". La configuración reportada es de 30.000 pasos, batch size 1, optimizador AdamW, learning rate 2,5e-05, semilla 1000 y LeRobot 0.6.2. No se menciona RLHF, DPO ni ninguna fase de alineación adicional.

Las entradas del modelo son el estado del robot (`observation.state`, vector de 6 dimensiones) y tres imágenes RGB de 480x640 (frontal, muñeca y polarización). La salida es un vector de acción de 6 dimensiones.

## Capacidades

- Control robótico de manipulación: genera acciones de 6 dimensiones para un robot `so_follower` a partir de observaciones visuales y de estado.
- Percepción visual multi-cámara: procesa simultáneamente vistas frontal, de muñeca y de polarización a 480x640.
- Condicionamiento por instrucción en lenguaje natural: acepta una descripción de tarea como "Pick up the glass cup and place it in the red area".
- Aprendizaje por imitación: reproduce la política aprendida de las demostraciones del dataset.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento general, código, matemáticas, visión general, audio ni modo de pensamiento. Es un modelo específico de robótica, no un LLM conversacional.

## Casos de uso

- Automatización de pick-and-place de laboratorio: recoger una taza de cristal y depositarla en una zona marcada, replicando la tarea exacta del dataset con el robot `so_follower` y las tres cámaras configuradas.
- Base para fine-tuning de tareas similares: usar este checkpoint como punto de partida para otras tareas de manipulación con el mismo robot y disposición de cámaras, aprovechando que ya está adaptado al dominio.
- Validación de pipelines LeRobot: servir como ejemplo reproducible de entrenamiento y despliegue con `lerobot-rollout` y `lerobot-train` en un entorno controlado.
- Investigación en aprendizaje por imitación: analizar el efecto de 50 episodios y 30.000 pasos sobre una política VLA preentrenada.
- Pruebas de percepción con cámara de polarización: evaluar cómo influye la tercera vista (polarización) en la precisión de agarre de objetos transparentes como el cristal.
- Docencia y demostraciones: ilustrar el flujo completo de recogida de datos, entrenamiento y ejecución de una política VLA en robótica de sobremesa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 4.028 millones de parámetros en safetensors, el peso en precisión completa ronda los 8 GB, pero no se confirma el formato de precisión ni los requisitos reales.
- GPU recomendadas: no disponible. El ejemplo de la model card usa `--policy.device=cuda` sin especificar modelo de GPU.
- ¿Cabe en GPU de consumo? No confirmado; dependería de la precisión y del resto del pipeline de inferencia.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot, `lerobot-train` para reentrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi0_combo11_pol (este) | 4.028.019.472 | no disponible | Pick-and-place de taza de cristal en robot `so_follower` | apache-2.0 | Hugging Face (LeRobot) |
| lerobot/pi0_base | no disponible en la información | no disponible | Política VLA generalista base | no disponible en la información | Hugging Face (LeRobot) |
| π₀ original (Physical Intelligence) | no disponible en la información | no disponible | Política VLA generalista multi-robot | no disponible en la información | OpenPI (open source) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: entrenado para una única tarea ("Pick up the glass cup and place it in the red area"); no se espera generalización a otras tareas sin reentrenamiento.
- Dependencia del hardware: asume robot `so_follower` y tres cámaras con nombres y disposición concretos (`front`, `wrist`, `polarization`); cambiar la configuración invalida la política.
- Dataset pequeño: 50 episodios y 14.235 fotogramas son una base limitada; riesgo de sobreajuste y baja robustez ante cambios de iluminación, posición de objetos o distractores.
- Sin evaluación publicada: no hay tasas de éxito ni pruebas en robot real reportadas, por lo que el rendimiento real es desconocido.
- Sin información sobre sesgos, alucinación o limitaciones de contexto: no aplica el marco de un LLM, pero tampoco se documentan fallos de percepción o de política.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base lerobot/pi0_base y del π₀ original de Physical Intelligence antes de producción.
- Sin garantías de producción: al no haber benchmarks ni evaluación, no debe desplegarse en entornos críticos sin validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ishaan-codes11/pi0_combo11_pol
- Modelo base: https://huggingface.co/lerobot/pi0_base
- Dataset de entrenamiento: https://huggingface.co/datasets/Ishaan-codes11/pick_place_glass_cup_combo11_20261207_20261208_224323
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Ishaan-codes11/pick_place_glass_cup_combo11_20261207_20261208_224323
- Blog de π₀ (Physical Intelligence): https://www.physicalintelligence.company/blog/pi0
- Guía de pi0 en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi0
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot: https://github.com/huggingface/lerobot
