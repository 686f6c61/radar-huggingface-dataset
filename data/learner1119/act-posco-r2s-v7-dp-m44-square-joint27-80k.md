# learner1119/act-posco-r2s-v7-dp-m44-square-joint27-80k

## Resumen

`act-posco-r2s-v7-dp-m44-square-joint27-80k` es un checkpoint de política robótica basado en ACT (Action Chunking Transformer) publicado por el usuario `learner1119` en Hugging Face. No es un modelo de lenguaje: es una política de imitación entrenada para una única tarea de manipulación —trasladar una bandeja cuadrada (saggar) de 400 g con el brazo y la mano derechos hasta una bandeja situada a la derecha— dentro de un entorno simulado en MuJoCo (modelo real2sim de POSCO v7).

El modelo se entrenó con 80 000 pasos sobre una NVIDIA B200, con checkpoints cada 10 000 pasos, y produce objetivos articulares absolutos de 27 dimensiones (7 del brazo derecho y 20 de la mano derecha) a partir de imágenes de cámara de cabeza y muñeca derecha. El repositorio ocupa 1,4 GB y contiene los pesos en formato `model.pt` (PyTorch) junto con las estadísticas de normalización.

Su relevancia es acotada: se trata de un artefacto de investigación reproducible para una tarea concreta de robótica de manipulación, con 44 layouts reales en el conjunto de entrenamiento, y no de un modelo de propósito general. La información pública disponible es escasa (sin licencia declarada, sin benchmarks y sin pipeline asignado).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), implementación LeRobot 0.4.4 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de imitación; chunk de 30 acciones) |
| Tipos de cuantización | no disponible (pesos PyTorch en `model.pt`) |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, incluye pesos y estadísticas) |

## Arquitectura y entrenamiento

ACT es un transformer de chunking de acciones: recibe observaciones visuales (cámaras de cabeza y muñeca derecha, renderizadas en MuJoCo) y el estado articular actual, y predice un chunk de 30 acciones futuras como objetivos articulares absolutos de 27 dimensiones (brazo derecho 7 + mano derecha 20). El entrenamiento usa normalización media/desviación estándar, optimizador AdamW con learning rate 5e-5, batch de 32 e imágenes de 192 x 336 píxeles.

El conjunto de datos `posco_r2s_v7_dp_m44_square_joint27` corresponde a la escalera de datos POSCO v7: 44 layouts reales (los 45 emparejados menos el layout 140), con una modificación de la pose de agarre respecto a D1 (se adopta la pose de palma del cierre de una demo de teleoperación de D4, desplazada con el saggar). La aproximación final se curva hacia esa pose y el transporte mantiene la trayectoria del saggar de D1. El modelo real2sim de MuJoCo incluye la pantalla derecha como muro de colisión y un saggar de 400 g. Semilla 42, 80 000 pasos, checkpoint cada 10 000. No se documenta uso de RLHF, DPO ni datos adicionales.

## Capacidades

- Generación de trayectorias de acción para una tarea única de manipulación (traslado de saggar cuadrado con brazo y mano derechos).
- Predicción de chunks de 30 acciones articulares absolutas de 27 dimensiones.
- Procesamiento de observaciones visuales de dos cámaras (cabeza y muñeca derecha, 192 x 336).
- Control de brazo de 7 grados de libertad y mano de 20 grados de libertad.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento ni de entrada de audio.

## Casos de uso

- Evaluación de políticas de imitación en simulación: el checkpoint permite reproducir la tarea de traslado de saggar en MuJoCo y comparar variantes de la escalera de datos POSCO v7 (D1 frente a D4) con métricas de éxito por layout.
- Estudio de transferencia real2sim: al entrenarse sobre un modelo MuJoCo con muro de colisión y masa de 400 g, sirve para analizar la brecha entre simulación y realidad antes de desplegar en hardware.
- Investigación en chunking de acciones: permite medir el efecto de un chunk de 30 acciones sobre la estabilidad de trayectorias de agarre y transporte en tareas de contacto.
- Análisis de sensibilidad a la pose de agarre: la modificación de la pose de cierre respecto a D1 permite estudiar cómo un único cambio en el agarre afecta la aproximación y el transporte.
- Reproducción de experimentos con LeRobot 0.4.4: el formato `model.pt` con estadísticas integradas facilita cargar el checkpoint en el pipeline de entrenamiento `posco_act_task_train.py`.
- Generación de datos sintéticos de demostración: las trayectorias predichas pueden usarse como demos iniciales para ampliar el conjunto de 44 layouts antes de recolectar teleoperaciones adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 1,4 GB, por lo que la inferencia cabe holgadamente en GPU consumer de 8 GB o menos.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una NVIDIA B200 durante 80 000 pasos.
- Compatibilidad con GPU consumer: previsiblemente sí (RTX 3060, RTX 4090 y similares), dado el tamaño del checkpoint, aunque no hay datos publicados de latencia.
- Opciones de despliegue: carga directa en PyTorch con LeRobot 0.4.4; no se documentan exportaciones a ONNX, TensorRT ni integraciones con vLLM, llama.cpp u Ollama (no aplicables a una política robótica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-dp-m44-square-joint27-80k | no disponible | no aplica (chunk 30) | sin benchmarks | no disponible | Hugging Face |
| ACT original (Zhao et al., 2023) | no disponible | no aplica | resultados en tareas ALBERT/robomimic | código abierto (según repo original) | Repositorio de investigación |
| Políticas LeRobot de referencia | no disponible | no aplica | sin datos en esta ficha | según LeRobot | Hugging Face / GitHub |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo de tarea única: no generaliza a otras tareas, objetos ni configuraciones de brazo distintas de la descrita.
- Entrenado sobre 44 layouts reales en simulación MuJoCo; el rendimiento en hardware real no está documentado.
- Sin licencia declarada: no se puede asumir uso comercial sin consultar al autor.
- Sin benchmarks publicados: no hay evidencia cuantitativa de tasa de éxito ni de robustez.
- Depende de la versión LeRobot 0.4.4 y del formato `model.pt` con estadísticas integradas; cambios de versión pueden requerir adaptación.
- Las observaciones son renders de MuJoCo a 192 x 336; el dominio visual difiere del de cámaras reales, lo que introduce riesgo de brecha sim2real.
- Riesgo de sobreajuste a los 44 layouts de entrenamiento y a la semilla 42.
- No es un modelo de lenguaje: no debe evaluarse con métricas de MMLU, HumanEval o GSM8K.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-dp-m44-square-joint27-80k
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
