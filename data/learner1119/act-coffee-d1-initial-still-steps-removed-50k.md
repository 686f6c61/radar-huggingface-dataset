# learner1119/act-coffee-d1-initial-still-steps-removed-50k

## Resumen

`learner1119/act-coffee-d1-initial-still-steps-removed-50k` es un checkpoint de un modelo de política robótica del tipo ACT (Action Chunking Transformer) entrenado con el dataset MimicGen Coffee D1. No es un modelo de lenguaje: es un agente de manipulación que recibe observaciones del entorno simulado y produce comandos motores de una mano robótica con pinza. Lo publica el usuario `learner1119` en Hugging Face y se distribuye en formato de pesos PyTorch (`model_epoch_500.pt`).

El entrenamiento usa 985 demostraciones generadas con el código público de la primera recolección de Agentic Data Curation (arXiv 2612.06252), tras eliminar un 19,4 % de pasos en los que la mano se movía menos de 1 mm y 1 grado y los dedos menos de 0,5 mm con el comando de pinza sin cambios. La configuración es LeRobot ACT con chunk de 40, frecuencia de 20 Hz y batch de 128, dentro de un plan de 100.000 pasos detenido en 50.000 (época 500). Se publicaron tres semillas (s101, s102, s103).

Es relevante para quienes investigan robots policy learning y data curation en simulación: permite reproducir experimentos de filtrado de demostraciones "estáticas" y evaluar el impacto en el aprendizaje de tareas de agarre y manipulación, siempre en entorno simulado. El repositorio ocupa 3,8 GB.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LeRobot ACT (Action Chunking Transformer), chunk de 40 a 20 Hz |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada por chunk de acciones de 40 pasos) |
| Tipos de cuantizacion | no disponible (pesos PyTorch `.pt`) |
| Idiomas soportados | no aplica (modelo de política robótica) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`), `model_epoch_500.pt` |
| Entrenamiento | 985 demostraciones MimicGen Coffee D1, 3 semillas (s101, s102, s103) |
| Entorno | simulación únicamente |

## Arquitectura y entrenamiento

El modelo es un ACT, una política de imitación tipo transformer que predice un bloque contiguo (chunk) de 40 acciones a 20 Hz en cada paso, condicionada en la observación actual del entorno. Entrena con 985 demostraciones del dataset MimicGen Coffee D1 producidas mediante el código de recolección de Agentic Data Curation (arXiv 2612.06252).

La innovación del experimento es el filtrado previo: se eliminan los pasos con movimiento de mano menor de 1 mm y 1 grado y movimiento de dedos menor de 0,5 mm mientras el comando de pinza no cambia, lo que suprime el 19,4 % de los pasos y concentra el entrenamiento en transiciones informativas. La optimización usa batch de 128 dentro de un calendario de 100.000 pasos interrumpido a 50.000 (época 500), con tres semillas publicadas. No se documenta en la model card el número de tokens ni el uso de RLHF/DPO (no aplica en este tipo de política).

## Capacidades

- Política de imitación para manipulación robótica en simulación (tarea MimicGen Coffee D1).
- Predicción de chunks de 40 acciones a 20 Hz con una mano robótica con pinza.
- Reproducción de experimentos de data curation (filtrado de pasos "motionless") con tres semillas.
- Compatible con el ecosistema LeRobot para carga y evaluación de checkpoints ACT.
- Sin capacidades de generación de texto, visión general, tool calling, agentes de lenguaje, matemáticas ni multilingüismo.

## Casos de uso

- Evaluación de políticas ACT en simulación: cargar `model_epoch_500.pt` en LeRobot y medir la tasa de éxito en la tarea Coffee D1 para validar la recolección de datos.
- Estudio de data curation: comparar esta política filtrada (19,4 % de pasos eliminados) contra una entrenada con todas las demostraciones para aislar el efecto del filtrado.
- Reproducibilidad de experimentos: usar las tres semillas (s101, s102, s103) para cuantificar la varianza de entrenamiento con el mismo calendario de 50.000 pasos.
- Transferencia del pipeline: reutilizar el código de filtrado de pasos estáticos en otros datasets robóticos para reducir coste de entrenamiento.
- Benchmark de eficiencia: medir el ahorro de cómputo (50k pasos frente a los 100k previstos) y su impacto en la calidad de la política como baseline para trabajos de curriculum learning.
- Docencia e investigación en robot learning: usar el checkpoint para explicar el flujo chunk de ACT y el efecto de la frecuencia de 20 Hz en la dinámica del manipulador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con detalle; el repositorio pesa 3,8 GB, por lo que la inferencia debe caber en aproximadamente 4 GB de memoria si se carga a precisión completa.
- GPU recomendadas: no disponible; una GPU consumer con ≥8 GB (RTX 3060, RTX 4060, RTX 4070/4090) debería ser suficiente por el tamaño del checkpoint.
- Opciones de despliegue: carga directa con PyTorch y el ecosistema LeRobot; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; dependen de la simulación y de la política ACT, no documentadas en la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `learner1119/act-coffee-d1-initial-still-steps-removed-50k` | ACT (robot policy) | no disponible | chunk 40 @ 20 Hz | no disponible | Hugging Face, 3,8 GB |
| ACT original (LeRobot) | ACT (robot policy) | no disponible | chunk configurable | no disponible | Referencia de la librería |
| Diffusion Policy | Robot policy | no disponible | horizonte configurable | no disponible | Librería pública |
| π0 / VLA genéricos | VLA | no disponible | no disponible | no disponible | Librerías públicas |

No se dispone de valores numéricos de parámetros, contexto o rendimiento para establecer comparaciones cuantitativas; la comparativa cualitativa se limita a familia arquitectónica y propósito.

## Limitaciones y advertencias

- Uso restringido a simulación; no hay evidencia publicada de transferencia a hardware real.
- Tarea y dataset concretos (MimicGen Coffee D1); no generaliza a otras tareas ni morfologías fuera de las entrenadas.
- Licencia no especificada: no se puede asumir uso comercial sin permiso del autor.
- No aporta documentación de número de parámetros, VRAM exacta, idiomas ni rendimiento medido.
- El filtrado del 19,4 % de pasos puede introducir sesgo hacia transiciones rápidas y penalizar reconstrucción de movimientos finos de pinza.
- Checkpoint detenido en 50.000 de 100.000 pasos: puede estar sub-entrenado respecto a la política final prevista.
- Riesgo de sobreajuste a las trayectorias de 985 demostraciones y a las configuraciones de los tres seeds documentados.

## Enlaces

- [Hugging Face: learner1119/act-coffee-d1-initial-still-steps-removed-50k](https://huggingface.co/learner1119/act-coffee-d1-initial-still-steps-removed-50k)
- arXiv 2612.06252 (referencia citada en la model card para Agentic Data Curation; enlace no disponible)
- LeRobot (librería de inferencia/entrenamiento ACT; enlace no disponible en la información proporcionada)
