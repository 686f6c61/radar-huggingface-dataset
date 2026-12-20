# learner1119/act-posco-r2s-v7-d0ngtn-m45-square-joint27-s43-80k

## Resumen

`act-posco-r2s-v7-d0ngtn-m45-square-joint27-s43-80k` es un checkpoint de política robótica entrenada con el algoritmo ACT (Action Chunking Transformer) sobre el framework LeRobot 0.4.4, publicado por el usuario `learner1119`. No es un modelo de lenguaje: es un modelo de control para una tarea única de manipulación (colocar un saggar cuadrado —una bandeja refractaria de 400 g— sobre la bandeja derecha con el brazo y la mano derechos) dentro de un entorno simulado en MuJoCo que reproduce una celda real de POSCO.

El modelo consume observaciones visuales de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo a 192 × 336 píxeles) más el estado articular, y predice secuencias de 30 pasos de objetivos articulares absolutos para 27 grados de libertad (7 del brazo derecho y 20 de la mano derecha). Se entrenó durante 80.000 pasos con semilla 43 sobre una NVIDIA B200, generando un checkpoint cada 10.000 pasos.

Su relevancia es acotada: se trata de un artefacto de investigación reproducible dentro de una "escalera de datos" (data ladder) del conjunto POSCO v7, útil para estudiar cómo escala el rendimiento de ACT con el número de layouts reales (45 en esta variante) y para comparar checkpoints intermedios de una misma campaña de entrenamiento. No hay pipeline, licencia ni idiomas declarados en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (chunk de acción de 30 pasos; ventana de observación no especificada) |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, sin cuantizaciones publicadas) |
| Idiomas soportados | no aplica (modelo de control robótico) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, pesos + estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es un transformer con encoder visual y decoder autorregresivo que predice "chunks" de acciones futuras en lugar de una sola acción por paso, lo que reduce el error de compuestos y suaviza el control. En esta configuración, el modelo toma imágenes de dos cámaras (cabeza y muñeca derecha, render MuJoCo a 192 × 336) junto con el estado articular (27 dimensiones) y emite 30 objetivos articulares absolutos por inferencia. La normalización es media/desviación estándar.

El entrenamiento usó AdamW con tasa de aprendizaje 5e-5, batch de 32, semilla 43 y 80.000 pasos sobre una NVIDIA B200, con checkpoints cada 10.000 pasos. El conjunto de datos `posco_r2s_v7_d0ngtn_m45_square_joint27` combina D0NGT con las excursiones y la etiqueta de retorno de D0NGN, e incluye 45 layouts reales (los 45 que conservaron las siete variantes de la escalera). El modelo real2sim de MuJoCo incorpora la pantalla derecha como pared de colisión y un saggar de 400 g. No se documenta número de tokens, composición del dataset ni uso de RLHF/DPO (no aplica en este dominio).

## Capacidades

- Control de manipulación robótica de tarea única: colocar un saggar cuadrado sobre la bandeja derecha con brazo y mano derechos.
- Predicción de chunks de 30 pasos de objetivos articulares absolutos (27 DoF: 7 brazo + 20 mano).
- Fusión de observaciones visuales de dos cámaras (cabeza y muñeca) con estado articular propioceptivo.
- Política entrenada en simulación (MuJoCo real2sim) con modelo de colisión para la pantalla derecha.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo "thinking", visión general ni audio.

## Casos de uso

- Evaluación de escalado de datos en ACT: comparar este checkpoint (45 layouts) con las otras variantes de la escalera POSCO v7 para medir cuánto mejora la política al aumentar el número de layouts reales.
- Estudio de checkpoints intermedios: los checkpoints cada 10.000 pasos permiten analizar curvas de aprendizaje y detectar sobreajuste o colapso en la tarea del saggar.
- Validación de real2sim: usar el modelo en el simulador MuJoCo con la pantalla derecha como pared de colisión para comprobar si la política transfiere del simulador a la celda física.
- Benchmark interno de manipulación diestra: servir como línea base de una tarea de precisión (colocar un objeto de 400 g en una bandeja) para comparar con políticas posteriores o con otros algoritmos (diffusion policy, VLA).
- Reproducción de experimentos: el repositorio de 1,0 GB con pesos y estadísticas permite reproducir la inferencia con LeRobot 0.4.4 y el script `posco_act_task_train.py`.
- Docencia e investigación en robótica: ejemplo completo y documentado de pipeline ACT (dataset, normalización, chunking, entrenamiento en B200) para cursos o trabajos de fin de máster.
- Análisis de robustez a variaciones de layout: al estar entrenado con 45 layouts concretos, permite estudiar la sensibilidad de la política a cambios de posición del saggar y de la bandeja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 1,0 GB, lo que sugiere un modelo pequeño (del orden de cientos de millones de parámetros o menos), pero no se confirma.
- GPU de entrenamiento: una NVIDIA B200 (80.000 pasos, batch 32, imágenes 192 × 336).
- GPU recomendadas para inferencia: no disponible; por el tamaño del repositorio, es plausible que quepa en GPUs consumer (RTX 3060/4090), pero no hay dato confirmado.
- Opciones de despliegue: LeRobot 0.4.4 con PyTorch (`checkpoint-<step>/model.pt`); no se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|
| act-posco-r2s-v7-d0ngtn-m45-square-joint27-s43-80k | no disponible | chunk 30, 27 DoF | no disponible | Hugging Face (0 descargas, 0 likes) |
| Otras variantes de la escalera POSCO v7 | no disponible | no disponible | no disponible | no confirmada en la información |
| ACT original (LeRobot) | no disponible | configurable | no disponible | no confirmada en la información |

No se dispone de datos comparativos de parámetros, contexto ni rendimiento para modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Tarea única y muy específica: solo coloca un saggar cuadrado de 400 g en la bandeja derecha con brazo y mano derechos; no generaliza a otras tareas.
- Entrenado en simulación (MuJoCo real2sim): el rendimiento en la celda física real no está verificado en la información disponible.
- Solo 45 layouts reales: la robustez ante variaciones de posición, iluminación o fricción es limitada.
- Licencia no declarada: no se puede asumir uso comercial; hay que contactar con el autor antes de cualquier despliegue.
- Sin pipeline ni idiomas declarados en la ficha de Hugging Face; 0 descargas y 0 likes, lo que indica un artefacto de investigación sin validación comunitaria.
- Riesgo de sobreajuste a los checkpoints concretos y a la configuración de cámaras (192 × 336, cámaras cabeza y muñeca); cambiar la resolución o el montaje de cámaras invalida la política.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de NLP ni usarse para generación de texto, código o razonamiento.
- Las estadísticas de normalización están embebidas en `model.pt`; usar pesos sin ellas produce acciones incorrectas.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0ngtn-m45-square-joint27-s43-80k
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
