# learner1119/act-posco-r2s-v7-d0-m45-square-joint27-80k

## Resumen

`act-posco-r2s-v7-d0-m45-square-joint27-80k` es un checkpoint de una política robótica de una sola tarea entrenada con el algoritmo ACT (Action Chunking with Transformers) sobre el framework LeRobot 0.4.4. Lo publica el usuario `learner1119` y corresponde al escalón `D0` de la "escalera de datos" POSCO v7: una tarea de manipulación concreta —colocar una bandeja cuadrada (saggar) con el brazo y la mano derechos sobre la bandeja derecha— definida en un modelo real2sim de MuJoCo.

El modelo consume observaciones de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo) y produce objetivos articulares absolutos de 27 dimensiones (7 del brazo derecho y 20 de la mano derecha), emitidos en chunks de 30 acciones. Se entrenó durante 80 000 pasos con AdamW a 5e-5, batch 32, imágenes de 192 x 336 y semilla 42, en una única GPU NVIDIA B200, con un checkpoint cada 10 000 pasos.

Es relevante como ejemplo reproducible de entrenamiento de políticas de imitación para robótica en simulación, y por su encaje en una escalera de datos que aísla el efecto de la planificación de movimiento frente a la variabilidad de layouts reales. No es un modelo de lenguaje ni un modelo fundacional multimodal: es un artefacto específico de tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación multimodal con chunk de 30 acciones |
| Tipos de cuantizacion | no disponible (checkpoint en `model.pt` con pesos y estadísticas) |
| Idiomas soportados | no disponible (modelo de control robótico, sin entrada de texto) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, pesos + estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es una arquitectura transformer de imitación tipo behavior cloning que predice secuencias de acciones (chunks) en lugar de acciones individuales, lo que reduce el error de compounding en horizontes largos. En esta configuración el modelo toma imágenes de dos cámaras (cabeza y muñeca derecha, render MuJoCo) junto con el estado articular y genera objetivos absolutos de 27 articulaciones del brazo y la mano derechos. La normalización de entradas y salidas es mean/std.

El entrenamiento se realizó sobre el conjunto `posco_r2s_v7_d0_m45_square_joint27`: un escenario D0 de planificación de movimiento pura con el planificador v7, incluyendo un muro en la comprobación de colisiones con margen de 5 cm, 45 layouts reales que todas las siete configuraciones de la escalera conservaron, y un modelo real2sim de MuJoCo con la pantalla derecha como pared de colisión y una bandeja de 400 g. Hiperparámetros: AdamW a 5e-5, batch 32, 80 000 pasos, semilla 42, checkpoints cada 10 000 pasos, una NVIDIA B200. No se indica número de tokens ni uso de RLHF/DPO (no aplica a este tipo de política).

## Capacidades

- Generación de comandos de control articular (27 dimensiones absolutas) para brazo y mano derechos.
- Política de una sola tarea: manipulación de una bandeja cuadrada sobre una bandeja objetivo.
- Entrada multimodal visual: dos cámaras (cabeza y muñeca derecha) renderizadas en MuJoCo.
- Predicción por chunks de 30 acciones, con estadísticas de normalización embebidas en el checkpoint.
- Entrenamiento y evaluación en simulación real2sim (MuJoCo) con modelo de colisiones.
- No soporta tool calling, agentes, razonamiento de múltiples pasos ni capacidades multilingües.

## Casos de uso

- Evaluación de políticas de imitación en simulación: usar el checkpoint como línea base en un banco de pruebas MuJoCo para medir tasa de éxito en la tarea de colocación de la bandeja y comparar variantes de la escalera de datos.
- Estudio del efecto de la planificación de movimiento: al ser el escalón D0 (planificación pura con muro a 5 cm), sirve para aislar cuánto aporta el planificador frente a los escalones con layouts reales.
- Investigación en real2sim: permite validar la transferencia de una política entrenada con render de MuJoCo a configuraciones físicas equivalentes antes de desplegar en hardware.
- Benchmarking de hiperparámetros de ACT: los checkpoints cada 10 000 pasos permiten trazar curvas de aprendizaje y seleccionar el punto de corte óptimo para la tarea.
- Docencia y reproducción: ejemplo autocontenido de pipeline LeRobot 0.4.4 (dataset, script `posco_act_task_train.py`, checkpoint con estadísticas) para formar a nuevos investigadores en robótica de imitación.
- Integración en cadenas de control robótico: el modelo emite objetivos articulares compatibles con controladores de posición de un manipulador de 7 grados de libertad con mano de 20.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,8 GB, lo que sugiere que la inferencia cabe holgadamente en una GPU de consumo, pero no se publica el tamaño exacto de parámetros ni el pico de memoria.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una NVIDIA B200. Para inferencia, cualquier GPU con suficiente memoria para el checkpoint y los renderizados MuJoCo debería ser viable.
- Cabe en GPU de consumo: probablemente sí (checkpoint < 1 GB), aunque no se confirma en la información disponible.
- Opciones de despliegue: inferencia vía PyTorch/LeRobot 0.4.4; no se mencionan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, ACT es una de las políticas de imitación más extendidas en LeRobot junto con Diffusion Policy y VQ-BeT, pero no se aportan datos de parámetros, contexto ni rendimiento de esas alternativas en esta ficha.

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo escenario: no generaliza a otras tareas, objetos ni configuraciones de brazo.
- Entrenado íntegramente en simulación (MuJoCo real2sim); el rendimiento en hardware físico no está verificado en la información disponible.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Sin datos de benchmarks ni de tasa de éxito: no hay evidencia cuantitativa de rendimiento.
- Depende del render de MuJoCo para las cámaras de entrada; cambios en la cámara o en la iluminación pueden degradar la política.
- El estado y la acción son objetivos articulares absolutos de 27 dimensiones; requiere un robot con la misma cinemática (brazo de 7 + mano de 20).
- Riesgo de sobreajuste a los 45 layouts del conjunto de entrenamiento; no se documenta validación fuera de distribución.
- No es un modelo de lenguaje: no debe evaluarse con métricas de texto ni usarse para tareas de NLP.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0-m45-square-joint27-80k
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
