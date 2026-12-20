# learner1119/act-posco-r2s-v7-d0n-m45-square-joint27-s45-80k

## Resumen

`act-posco-r2s-v7-d0n-m45-square-joint27-s45-80k` es un checkpoint de una política robótica de una sola tarea entrenada con ACT (Action Chunking with Transformers) sobre el stack LeRobot 0.4.4. El autor, `learner1119`, lo publica como parte de una "escalera de datos" (data ladder) denominada POSCO v7, orientada a una tarea concreta de manipulación: colocar una saggar cuadrada con el brazo y la mano derechos sobre la bandeja derecha.

El modelo no es un modelo de lenguaje, sino una política de imitación que mapea observaciones (imágenes de cámara de cabeza y muñeca derecha más estado articular) a objetivos articulares absolutos de 27 grados de libertad (7 del brazo derecho y 20 de la mano derecha). Se entrenó durante 80.000 pasos con semilla 45, tamaño de chunk 30, normalización mean/std, optimizador AdamW con tasa de aprendizaje 5e-5 y batch de 32, sobre una única GPU NVIDIA B200.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de un entrenamiento real2sim en MuJoCo, con un conjunto de datos depurado (D0N, con todas las esperas eliminadas y 45 layouts reales) y un protocolo de checkpoints cada 10.000 pasos que permite estudiar la curva de aprendizaje de ACT en tareas de precisión con contacto físico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; chunk de acción de 30 pasos) |
| Tipos de cuantización | no disponible (pesos en `model.pt`, sin cuantización publicada) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `model.pt` dentro de `checkpoint-<step>/`, con estadísticas de normalización incluidas |
| Tamaño del repositorio | 1,0 GB |
| Entrada de observación | imágenes 192 x 336 (cámara de cabeza y muñeca derecha, render MuJoCo) + estado articular |
| Espacio de acción | joint27: brazo derecho 7 + mano derecha 20, objetivos articulares absolutos |
| Entrenamiento | 80.000 pasos, batch 32, AdamW 5e-5, semilla 45, 1 x NVIDIA B200 |
| Checkpoints | cada 10.000 pasos |

## Arquitectura y entrenamiento

ACT es un transformer de política de imitación que predice un chunk de acciones futuras (aquí 30 pasos) a partir de observaciones visuales y propioceptivas, en lugar de una única acción por paso. Esto reduce el error de acumulación típico de las políticas reactivas y suaviza la ejecución en tareas de manipulación con contacto. La entrada visual combina dos cámaras renderizadas en MuJoCo (cabeza y muñeca derecha) a resolución 192 x 336, y la salida son objetivos articulares absolutos de 27 grados de libertad.

El entrenamiento usa el conjunto `posco_r2s_v7_d0n_m45_square_joint27`, una variante D0N en la que se han eliminado todas las esperas de la trayectoria original D0 (inicio, cierre y apertura de mano, uniones y final): los ticks en movimiento conservan la velocidad de D0 y las esperas se recorren a la velocidad de sus vecinos en movimiento, sin retención en el cierre y sin ticks de D1. El dataset cubre 45 layouts reales, los 45 que conservaron las siete configuraciones de la escalera. La simulación es un modelo real2sim de MuJoCo con la pantalla derecha como pared de colisión y una saggar de 400 g. No se documenta en la información disponible si hubo aumento de datos, regularización adicional o validación cruzada entre layouts.

## Capacidades

- Política de imitación de una sola tarea: colocar la saggar cuadrada con el brazo y la mano derechos sobre la bandeja derecha.
- Predicción de chunks de acción de 30 pasos con objetivos articulares absolutos de 27 grados de libertad.
- Fusión de dos vistas visuales (cabeza y muñeca derecha) con estado articular propioceptivo.
- Control de brazo de 7 grados de libertad y mano de 20 grados de libertad.
- Ejecución en simulación MuJoCo con contacto físico modelado (saggar de 400 g, pared de colisión).
- No dispone de generación de texto, razonamiento simbólico, tool calling, capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Evaluación de políticas de imitación en simulación: el checkpoint permite reproducir la curva de aprendizaje de ACT a lo largo de los 80.000 pasos y comparar checkpoints cada 10.000 pasos sobre los 45 layouts del conjunto.
- Estudio de contacto y agarre: al modelar la saggar de 400 g y la pantalla derecha como pared de colisión, sirve para analizar estabilidad de agarre y colisiones en tareas de colocación con precisión.
- Real2sim y transferencia sim-a-real: el modelo MuJoCo con parámetros reales (masa, geometría, pared de colisión) permite validar políticas antes de desplegarlas en el robot físico.
- Benchmark interno de ACT: como referencia de una configuración concreta (chunk 30, AdamW 5e-5, batch 32, 192 x 336) para comparar variantes de arquitectura o de datos dentro de la escalera POSCO v7.
- Depuración de datasets de demostración: la variante D0N (sin esperas, sin ticks de D1) permite medir el efecto de eliminar pausas en la calidad de la política entrenada.
- Generación de datos sintéticos de evaluación: el entorno MuJoCo y los 45 layouts permiten muestrear trayectorias de referencia para entrenar o validar otros modelos de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,0 GB, pero incluye múltiples checkpoints (uno cada 10.000 pasos), por lo que el peso de un checkpoint individual no se detalla en la información proporcionada.
- GPU de entrenamiento: una NVIDIA B200, según la model card.
- GPU recomendadas para inferencia: no disponible. ACT con dos cámaras a 192 x 336 y un transformer de chunk 30 es un modelo pequeño en comparación con LLM, por lo que es plausible que quepa en GPUs de consumo, pero no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot 0.4.4 (script `posco_act_task_train.py` citado en la model card) y el entorno MuJoCo del real2sim. No se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d0n-m45-square-joint27-s45-80k | Política ACT (una tarea) | no disponible | chunk 30 | no disponible | Hugging Face, 0 descargas, 0 likes |
| Otros checkpoints de la escalera POSCO v7 | Política ACT (una tarea) | no disponible | no disponible | no disponible | no disponible |
| ACT original (Zhao et al., 2023) | Política ACT (referencia) | no disponible | chunk configurable | no disponible en esta ficha | Repositorio público del paper |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría (diffusion policy, VLA, etc.); la información proporcionada solo describe este checkpoint y su configuración de entrenamiento.

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo objeto: no generaliza a otras tareas, objetos ni configuraciones de bandeja fuera de las 45 layouts del conjunto.
- Sesgo de datos: entrenado exclusivamente con los 45 layouts que sobrevivieron a las siete configuraciones de la escalera, lo que puede introducir sesgo hacia esas geometrías concretas.
- Riesgo de sobreajuste a la simulación: el entrenamiento es real2sim en MuJoCo; el rendimiento en el robot físico no está documentado.
- Dependencia del render de MuJoCo: las cámaras de entrada son renders sintéticos (192 x 336); diferencias de iluminación, calibración o textura en el mundo real pueden degradar el rendimiento.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución de los pesos.
- Sin métricas publicadas: no hay tasas de éxito, curvas de pérdida ni comparativas con otros checkpoints de la escalera.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa.
- El checkpoint incluye estadísticas de normalización (mean/std) en `model.pt`; usarlo sin ellas o con otra normalización invalidaría las predicciones.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0n-m45-square-joint27-s45-80k
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información proporcionada.
