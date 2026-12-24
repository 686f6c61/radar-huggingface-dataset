# learner1119/act-posco-r2s-v7-mixtp45d0ngtn45-m45-square-joint27-s44-80k

## Resumen

`act-posco-r2s-v7-mixtp45d0ngtn45-m45-square-joint27-s44-80k` es un checkpoint de política robótica de una sola tarea entrenado con ACT (Action Chunking Transformer) sobre LeRobot 0.4.4, publicado por el usuario `learner1119`. La tarea consiste en manipular una bandeja cuadrada ("square saggar", 400 g) con el brazo y la mano derechos y depositarla sobre la bandeja derecha, en un entorno MuJoCo de tipo real2sim con la pantalla derecha modelada como pared de colisión.

El modelo no es un LLM: es una política de imitación que mapea observaciones (cámaras de cabeza y muñeca derecha renderizadas en MuJoCo) a objetivos articulares absolutos de 27 grados de libertad (7 del brazo derecho y 20 de la mano derecha). El dataset combina 45 episodios de teleoperación humana reproducidos en el simulador v7 y 45 episodios generados por MP + GRP (movimiento planificado con perturbación gaussiana), todos sobre los mismos 45 layouts reales.

Su relevancia es acotada: es un artefacto de investigación reproducible (seed 44, 80 000 pasos, checkpoint cada 10 000) para comparar datos de teleoperación frente a datos sintéticos en una tarea concreta de manipulación diestra. No hay pipeline, licencia ni idiomas declarados en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte de chunk de 30 pasos |
| Tipos de cuantizacion | no disponible (checkpoint `model.pt` en precisión de entrenamiento) |
| Idiomas soportados | no aplica (modelo de política robótica) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, con pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es un transformer de imitación que predice un chunk de 30 acciones futuras a partir de la observación actual, con normalización mean/std de las acciones. La entrada visual son dos cámaras (cabeza y muñeca derecha) a resolución 192 x 336, renderizadas desde el modelo MuJoCo real2sim. La salida son objetivos articulares absolutos de 27 dimensiones: 7 del brazo derecho y 20 de la mano derecha.

El entrenamiento se realizó con AdamW a tasa 5e-5, batch de 32, semilla 44 y 80 000 pasos en una única NVIDIA B200, guardando checkpoint cada 10 000 pasos. El dataset `posco_r2s_v7_mixtp45d0ngtn45_m45_square_joint27` contiene 90 episodios: 45 de teleoperación humana (TP replay de los 45 layouts reales en el modelo MuJoCo v7) y 45 de MP + GRP (D0NGTN, con tiempos de fase escalados por layout y excursiones con etiqueta de retorno). No se documenta número de tokens, composición más allá de esos dos bloques, ni uso de RLHF/DPO (no aplica en imitación supervisada).

## Capacidades

- Generación de acciones de manipulación para una única tarea: depositar la bandeja cuadrada de 400 g en la bandeja derecha con brazo y mano derechos.
- Control articular absoluto de 27 grados de libertad (7 brazo + 20 mano).
- Predicción por chunks de 30 pasos, lo que reduce el error de acumulación típico de políticas paso a paso.
- Entrada multimodal visual: cámara de cabeza y cámara de muñeca derecha a 192 x 336.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Evaluación de políticas en simulación: cargar el checkpoint en LeRobot 0.4.4 y ejecutar rollouts en el modelo MuJoCo v7 para medir tasa de éxito en la tarea de bandeja cuadrada.
- Comparativa teleoperación frente a datos sintéticos: usar el checkpoint como referencia del régimen mixto (45 TP + 45 D0NGTN) y compararlo con políticas entrenadas solo con teleoperación o solo con MP + GRP.
- Reproducción de experimentos: el seed 44, el schedule de 80 000 pasos y los checkpoints cada 10 000 permiten replicar curvas de aprendizaje y analizar en qué paso converge la política.
- Estudio de transferencia real2sim: al haberse entrenado sobre renders MuJoCo con la pantalla derecha como pared de colisión, sirve para analizar cuánto afecta la fidelidad del modelo de colisión al rendimiento.
- Base para fine-tuning en tareas análogas: el checkpoint puede inicializar políticas ACT para variantes de la misma tarea (otros objetos, otras bandejas) con pocos episodios adicionales.
- Análisis de robustez ante perturbaciones: los episodios D0NGTN incluyen excursiones con etiqueta de retorno, lo que permite estudiar la recuperación de la política tras desviaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 0,6 GB, lo que sugiere un modelo de decenas de millones de parámetros como máximo; el número exacto de parámetros no está disponible.
- VRAM estimada para inferencia: no disponible; por el tamaño del checkpoint y las imágenes de 192 x 336, es plausible que quepa en GPU consumer de gama media, pero no hay dato confirmado.
- GPU de entrenamiento documentada: una NVIDIA B200 para 80 000 pasos con batch 32.
- GPU recomendadas para inferencia: no disponible.
- Opciones de despliegue: LeRobot 0.4.4 con PyTorch (`model.pt`); no se documenta exportación a ONNX, TensorRT ni otros runtimes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-mixtp45d0ngtn45-m45-square-joint27-s44-80k | ACT (LeRobot 0.4.4) | no disponible | chunk de 30 pasos | no disponible | Hugging Face, 0 descargas |
| ACT estándar (LeRobot) | Action Chunking Transformer | no disponible | chunk configurable | Apache 2.0 (según LeRobot) | Repositorio LeRobot |
| Políticas de imitación tipo Diffusion Policy | Transformer de difusión | no disponible | horizonte configurable | no disponible | Repositorios de investigación |

No hay datos públicos de rendimiento de este checkpoint que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo objeto: no generaliza a otras tareas sin reentrenamiento.
- Entrenado exclusivamente en simulación (MuJoCo real2sim); el gap sim-a-real no está cuantificado en la información disponible.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.
- Sin pipeline declarado en Hugging Face, por lo que no se puede usar con la Inference API estándar.
- Depende de la versión concreta de LeRobot (0.4.4) y del formato `model.pt` con estadísticas de normalización embebidas; cargarlo fuera de ese entorno requiere replicar la normalización mean/std.
- La resolución de entrada (192 x 336) y el número de cámaras (2) están fijados por el entrenamiento; cambiar la configuración de sensores invalida el checkpoint.
- Riesgo de sobreajuste a los 45 layouts concretos del dataset; no hay evaluación en layouts no vistos.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-mixtp45d0ngtn45-m45-square-joint27-s44-80k
- LeRobot (framework): https://github.com/huggingface/lerobot
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
