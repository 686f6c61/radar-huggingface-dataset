# learner1119/act-posco-r2s-v7-d0s-m45-square-joint27-s43-80k

## Resumen

`act-posco-r2s-v7-d0s-m45-square-joint27-s43-80k` es una política de robótica de una sola tarea entrenada con el algoritmo ACT (Action Chunking Transformer) sobre LeRobot 0.4.4. El modelo aprende a manipular una "saggar" (bandeja refractaria) cuadrada con el brazo y la mano derechos, depositándola sobre la bandeja derecha, dentro de un entorno simulado en MuJoCo que replica una celda real (real2sim) con la pantalla derecha modelada como muro de colisión.

El autor es el usuario de Hugging Face `learner1119`, y el checkpoint corresponde a la escalera de datos "POSCO v7" (variante `D0S`, con 45 layouts reales y una saggar de 400 g). No es un modelo de lenguaje: es un modelo de imitación visuomotora que consume imágenes de dos cámaras (cabeza y muñeca derecha) y el estado articular, y produce objetivos articulares absolutos de 27 dimensiones (7 del brazo derecho + 20 de la mano derecha).

Su relevancia es acotada pero clara: sirve como referencia reproducible de entrenamiento de una política ACT con normalización mean/std, chunk de 30 pasos y 80.000 iteraciones sobre una NVIDIA B200, útil para quien quiera replicar o comparar pipelines de aprendizaje por imitación en LeRobot con datos real2sim.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de imitación; chunk de 30 pasos de acción) |
| Tipos de cuantizacion | no disponible (checkpoint en `model.pt`) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, incluye pesos y estadísticas de normalización) |
| Entrada | imágenes de cámara de cabeza y muñeca derecha (192 x 336) + estado articular |
| Salida | 27 objetivos articulares absolutos (brazo derecho 7 + mano derecha 20) |
| Tamaño del repositorio | 0,6 GB |
| Entrenamiento | 80.000 pasos, AdamW con lr 5e-5, batch 32, seed 43, 1 x NVIDIA B200 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT (Action Chunking Transformer), un transformer con codificador visual que predice un chunk de 30 acciones futuras a partir de observaciones de imagen y estado propioceptivo. La configuración concreta es la de LeRobot 0.4.4, con normalización mean/std de las entradas y salidas, resolución de imagen 192 x 336 y dos cámaras: una de cabeza y otra en la muñeca derecha, ambas renderizadas en MuJoCo.

El entrenamiento se realizó sobre el conjunto `posco_r2s_v7_d0s_m45_square_joint27`, que combina 45 layouts reales (los 45 que conservaron las siete variantes de la escalera) con un modelo real2sim en MuJoCo donde la pantalla derecha actúa como muro de colisión y la saggar pesa 400 g. La variante D0S mantiene los tiempos de movimiento de D0 pero introduce las paradas (holds) de D1 en los puntos donde D1 se detiene. Se ejecutaron 80.000 pasos con AdamW, learning rate 5e-5, batch 32 y semilla 43, guardando un checkpoint cada 10.000 pasos. El script de entrenamiento referenciado es `posco_act_task_train.py`.

## Capacidades

- Generación de comandos motores para una única tarea: tomar una saggar cuadrada con brazo y mano derechos y colocarla sobre la bandeja derecha.
- Predicción de chunks de 30 acciones articulares absolutas (joint27: 7 del brazo + 20 de la mano) a partir de observaciones visuales y propioceptivas.
- Fusión de dos vistas (cabeza y muñeca derecha) para control visuomotor.
- Generalización limitada a los 45 layouts de entrenamiento y a las condiciones del simulador MuJoCo real2sim.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento: es una política de control, no un modelo generativo de texto.

## Casos de uso

- Investigación en aprendizaje por imitación: servir como punto de partida o referencia reproducible para comparar variantes de ACT con normalización mean/std y chunk de 30 pasos en tareas de manipulación de una sola etapa.
- Validación de pipelines real2sim: el modelo permite comprobar la fidelidad del gemelo MuJoCo (colisión de la pantalla derecha, masa de la saggar de 400 g) frente a los 45 layouts reales antes de transferir políticas a hardware.
- Benchmark interno de LeRobot: usar el checkpoint como línea base al evaluar cambios en el dataset (variantes D0, D1, D0S) o en hiperparámetros de entrenamiento (lr, batch, pasos).
- Estudio de currículos de datos: la escalera POSCO v7 permite analizar cómo afecta la introducción de paradas (holds de D1) en los tiempos de movimiento a la precisión de colocación de la saggar.
- Control de brazo y mano de 27 grados de libertad en simulación: útil para probar controladores articulares absolutos con mano de 20 DoF en tareas de agarre y depósito.
- Docencia y formación en robótica: ejemplo autocontenido (0,6 GB) de política ACT entrenada en una sola GPU B200 con 80.000 pasos, adecuado para demostrar el flujo completo de LeRobot 0.4.4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio ocupa 0,6 GB en disco, por lo que la inferencia en FP32 debería caber holgadamente en GPUs de consumo, aunque no se especifica.
- GPU de entrenamiento: una NVIDIA B200 (80.000 pasos, batch 32).
- GPU recomendadas para inferencia: no disponibles; por el tamaño del checkpoint, cualquier GPU con al menos unos pocos GB de VRAM debería ser suficiente, pero no hay datos confirmados.
- Cabe en GPU de consumo: previsiblemente sí, aunque no está verificado en la información proporcionada.
- Opciones de despliegue: carga directa del checkpoint `model.pt` (pesos + estadísticas) mediante LeRobot 0.4.4; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas ACT).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada. Como referencia cualitativa de la misma categoría (políticas de imitación tipo ACT en LeRobot), podrían considerarse otras políticas ACT o Diffusion Policy del ecosistema LeRobot, pero no se aportan cifras comparables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d0s-m45-square-joint27-s43-80k | no disponible | no aplica (chunk 30) | no disponible | no disponible | Hugging Face (0,6 GB) |
| Otras políticas ACT en LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |
| Diffusion Policy (LeRobot) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Tarea única: el modelo solo está entrenado para depositar una saggar cuadrada con brazo y mano derechos sobre la bandeja derecha; no generaliza a otras tareas ni objetos.
- Dominio restringido: entrenado sobre 45 layouts reales y un gemelo MuJoCo concreto (pantalla derecha como muro, saggar de 400 g); el rendimiento fuera de esa distribución no está caracterizado.
- Sin métricas publicadas: no hay datos de éxito, error de colocación ni curvas de aprendizaje en la información disponible.
- Licencia no especificada: no se indica licencia, por lo que el uso comercial queda sin marco legal explícito hasta que el autor la declare.
- Sin idiomas ni pipeline declarados: la model card no define pipeline de Hugging Face ni idiomas (no aplica a un modelo de control).
- Riesgo de sobreajuste a la simulación: al entrenarse en MuJoCo renderizado, puede degradarse al transferir a cámaras reales sin ajuste adicional.
- Checkpoint único por paso: se guardan checkpoints cada 10.000 pasos, pero no se documenta cuál es el óptimo ni su evaluación.
- Dependencia de versión: requiere LeRobot 0.4.4 y el formato `model.pt` con estadísticas incluidas; cambios de versión pueden romper la carga.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0s-m45-square-joint27-s43-80k
- Script de entrenamiento referenciado en la model card: `posco_act_task_train.py` (no se proporciona URL)
- LeRobot 0.4.4: no se proporciona enlace en la información disponible
- MuJoCo: no se proporciona enlace en la información disponible
