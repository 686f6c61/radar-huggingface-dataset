# learner1119/act-posco-r2s-v7-d0ngtn-m45-square-joint27-s44-80k

## Resumen

`act-posco-r2s-v7-d0ngtn-m45-square-joint27-s44-80k` es una política robótica de tarea única entrenada con la arquitectura ACT (Action Chunking Transformer) dentro del ecosistema LeRobot 0.4.4. El modelo ha sido publicado por el usuario `learner1119` y resuelve una tarea concreta de manipulación: colocar un saggar cuadrado (400 g) sobre la bandeja derecha utilizando el brazo y la mano derechos de un robot simulado en MuJoCo.

El entrenamiento se realizó sobre el conjunto de datos `posco_r2s_v7_d0ngtn_m45_square_joint27`, que combina 45 configuraciones reales de layout con un modelo real2sim en MuJoCo (incluyendo la pantalla derecha como muro de colisión). El espacio de estado y acción es `joint27`: 7 articulaciones del brazo derecho más 20 de la mano derecha, con objetivos articulares absolutos. Se entrenaron 80.000 pasos con semilla 44 en una NVIDIA B200, generando checkpoints cada 10.000 pasos.

Es relevante como ejemplo de política visuomotora ligera (repo de 1,0 GB) orientada a una tarea industrial concreta, reproducible y entrenada íntegramente en simulación, lo que facilita su evaluación antes de un posible despliegue en un gemelo digital o en un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de horizonte fijo: chunk de 30 pasos de acción) |
| Tipos de cuantizacion | no disponible (checkpoint en `model.pt`, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt` con pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder diseñado para imitación visuomotora que predice un "chunk" de 30 acciones futuras a partir de observaciones visuales y del estado articular. En esta configuración, las entradas son dos cámaras renderizadas en MuJoCo (cabeza y muñeca derecha) a resolución 192 x 336, junto con el estado `joint27` (7 articulaciones del brazo derecho y 20 de la mano derecha). Las acciones son objetivos articulares absolutos, normalizados con media y desviación estándar calculadas sobre el dataset.

El entrenamiento usó AdamW con tasa de aprendizaje 5e-5, batch de 32, 80.000 pasos y semilla 44, con checkpoints cada 10.000 pasos. El dataset `posco_r2s_v7_d0ngtn_m45_square_joint27` deriva de la escalera de datos POSCO v7: parte de D0NGT más las excursiones y etiqueta de retorno de D0NGN, cubriendo 45 layouts reales que se mantuvieron en los siete conjuntos de la escalera. El modelo real2sim incluye la pantalla derecha como muro de colisión y un saggar de 400 g. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de ajuste por preferencias.

## Capacidades

- Generación de trayectorias de acción para una tarea única: colocar el saggar cuadrado sobre la bandeja derecha.
- Control articular de 27 grados de libertad (brazo derecho 7 + mano derecha 20) con objetivos absolutos.
- Percepción visual desde dos cámaras (cabeza y muñeca derecha) renderizadas en MuJoCo.
- Predicción de chunks de 30 acciones, lo que reduce el error de compounding típico de políticas paso a paso.
- Operación en simulación real2sim con contacto físico modelado (muro de colisión y peso del saggar).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Validación de políticas en gemelo digital: ejecutar el checkpoint en el entorno MuJoCo `posco_r2s_v7` para comprobar la tasa de éxito de la tarea antes de transferir a hardware real, aprovechando que el modelo fue entrenado en ese mismo simulador.
- Benchmark interno de la escalera de datos POSCO v7: usar este checkpoint (45 layouts, semilla 44) como referencia frente a otros modelos de la misma escalera para medir el efecto del número de layouts y de las excursiones de retorno.
- Investigación en imitación visuomotora: servir como baseline reproducible de ACT con hiperparámetros documentados (AdamW 5e-5, batch 32, 80.000 pasos) para comparar variantes de arquitectura o de normalización.
- Desarrollo de pipelines de robótica con LeRobot: integrar el `model.pt` en scripts de LeRobot 0.4.4 para evaluación offline sobre episodios grabados y cálculo de métricas de error articular.
- Análisis de robustez a layout: evaluar el modelo sobre las 45 configuraciones reales del dataset para identificar en qué disposiciones falla la colocación del saggar.
- Formación y docencia: ejemplo didáctico de política de tarea única con espacio de acción articular de 27 dimensiones, útil para explicar chunking de acciones y normalización de estados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el repo ocupa 1,0 GB, por lo que la inferencia en FP32 requiere del orden de 2-4 GB de VRAM (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200, pero no se documentan requisitos mínimos de inferencia.
- Compatibilidad con GPU de consumo: probable en tarjetas con 4-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) dada la naturaleza ligera de ACT, aunque no está verificado en la información proporcionada.
- Opciones de despliegue: LeRobot 0.4.4 (`posco_act_task_train.py` como script de referencia); no se publican exportaciones a ONNX, TensorRT, GGUF ni integraciones con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d0ngtn-m45-square-joint27-s44-80k | ACT (LeRobot 0.4.4) | no disponible | chunk de 30 acciones | no disponible | Hugging Face, 1,0 GB |
| Otros checkpoints de la escalera POSCO v7 | ACT (LeRobot 0.4.4) | no disponible | chunk de 30 acciones | no disponible | no confirmada en la información |
| Políticas ACT genéricas de LeRobot | ACT | no disponible | chunk configurable | Apache 2.0 (LeRobot) | repositorio público de LeRobot |
| Políticas de difusión (Diffusion Policy) | Diffusion Policy | no disponible | horizonte configurable | variable según implementación | repositorios públicos |

La comparativa cuantitativa no está disponible: no se han publicado métricas de éxito ni parámetros exactos en la información proporcionada.

## Limitaciones y advertencias

- Tarea única: el modelo solo está entrenado para colocar el saggar cuadrado en la bandeja derecha; no generaliza a otras tareas ni objetos.
- Entrenado exclusivamente en simulación (MuJoCo real2sim): el gap sim-to-real no está caracterizado en la información disponible.
- Dependencia del layout: el entrenamiento cubre 45 configuraciones concretas; el comportamiento fuera de ese conjunto no está documentado.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución de los pesos.
- Sin métricas publicadas: no hay tasas de éxito, curvas de pérdida ni comparativas con otros checkpoints.
- Repositorio con 0 descargas y 0 likes: no hay evidencia comunitaria de validación independiente.
- Formato de pesos PyTorch con estadísticas de normalización embebidas: requiere el script de LeRobot 0.4.4 para cargar correctamente el estado y las acciones.
- No es un modelo de lenguaje: no admite prompts textuales, tool calling ni razonamiento simbólico.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0ngtn-m45-square-joint27-s44-80k
- LeRobot (framework): https://github.com/huggingface/lerobot
- MuJoCo (simulador): https://mujoco.org
