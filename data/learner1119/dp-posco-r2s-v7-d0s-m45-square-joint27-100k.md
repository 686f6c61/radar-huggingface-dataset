# learner1119/dp-posco-r2s-v7-d0s-m45-square-joint27-100k

## Resumen

`dp-posco-r2s-v7-d0s-m45-square-joint27-100k` es una política robótica de una sola tarea entrenada con Diffusion Policy sobre el framework LeRobot 0.4.4. El autor, el usuario `learner1119`, la entrena para una tarea concreta de manipulación: colocar una vasija de saggar («square saggar») en una bandeja situada a la derecha, usando el brazo y la mano derechos. No es un modelo de lenguaje, sino un modelo de control visuomotor que mapea observaciones de cámara y estado articular a acciones articulares absolutas.

El entrenamiento se realiza sobre el conjunto `posco_r2s_v7_d0s_m45_square_joint27`, un peldaño de una «escalera de datos» POSCO v7 que combina 45 disposiciones reales con un modelo real2sim en MuJoCo (incluyendo la pantalla derecha como muro de colisión y una vasija de 400 g). La política usa dos observaciones (cámara de cabeza y cámara de muñeca derecha, renderizadas en MuJoCo) y produce objetivos articulares de 27 dimensiones (7 del brazo derecho más 20 de la mano derecha).

Su relevancia es acotada pero clara: sirve como referencia reproducible de entrenamiento de Diffusion Policy con un presupuesto de 100 000 pasos en una NVIDIA B200, con semilla fijada (42) y checkpoints cada 50 000 pasos, lo que facilita comparaciones controladas entre configuraciones del mismo dataset ladder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot 0.4.4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; horizonte de predicción de 32 pasos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (pesos y estadísticas) |
| Tarea | Colocar square saggar en la bandeja derecha con brazo y mano derechos |
| Observaciones | 2 cámaras (cabeza + muñeca derecha), render MuJoCo, 192 x 336 |
| Espacio de estado/acción | joint27 = brazo derecho 7 + mano derecha 20, objetivos articulares absolutos |
| Escalado de estado/acción | [-1, 1] |
| Dataset | `posco_r2s_v7_d0s_m45_square_joint27` (45 disposiciones reales) |
| Pasos de entrenamiento | 100 000 (checkpoint cada 50 000) |
| Hardware de entrenamiento | 1 x NVIDIA B200 |
| Semilla | 42 |

## Arquitectura y entrenamiento

La política sigue el paradigma Diffusion Policy: un modelo generativo de difusión que produce secuencias de acciones condicionadas por observaciones visuales y de estado, en lugar de un mapeo determinista directo. El horizonte de predicción es de 32 pasos y las observaciones consisten en dos flujos de imagen (cámara de cabeza y cámara de muñeca derecha) a resolución 192 x 336, junto con el estado articular de 27 dimensiones. Las acciones son objetivos articulares absolutos, escalados al rango [-1, 1] tanto en entrada como en salida.

El entrenamiento se realizó con AdamW a tasa de aprendizaje 1e-4 con decaimiento coseno, tamaño de lote 32 y 100 000 pasos, guardando checkpoints cada 50 000 pasos. El conjunto de datos `posco_r2s_v7_d0s_m45_square_joint27` corresponde a la configuración D0S del ladder POSCO v7: conserva los tiempos de movimiento de D0 pero sustituye sus esperas por las pausas de D1, sobre 45 disposiciones reales (las 45 que mantuvieron las siete configuraciones del ladder). La simulación real2sim en MuJoCo modela la pantalla derecha como muro de colisión y asigna 400 g a la vasija. El script de entrenamiento referenciado es `posco_act_task_train.py`.

## Capacidades

- Control visuomotor de una única tarea de manipulación (recoger y colocar una vasija cuadrada en una bandeja a la derecha).
- Generación de trayectorias articulares de 27 dimensiones (brazo derecho de 7 grados de libertad más mano derecha de 20) como objetivos absolutos.
- Condicionamiento multimodal: dos cámaras (cabeza y muñeca derecha) más estado articular.
- Predicción de secuencias de acción con horizonte 32, adecuada para control reactivo en bucle cerrado.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento: no es un modelo de lenguaje.

## Casos de uso

- Investigación en políticas de difusión para manipulación robótica: el modelo sirve como punto de partida reproducible (semilla 42, 100 000 pasos, checkpoints a 50 000) para comparar variantes del ladder de datos POSCO v7 en igualdad de condiciones.
- Evaluación de real2sim: al entrenarse sobre renders de MuJoCo con la pantalla derecha como muro de colisión, permite medir la brecha entre simulación y realidad al transferir la política a un brazo físico con mano de 20 grados de libertad.
- Benchmark de configuración de datos (ablation): la variante D0S (tiempos de D0 con pausas de D1) puede compararse frente a D0 y D1 para aislar el efecto de la temporización en el éxito de la tarea.
- Automatización de una celda de colocación en laboratorio: la tarea de trasladar una vasija de 400 g a una bandeja derecha es representativa de operaciones pick-and-place con restricciones de colisión lateral.
- Estudio de escalado de datos: con 45 disposiciones reales, el modelo permite analizar cuánta generalización espacial se obtiene con un número reducido de layouts.
- Base para ajuste fino en tareas adyacentes: los pesos y estadísticas en `model.pt` pueden reutilizarse como inicialización para tareas de colocación similares en el mismo entorno POSCO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,1 GB, lo que da una cota superior aproximada del peso de los checkpoints, pero no se detalla el desglose por checkpoint ni el consumo en ejecución.
- GPU de entrenamiento: 1 x NVIDIA B200 (según la model card).
- GPU recomendadas para inferencia: no disponible. Por el tamaño del repositorio (1,1 GB) es plausible que quepa en GPU de consumo, pero no hay datos que lo confirmen.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: LeRobot 0.4.4 (formato `model.pt` con pesos y estadísticas); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp-posco-r2s-v7-d0s-m45-square-joint27-100k | Diffusion Policy (LeRobot 0.4.4) | no disponible | horizonte 32 | no disponible | Hugging Face (0 descargas, 0 likes) |
| Otras variantes del ladder POSCO v7 (D0, D1) | Diffusion Policy | no disponible | no disponible | no disponible | no disponible en la información proporcionada |
| Otras políticas Diffusion Policy de LeRobot | Diffusion Policy | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas ni a otros objetos fuera de la vasija cuadrada y la bandeja derecha.
- Entrenado sobre renders de MuJoCo (real2sim): el rendimiento en el robot físico no está documentado y puede degradarse por la brecha sim-real.
- Dependencia fuerte de las cámaras de cabeza y muñeca derecha a resolución 192 x 336; cambios de cámara, iluminación o calibración pueden afectar al comportamiento.
- Solo 45 disposiciones reales en el dataset, lo que limita la diversidad espacial cubierta.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Sin métricas publicadas de éxito, latencia ni consumo de recursos.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia comunitaria de validación.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para tareas de NLP.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-r2s-v7-d0s-m45-square-joint27-100k
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
