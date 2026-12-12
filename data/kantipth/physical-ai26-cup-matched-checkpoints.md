# kantipTH/physical-ai26-cup-matched-checkpoints

## Resumen

`physical-ai26-cup-matched-checkpoints` es una colección de checkpoints de robótica orientada a imitación (imitation learning) para una tarea de apilamiento de vasos ("cup stacking") sobre un brazo Franka en simulación. Lo publica el usuario kantipTH como material de un estudio comparativo ("matched study") dentro de un curso de IA física. No es un modelo de lenguaje: es un conjunto de políticas de control entrenadas con LeRobot, empaquetadas en safetensors y consumidas por un cargador propio del proyecto.

El repositorio raíz corresponde al checkpoint "Targeted 2", que según la model card obtuvo el mayor recuento de primeros aciertos en la comparación suplementaria (98/100, con 62/100 sostenidos al final). El autor advierte explícitamente de que la selección del máximo tras la evaluación puede sobreestimar la generalización, y señala que el checkpoint histórico "Broader-50" es el que tiene la ejecución pública archivada de 24/24.

El repo contiene 13 políticas de trayectoria evaluadas (raíz y `trajectory/`), ocho checkpoints ACT en `act/` —incluidas ejecuciones fallidas— y ablaciones (mean, joint, centroid) sobre Broader-50. El tamaño total es de 0,5 GB y el recuento de parámetros reportado en safetensors es de 28.592, un orden de magnitud propio de políticas pequeñas de control, no de modelos generativos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Políticas de imitación sobre LeRobot; incluye políticas de trayectoria (`CupTrajectoryPolicy`) y checkpoints ACT |
| Parámetros totales | 28.592 (según safetensors) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; la política observa la imagen de muñeca y la articulación 7 tras 30 pasos de asentamiento y ejecuta una secuencia de 595 pasos |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (con `config.json` y ficheros de procesadores de normalización) |

## Arquitectura y entrenamiento

El repositorio agrupa dos familias. Por un lado, 13 políticas de trayectoria evaluadas: la raíz más las de `trajectory/`, con ablaciones Broader-50 (mean, joint, centroid) y seis extensiones más tres ablaciones cuyos pesos ajustados se empaquetan con la configuración de política Broader-50 y procesadores de identidad; sus metadatos de entrenamiento se reconstruyeron a partir de los registros de ajuste. Por otro, ocho checkpoints ACT en `act/`, entrenados durante 2.000 o 10.000 actualizaciones, incluyendo ejecuciones no exitosas; los sufijos sin etiqueta (baseline y broader) corresponden a las ejecuciones originales de 2.000 actualizaciones. Cada carpeta incluye la política y ambos procesadores de normalización, y se omiten los estados del optimizador.

La inferencia de la política de trayectoria extrae la imagen de muñeca y la articulación 7 tras 30 pasos de asentamiento, y después ejecuta una secuencia de acción absoluta de 595 pasos. El autor subraya que ninguna pose de objeto del simulador entra en la política: la entrada es puramente visual y proprioceptiva. El conjunto de datos asociado, `physical-ai26-cup-targeted-50-2`, contiene 26 episodios reutilizados y 24 adiciones dirigidas. No se documentan en la información disponible detalles sobre composición del dataset más allá de ese recuento, ni sobre uso de RLHF/DPO (no aplicable en este dominio).

## Capacidades

- Control robótico por imitación para apilamiento de vasos sobre Franka en simulación.
- Política de trayectoria de acción absoluta de 595 pasos condicionada por imagen de muñeca y estado articular.
- Checkpoints ACT con dos presupuestos de entrenamiento (2.000 y 10.000 actualizaciones).
- Ablaciones de agregación (mean, joint, centroid) para comparar estrategias sobre Broader-50.
- Empaquetado reproducible con política y procesadores de normalización en cada carpeta.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento: no es un modelo de lenguaje.

## Casos de uso

- Reproducción de experimentos de imitación en robótica: cargar la raíz o una política de `trajectory/` con `config.json`, `model.safetensors` y ambos procesadores para replicar la evaluación del estudio matched.
- Comparación de presupuestos de entrenamiento: usar los checkpoints ACT de 2.000 y 10.000 actualizaciones, incluidas las ejecuciones fallidas, para analizar curvas de éxito y modos de fallo.
- Estudio de ablaciones de agregación: contrastar mean, joint y centroid sobre Broader-50 para aislar el efecto de la estrategia de combinación en el éxito de la tarea.
- Docencia en IA física: emplear el conjunto como material de laboratorio para enseñar el flujo completo de LeRobot, desde el dataset hasta la política desplegada.
- Análisis de sesgo de selección de checkpoints: el propio autor documenta que elegir el máximo tras evaluar sobre escenarios fijos puede sobreestimar la generalización, lo que convierte el repo en un caso de estudio metodológico.
- Punto de partida para políticas de manipulación: reutilizar la configuración Broader-50 y los procesadores de identidad para empaquetar nuevos pesos ajustados con metadatos reconstruidos.

## Benchmarks y rendimiento

| Escenario | Métrica | Resultado |
|---|---|---|
| Comparación suplementaria, checkpoint raíz (Targeted 2) | Primeros aciertos | 98/100 |
| Comparación suplementaria, checkpoint raíz (Targeted 2) | Aciertos sostenidos al final | 62/100 |
| Ejecución pública archivada, Broader-50 histórico | Éxito | 24/24 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a este dominio.

## Requisitos de hardware

- VRAM estimada: no disponible; con 28.592 parámetros y 0,5 GB de repositorio, la inferencia cabe holgadamente en cualquier GPU consumer, aunque el cuello de botella real es el simulador.
- GPU recomendadas: no especificadas; cualquier GPU con soporte para el simulador y LeRobot debería bastar para la política.
- Cabe en GPU consumer: sí, por el tamaño de los pesos; el requisito práctico lo impone el entorno de simulación.
- Opciones de despliegue: cargador del proyecto (`experiments/matched`) que registra `CupTrajectoryPolicy` localmente; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| physical-ai26-cup-matched-checkpoints | 28.592 | no aplica | 98/100 primeros aciertos (Targeted 2); 24/24 archivado (Broader-50) | no disponible | Hugging Face |
| physical-ai26-cup-broader-50-trajectory | no disponible | no aplica | 24/24 en ejecución pública archivada | no disponible | Hugging Face |
| Checkpoints ACT incluidos en este repo | no disponible | no aplica | ejecuciones de 2.000 y 10.000 actualizaciones, algunas fallidas | no disponible | Hugging Face |

No se dispone de comparaciones con políticas de terceros en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que seleccionar el máximo tras la evaluación sobre escenarios fijos puede sobrestimar la generalización; los resultados de Targeted 2 deben leerse con esa cautela.
- Son experimentos exclusivamente de simulación; no hay evidencia de transferencia a un Franka físico.
- El repositorio incluye ejecuciones fallidas de ACT de forma deliberada; no deben tratarse como checkpoints listos para producción.
- Los metadatos de entrenamiento de las extensiones y ablaciones se reconstruyeron a partir de los registros de ajuste, no se conservaron de forma nativa.
- Se omiten los estados del optimizador, lo que impide reanudar el entrenamiento desde estos checkpoints.
- La licencia no está disponible, por lo que no puede confirmarse el uso comercial.
- La política depende de un cargador propio del proyecto (`CupTrajectoryPolicy`); no es un artefacto plug-and-play fuera de ese entorno.
- No hay información sobre sesgos, idiomas ni alucinación porque no es un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kantipTH/physical-ai26-cup-matched-checkpoints
- Dataset asociado: https://huggingface.co/datasets/kantipTH/physical-ai26-cup-targeted-50-2
- Checkpoint histórico Broader-50: https://huggingface.co/kantipTH/physical-ai26-cup-broader-50-trajectory/tree/9cd7f4815248138f1cfaa9d37e3d4dbb06585ae2
- Instrucciones de instalación y evaluación: https://github.com/kantippayamontri/physical_ai_course_project/tree/main/experiments/matched
