# learner1119/act-posco-r2s-v7-d0s-m45-square-joint27-80k

## Resumen

`act-posco-r2s-v7-d0s-m45-square-joint27-80k` es una política robótica de una sola tarea entrenada con la arquitectura ACT (Action Chunking Transformer, implementación de LeRobot 0.4.4) por el usuario learner1119. La tarea consiste en coger un saggar cuadrado con el brazo y la mano derechos y depositarlo en la bandeja derecha, en un entorno simulado en MuJoCo (modelo real2sim) con una pantalla derecha configurada como muro de colisión y un saggar de 400 g.

El modelo no es un LLM: es un policy checkpoint para control robótico que mapea observaciones (cámaras de cabeza y muñeca derecha, renderizadas en MuJoCo) a objetivos de articulación absolutos de 27 grados de libertad (7 del brazo derecho y 20 de la mano derecha). Se entrenó durante 80.000 pasos con un único NVIDIA B200 sobre el conjunto de datos `posco_r2s_v7_d0s_m45_square_joint27`, que contiene 45 layouts reales seleccionados por estar presentes en las siete variantes de la escalera de datos POSCO v7.

Su relevancia es acotada: se trata de un artefacto de investigación reproducible (semilla 42, checkpoints cada 10.000 pasos) para experimentos de manipulación diestra en simulación, no de un modelo de propósito general. El repositorio ocupa 0,8 GB y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (chunk de acción de 30 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de política robótica, sin salida de texto) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, pesos + estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es un transformer con codificador de visión y decodificador de acciones que predice un chunk de 30 acciones futuras en lugar de una sola acción por paso, lo que reduce el error de acumulación en control de imitación. En esta configuración, la entrada son imágenes de 192 x 336 píxeles procedentes de dos cámaras (cabeza y muñeca derecha) más el estado de articulaciones, y la salida son objetivos absolutos de 27 articulaciones (7 del brazo derecho y 20 de la mano derecha). La normalización es media/desviación estándar.

El entrenamiento usó AdamW con tasa de aprendizaje 5e-5, batch de 32, semilla 42 y 80.000 pasos, con un checkpoint cada 10.000 pasos, en una sola NVIDIA B200. El dataset `posco_r2s_v7_d0s_m45_square_joint27` combina la variante D0S (temporización de movimiento de D0 con las pausas de D1) y 45 layouts reales conservados en las siete variantes de la escalera POSCO v7, sobre un modelo MuJoCo real2sim con el saggar de 400 g. No se documenta uso de RLHF, DPO ni datos sintéticos adicionales.

## Capacidades

- Generación de acciones de manipulación: predice chunks de 30 pasos de objetivos articulares absolutos para brazo y mano derechos (27 DoF).
- Control de una sola tarea: coger un saggar cuadrado con la mano derecha y colocarlo en la bandeja derecha.
- Percepción visual desde dos cámaras: cabeza y muñeca derecha, con imágenes de 192 x 336.
- Razonamiento multi-paso implícito mediante chunking de acciones (30 pasos por inferencia).
- No soporta tool calling, function calling, agentes basados en texto, ni capacidades multilingües.
- No dispone de modo de razonamiento explícito ni de salida textual.

## Casos de uso

- Evaluación de políticas de imitación en simulación: ejecutar el checkpoint en MuJoCo con el modelo real2sim descrito para medir tasa de éxito en la tarea del saggar cuadrado y comparar variantes de la escalera de datos POSCO v7.
- Estudio de transferencia real2sim: usar el modelo como línea base para analizar la brecha entre simulación (con la pantalla derecha como muro de colisión) y un montaje físico equivalente.
- Ablación de datos de entrenamiento: los 45 layouts compartidos permiten comparar D0S frente a D0, D1 y otras variantes de la escalera manteniendo el conjunto de escenas.
- Benchmark de control diestro de mano: los 20 grados de libertad de la mano derecha lo hacen útil para probar políticas que requieren agarre fino sobre un objeto de 400 g.
- Análisis de chunking de acciones: con chunk 30 se puede estudiar el efecto del horizonte de predicción en estabilidad y suavidad de trayectorias.
- Reproducción de experimentos: semilla fija (42) y checkpoints cada 10.000 pasos permiten reproducir curvas de aprendizaje y estudiar la evolución de la política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio pesa 0,8 GB, por lo que la inferencia cabe holgadamente en GPUs consumer, aunque el dato exacto no está documentado.
- GPU de entrenamiento: una NVIDIA B200 (80.000 pasos, batch 32).
- GPU recomendadas para inferencia: no disponible; por tamaño de checkpoint es plausible en RTX 3090/4090 y GPUs de datacenter (A100, H100), pero no está verificado en la información proporcionada.
- Cabe en GPU consumer: sí, por el tamaño del repositorio (0,8 GB), sin cifra oficial de VRAM.
- Opciones de despliegue: inferencia con PyTorch cargando `checkpoint-<step>/model.pt` mediante LeRobot 0.4.4 y el script `posco_act_task_train.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d0s-m45-square-joint27-80k | ACT (LeRobot 0.4.4) | no disponible | chunk 30 | no disponible | Hugging Face (0 descargas, 0 likes) |
| Políticas ACT genéricas de LeRobot | ACT | no disponible | configurable | según repositorio | Hugging Face |
| Políticas Diffusion Policy | Diffusion | no disponible | horizonte configurable | según repositorio | Hugging Face / repos académicos |
| Políticas VLA (p. ej. OpenVLA) | Transformer visión-lenguaje-acción | miles de millones | variable | según modelo | Hugging Face |

La comparación cuantitativa con alternativas concretas no está disponible en la información proporcionada; las filas de alternativas son categorías generales, no modelos verificados con datos de esta ficha.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a objetos, bandejas ni brazos distintos del saggar cuadrado con la mano derecha.
- Entrenado en simulación (MuJoCo real2sim): el rendimiento en un robot físico no está documentado y puede degradarse por la brecha sim-real.
- Dependencia de la configuración de cámaras (cabeza y muñeca derecha) y de la resolución 192 x 336; cambios en el montaje invalidan la política.
- Dependencia del modelo de colisión (pantalla derecha como muro) y del peso del saggar (400 g); variaciones físicas no están cubiertas.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Sin métricas publicadas de éxito, latencia ni robustez; no hay evidencia de rendimiento fuera del conjunto de 45 layouts.
- Riesgo de sobreajuste a los 45 layouts compartidos por la escalera POSCO v7.
- Sin soporte multilingüe ni de texto: no es un modelo de lenguaje y no debe evaluarse como tal.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0s-m45-square-joint27-80k
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
