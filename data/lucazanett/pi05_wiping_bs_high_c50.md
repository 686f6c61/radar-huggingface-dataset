# lucazanett/pi05_wiping_bs_high_c50

## Resumen

`lucazanett/pi05_wiping_bs_high_c50` es un policy de robótica basado en π₀.₅ (Pi05), un modelo Vision-Language-Action (VLA) desarrollado originalmente por Physical Intelligence y adaptado a la librería LeRobot de Hugging Face. El modelo ha sido ajustado por el usuario `lucazanett` a partir de `lerobot/pi05_base` para ejecutar una tarea concreta de manipulación: limpiar una pizarra blanca ("Wipe the white board clean.").

Se trata de un fine-tuning de imitación sobre 100 episodios (119.041 frames a 50 FPS) recogidos con un robot `hrii_panda` y dos cámaras (`behind_rgb` y `wrist_rgb`). El modelo consume observaciones visuales de 224×224 píxeles y un vector de estado de 32 dimensiones, y produce un vector de acción de 10 dimensiones. Con 4.143.404.816 parámetros y un tamaño de repositorio de 9,4 GB en formato safetensors, es un modelo de gran tamaño para inferencia robótica en tiempo real.

Su relevancia radica en que ejemplifica el flujo actual de fine-tuning de modelos VLA open source para tareas específicas de robótica mediante LeRobot, aunque se trata de un modelo de nicho con cero descargas y sin resultados de evaluación publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) π₀.₅ (Pi05), adaptada de OpenPI a LeRobot |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `lerobot/pi05_base`, la implementación en LeRobot del modelo π₀.₅ de Physical Intelligence, un VLA diseñado para generalización en entornos abiertos. La arquitectura combina un backbone de visión-lenguaje con un cabezal de acción que mapea observaciones (tres imágenes RGB de 224×224 y un vector de estado de 32 dimensiones) a acciones de 10 dimensiones. No se dispone de detalles adicionales sobre la arquitectura interna (número de capas, mecanismo de atención, etc.) en la información proporcionada.

El entrenamiento se realizó mediante imitación supervisada sobre el dataset `lucazanett/wiping_policy_bs_high_01` (100 episodios, 119.041 frames, 50 FPS, tarea "Wipe the white board clean."). La configuración reportada es: 30.000 pasos, batch size 8, optimizador AdamW, learning rate 2,5e-05, semilla 1000 y LeRobot 0.7.0. No se indica si hubo RLHF, DPO u otras fases de alineamiento, ni el número de tokens o composición del dataset de preentrenamiento del modelo base.

## Capacidades

- Generación de acciones robóticas de 10 dimensiones a partir de observaciones visuales y de estado.
- Percepción visual multi-cámara: procesa tres vistas RGB simultáneas (`base_0_rgb`, `left_wrist_0_rgb`, `right_wrist_0_rgb`) de 224×224.
- Ejecución de una tarea específica de manipulación: limpiar una pizarra blanca.
- Integración con el ecosistema LeRobot para rollout y entrenamiento (`lerobot-rollout`, `lerobot-train`).
- Condicionamiento por instrucción textual (`--task="Wipe the white board clean."`).
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos especiales (thinking, audio, etc.).

## Casos de uso

- Automatización de limpieza de pizarras en entornos controlados: el policy puede ejecutarse en un robot `hrii_panda` con las cámaras calibradas para realizar la tarea de borrado de forma autónoma durante el tiempo configurado en `lerobot-rollout`.
- Investigación en imitación robótica: sirve como caso de estudio reproducible para analizar el efecto de 100 episodios y 30.000 pasos de fine-tuning sobre un modelo VLA de 4.100 millones de parámetros.
- Benchmark de pipelines LeRobot: permite validar el flujo completo de grabación de datos, entrenamiento y despliegue con la versión 0.7.0 de LeRobot.
- Prototipado de tareas de manipulación con robots Panda: el modelo puede integrarse en laboratorios que ya dispongan de un `hrii_panda` y cámaras OpenCV para evaluar políticas VLA en tareas de contacto con superficies.
- Base para fine-tuning adicional: al derivar de `lerobot/pi05_base`, puede reentrenarse con nuevos datasets de tareas similares (limpieza, borrado, manipulación de superficies) usando el mismo pipeline.
- Evaluación comparativa de políticas VLA: útil como referencia en estudios que comparen políticas de imitación entrenadas con pocos episodios frente a modelos base sin ajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.143.404.816 parámetros en safetensors (9,4 GB de repositorio), la inferencia en fp16 requeriría del orden de 8-9 GB de VRAM solo para pesos, más overhead de activaciones y visión.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría esperar GPU de gama alta (A100, H100) o consumer de gama alta (RTX 4090) para fp16, pero no se confirma.
- Cabe en consumer GPU: no confirmado; el tamaño de pesos sugiere que sería ajustado en GPU de 12-16 GB y no cabría en GPU de 8 GB sin cuantización.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), con `--policy.device=cuda` para entrenamiento. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La tarea se ejecuta a 50 FPS en los datos de entrenamiento, pero no se reporta latencia de inferencia en tiempo real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lucazanett/pi05_wiping_bs_high_c50` | 4.143.404.816 | no disponible | Limpieza de pizarra (Panda) | gemma | Hugging Face, 0 descargas |
| `lerobot/pi05_base` | no disponible | no disponible | VLA base generalista | no disponible | Hugging Face |
| π₀.₅ (Physical Intelligence, original) | no disponible | no disponible | VLA generalista | no disponible | Blog y OpenPI |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo está entrenado con un único dataset y una única tarea, por lo que su generalización fuera de "Wipe the white board clean." es muy limitada.
- Riesgo de alucinación: no aplica en el sentido textual, pero el policy puede generar acciones incorrectas o inseguras fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no se reporta longitud de contexto ni soporte multilingüe; la instrucción textual se limita a la tarea entrenada.
- Restricciones de licencia: licencia `gemma`, que impone condiciones de uso comercial y de redistribución específicas; es necesario revisar los términos de la licencia Gemma antes de uso comercial.
- Caveats para producción: cero descargas y cero likes en el Hub, sin resultados de evaluación, lo que indica que no ha sido validado por la comunidad. El modelo depende de hardware específico (`hrii_panda`, cámaras `behind_rgb` y `wrist_rgb`) y de la versión 0.7.0 de LeRobot. El tamaño de 9,4 GB y 4.100 millones de parámetros complica el despliegue en robots con cómputo limitado.

## Enlaces

- Hugging Face: https://huggingface.co/lucazanett/pi05_wiping_bs_high_c50
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset: https://huggingface.co/datasets/lucazanett/wiping_policy_bs_high_01
- Blog de π₀.₅: https://www.physicalintelligence.company/blog/pi05
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de pi05 en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=lucazanett/wiping_policy_bs_high_01
