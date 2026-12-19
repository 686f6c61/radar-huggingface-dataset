# learner1119/act-posco-r2s-v7-d3-m45-square-joint27-s43-80k

## Resumen

`act-posco-r2s-v7-d3-m45-square-joint27-s43-80k` es un checkpoint de política robótica de una sola tarea entrenada con el algoritmo ACT (Action Chunking with Transformers) sobre el framework LeRobot 0.4.4. Lo publica el usuario de Hugging Face `learner1119` y corresponde a la tarea "square saggar with the right arm and hand onto the right tray", es decir, colocar un saggar cuadrado sobre la bandeja derecha con el brazo y la mano derechos. El modelo no es un modelo de lenguaje: es una política de imitación que mapea observaciones visuales y estado articular a objetivos articulares absolutos.

La relevancia es acotada y muy específica: forma parte de una escalera de datos ("POSCO v7 data ladder") que compara variantes de dataset (`posco_r2s_v7_d3_m45_square_joint27`) para una tarea de manipulación en un entorno simulado real2sim de MuJoCo con un saggar de 400 g. El espacio de estado/acción es `joint27` (7 articulaciones del brazo derecho más 20 de la mano derecha, objetivos articulares absolutos), con dos cámaras (cabeza y muñeca derecha) renderizadas en MuJoCo.

El repositorio ocupa 0,6 GB y contiene únicamente pesos y estadísticas de normalización en formato PyTorch (`model.pt`), sin licencia, idiomas ni pipeline declarados. Es un artefacto de investigación reproducible, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte de chunk de 30 pasos de acción |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, sin GGUF ni safetensors publicados) |
| Idiomas soportados | no aplica (política robótica, sin entrada ni salida de texto) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt` con pesos y estadísticas) |

Otros parámetros relevantes declarados en la model card:

| Parametro | Valor |
|---|---|
| Tarea | Colocar saggar cuadrado en la bandeja derecha (brazo y mano derechos) |
| Dataset | `posco_r2s_v7_d3_m45_square_joint27` (D3: D2 + desviación aleatoria suave; 45 layouts reales) |
| Entrada visual | 2 cámaras: cabeza + muñeca derecha (render MuJoCo), 192 x 336 px |
| Estado/acción | `joint27`: brazo derecho 7 + mano derecha 20, objetivos articulares absolutos |
| Normalización | media/desviación estándar |
| Optimizador | AdamW, lr 5e-5, batch 32 |
| Entrenamiento | 80.000 pasos, semilla 43, checkpoint cada 10.000 pasos |
| Hardware de entrenamiento | 1 x NVIDIA B200 |
| Simulador | MuJoCo real2sim, pantalla derecha como muro de colisión, saggar de 400 g |

## Arquitectura y entrenamiento

ACT es una arquitectura transformer de imitación por chunking de acciones: un codificador visual procesa las imágenes de las cámaras de cabeza y muñeca, se concatena con el estado articular (`joint27`) y un decoder transformer predice un bloque de 30 acciones futuras (objetivos articulares absolutos), que se ejecutan de forma abierta hasta el siguiente chunk. El modelo se implementa con LeRobot 0.4.4 y el script de entrenamiento citado es `posco_act_task_train.py`.

El entrenamiento se realizó durante 80.000 pasos con AdamW (lr 5e-5), batch 32 y normalización media/desviación estándar, con semilla 43 y un checkpoint cada 10.000 pasos, sobre una única NVIDIA B200. Los datos provienen del dataset `posco_r2s_v7_d3_m45_square_joint27`, que en su variante D3 añade a D2 una desviación aleatoria suave cuya desviación típica sigue la de la teleoperación en función de la distancia al agarre (solo posición), y que filtra a 45 layouts reales conservados por los siete conjuntos de la escalera. La model card no indica número de episodios, tokens ni uso de RLHF/DPO (no aplica en imitación supervisada).

## Capacidades

- Política de imitación de una sola tarea: colocar un saggar cuadrado de 400 g sobre la bandeja derecha.
- Control articular continuo de 27 grados de libertad (7 del brazo derecho, 20 de la mano derecha) mediante objetivos articulares absolutos.
- Predicción de chunks de 30 acciones para reducir el error de composición y la varianza de la política.
- Percepción visual desde dos cámaras (cabeza y muñeca derecha) a resolución 192 x 336.
- Entrenada en simulación real2sim (MuJoCo) con la pantalla derecha modelada como muro de colisión.
- No soporta tool calling, agentes, razonamiento multi-paso, texto ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Evaluación comparativa de datasets en una escalera de datos: el checkpoint sirve para medir el efecto de la variante D3 (desviación aleatoria suave proporcional a la distancia al agarre) frente a D2 y otros conjuntos, manteniendo fijos semilla, pasos y arquitectura.
- Reproducción de experimentos de imitación robótica: al fijar semilla 43, 80.000 pasos y checkpoints cada 10.000, permite reproducir curvas de éxito frente a pasos de entrenamiento en un entorno MuJoCo real2sim.
- Validación de transferencia sim-a-real: al estar entrenado con un modelo real2sim que incluye la pantalla como muro de colisión y la masa del saggar (400 g), es un punto de partida para probar la brecha de realidad en una tarea de pick-and-place con mano articulada de 20 DoF.
- Estudio de representaciones de acción: el uso de objetivos articulares absolutos en `joint27` permite comparar frente a políticas que predicen deltas o poses de efector final en la misma tarea.
- Benchmark interno de manipulación de precisión: la tarea de colocar un saggar en una bandeja concreta exige alineación fina; el checkpoint sirve como línea base de éxito por episodio en ese escenario.
- Docencia y prototipado con LeRobot: al ser un `model.pt` con estadísticas de normalización y un script de entrenamiento identificado, es un ejemplo autocontenido de pipeline ACT en LeRobot 0.4.4 para cursos o laboratorios de aprendizaje por imitación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error articular ni comparaciones numéricas con otras variantes de la escalera de datos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo pesa 0,6 GB, lo que da un orden de magnitud del tamaño de los pesos, pero no se especifica el desglose entre checkpoints ni el pico de memoria en ejecución.
- GPU de entrenamiento declarada: 1 x NVIDIA B200.
- GPU recomendadas para inferencia: no disponible; por el tamaño del artefacto (0,6 GB) es plausible que quepa en GPU de consumo, pero no hay dato confirmado.
- Cabe en consumer GPU: no confirmado; no hay información sobre VRAM mínima.
- Opciones de despliegue: carga mediante LeRobot 0.4.4 (formato `model.pt` con pesos y estadísticas); no se publican exportaciones a ONNX, TensorRT ni GGUF. El entorno de ejecución asociado es MuJoCo real2sim.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de otros checkpoints de la escalera POSCO v7 ni de políticas ACT alternativas, por lo que no es posible establecer una comparación numérica fiable.

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d3-m45-square-joint27-s43-80k | no disponible | chunk de 30 acciones | no disponible | no disponible | Hugging Face, repo de 0,6 GB |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Política de una sola tarea y un solo entorno: no generaliza a otras tareas, objetos ni configuraciones de cámara fuera de la distribución de `posco_r2s_v7_d3_m45_square_joint27`.
- Entrenada en simulación (MuJoCo real2sim): el rendimiento en hardware real no está documentado y puede degradarse por diferencias de dinámica, fricción, iluminación y calibración de cámaras.
- Licencia no declarada: no hay autorización explícita de uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Sin métricas publicadas: no existen tasas de éxito ni curvas de aprendizaje que permitan juzgar la calidad del checkpoint.
- Dependencia de versión: el checkpoint está atado a LeRobot 0.4.4 y a la convención `joint27` (7 + 20) y a la normalización media/desviación estándar; cambios de versión o de estadísticas pueden invalidar la carga.
- Riesgo de sobreajuste a los 45 layouts reales filtrados: la variabilidad de escenas es limitada por construcción del dataset.
- Sin información sobre sesgos: no aplica en el sentido de sesgos lingüísticos, pero sí existe el sesgo de distribución propio de los datos de teleoperación.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso o validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d3-m45-square-joint27-s43-80k
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
