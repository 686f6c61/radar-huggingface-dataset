# ann1208/act-cutlery-iter2

## Resumen

`ann1208/act-cutlery-iter2` es una política de robótica basada en la arquitectura ACT (Action Chunking with Transformers) publicada en Hugging Face bajo el formato de LeRobot. La desarrolla el usuario `ann1208` como proyecto de curso de Physical AI y resuelve una tarea concreta de manipulación: la colocación de cubiertos («cutlery arrangement») con un robot Franka en el simulador Isaac Sim. El modelo se ha entrenado sobre el conjunto de datos `ann1208/cutlery-r2-merged`, con el que aprende a mapear observaciones (imágenes y estado del robot) a secuencias de acciones.

Técnicamente es una política de imitación (behavior cloning) con *action chunking* de 100 pasos, entrenada 40.000 pasos con batch de 8. Los pesos ocupan 51.673.736 parámetros en formato `safetensors` (0,2 GB de repositorio), lo que la hace muy ligera y desplegable en GPUs de consumo. Su relevancia es limitada fuera del ámbito académico: es un artefacto de curso, sin licencia declarada ni evaluación fuera del script del propio repositorio, pero sirve como referencia reproducible de un pipeline LeRobot+ACT completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de imitación; horizonte de chunk de 100 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | `safetensors` (librería LeRobot) |

Otros metadatos del Hub: pipeline `robotics`, tamaño de repo 0,2 GB, 0 descargas y 0 likes en el momento de la consulta, creado el 2026-12-31.

## Arquitectura y entrenamiento

ACT es un transformer orientado a *behavior cloning* que predice un *chunk* de 100 acciones futuras a partir de las observaciones actuales, usando un cuello de botella estilo CVAE con un token latente que modela la variabilidad de las demostraciones. En este caso se ha entrenado con la implementación de LeRobot (`--policy.type=act`, `chunk_size=100`) durante 40.000 pasos con `batch=8`, sobre el dataset `ann1208/cutlery-r2-merged`. No se dispone de información sobre composición del dataset, número de episodios, aumento de datos, ni sobre hiperparámetros adicionales del CVAE.

Según la model card, la evaluación se realizó con el script `eval/cutlery_arrangement_eval.py` sobre 50 episodios con semilla 42, obteniendo 25/50 = 50 % de éxito. El entorno de validación es Isaac Sim con robots Franka. No se ha indicado si se usó *temporal ensembling* ni técnicas de *decoding speculativo* en la inferencia.

## Capacidades

- Genera comandos de acción para un robot Franka en el dominio específico de colocación de cubiertos en Isaac Sim.
- Predice *chunks* de 100 acciones contiguas, lo que reduce el error de acumulación frente a políticas de paso único.
- Operación como política de imitación condicionada por observaciones visuales y estado del robot (la model card no detalla el espacio de observación).
- Integrable en el ecosistema LeRobot con `scripts/rollout.py --policy_type=lerobot-act --policy_checkpoint_path=<carpeta>`.
- No tiene capacidades de generación de texto, visión general, tool calling, agentes o multilingüismo: no está pensado para ello.

## Casos de uso

- Fine-tuning sobre datasets propios de colocación de cubiertos en el simulador Isaac Sim: dado que es un checkpoint intermedio de un curso, sirve como inicialización si el usuario dispone de episodios adicionales del mismo dominio.
- Benchmark metodológico para comparar variantes de ACT (chunk size, uso de CVAE, número de pasos de entrenamiento) en un pipeline reproducible de LeRobot.
- Punto de partida para *sim-to-real*: al estar entrenado en Isaac Sim con robot Franka, puede servir para planificar transferencia a hardware real antes de entrenar la versión definitiva.
- Investigación sobre *behavior cloning* de baja dimensión: con 51,7 M de parámetros, permite experimentar con técnicas de regularización, data augmentation o *temporal ensembling* en coste reducido.
- Docencia y aprendizaje de LeRobot: es un ejemplo autocontenido con dataset y script de evaluación indicados, útil para enseñar el flujo completo de un proyecto de robótica de imitación.
- Evaluación comparativa de fallos (*failure analysis*): el 50 % de éxito y la semilla 42 documentada permiten reproducir el punto de partida y analizar en qué pasos se producen fallos en la colocación.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Éxito en `eval/cutlery_arrangement_eval.py` (50 episodios, semilla 42) | 25/50 (50 %) |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 51,7 M de parámetros, por debajo de 1 GB en fp32 (unos 0,21 GB de pesos, más buffers de imágenes y del entorno de Isaac Sim).
- La memoria dominante en este caso proviene del simulador Isaac Sim, no de la política; la GPU debe soportar el simulador, no solo la inferencia.
- GPU recomendadas: cualquier RTX con drivers para Isaac Sim (RTX 3060 12 GB o superior se suele usar en cursos de este tipo); A100/H100 innecesarias para la política, pero válidas si el simulador lo requiere.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con memoria suficiente para Isaac Sim.
- Opciones de despliegue: LeRobot (`scripts/rollout.py --policy_type=lerobot-act --policy_checkpoint_path=<carpeta>`). No se documentan exportaciones a vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ann1208/act-cutlery-iter2` | 51.673.736 | chunk de 100 pasos | 50 % en 50 episodios (seed 42) | no disponible | Hugging Face (`ann1208/act-cutlery-iter2`) |
| ACT estándar de LeRobot (checkpoint genérico) | ~51 M (arquitectura ACT por defecto) | chunk configurable | no disponible en la información | Apache-2.0 en el repositorio de LeRobot | Repositorio `lerobot` |
| Políticas de imitación alternativas (p. ej. Diffusion Policy) | mayor, no disponible | no disponible | no disponible en la información | no disponible en la información | Repositorios públicos |
| Políticas VLA tipo OpenVLA | ~7 000 M | cientos de tokens de contexto multimodal | no disponible en la información | no disponible en la información | Hugging Face |

No se dispone de datos comparativos oficiales entre estos modelos en el dominio de colocación de cubiertos; la comparación con ACT de LeRobot es la más cercana por arquitectura, y con OpenVLA por familia de modelos robóticos, pero no se han aportado métricas comunes.

## Limitaciones y advertencias

- Licencia no declarada: no se puede garantizar el uso comercial ni la redistribución; conviene contactar con el autor antes de reutilizarlo.
- Rendimiento modesto: 50 % de éxito en 50 episodios es una señal clara de que el checkpoint es intermedio y no está listo para producción.
- Dominio muy restringido: solo cubiertos, solo en Isaac Sim con robot Franka; no generaliza a otras tareas, objetos ni robots.
- Sesgos potenciales heredados del dataset `ann1208/cutlery-r2-merged`: composición, distribuciones de poses y variabilidad no se han documentado en la información disponible, lo que impide evaluar su sesgo.
- Sin información sobre idiomas ni capacidades lingüísticas: no aplica a este tipo de modelo, pero conviene tenerlo presente si se intenta usar como modelo multimodal.
- Riesgo de sobreajuste al simulador: no hay evidencia de evaluación *sim-to-real* en la información proporcionada.
- Evaluación reproducible solo en el script del propio repositorio del curso; sin métricas adicionales (éxito parcial, precisión de agarre, tiempo de tarea).
- No se ha publicado información sobre cuantización, exportación a ONNX o despliegue en hardware de bajo consumo.

## Enlaces

- Hugging Face: https://huggingface.co/ann1208/act-cutlery-iter2
- Dataset asociado: https://huggingface.co/datasets/ann1208/cutlery-r2-merged
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
- Isaac Sim: https://developer.nvidia.com/isaac-sim
- Paper de ACT original: no disponible en la información proporcionada
- Script de evaluación `eval/cutlery_arrangement_eval.py`: no disponible como enlace público en la información proporcionada
- Script de rollout `scripts/rollout.py`: no disponible como enlace público en la información proporcionada
