# hack202612/act_apple_v3_abc_shift8

## Resumen

`hack202612/act_apple_v3_abc_shift8` es una política de imitación basada en Action Chunking with Transformers (ACT), publicada en el Hub de Hugging Face mediante la librería LeRobot. El modelo aprende a partir de datos de teleoperación y predice bloques cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error acumulado y suele mejorar la tasa de éxito en tareas de manipulación robótica. Fue desarrollado por el usuario `hack202612` y entrenado sobre el dataset `Hrishikesh332/apple_v3_abc_shift8`.

Se trata de un modelo específico para un robot MechArm 270 equipado con una cámara frontal (`Main_Camera`). Consume el estado proprioceptivo de 7 dimensiones y una imagen RGB de 480x640, y produce una acción de 7 dimensiones. Con 51.670.663 parámetros, es un modelo compacto orientado a control robótico de tiempo real, no a generación de texto ni a tareas de lenguaje.

Su relevancia radica en que ejemplifica el flujo actual de entrenamiento y despliegue de políticas robóticas con LeRobot: reproducible, con licencia Apache 2.0 y ejecutable mediante la CLI `lerobot-rollout`. No obstante, el dataset de entrenamiento es muy reducido (18 episodios, 16.190 fotogramas) y no se han publicado resultados de evaluación, por lo que debe considerarse un artefacto experimental más que una política lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.670.663 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de imitación; ventana de observación fija por chunk) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder con un cuello de botella estilo CVAE que modela la variabilidad de las demostraciones humanas. El encoder procesa la observación (estado de 7 dimensiones más la imagen de la cámara `Main_Camera` a 480x640) y el decoder genera un chunk de acciones de dimensión 7. La predicción por chunks mitiga el sesgo de compounding errors típico de las políticas paso a paso. El paper de referencia es arXiv:2304.13705 (Zhao et al., 2023).

El entrenamiento se realizó con LeRobot 0.6.0 durante 20.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. El dataset contiene 18 episodios y 16.190 fotogramas a 30 FPS, con seis tareas de manipulación etiquetadas (`policy_training_apple_v3_a1_hand`, `a_hand`, `b1_hand`, `b_hand`, `c1_hand`, `c_hand`). No se documenta el uso de RLHF, DPO ni aumentos de datos; el volumen de demostraciones es muy bajo para generalización robusta.

## Capacidades

- Control robótico de manipulación mediante imitación: predice chunks de acciones de 7 grados de libertad a partir de estado y visión.
- Percepción visual monocular: procesa imágenes RGB de 480x640 de una única cámara frontal.
- Ejecución multi-tarea dentro del mismo dominio: entrenado para seis variantes de una tarea de manipulación de manzana sobre el robot MechArm 270.
- Integración con LeRobot: compatible con `lerobot-rollout` para despliegue y `lerobot-train` para reentrenamiento.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Automatización de pick-and-place en laboratorio: la política puede ejecutar la secuencia de agarre y desplazamiento de una manzana sobre el MechArm 270 usando la cámara frontal, adecuada para prototipos de investigación con hardware de bajo coste.
- Replicación de demostraciones teleoperadas: sirve como punto de partida para validar el pipeline de LeRobot (grabación, entrenamiento y rollout) en un robot de 6 ejes más pinza.
- Benchmark interno de imitación: útil para comparar variantes de ACT, tasas de aprendizaje o tamaños de dataset en un dominio acotado de manipulación.
- Docencia y formación: ejemplo reproducible de entrenamiento de una política con 18 episodios y 20.000 pasos, apropiado para cursos de robótica de imitación.
- Base para fine-tuning con datos propios: al estar en formato LeRobot y licencia Apache 2.0, puede reentrenarse con nuevas demostraciones del mismo robot o de uno similar.
- Investigación en chunking de acciones: permite estudiar el efecto del tamaño de chunk y del cuello CVAE en tareas de manipulación con pocos datos.
- Pruebas de integración hardware-software: valida la cadena cámara OpenCV, calibración y puerto serie del MechArm 270 antes de escalar a políticas mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real (tasas de éxito por tarea).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en FP32 dado el tamaño de 51,7 M de parámetros; en la práctica, la imagen de 480x640 y los buffers de LeRobot dominan el consumo, estimándose 2-4 GB en GPU.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y en gran medida sobredimensionadas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650 en adelante).
- Opciones de despliegue: CLI `lerobot-rollout` con `--strategy.type=base`; también es posible cargar la política con la API de Python de LeRobot. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Al ejecutarse a 30 FPS sobre el robot, el requisito práctico es inferencia por debajo de 33 ms por paso, holgadamente alcanzable con este tamaño en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observacion | Licencia | Disponibilidad |
|---|---|---|---|---|
| act_apple_v3_abc_shift8 (este) | 51,7 M | estado 7D + imagen 480x640 | Apache 2.0 | Hugging Face (LeRobot) |
| ACT original (Zhao et al., 2023) | ~80 M (config. paper, referencia) | estado + múltiples cámaras | MIT (código de referencia) | GitHub / paper |
| Diffusion Policy (Chi et al., 2023) | variable, típicamente 10-100 M | estado + imagen | MIT (código de referencia) | GitHub / paper |
| Políticas LeRobot ACT genéricas en el Hub | ~50-80 M | según dataset | Apache 2.0 | Hugging Face |

La comparación cuantitativa de rendimiento no está disponible porque este modelo no publica tasas de éxito. Frente a Diffusion Policy, ACT suele ser más rápido en inferencia al no requerir pasos de difusión, a costa de menor modelado multimodal; frente a políticas genéricas del Hub, este modelo está especializado en un único robot y tarea.

## Limitaciones y advertencias

- Dataset muy reducido: 18 episodios y 16.190 fotogramas limitan la generalización a posiciones, iluminación y objetos no vistos.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que se desconoce su robustez.
- Especialización estrecha: entrenado para el robot MechArm 270 con una sola cámara `Main_Camera`; no transferible directamente a otro hardware sin reentrenamiento.
- Dependencia de calibración: el rendimiento depende de la calibración del robot, del puerto serie y de la coincidencia exacta de los nombres de cámara con las claves de observación.
- Riesgo de sobreajuste a las seis tareas etiquetadas; el prompt de tarea debe coincidir con una de las cadenas de entrenamiento.
- No es un modelo de lenguaje: no genera texto, no razona simbólicamente y no soporta tool calling.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación y el origen experimental desaconsejan su despliegue en producción sin validación propia.
- Posibles sesgos de dominio: el dataset parece centrado en una tarea concreta de manipulación de manzana, lo que puede introducir sesgos de posición y apariencia del objeto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hack202612/act_apple_v3_abc_shift8
- Dataset de entrenamiento: https://huggingface.co/datasets/Hrishikesh332/apple_v3_abc_shift8
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Hrishikesh332/apple_v3_abc_shift8
- Paper ACT: https://huggingface.co/papers/2304.13705
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot: https://github.com/huggingface/lerobot
