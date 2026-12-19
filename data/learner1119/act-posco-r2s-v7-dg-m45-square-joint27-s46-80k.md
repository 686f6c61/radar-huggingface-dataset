# learner1119/act-posco-r2s-v7-dg-m45-square-joint27-s46-80k

## Resumen

`act-posco-r2s-v7-dg-m45-square-joint27-s46-80k` es un checkpoint de política robótica entrenado con el algoritmo ACT (Action Chunking Transformer) sobre la librería LeRobot 0.4.4. Lo publica el usuario `learner1119` en Hugging Face y está especializado en una única tarea de manipulación: coger un saggar cuadrado (una bandeja refractaria) con el brazo y la mano derechos y depositarlo sobre la bandeja derecha, dentro de un entorno POSCO simulado en MuJoCo.

El modelo no es un LLM ni un modelo de propósito general: es una política de imitación que mapea observaciones (imágenes de cámara de cabeza y muñeca derecha más estado articular) a acciones articulares absolutas de 27 dimensiones (7 del brazo derecho y 20 de la mano derecha). Se entrenó durante 80.000 pasos con datos de una escalera de dificultad (`posco_r2s_v7`) que combina una trayectoria nominal, perturbaciones gaussianas y 45 layouts reales, con el objetivo de generalizar a variaciones de posición del objeto.

Su relevancia es acotada pero clara para quien trabaje en robótica de manipulación con ACT y LeRobot: documenta una receta completa de entrenamiento (normalización, hiperparámetros, tamaño de chunk, resolución de imagen) y ofrece checkpoints cada 10.000 pasos para estudiar curvas de aprendizaje en una tarea realista de real2sim.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; chunk de acción de 30 pasos |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, sin cuantizaciones publicadas) |
| Idiomas soportados | no aplica (modelo de robótica, sin entrada/salida de texto) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, incluye pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder que predice un chunk de 30 acciones futuras a partir de la observación actual. La entrada combina imágenes de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo a 192 x 336 píxeles) con el estado articular; la salida son objetivos articulares absolutos de 27 dimensiones (7 del brazo derecho y 20 de la mano derecha). La normalización de acciones usa media y desviación estándar calculadas sobre el dataset.

El entrenamiento se hizo con AdamW a 5e-5, batch 32, semilla 46 y 80.000 pasos, guardando un checkpoint cada 10.000, en una única NVIDIA B200. Los datos provienen de `posco_r2s_v7_dg_m45_square_joint27`: una trayectoria nominal D0, una trayectoria gaussiana alrededor de ella (sigma 0.15 rad, longitud de escala 1 s, anclada en el cierre y la apertura), una banda cercana 2,5-0,5 s antes del cierre, y 45 layouts reales (los 45 que conservaron las siete configuraciones de la escalera). El modelo real2sim de MuJoCo incluye la pantalla derecha como pared de colisión y un saggar de 400 g.

## Capacidades

- Política de imitación de una sola tarea: coger el saggar cuadrado con brazo y mano derechos y colocarlo en la bandeja derecha.
- Control articular continuo de 27 dimensiones (7 brazo + 20 mano) con objetivos absolutos.
- Predicción de chunks de 30 acciones, lo que reduce el error de acumulación típico de políticas paso a paso.
- Entrada multimodal: dos cámaras (cabeza y muñeca derecha) más estado articular.
- Generalización a variaciones de layout dentro del dominio de entrenamiento (45 layouts reales más perturbaciones gaussianas).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en imitación robótica: usar los checkpoints intermedios (cada 10.000 pasos) para estudiar curvas de aprendizaje y estabilidad de ACT en una tarea de pick-and-place con contacto.
- Benchmark de real2sim: evaluar la brecha entre política entrenada en MuJoCo y ejecución en robot real, aprovechando que el modelo real2sim incluye la pared de colisión y el peso del saggar.
- Punto de partida para fine-tuning: reutilizar el checkpoint como inicialización para tareas similares de manipulación con brazo y mano derechos en el mismo entorno POSCO.
- Validación de pipelines LeRobot 0.4.4: el repo documenta la receta exacta (`posco_act_task_train.py`, normalización, chunk 30, resolución 192 x 336) y sirve como referencia reproducible.
- Estudio de robustez a perturbaciones: comparar el rendimiento del checkpoint final frente a los intermedios bajo las trayectorias gaussianas (sigma 0.15 rad) del dataset.
- Docencia y reproducción: ejemplo completo de entrenamiento de ACT en una sola GPU B200 con hiperparámetros explícitos y dataset descrito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 0,6 GB, por lo que la inferencia cabe holgadamente en GPUs consumer.
- GPU de entrenamiento documentada: una NVIDIA B200 para 80.000 pasos.
- GPU recomendadas para inferencia: cualquier GPU con al menos unos pocos GB de VRAM (RTX 3060 o superior es suficiente por el tamaño del repo); no se especifica un mínimo oficial.
- Cabe en GPU consumer: sí, dado el tamaño del checkpoint (0,6 GB).
- Opciones de despliegue: carga directa con LeRobot 0.4.4 (`checkpoint-<step>/model.pt`); no se documentan exportaciones a ONNX, TensorRT ni integraciones con vLLM/llama.cpp/Ollama (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-dg-m45-square-joint27-s46-80k | ACT (LeRobot 0.4.4) | no disponible | chunk 30 | no disponible | Hugging Face (0 descargas, 0 likes) |
| Otros checkpoints ACT de LeRobot | ACT | no disponible | chunk variable | según repo | Hugging Face (varios) |
| Políticas de imitación tipo Diffusion Policy | Difusión | no disponible | horizonte variable | según repo | Hugging Face / repos académicos |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo entorno: no generaliza fuera de la tarea "saggar cuadrado a bandeja derecha" en el simulador POSCO.
- Entrenado en MuJoCo (real2sim); el rendimiento en robot real no está documentado y puede degradarse por la brecha sim-real.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Sin métricas publicadas de éxito, error de posición ni curvas de evaluación: no hay evidencia cuantitativa de rendimiento.
- Repo con 0 descargas y 0 likes: no hay validación externa ni reportes de terceros.
- Depende de la versión LeRobot 0.4.4 y del formato `model.pt` con estadísticas de normalización; cambios de versión pueden romper la carga.
- Las observaciones asumen exactamente dos cámaras (cabeza y muñeca derecha) a 192 x 336 y estado articular de 27 dimensiones; cualquier cambio en la configuración de sensores invalida la política.
- No apto para tareas de lenguaje, razonamiento, código ni agentes: es una política de control motor.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-dg-m45-square-joint27-s46-80k
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
