# Jonathanlin/taica-cup-stacking-act-grasp-v1

## Resumen

taica-cup-stacking-act-grasp-v1 es una política robótica basada en Action Chunking Transformer (ACT) publicada por el usuario Jonathanlin en Hugging Face. Su objetivo es ejecutar la tarea de apilar una taza azul sobre una taza rosa en el entorno simulado Cup Stacking del curso TAICA, utilizando como entrada imágenes RGB de cámara frontal y de muñeca junto con las nueve posiciones articulares del brazo Franka Panda.

El modelo se entrenó mediante aprendizaje por imitación (imitation learning) a partir de 62 demostraciones simuladas y se presenta como un ajuste fino de un checkpoint anterior de recuperación de tazas. En cada inferencia predice una secuencia de 100 pasos con siete objetivos articulares del brazo y una instrucción de pinza. Su relevancia es limitada fuera del ámbito académico: se trata de un artefacto de curso con licencia no especificada, cero descargas y un rendimiento de éxito del 32 % en 50 rollouts emparejados con semilla 42.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking Transformer (ACT) |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de robótica, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de robótica) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ACT (Action Chunking Transformer), una política de imitación que combina un backbone de visión con un transformer que predice bloques de acciones (action chunks) en lugar de acciones individuales. La entrada está compuesta por imágenes RGB de dos cámaras (frontal y de muñeca) y las nueve posiciones articulares del Franka Panda; la salida es una secuencia de 100 pasos con siete objetivos articulares del brazo y una señal de pinza.

El entrenamiento parte de un checkpoint previo de recuperación de tazas y se realizó un ajuste fino de 3.500 pasos con tamaño de lote 1, semilla 42, tasa de aprendizaje 2e-6 y tasa de aprendizaje del backbone 1e-6. El muestreador de ajuste fino incrementó la frecuencia de observaciones alrededor del primer cierre de pinza, manteniendo disponibles los episodios completos. El conjunto de datos contiene 62 demostraciones simuladas distintas y 76 entradas almacenadas tras la ponderación por repetición. No se especifica el número total de tokens ni la composición detallada del dataset, ni si hubo RLHF o DPO (no aplica en aprendizaje por imitación).

## Capacidades

- Control robótico simulado de un brazo Franka Panda para la tarea de apilar tazas.
- Predicción de secuencias de acciones (action chunking) de 100 pasos con siete objetivos articulares y una instrucción de pinza por inferencia.
- Procesamiento de visión multimodal: imágenes RGB de cámara frontal y de muñeca.
- Aprendizaje por imitación a partir de demostraciones simuladas en Isaac Sim.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking), visión general, audio ni generación de texto.

## Casos de uso

- Evaluación académica de políticas de imitación: el modelo sirve como referencia reproducible en el curso TAICA para comparar checkpoints de ACT en la tarea de apilado de tazas mediante el script `rollout.py` con Isaac Sim.
- Estudio de ajuste fino con reweighting: el incremento selectivo de observaciones alrededor del primer cierre de pinza permite analizar cómo la ponderación del muestreador afecta la tasa de éxito (de 9/50 a 16/50).
- Línea base para experimentos de recuperación: al partir de un checkpoint de recuperación, puede utilizarse como punto de partida para investigar políticas de recuperación ante fallos de agarre.
- Benchmarking de arquitecturas ACT en simulación: útil para comparar variantes de action chunking con el mismo entorno, límite de tiempo de 20 segundos y criterio de éxito (2 cm en ejes horizontales, altura relativa de 8–10 cm).
- Validación de pipelines de evaluación emparejada: el modelo y sus informes de evaluación sirven para verificar metodologías de rollouts emparejados con semillas fijas (42 y 117).
- Docencia en robótica con aprendizaje por imitación: ejemplo completo de extremo a extremo que incluye dataset, checkpoint, script de rollout y criterios de éxito medibles.

## Benchmarks y rendimiento

| Evaluacion publica | Checkpoint anterior | Checkpoint publicado |
|---|---:|---:|
| Semilla 42, 50 rollouts emparejados | 9/50 | 16/50 (32 %) |
| Semilla independiente 117, 12 rollouts emparejados | 1/12 | 2/12 |

Ambas evaluaciones usan el límite de tiempo simulado de 20 segundos de la tarea, un entorno y arranques de evaluación emparejados. Un rollout se considera exitoso cuando la taza azul queda a menos de 2 cm de la taza rosa en cada eje horizontal y su altura relativa está entre 8 y 10 cm. El resultado con semilla 117 es una comprobación independiente de pequeño tamaño. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 51,7 millones de parámetros en safetensors (repo de 0,2 GB), la huella en memoria es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: el script de rollout del autor usa `--device cuda:0`; no se especifican modelos concretos de GPU.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (51,7 M de parámetros), aunque la inferencia requiere el entorno Isaac Sim activo, que sí demanda recursos gráficos y de cómputo significativos.
- Opciones de despliegue: librería lerobot y el script `scripts/rollout.py` del repositorio del curso con Isaac Sim en modo headless (`--enable_cameras --headless`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| taica-cup-stacking-act-grasp-v1 | 51,7 M | no aplica | 16/50 (32 %) en semilla 42 | no disponible | Hugging Face (0 descargas) |
| Checkpoint anterior de recuperación de tazas | no disponible | no aplica | 9/50 en semilla 42 | no disponible | referenciado en la model card |
| Otras políticas ACT de lerobot | no disponible | no aplica | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos de benchmarks ni especificaciones de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento bajo: tasa de éxito del 32 % en 50 rollouts (semilla 42) y 2/12 en la comprobación independiente (semilla 117).
- Evaluado únicamente en simulación (Isaac Sim); no hay evidencia de transferencia a un robot físico.
- Entrenado con solo 62 demostraciones simuladas distintas, lo que limita la generalización a variaciones de la tarea.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingües.
- Dependencia fuerte del entorno de evaluación del curso (script `rollout.py`, Isaac Sim, configuración de cámaras y límite de 20 segundos); los resultados fuera de ese entorno no están garantizados.
- El resultado con semilla 117 se basa en solo 12 rollouts, por lo que su fiabilidad estadística es baja.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido habitual, pero la política puede producir trayectorias erróneas o fallos de agarre no detectados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jonathanlin/taica-cup-stacking-act-grasp-v1
- Dataset de demostraciones: https://huggingface.co/datasets/Jonathanlin/taica-cup-stacking-recovery-v1
- Repositorio del curso con el script de rollout: https://github.com/HCIS-Lab/physical-ai26-course-project
