# learner1119/act-posco-r2s-v7-dg-m45-square-joint27-s45-80k

## Resumen

`act-posco-r2s-v7-dg-m45-square-joint27-s45-80k` es una política robótica de una sola tarea entrenada con el algoritmo ACT (Action Chunking Transformer) sobre LeRobot 0.4.4. El modelo aprende a manipular una "square saggar" (bandeja cuadrada de 400 g) llevándola con el brazo y la mano derechos hasta una bandeja situada a la derecha, en un entorno simulado con MuJoCo (modelo real2sim con una pantalla derecha como muro de colisión). Lo publica el usuario `learner1119` en Hugging Face.

Es relevante como ejemplo de entrenamiento de políticas de imitación con datos aumentados: el dataset `posco_r2s_v7_dg_m45_square_joint27` combina 45 disposiciones reales con una trayectoria gaussiana sintética alrededor de la trayectoria nominal (sigma 0.15 rad, longitud de escala 1 s, fijada en las posiciones de apertura y cierre) más una banda cercana entre 2,5 y 0,5 s antes del cierre. El modelo se entrenó 80.000 pasos con semilla 45 en una NVIDIA B200, guardando checkpoints cada 10.000 pasos.

No se trata de un modelo de lenguaje: no procesa texto ni tiene ventana de contexto conversacional. Su entrada son imágenes de dos cámaras (cabeza y muñeca derecha) más el estado articular, y su salida son objetivos articulares absolutos de 27 grados de libertad (7 del brazo derecho y 20 de la mano derecha).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política robótica; chunk de acción de 30 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (checkpoint-<step>/model.pt con pesos y estadísticas) |

Otros datos técnicos relevantes:

| Parametro | Valor |
|---|---|
| Resolución de imagen | 192 x 336 |
| Cámaras de entrada | Cabeza + muñeca derecha (render MuJoCo) |
| Espacio de estado/acción | joint27 (brazo derecho 7 + mano derecha 20), objetivos articulares absolutos |
| Normalización | media/desviación estándar |
| Optimizador | AdamW, learning rate 5e-5 |
| Batch size | 32 |
| Pasos de entrenamiento | 80.000 (checkpoint cada 10.000) |
| Semilla | 45 |
| Hardware de entrenamiento | 1 x NVIDIA B200 |
| Tamaño del repositorio | 1,0 GB |

## Arquitectura y entrenamiento

El modelo emplea ACT (Action Chunking Transformer), una arquitectura de imitación basada en transformer que predice bloques de acciones futuras (chunks) en lugar de acciones individuales, lo que reduce el error de acumulación y suaviza el control. En esta configuración el chunk es de 30 pasos. La entrada combina observaciones visuales de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo a 192 x 336 píxeles) con el estado articular de 27 grados de libertad, y la salida son objetivos articulares absolutos para el brazo y la mano derechos.

El entrenamiento se realizó sobre el dataset `posco_r2s_v7_dg_m45_square_joint27`, construido en el marco de la "data ladder" POSCO v7. El conjunto combina 45 disposiciones reales (las 45 que conservaron las siete configuraciones de la ladder) con aumentación sintética: una trayectoria gaussiana aleatoria alrededor de la trayectoria nominal (sigma 0.15 rad, longitud de escala 1 s, fijada en las posiciones de apertura y cierre) y una banda cercana entre 2,5 y 0,5 s antes del cierre. La simulación usa un modelo real2sim de MuJoCo con la pantalla derecha como muro de colisión y una saggar de 400 g. Se entrenó 80.000 pasos con AdamW (lr 5e-5), batch 32, normalización media/desviación estándar y semilla 45, en una única NVIDIA B200. No se documenta en la información disponible el número total de tokens, la composición detallada del dataset ni el uso de RLHF o DPO (no aplicables a este tipo de política).

## Capacidades

- Política de imitación de una sola tarea: trasladar una saggar cuadrada de 400 g con el brazo y la mano derechos hasta una bandeja a la derecha.
- Control continuo de 27 grados de libertad (7 del brazo derecho + 20 de la mano derecha) mediante objetivos articulares absolutos.
- Predicción de chunks de acción de 30 pasos, lo que permite un control más estable que la predicción paso a paso.
- Percepción visual desde dos cámaras simultáneas (cabeza y muñeca derecha).
- Generalización limitada a variaciones de disposición dentro del rango cubierto por el dataset aumentado (45 disposiciones reales más perturbaciones gaussianas).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking) ni de entrada de audio.

## Casos de uso

- Automatización de pick-and-place en simulación: el modelo puede ejecutar la tarea completa de recogida y depósito de la saggar en el entorno MuJoCo, sirviendo como referencia para evaluar políticas antes de transferirlas a un robot físico.
- Generación de datos de entrenamiento por imitación: al estar entrenado con una ladder de datos aumentados, puede utilizarse para estudiar cómo escala el rendimiento con el número de disposiciones reales frente a las sintéticas.
- Validación de modelos real2sim: permite comprobar si una política entrenada con un modelo de colisión concreto (pantalla derecha como muro) se comporta de forma consistente en el simulador antes de desplegarla en hardware.
- Benchmark interno de manipulación con mano articulada: sus 20 grados de libertad en la mano derecha lo hacen útil para probar control fino de dedos en tareas de agarre de objetos de 400 g.
- Investigación en aumento de datos con ruido gaussiano: el diseño del dataset (sigma 0.15 rad, longitud de escala 1 s, banda cercana al cierre) permite analizar el efecto de cada componente de la aumentación sobre la tasa de éxito.
- Punto de partida para fine-tuning en tareas relacionadas: al estar en formato LeRobot 0.4.4 con `model.pt` y estadísticas incluidas, puede reentrenarse con nuevos datasets de la misma familia POSCO.
- Evaluación de checkpoints intermedios: los checkpoints cada 10.000 pasos permiten estudiar la curva de aprendizaje y seleccionar el punto de mejor compromiso entre precisión y robustez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 1,0 GB, lo que da una cota superior del tamaño de los pesos, pero no se detalla el consumo en inferencia.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200; no se especifica hardware mínimo para inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan explícitamente; el modelo se distribuye en formato `model.pt` de LeRobot 0.4.4, por lo que el despliegue natural es mediante LeRobot. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política robótica).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la información proporcionada. Como referencia cualitativa de la familia, ACT es el algoritmo base de LeRobot y existen otras políticas de imitación (por ejemplo, Diffusion Policy o políticas basadas en VLA), pero no se aportan métricas que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-dg-m45-square-joint27-s45-80k | no disponible | no aplica | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo entorno: no generaliza a otras tareas, objetos ni configuraciones de robot fuera de la tarea POSCO descrita.
- Dependencia del simulador: entrenado con renders de MuJoCo y un modelo real2sim concreto (pantalla derecha como muro de colisión, saggar de 400 g); el rendimiento en el robot físico no está documentado.
- Sesgos de datos: el dataset contiene 45 disposiciones reales; el resto de la cobertura proviene de aumentación gaussiana, por lo que puede haber sesgo hacia la trayectoria nominal.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de predicciones de acción inválidas fuera de la distribución de estados observados.
- Licencia no disponible: no se especifica licencia, por lo que el uso comercial no está autorizado de forma explícita y debe consultarse con el autor.
- Idiomas y contexto: no aplica; el modelo no procesa texto.
- Repositorio sin descargas ni likes y con fecha de creación en 2026-12-19, lo que sugiere un modelo muy reciente o de uso interno; no hay evidencia de validación externa.
- No se documentan métricas de éxito, curvas de entrenamiento ni comparaciones con checkpoints anteriores, lo que dificulta evaluar su calidad real.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-dg-m45-square-joint27-s45-80k
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
