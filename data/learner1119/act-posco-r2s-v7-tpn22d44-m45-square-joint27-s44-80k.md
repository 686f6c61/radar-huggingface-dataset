# learner1119/act-posco-r2s-v7-tpn22d44-m45-square-joint27-s44-80k

## Resumen

`act-posco-r2s-v7-tpn22d44-m45-square-joint27-s44-80k` es un checkpoint de política robótica de una sola tarea entrenado con el algoritmo ACT (Action Chunking with Transformers) sobre LeRobot 0.4.4. Lo publica el usuario de Hugging Face `learner1119` como parte de una serie de experimentos de comparación de datos sobre el dataset POSCO v7. La tarea concreta es trasladar un saggar cuadrado (bandeja refractaria) con el brazo y la mano derechos hasta una bandeja situada a la derecha, en un entorno de simulación MuJoCo del tipo real2sim.

El modelo consume observaciones procedentes de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo) a resolución 192 x 336 y produce acciones como objetivos absolutos de articulación de 27 dimensiones: 7 del brazo derecho y 20 de la mano derecha. Se entrenó durante 80.000 pasos con AdamW a 5e-5, batch de 32 y una semilla fija (44) en una NVIDIA B200, con un checkpoint cada 10.000 pasos.

Su relevancia es acotada pero clara: sirve como punto de referencia reproducible para estudiar el efecto del submuestreo de datos de teleoperación (22 de 45 episodios) en el rendimiento de políticas ACT, y como demostración de entrenamiento real2sim en MuJoCo con una configuración de hiperparámetros y selección de datos completamente especificada. No es un modelo de lenguaje ni un modelo multimodal general: es una política de control para una única tarea.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), implementación de LeRobot 0.4.4 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; la política opera con chunks de acción de 30 pasos |
| Tipos de cuantización | no disponible; los pesos se distribuyen en `model.pt` (PyTorch) sin versiones cuantizadas |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, que incluye pesos y estadísticas de normalización) |
| Entradas | 2 cámaras (cabeza y muñeca derecha, render MuJoCo) a 192 x 336 |
| Salida | 27 dimensiones: 7 del brazo derecho + 20 de la mano derecha, objetivos absolutos de articulación |
| Normalización | media/desviación típica (mean/std) |
| Semilla | 44 |
| Pasos de entrenamiento | 80.000, con checkpoint cada 10.000 |
| Dataset | `posco_r2s_v7_tpn22d44_m45_square_joint27`: 22 de 45 episodios de teleoperación humana |
| Entorno | MuJoCo real2sim (v7), pantalla derecha como pared de colisión, saggar de 400 g |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT, que combina un codificador de imágenes con un transformer que predice secuencias de acciones futuras (action chunks) condicionadas en las observaciones recientes. En esta configuración el chunk es de 30 pasos y las entradas visuales se resuelven a 192 x 336 píxeles. La política no es autoregresiva sobre texto ni mantiene un estado de lenguaje: mantiene un historial de observaciones de acuerdo con la implementación de ACT en LeRobot 0.4.4.

El entrenamiento usa el script `posco_act_task_train.py` con AdamW a tasa 5e-5, batch de 32 y 80.000 pasos sobre una única NVIDIA B200. Los datos provienen de `posco_r2s_v7_tp_m45_square_joint27`, compuesto por 45 episodios de teleoperación humana re-ejecutados en el modelo MuJoCo v7 (TP replay). Para este experimento se seleccionaron 22 episodios mediante `numpy.default_rng(44).permutation(45)[:22]`; el autor señala que la muestra de 11 episodios de la misma semilla está contenida en esta de 22, y la lista de episodios se guarda en `meta/subset.json` del dataset. No se menciona ningún uso de RLHF, DPO ni ajuste por preferencias, algo esperable en este tipo de política.

## Capacidades

- Control robótico de una única tarea: trasladar un saggar cuadrado de 400 g con el brazo y la mano derechos hasta una bandeja a la derecha.
- Generación de secuencias de 30 acciones (action chunking) a partir de observaciones de dos cámaras.
- Predicción de objetivos absolutos de articulación de 27 dimensiones (7 brazo + 20 mano).
- Política condicionada en imágenes: consume renders de MuJoCo de la cámara de cabeza y de la muñeca derecha.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.
- No tiene modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Reproducción de experimentos de ablación de datos: el checkpoint permite comparar el rendimiento de ACT con 22 episodios frente a configuraciones con más o menos datos, manteniendo fija la semilla (44), los hiperparámetros y el entorno MuJoCo v7.
- Validación de pipelines real2sim: sirve para comprobar que una política entrenada sobre TP replay en MuJoCo produce trayectorias coherentes antes de transferirla a hardware físico.
- Evaluación de action chunking en manipulación: con chunks de 30 pasos se puede medir cómo el horizonte de predicción afecta a la estabilidad del agarre y el traslado de un objeto de 400 g.
- Integración en LeRobot: el formato `model.pt` con pesos y estadísticas de normalización se carga directamente en LeRobot 0.4.4, lo que permite incluirlo en scripts de rollout o evaluación sin conversiones adicionales.
- Análisis de controles de articulaciones de mano: las 20 dimensiones de la mano derecha permiten estudiar políticas de prensión y sujeción del saggar en simulación con colisiones configuradas.
- Base para experimentos de destilación o replicación: al estar completamente especificados script, dataset, semilla y número de pasos, el checkpoint puede servir de referencia para reproducir el entrenamiento con otros seeds o arquitecturas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no reporta tasas de éxito, recompensas, errores de seguimiento ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,4 GB, lo que incluye varios checkpoints de 80.000 pasos (uno cada 10.000), por lo que el tamaño de un único `model.pt` es inferior a ese total; no se desglosa en la información.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200. Para inferencia, una política ACT con dos cámaras a 192 x 336 es sustancialmente más ligera que el entrenamiento, pero no hay mediciones publicadas.
- GPU de consumo: no hay datos que confirmen si cabe en RTX 4090 o similar; con 1,4 GB de repositorio repartido entre checkpoints, es probable que un solo checkpoint quepa en GPUs de consumo, pero es una estimación no verificada.
- Opciones de despliegue: carga mediante LeRobot 0.4.4 (`model.pt` con pesos y estadísticas). No se ofrecen versiones GGUF, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. En la información proporcionada no se listan otros modelos comparables ni el autor ofrece referencias a políticas ACT rivales, y no se puede construir una tabla con datos verificables.

## Limitaciones y advertencias

- Licencia no especificada: el repositorio no declara licencia, por lo que el uso comercial o su redistribución no están claramente autorizados.
- Alcance muy restringido: la política está entrenada para una única tarea y un único entorno MuJoCo (v7); no se garantiza generalización a otras posiciones, objetos, cámaras o robots reales.
- Dependencia del simulador: las entradas son renders de MuJoCo con una configuración concreta (pantalla derecha como pared de colisión, saggar de 400 g); cambios en el modelo físico o en la iluminación pueden degradar el comportamiento.
- Datos limitados: 22 episodios de teleoperación son un conjunto pequeño, asociado a un rendimiento potencialmente inferior al de políticas entrenadas con más demostraciones.
- Sin métricas de evaluación publicadas: no se conoce la tasa de éxito ni la fiabilidad, por lo que el checkpoint debería validarse antes de cualquier uso en producción.
- Cero descargas y cero likes en el momento de la ficha: el modelo no tiene validación comunitaria.
- Riesgo de alucinación: no aplica como en un LLM, pero sí existe riesgo de acciones erróneas o inseguras en brazos robóticos reales; se recomienda validar en simulación y usar límites de seguridad físicos.
- Ficha construida a partir de una model card muy breve: faltan detalles sobre tamaño exacto de pesos, número de capas y parámetros del transformer, y sobre el número de episodios usados en cada checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-tpn22d44-m45-square-joint27-s44-80k
- Paper de ACT (no enlazado en la model card): no disponible
- Script de entrenamiento `posco_act_task_train.py`: no disponible como enlace
- Dataset `posco_r2s_v7_tpn22d44_m45_square_joint27`: no disponible como enlace
