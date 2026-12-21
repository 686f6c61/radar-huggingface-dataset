# cagataydev/microduck-arena-quiet-getaway

## Resumen

Quiet Getaway es una política de control entrenada para el reto "Sock Heist 6 m" de MicroDuck Arena, un entorno de simulación de robótica desarrollado por Pollen Robotics. El modelo es un actor único entrenado mediante PPO (Proximal Policy Optimization) con mjlab que produce consignas de control para un robot MicroDuck simulado: recibe 61 valores de entrada y emite 14 objetivos articulares a 50 Hz. Su objetivo es completar un recorrido de 6 metros en el menor tiempo posible, frenando cuando el "gigante" se gira y reanudando la marcha cuando lo indica la señal.

El checkpoint publicado (850) logra un tiempo oficial de 11,107 s con 5/5 finalizaciones en las cinco salidas estándar del Arena, y 64/64 finalizaciones con una media de 11,043 s en 64 salidas adicionales sobre Apple silicon. Se entrenó en 4.096 mundos simulados usando Hugging Face Jobs con semilla 1, partiendo de un walker preentrenado.

Es relevante como ejemplo de política de control entrenada con RL en simulación, exportada a ONNX para su evaluación reproducible en el Arena. No es un modelo de lenguaje ni de visión: es un controlador específico de una tarea, y el propio autor indica que no ha sido validado para robots físicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control (actor único) entrenada con PPO; arquitectura de red no detallada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de 61 valores; salida de 14 objetivos articulares a 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

El modelo es una política de control entrenada con mjlab PPO en el entorno Mjlab-SockHeist6m-MicroDuck de Pollen Robotics, sobre 4.096 mundos simulados con Hugging Face Jobs y semilla 1. El entrenamiento partió de un walker preentrenado ("warm-start walker") proporcionado para el reto Sock Heist. El checkpoint publicado corresponde al paso 850.

La política consume 61 valores de observación y genera 14 objetivos articulares a 50 Hz. La selección del checkpoint comparó el actor público anterior y tres checkpoints posteriores en Linux y en 64 salidas adicionales sobre Apple silicon, exigiendo 64/64 finalizaciones y una media más rápida en cada comparación. La clasificación ponderó las medias estándar de Linux, las adicionales de Linux y las de Mac con pesos del 40%, 30% y 30%. El comando de avance seleccionado es de 1,20 m/s, un valor de control independiente de la velocidad real.

## Capacidades

- Control de locomoción en simulación para el reto Sock Heist 6 m de MicroDuck Arena.
- Frenado reactivo cuando el "gigante" se gira y reanudación de la marcha al recibir la señal de comando.
- Ejecución de una tarea de navegación de 6 metros con finalización consistente (5/5 en las salidas estándar y 64/64 en las adicionales).
- Inferencia exportada en ONNX, evaluable con el runner del Arena (`arena score policy.onnx --event sock-heist-6m`).
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Evaluación reproducible en MicroDuck Arena: la política se puntúa con el evaluador oficial del Arena y el comando `uv run arena score policy.onnx --event sock-heist-6m`, permitiendo comparar checkpoints con las mismas salidas y criterios.
- Referencia de línea base para el reto Sock Heist 6 m: sirve como actor público de comparación para nuevas políticas entrenadas con PPO en el mismo entorno.
- Investigación en aprendizaje por refuerzo en simulación: el checkpoint y los datos de evaluación (`evaluation.json`) permiten estudiar la evolución del rendimiento entre pasos 300, 700, 800 y 850.
- Análisis de robustez de políticas: las 64 salidas adicionales en Linux y Apple silicon, con 64/64 finalizaciones, ofrecen un conjunto de pruebas para medir consistencia entre plataformas.
- Estudio de estrategias de control reactivo: el comportamiento de frenado ante el giro del gigante y la reanudación por comando es un caso concreto de política reactiva a eventos.
- Integración en pipelines de simulación con ONNX: al ser un modelo ONNX de entrada/salida fija (61 valores a 14 objetivos a 50 Hz), puede cargarse en el runner del Arena o en entornos de simulación compatibles para pruebas automatizadas.
- Comparación de checkpoints intermedios: los datos de los pasos 300, 700, 800 y 850 permiten analizar la mejora del tiempo de finalización (de 16,932 s a 11,107 s en las cinco salidas estándar).

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (tiempos de finalización en segundos; "Standard five" son las cinco salidas estándar del Arena):

| Checkpoint PPO | Standard five | Diez salidas extra | Media Mac | Finalizaciones Mac |
|---|---:|---:|---:|---:|
| 300 | 16,932 s | 16,927 s | 16,757 s | 64/64 |
| 700 | 12,165 s | 12,373 s | 12,176 s | 64/64 |
| 800 | 11,906 s | 12,101 s | 11,868 s | 64/64 |
| 850 | 11,107 s | 11,573 s | 11,043 s | 64/64 |

Resultado oficial del Arena: **11,107 s · 5/5 finalizaciones**. Validación independiente en Linux: 10/10 finalizaciones con media de 11,573 s. Comando de avance seleccionado: 1,20 m/s. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 0,0 GB y el modelo es un ONNX de política de control; el consumo real no se especifica).
- GPU recomendadas: no disponible; la evaluación se ha realizado en Linux y en Apple silicon (Mac).
- Cabe en GPU de consumo: no disponible; al ser un modelo ONNX pequeño, es plausible en hardware modesto, pero no hay datos oficiales.
- Opciones de despliegue: runner del Arena (`uv run arena score policy.onnx --event sock-heist-6m`) con Python 3.12 y versión 5 del runner; inferencia ONNX.
- Latencia y throughput: no disponible; la política emite 14 objetivos articulares a 50 Hz como frecuencia de control.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Quiet Getaway (checkpoint 850) | Política PPO para Sock Heist 6 m | no disponible | no aplica (61 entradas) | 11,107 s · 5/5 (oficial); 64/64 en 64 salidas extra | no disponible | Hugging Face (ONNX) |
| MicroDuck Arena Sock Splitter (checkpoint anterior) | Política PPO para Sock Heist 6 m | no disponible | no aplica | Comparado en la model card; no se detallan sus tiempos | no disponible | Hugging Face |
| Checkpoints 300, 700 y 800 del mismo entrenamiento | Políticas PPO intermedias | no disponible | no aplica | 16,932 s / 12,165 s / 11,906 s (Standard five) | no disponible | Incluidos en la comparación de la model card |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El propio autor indica que la exportación es solo para simulación y no ha sido validada para robots físicos.
- La licencia no está disponible, por lo que no se puede confirmar si se permite el uso comercial.
- El modelo está especializado en una única tarea (Sock Heist 6 m); no generaliza a otras tareas ni entornos.
- La arquitectura de red y el número de parámetros no se detallan, lo que dificulta estimar requisitos de cómputo y memoria.
- El tiempo de finalización depende de la salida inicial, la plataforma y el comando seleccionado; el comando de avance (1,20 m/s) es un valor de control independiente de la velocidad real.
- Los conjuntos de validación se usaron en la selección del checkpoint, por lo que las métricas de validación pueden estar optimizadas respecto a ellos.
- Solo el Arena establece la puntuación oficial; las evaluaciones locales son de referencia.
- No es un modelo de lenguaje: no tiene capacidades de texto, código, visión ni multilingüismo.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-arena-quiet-getaway
- Arena (demo): https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MAB8HC41QYSRE2KS5SEB
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-quiet-getaway/tree/d66fb9b1e7db64e4404ccece041629a9acd1907f
- Checkpoint anterior: https://huggingface.co/cagataydev/microduck-arena-sock-splitter
- Repositorio del reto: https://github.com/pollen-robotics/microduck-challenges/tree/5cee942d8b434aafd395070facb659034aac3b5e
- Evaluador del Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
