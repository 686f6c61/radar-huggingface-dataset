# learner1119/act-posco-r2s-v7-tpn11d42-m45-square-joint27-80k

## Resumen

`act-posco-r2s-v7-tpn11d42-m45-square-joint27-80k` es un checkpoint de política robótica de una sola tarea entrenado con el algoritmo ACT (Action Chunking with Transformers) sobre LeRobot 0.4.4. El modelo aprende a controlar un brazo derecho de 7 articulaciones y una mano derecha de 20 articulaciones (espacio de acción `joint27`) para trasladar un saggar cuadrado de 400 g hasta la bandeja derecha en un entorno MuJoCo de real2sim, con la pantalla derecha modelada como muro de colisión.

El autor es `learner1119` y el checkpoint corresponde al paso 80.000 de un entrenamiento de 80.000 pasos ejecutado en una NVIDIA B200, con un checkpoint cada 10.000 pasos y semilla 42. El conjunto de datos de entrenamiento (`posco_r2s_v7_tpn11d42_m45_square_joint27`) contiene 11 de los 45 episodios de teleoperación humana, seleccionados con `numpy default_rng(42).permutation(45)[:11]`, sobre réplicas en MuJoCo de los 45 layouts reales.

Es relevante como ejemplo de política de imitación de bajo coste computacional y de una sola tarea, útil para evaluar pipelines de entrenamiento con LeRobot, comparativas de subconjuntos de datos (11 frente a 22 o 45 episodios) y despliegue de control robótico con observaciones de cámara de cabeza y muñeca derecha. El repositorio ocupa 0,2 GB y no tiene descargas ni likes registrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (chunk de acción de 30 pasos) |
| Tipos de cuantizacion | no disponible (checkpoint en `model.pt` con pesos y estadísticas) |
| Idiomas soportados | no disponible (modelo de política robótica, sin lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, pesos + estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es un transformer de imitación que predice un chunk de 30 acciones futuras a partir de observaciones de imagen y estado. Las observaciones son dos cámaras renderizadas en MuJoCo (cabeza y muñeca derecha) a resolución de 192 x 336 píxeles, y el estado/acción es un vector de 27 dimensiones (`joint27` = 7 articulaciones del brazo derecho + 20 de la mano derecha) con objetivos articulares absolutos. La normalización de entradas y salidas usa media/desviación estándar.

El entrenamiento emplea AdamW con tasa de aprendizaje 5e-5, tamaño de lote 32, semilla 42 y 80.000 pasos en una NVIDIA B200, guardando un checkpoint cada 10.000 pasos. El dataset de entrenamiento es un subconjunto de 11 episodios de los 45 episodios de teleoperación humana (`posco_r2s_v7_tp_m45_square_joint27`), reproducidos en el modelo MuJoCo v7 con el saggar de 400 g y la pantalla derecha como muro de colisión. No se documenta el uso de RLHF, DPO ni otras técnicas de ajuste por preferencias; el paradigma es imitación supervisada pura. El script de entrenamiento citado es `posco_act_task_train.py`.

## Capacidades

- Control robótico de una sola tarea: trasladar un saggar cuadrado con el brazo y la mano derechos hasta la bandeja derecha.
- Predicción de chunks de acción de 30 pasos en el espacio articular `joint27` (brazo 7 + mano 20), con objetivos articulares absolutos.
- Fusión multimodal de dos cámaras de entrada (cabeza y muñeca derecha) renderizadas en MuJoCo a 192 x 336.
- Ejecución en bucle cerrado mediante re-planificación por chunk en un entorno simulado real2sim.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Evaluación de pipelines de imitación con LeRobot: cargar el checkpoint en LeRobot 0.4.4 y reproducir la tarea en el entorno MuJoCo v7 para validar el flujo de entrenamiento, carga de `model.pt` y normalización media/desviación estándar.
- Estudio de escalado de datos: comparar esta política entrenada con 11 episodios frente a variantes entrenadas con 22 o 45 episodios del mismo dataset (`posco_r2s_v7_tp_m45_square_joint27`) para medir el efecto del volumen de teleoperación en la tasa de éxito.
- Validación de real2sim: usar el modelo como referencia para cuantificar la brecha entre políticas entrenadas en MuJoCo y su transferencia al hardware real, dado que el entorno modela el saggar de 400 g y la pantalla derecha como muro de colisión.
- Control de manipulación con mano articulada: emplear el espacio `joint27` (7 del brazo + 20 de la mano) como base para tareas de agarre y colocación de objetos con dedos articulados en simulador.
- Benchmark interno de hardware: reproducir el entrenamiento de 80.000 pasos con batch 32 en una NVIDIA B200 para calibrar tiempos y coste frente a GPUs de menor gama.
- Depuración de políticas por checkpoint: cargar checkpoints intermedios (cada 10.000 pasos) para analizar la curva de aprendizaje y detectar sobreajuste con solo 11 episodios de entrenamiento.
- Generación de datos sintéticos de evaluación: ejecutar la política en el simulador para producir trayectorias de referencia y comparar con teleoperación humana en los 45 layouts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio completo ocupa 0,2 GB, por lo que el checkpoint cabe holgadamente en GPUs de consumo, aunque el tamaño exacto de parámetros no se documenta.
- GPU recomendadas para entrenamiento: NVIDIA B200 (la empleada por el autor para 80.000 pasos con batch 32). Para inferencia se desconoce la GPU mínima recomendada.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio (0,2 GB), aunque no se especifica modelo concreto ni requisito de VRAM.
- Opciones de despliegue: carga directa del checkpoint `model.pt` en LeRobot 0.4.4; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política robótica).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-tpn11d42-m45-square-joint27-80k | no disponible | chunk 30 | no disponible | no disponible | Hugging Face, 0 descargas |
| Políticas ACT entrenadas con 22 o 45 episodios del mismo dataset | no disponible | chunk 30 | no disponible | no disponible | referenciadas en la model card, sin enlace |
| Otras políticas de imitación robótica (p. ej. Diffusion Policy, pi0) | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos comparativos de rendimiento ni de parámetros para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Política de una sola tarea: solo cubre el traslado del saggar cuadrado a la bandeja derecha; no generaliza a otras tareas ni objetos.
- Entrenada con solo 11 episodios de teleoperación, lo que incrementa el riesgo de sobreajuste y de baja robustez ante variaciones de layout no vistas.
- Depende del entorno MuJoCo v7 concreto (saggar de 400 g, pantalla derecha como muro de colisión); cambios en la física o en la escena pueden degradar el rendimiento.
- Las observaciones son renders de MuJoCo a 192 x 336; no se documenta transferencia a cámaras reales.
- Licencia no disponible: no puede asumirse uso comercial sin confirmación del autor.
- Sesgos conocidos, riesgo de alucinación y limitaciones de idioma no aplican en el sentido habitual, pero no hay información sobre sesgos de política (por ejemplo, sesgo hacia trayectorias de los 11 episodios muestreados).
- El muestreo de episodios con `default_rng(42).permutation(45)[:11]` fija un subconjunto concreto; los resultados no son directamente comparables con entrenamientos sobre otros subconjuntos.
- Sin descargas ni likes registrados: no hay evidencia pública de validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-tpn11d42-m45-square-joint27-80k
- Dataset referenciado (no enlazado en la información disponible): `posco_r2s_v7_tpn11d42_m45_square_joint27`
- Dataset base referenciado (no enlazado en la información disponible): `posco_r2s_v7_tp_m45_square_joint27`
- Script de entrenamiento citado (no enlazado en la información disponible): `posco_act_task_train.py`
- LeRobot 0.4.4: no se proporciona enlace en la información disponible.
