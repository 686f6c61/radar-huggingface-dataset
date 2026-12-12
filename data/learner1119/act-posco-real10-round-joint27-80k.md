# learner1119/act-posco-real10-round-joint27-80k

## Resumen

`act-posco-real10-round-joint27-80k` es una política robótica de una sola tarea entrenada con el algoritmo ACT (Action Chunking Transformer) sobre datos de teleoperación reales recogidos con un robot FFW SH5 en las instalaciones de POSCO (fecha 12-09). La tarea consiste en trasladar el saggar redondo con el brazo y la mano izquierdos hasta la bandeja izquierda. El autor, `learner1119`, publica el checkpoint final tras 80.000 pasos de entrenamiento en una única NVIDIA B200.

El modelo no es un LLM ni un modelo de lenguaje: es un policy de imitación que mapea observaciones visuales (cámara de cabeza y cámara de muñeca del brazo activo) y el estado articular a objetivos articulares absolutos de 27 dimensiones (7 articulaciones del brazo + 20 de la mano). Está implementado sobre LeRobot 0.4.4 y se distribuye como un único fichero `model.pt` que contiene pesos y estadísticas de normalización.

Su relevancia es acotada pero práctica: sirve como referencia reproducible de un pipeline ACT completo (dataset a 10 fps, chunk de 30, normalización media/desviación, AdamW a 5e-5, batch 32, imágenes 192x336) para manipulación bimanual con agarre diestro en un entorno industrial real. El repositorio ocupa 0,2 GB y no declara licencia, idiomas ni pipeline.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; chunk de acción de 30 pasos |
| Tipos de cuantización | no disponible (checkpoint en `model.pt`, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch) con pesos y estadísticas de normalización integradas |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder con un cuello de botella estilo CVAE que predice un chunk de 30 acciones futuras en lugar de una acción por paso, lo que reduce el error de acumulación típico de las políticas de imitación paso a paso. La entrada combina imágenes de dos cámaras (cabeza y muñeca del brazo activo) redimensionadas a 192x336, junto con el estado articular de 27 dimensiones; la salida son objetivos articulares absolutos de las mismas 27 dimensiones.

El entrenamiento usa el dataset `learner1119/261209-POSCO-merge-10fps-sim-text`, restringido a los episodios de la tarea del saggar redondo, excluyendo 8 episodios reservados (uno de cada diez) para seleccionar el checkpoint por error de acción. Se aplica normalización media/desviación, optimizador AdamW con learning rate 5e-5, batch de 32, semilla 42 y 80.000 pasos con checkpoint cada 10.000. Todo el entrenamiento se ejecutó en una sola NVIDIA B200. No se documenta uso de RLHF, DPO ni aumento de datos más allá del filtrado por tarea.

## Capacidades

- Ejecución de una única tarea de manipulación: llevar el saggar redondo con el brazo y la mano izquierdos a la bandeja izquierda.
- Control articular absoluto de 27 grados de libertad (7 del brazo + 20 de la mano).
- Percepción visual desde dos cámaras simultáneas (cabeza y muñeca activa).
- Predicción de chunks de 30 acciones, lo que permite ejecución con control a mayor frecuencia que la de inferencia.
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking) ni de visión general más allá de las dos cámaras de entrada.

## Casos de uso

- Automatización de una celda de manipulación en POSCO: la política ejecuta el traslado del saggar redondo a la bandeja izquierda en el entorno para el que fue entrenada, sustituyendo la teleoperación por ejecución autónoma.
- Referencia para réplicas de pipelines ACT: sirve como checkpoint de partida para validar la integración con LeRobot 0.4.4 y el script `posco_act_task_train.py` antes de entrenar tareas nuevas.
- Evaluación de selección de checkpoint: los 8 episodios retenidos permiten reproducir el criterio de elección por error de acción y comparar checkpoints intermedios cada 10.000 pasos.
- Estudio de manipulación bimanual con mano diestra: el espacio de acción de 27 dimensiones (incluida la mano de 20 articulaciones) es útil para analizar el control fino de agarre en tareas de pick-and-place industrial.
- Base para fine-tuning en tareas análogas: al compartir dataset y esquema de observación con otros experimentos del mismo autor, se puede reutilizar como inicialización para variantes de la misma celda.
- Docencia y divulgación: ejemplo completo y reproducible de entrenamiento ACT con datos reales a 10 fps, útil para explicar chunking, normalización y evaluación por error de acción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona que el checkpoint se eligió por error de acción sobre 8 episodios retenidos, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,2 GB, por lo que el checkpoint cabe en GPUs de consumo con holgura, pero no se publica el consumo real.
- GPU de entrenamiento documentada: una NVIDIA B200.
- GPU recomendadas para inferencia: no disponible; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM debería poder cargar el `model.pt`, pero no se confirma.
- ¿Cabe en GPU de consumo? Probablemente sí por tamaño de fichero, aunque no se especifica.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `model.pt` con pesos y estadísticas); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-real10-round-joint27-80k | ACT (política robótica) | no disponible | chunk 30 | no disponible | Hugging Face |
| Políticas ACT genéricas de LeRobot | ACT | no disponible | chunk configurable | según repositorio | Hugging Face / GitHub |
| Políticas Diffusion Policy | Diffusion Policy | no disponible | horizonte configurable | según repositorio | Hugging Face / GitHub |
| Políticas VLA (p. ej. OpenVLA) | VLA | miles de millones | contexto de lenguaje | según modelo | Hugging Face |

No se dispone de datos de rendimiento comparables para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas, objetos ni posiciones distintas de las del entrenamiento.
- Entrenado con datos de una celda concreta (POSCO, 12-09) y un robot FFW SH5; el cambio de calibración, cámaras o entorno puede degradar el rendimiento.
- Sin licencia declarada: no se puede asumir uso comercial; es necesario contactar con el autor antes de cualquier despliegue en producción.
- Riesgo de sobreajuste a la distribución de teleoperación; no se documentan evaluaciones en entornos no vistos.
- Sin información sobre sesgos, alucinación (no aplica en el sentido de LLM) ni robustez ante oclusiones o fallos de percepción.
- El checkpoint se publica como `model.pt` único, sin variantes cuantizadas ni formatos alternativos, lo que limita su despliegue en entornos con restricciones de runtime.
- Solo se conservan 8 episodios de validación; la selección de checkpoint por error de acción puede no reflejar el éxito real en ejecución.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-real10-round-joint27-80k
- Dataset referenciado: https://huggingface.co/datasets/learner1119/261209-POSCO-merge-10fps-sim-text
- LeRobot (framework): https://github.com/huggingface/lerobot
- Script de entrenamiento citado: `posco_act_task_train.py` (no se proporciona URL directa)
