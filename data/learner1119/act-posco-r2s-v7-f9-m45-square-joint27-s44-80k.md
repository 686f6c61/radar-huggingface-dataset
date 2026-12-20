# learner1119/act-posco-r2s-v7-f9-m45-square-joint27-s44-80k

## Resumen

`act-posco-r2s-v7-f9-m45-square-joint27-s44-80k` es un checkpoint de política robótica de una sola tarea entrenado con el algoritmo ACT (Action Chunking Transformer) sobre la librería LeRobot 0.4.4. Lo publica el usuario `learner1119` y corresponde a la tarea de manipulación "square saggar con el brazo y la mano derechos hacia la bandeja derecha", dentro de una escalera de datos denominada POSCO v7 (conjunto `posco_r2s_v7_f9_m45_square_joint27`).

No es un modelo de lenguaje: es un modelo de imitación (visuomotor policy) que consume imágenes de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo) y el estado articular de 27 articulaciones (7 del brazo derecho y 20 de la mano derecha), y predice objetivos articulares absolutos en forma de chunks de 30 pasos. El entrenamiento se realizó durante 80.000 pasos con semilla 44 sobre una NVIDIA B200, con un checkpoint cada 10.000 pasos.

Su relevancia es acotada: se trata de un artefacto de investigación reproducible para una tarea concreta de real2sim, no de un modelo de propósito general. El repositorio ocupa 1,2 GB y no incluye pipeline, licencia ni idiomas declarados en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte de chunk de 30 pasos de acción |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo visuomotor, sin capacidades de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, incluye pesos y estadísticas de normalización) |
| Entrada visual | 2 cámaras: cabeza y muñeca derecha (render MuJoCo), imágenes de 192 x 336 |
| Estado / acción | 27 articulaciones (brazo derecho 7 + mano derecha 20), objetivos articulares absolutos |
| Normalización | media/desviación estándar (mean/std) |
| Semilla | 44 |
| Pasos de entrenamiento | 80.000 (checkpoint cada 10.000) |
| Hardware de entrenamiento | 1 x NVIDIA B200 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT (Action Chunking Transformer): un transformer que codifica observaciones visuales y de estado y decodifica un chunk de 30 acciones futuras, lo que reduce el error de composición típico de las políticas paso a paso. La configuración de entrenamiento indicada en la model card es AdamW con tasa de aprendizaje 5e-5, tamaño de lote 32 e imágenes de 192 x 336 píxeles, con normalización mean/std sobre las acciones.

Los datos provienen del conjunto `posco_r2s_v7_f9_m45_square_joint27` (set 9 de la escalera POSCO v7), con 45 layouts reales (los 45 que conservaron los siete conjuntos de la escalera). Las trayectorias se construyeron con un embudo de aproximación: waypoints por encima del agarre, en el levantamiento, por encima del lugar de depósito y en el retroceso, dibujados por demostración con amplitudes de 6 a 14 cm e inclinaciones de hasta 30 grados, unidos por curvas sin paradas. El agarre se sitúa entre 0 y 1,1 cm más profundo que el del planificador, y se fijó una restricción GRP (sigma 0,03 rad, escala de longitud 1 s) solo mientras la mano se cierra y se abre. Se eliminaron las paradas y se escaló el tiempo de cada fase por layout. El simulador es un modelo real2sim en MuJoCo con la pantalla derecha como muro de colisión y un saggar de 400 g.

## Capacidades

- Política visuomotora de una sola tarea: ejecutar la maniobra de agarre y depósito del saggar cuadrado con brazo y mano derechos.
- Predicción de chunks de acción de 30 pasos con objetivos articulares absolutos para 27 articulaciones.
- Fusión de dos vistas (cabeza y muñeca derecha) para estimar la pose relativa del objeto y de la mano.
- Control de una mano articulada de 20 grados de libertad junto con un brazo de 7 grados de libertad.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Evaluación de políticas de imitación en simulación: cargar el checkpoint en LeRobot y ejecutar rollouts en MuJoCo con el modelo real2sim para medir tasa de éxito en los 45 layouts del conjunto.
- Estudio de escalado de datos ("data ladder"): comparar este set 9 frente a los otros sets de la escalera POSCO v7 para aislar el efecto del número de demostraciones y layouts.
- Análisis de diseño de trayectorias: usar los waypoints de aproximación (6-14 cm, inclinación hasta 30 grados) como referencia para estudiar cómo afecta la geometría del embudo a la tasa de agarre.
- Transferencia sim-a-real: el modelo real2sim con la pantalla como muro de colisión y saggar de 400 g sirve como banco de pruebas previo al despliegue en el robot físico.
- Control de mano articulada: aprovechar los 20 grados de libertad de la mano derecha para experimentos de agarre fino con restricción GRP durante cierre y apertura.
- Reproducibilidad de experimentos: el checkpoint incluye pesos y estadísticas de normalización, lo que permite reproducir exactamente la inferencia con la misma semilla y configuración de entrenamiento.
- Benchmark interno de ACT: servir como línea base de una tarea concreta frente a otras políticas (por ejemplo, difusión de acciones) entrenadas sobre los mismos datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 1,2 GB, lo que da una cota superior del peso en disco de los checkpoints publicados.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200, pero no se especifica el requisito mínimo de inferencia.
- Cabe en GPU de consumo: no disponible; el tamaño del modelo ACT con imágenes de 192 x 336 suele ser moderado, pero no hay datos confirmados en la ficha.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt` con pesos y estadísticas). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-f9-m45-square-joint27-s44-80k | ACT (LeRobot 0.4.4), política de una tarea | no disponible | chunk de 30 pasos | no disponible | Hugging Face, 0 descargas, 0 likes |
| Otros checkpoints de la escalera POSCO v7 | ACT, misma tarea | no disponible | no disponible | no disponible | no disponible en la información proporcionada |
| Políticas de difusión de acciones (referencia genérica) | Diffusion Policy | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo objeto (saggar cuadrado de 400 g): no generaliza a otras tareas, objetos ni configuraciones de brazo.
- Entrenado sobre 45 layouts reales concretos; el rendimiento fuera de esa distribución no está caracterizado.
- Depende de la configuración exacta de cámaras (cabeza y muñeca derecha) y de la resolución 192 x 336; cambios de calibración o resolución invalidan la política.
- Requiere el estado articular de 27 articulaciones como entrada; no es un modelo autónomo basado solo en imagen.
- Sin licencia declarada en la ficha de Hugging Face: no se puede asumir uso comercial sin consultar al autor.
- Sin pipeline declarado, sin idiomas y con 0 descargas y 0 likes: no hay evidencia pública de validación por terceros.
- Riesgo de sobreajuste a la física del modelo real2sim en MuJoCo (pantalla como muro de colisión, masa del saggar fijada en 400 g); la transferencia al robot real no está documentada.
- No incluye información sobre sesgos, alucinación ni comportamiento fuera de distribución más allá de lo indicado.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-f9-m45-square-joint27-s44-80k
- Script de entrenamiento mencionado en la model card: `posco_act_task_train.py` (no se proporciona URL)
- LeRobot 0.4.4 (framework utilizado): no se proporciona URL en la información disponible
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
