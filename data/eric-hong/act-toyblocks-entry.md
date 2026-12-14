# Eric-Hong/act-toyblocks-entry

## Resumen

ACT-toyblocks-entry es una política de robótica basada en el algoritmo Action Chunking Transformer (ACT) publicada por el usuario Eric-Hong en Hugging Face, entrenada para la tarea de recogida de bloques de juguete en el entorno simulado `HCIS-ToyBlocksCollection-SingleArm-v0`. Se trata de un artefacto académico vinculado al curso NYCU Physical AI 2026 (proyecto del grupo 4, nivel "entry"), no de un modelo de lenguaje de propósito general. El modelo toma como entrada el estado del robot (9 dimensiones) y dos cámaras (frontal y de muñeca, 3x480x640) y produce una acción de 8 dimensiones.

Técnicamente es una política de imitación con backbone ResNet18 y chunk size de 100, entrenada sobre 198 demostraciones generadas por máquina de estados en Isaac Sim y guardada en el checkpoint de 200k pasos del job `act_v6`. El repositorio pesa 0,2 GB y contiene 51.673.736 parámetros, en formato safetensors, consumible mediante la librería LeRobot.

Su relevancia es limitada fuera del contexto del curso: no es un modelo fundacional ni un VLA generalista, sino una política específica de tarea cuyo rendimiento declarado (200/200 episodios sobre cuatro semillas) el propio autor marca como no válido tras una corrección de la pipeline de evaluación. Resulta útil como referencia de formato, configuración y flujo de trabajo con LeRobot ACT para robótica simulada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking Transformer (ACT) con backbone ResNet18 |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control robótico; chunk size 100) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT (Action Chunking Transformer) es una política de imitación que predice secuencias de acciones ("chunks") en lugar de acciones individuales, combinando un codificador visual ResNet18 con un transformer que modela la secuencia de acciones condicionada por el estado y las observaciones visuales. En este caso el chunk size es 100, con entradas `observation.state` (9 dimensiones) y dos cámaras de 3x480x640, y salida `action` de 8 dimensiones.

El entrenamiento se realizó sobre 198 demostraciones generadas por máquina de estados en el simulador Isaac Sim (dataset `toyblocks_v6_merged`), hasta el checkpoint de 200k pasos. No se documenta el número de tokens ni el uso de RLHF/DPO, algo que no aplica a este tipo de política. La inferencia se configura con temporal ensembling (`temporal_ensemble_coeff = 0.01`, `n_action_steps = 1`), mientras que el entrenamiento usó `temporal_ensemble_coeff = null` y `n_action_steps = 100`; según el autor, solo esos dos campos de inferencia difieren del entrenamiento.

## Capacidades

- Control robótico de manipulación de un solo brazo para la tarea de recogida de bloques de juguete en simulación.
- Predicción de secuencias de acción (action chunking) de 8 dimensiones a partir de estado propioceptivo y dos vistas de cámara.
- Fusión de observaciones visuales (cámara frontal y de muñeca) con el estado del robot.
- Inferencia con temporal ensembling para suavizar la ejecución de acciones.
- Ejecución en paralelo en múltiples entornos (`--num_envs 4` en el script de rollout).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, ni capacidades multilingües; no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del control motor simulado.

## Casos de uso

- Evaluación de políticas de imitación en cursos y proyectos académicos: sirve como checkpoint de referencia para comparar variantes de ACT dentro del pipeline de LeRobot e Isaac Sim.
- Reproducción de experimentos de robótica simulada: permite relanzar el rollout con el script del curso y verificar el comportamiento bajo las correcciones de evaluación de 2026-12-14.
- Punto de partida para fine-tuning en tareas de recogida de objetos: al estar entrenado sobre 198 demostraciones de una tarea concreta, puede adaptarse a variantes de la misma tarea con datos adicionales.
- Estudio de action chunking y temporal ensembling: la diferencia documentada entre configuración de entrenamiento e inferencia lo hace útil para analizar el efecto del ensamblado temporal.
- Benchmark interno de infraestructura de simulación: útil para medir throughput y estabilidad de Isaac Sim con políticas ACT en 4 entornos paralelos.
- Docencia sobre formatos de publicación de modelos en LeRobot: ejemplo de estructura de repositorio (config.json, safetensors) y de flujo `hf download` más `rollout.py`.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| Éxito en evaluación (pre-fix) | 200/200 episodios | Semillas 42 / 0 / 123 / 2026, 50 episodios cada una; el autor declara estos números no válidos tras las correcciones |
| Éxito en evaluación (post-fix) | no disponible | Reevaluación en curso según la model card |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros y dos cámaras de 480x640, la huella es moderada y cabe holgadamente en GPUs de consumo actuales.
- GPU recomendadas: el script de rollout usa `--device=cuda`; no se especifican modelos concretos de GPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU NVIDIA con soporte CUDA y VRAM suficiente para el renderizado de Isaac Sim, que suele ser el cuello de botella más que la política.
- Opciones de despliegue: LeRobot con el script `rollout.py` del curso, sobre Isaac Sim con `--enable_cameras`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles; el rollout se ejecuta con 4 entornos en paralelo y 50 rondas de evaluación por semilla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT-toyblocks-entry (este) | 51,7 M | no aplica (chunk 100) | 200/200 pre-fix, no válido; post-fix no disponible | no disponible | Hugging Face, 0 descargas |
| Otras políticas ACT de LeRobot | no disponible | no aplica | no disponible | no disponible | no disponible en la información proporcionada |
| Políticas VLA generalistas (p. ej. RT-2, OpenVLA) | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Los resultados de éxito publicados (200/200) están invalidados por el propio autor tras las correcciones de la pipeline de evaluación del 2026-12-14; no deben citarse como rendimiento vigente.
- Política específica de una única tarea y entorno simulado (`HCIS-ToyBlocksCollection-SingleArm-v0`); no generaliza a otras tareas ni a robots reales sin adaptación.
- Entrenada exclusivamente con demostraciones de máquina de estados en Isaac Sim, lo que puede introducir un sesgo hacia trayectorias sintéticas y limitar la robustez ante variaciones reales.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Riesgo de sobreajuste a la configuración de simulación (iluminación, físicas, actuadores); la corrección de damping de actuadores sugiere sensibilidad a parámetros del entorno.
- Sin idiomas ni capacidades de lenguaje: no apta para tareas de texto, razonamiento o agentes.
- Repositorio con 0 descargas y 0 likes: sin validación externa por parte de la comunidad.
- Fechas de creación y actualización del repositorio (2026-12-14) posteriores a la fecha habitual de referencia; conviene verificar la vigencia del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/Eric-Hong/act-toyblocks-entry
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
