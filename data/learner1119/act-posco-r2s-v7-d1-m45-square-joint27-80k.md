# learner1119/act-posco-r2s-v7-d1-m45-square-joint27-80k

## Resumen

`act-posco-r2s-v7-d1-m45-square-joint27-80k` es un checkpoint de política robótica de una sola tarea entrenado con el algoritmo ACT (Action Chunking with Transformers) sobre la librería LeRobot 0.4.4. Lo publica el usuario `learner1119` como parte de una escalera de datos interna denominada "POSCO v7", orientada a la tarea de manipulación "square saggar": trasladar una bandeja cuadrada (saggar) de 400 g con el brazo y la mano derechos hasta una bandeja situada a la derecha.

El modelo no es un modelo de lenguaje: es un policy de imitación que mapea observaciones (dos cámaras MuJoCo, cabeza y muñeca derecha, a 192 x 336 píxeles, más el estado articular) a objetivos articulares absolutos de 27 grados de libertad (7 del brazo derecho y 20 de la mano derecha). Se entrenó durante 80.000 pasos con un único seed (42) sobre una NVIDIA B200 y el repositorio ocupa 0,8 GB.

Su relevancia es acotada y de nicho: sirve como referencia reproducible de un pipeline real2sim con ACT para robótica de manipulación, y como ejemplo de entrenamiento de bajo coste en una tarea muy concreta. No hay información pública sobre licencia, idiomas ni pipeline de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (chunk de acciones de 30 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (checkpoint por paso, con pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder con chunking de acciones: en lugar de predecir una acción por paso, predice un bloque de 30 acciones futuras, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. El modelo consume dos imágenes (cámara de cabeza y cámara de muñeca derecha, renderizadas en MuJoCo, 192 x 336) y el estado articular, y produce objetivos articulares absolutos de 27 dimensiones.

El entrenamiento usó el conjunto `posco_r2s_v7_d1_m45_square_joint27`, con 45 layouts reales que sobrevivieron a los siete conjuntos de la escalera. La variante D1 re-temporiza la trayectoria D0 según el progreso de la demo de teleoperación más cercana, elimina las paradas cerca del agarre y cierra la mano mientras se mueve. El entorno real2sim es un modelo MuJoCo con la pantalla derecha como pared de colisión y un saggar de 400 g. Hiperparámetros: AdamW con lr 5e-5, batch 32, normalización mean/std, seed 42, 80.000 pasos con checkpoint cada 10.000, entrenado en una NVIDIA B200. No se documenta RLHF, DPO ni datos sintéticos adicionales.

## Capacidades

- Política de imitación de una sola tarea: mover el saggar cuadrado con el brazo y la mano derechos hasta la bandeja derecha.
- Predicción de chunks de 30 acciones articulares absolutas (27 DoF: 7 brazo + 20 mano).
- Entrada multimodal: dos cámaras (cabeza y muñeca derecha) más estado articular.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo "thinking", visión genérica ni audio.

## Casos de uso

- Investigación en imitación robótica: usar el checkpoint como línea base reproducible para comparar variantes de ACT (chunk size, normalización, número de pasos) en la misma tarea.
- Validación de pipelines real2sim: ejecutar la política en el entorno MuJoCo descrito (pared de colisión en la pantalla derecha, saggar de 400 g) para medir la brecha sim-a-real antes de desplegar en hardware.
- Benchmark de escaleras de datos: comparar el efecto de la variante D1 (re-temporización y cierre de mano en movimiento) frente a D0 con el mismo seed y presupuesto de pasos.
- Generación de trayectorias de referencia: extraer los chunks de 30 acciones para inicializar controladores o para análisis de cinemática del brazo derecho.
- Estudio de sensibilidad a la cámara de muñeca: evaluar el impacto de la segunda vista (wrist) frente a usar solo la cámara de cabeza en tareas de agarre.
- Docencia y formación en LeRobot: ejemplo completo de entrenamiento ACT con `posco_act_task_train.py`, incluido el guardado de estadísticas junto a los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta tasas de éxito, errores de posición ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 0,8 GB, lo que sugiere que la inferencia cabe holgadamente en GPUs de consumo, pero no se documenta el consumo real.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una NVIDIA B200.
- Cabe en GPU de consumo: probablemente sí por tamaño de checkpoint, sin datos confirmados.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt` con pesos y estadísticas); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a una política ACT).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d1-m45-square-joint27-80k | no disponible | chunk 30 acciones | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| ACT (LeRobot oficial) | no disponible | configurable | no disponible | no disponible | Hugging Face / GitHub |
| Diffusion Policy | no disponible | horizonte configurable | no disponible | no disponible | Hugging Face / GitHub |

No se dispone de datos públicos de rendimiento ni de licencia para establecer una comparación cuantitativa fiable con alternativas.

## Limitaciones y advertencias

- Política de una sola tarea: no generaliza a objetos, trayectorias ni brazos distintos del saggar cuadrado con el brazo derecho.
- Entrenada con un único seed (42) y 45 layouts; la varianza entre semillas no está caracterizada.
- Depende del modelo real2sim MuJoCo (pared de colisión en la pantalla derecha, saggar de 400 g); cambios en la escena física pueden degradar el comportamiento.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Sin métricas publicadas de tasa de éxito ni de brecha sim-a-real.
- Checkpoint de 0,8 GB con pesos y estadísticas de normalización; requiere respetar la normalización mean/std en inferencia.
- Riesgo de alucinación no aplica (no es un modelo generativo de texto), pero sí de deriva acumulada si se ejecutan chunks sin re-planificación.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d1-m45-square-joint27-80k
- LeRobot (librería referenciada en la model card, versión 0.4.4): no se proporciona enlace en la información disponible.
- Script de entrenamiento `posco_act_task_train.py`: mencionado en la model card, sin URL.
