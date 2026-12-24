# learner1119/act-posco-r2s-v7-mixtp45d0ngtn22d44-m45-square-joint27-s44-80k

## Resumen

`act-posco-r2s-v7-mixtp45d0ngtn22d44-m45-square-joint27-s44-80k` es un checkpoint de política robótica entrenada con el algoritmo ACT (Action Chunking with Transformers) sobre LeRobot 0.4.4. Lo publica el usuario `learner1119` en Hugging Face y resuelve una única tarea de manipulación: coger un saggar cuadrado con el brazo y la mano derechos y depositarlo sobre la bandeja derecha en un entorno simulado de MuJoCo.

El interés del modelo es metodológico: forma parte de un experimento controlado que compara datos de teleoperación real reejecutados en simulación (TP replay) frente a datos generados por movimiento planificado más path gaussiano (MP + GRP), sobre los mismos 45 diseños de escena. El checkpoint corresponde al paso 80.000 de un entrenamiento de 80.000 pasos con semilla 44, con una política de horizonte de predicción (chunk) de 30 pasos sobre un espacio de acción de 27 articulaciones (7 del brazo derecho y 20 de la mano derecha).

Arquitectura: ACT (transformer con codificador visual y decodificador de acción). Tamaño: no disponible explícitamente; el repositorio ocupa 1,4 GB. Contexto: no aplica en el sentido de LLM; la ventana de observación es un conjunto de imágenes de cámara de cabeza y muñeca derecha a 192 x 336 píxeles. Relevante ahora porque publica el artefacto completo (pesos y estadísticas de normalización) junto con los datos y la receta de entrenamiento (AdamW 5e-5, batch 32, una NVIDIA B200), lo que permite reproducir la línea base de comparación.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), framework LeRobot 0.4.4 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; chunk de acción de 30 pasos sobre observaciones de imagen 192 x 336 y estado de 27 articulaciones |
| Tipos de cuantización | no disponible (se distribuye `model.pt` en punto flotante sin cuantizar) |
| Idiomas soportados | no disponible (modelo de política robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, con pesos y estadísticas de normalización) |

Otros datos técnicos de la model card:

| Parámetro | Valor |
|---|---|
| Tarea | Una sola: saggar cuadrado, brazo y mano derechos, bandeja derecha, en MuJoCo real2sim con pantalla derecha como muro de colisión |
| Espacio de estado y acción | `joint27`: brazo derecho 7 + mano derecha 20, objetivos absolutos de articulación |
| Entrada sensorial | Cámara de cabeza + cámara de muñeca derecha (render MuJoCo) |
| Normalización | media/desviación estándar |
| Datos de entrenamiento | 45 episodios de teleoperación (TP replay) + 22 episodios MP + GRP (d0ngtn), sobre los mismos 45 diseños |
| Presupuesto de entrenamiento | 80.000 pasos, checkpoint cada 10.000, semilla 44 |
| Hardware de entrenamiento | 1 x NVIDIA B200 |
| Optimizador | AdamW, learning rate 5e-5, batch 32 |

## Arquitectura y entrenamiento

El modelo es una política ACT: un codificador visual procesa las imágenes de cámara de cabeza y muñeca derecha (192 x 336) y un transformer predice un chunk de 30 acciones futuras en el espacio `joint27` (7 articulaciones del brazo derecho más 20 de la mano derecha), expresadas como objetivos absolutos de articulación y normalizadas con media y desviación estándar. No hay componente de lenguaje ni ventana de contexto textual; el horizonte efectivo de decisión es de 30 pasos.

El entrenamiento se realizó durante 80.000 pasos con AdamW a 5e-5 y batch 32, con semilla 44 y guardado de checkpoint cada 10.000 pasos, sobre una única NVIDIA B200. El conjunto de datos mezcla 45 episodios de teleoperación real reproducidos en el modelo MuJoCo v7 (TP replay) con 22 episodios generados por movimiento planificado más camino aleatorio gaussiano (D0NGTN: D0N + path gaussiano, escalado de tiempos de fase por diseño y retornos etiquetados), seleccionados con `numpy.random.default_rng(44).permutation(45)[:22]`. La escena simula un saggar de 400 g y trata la pantalla derecha como pared de colisión; el script de entrenamiento citado es `posco_act_task_train.py`.

## Capacidades

- Manipulación robótica de una sola tarea: transporte del saggar cuadrado desde su posición inicial hasta la bandeja derecha con brazo y mano derechos.
- Control continuo de alta dimensión: predice 27 objetivos absolutos de articulación por paso (7 del brazo, 20 de la mano).
- Planificación en horizonte corto: salida en chunks de 30 acciones, pensada para ejecución con re-planificación periódica.
- Política reactiva a dos cámaras (cabeza y muñeca derecha) renderizadas en MuJoCo.
- Entrada multi-modal de estado: imagen más vector de estado articular `joint27`.
- Integración en el ecosistema LeRobot 0.4.4, con estadísticas de normalización embebidas en el checkpoint.
- Sin soporte de lenguaje, tool calling, agentes, visión general, audio ni razonamiento multi-paso.

## Casos de uso

- Reproducción de la línea base TP replay: el checkpoint permite replicar exactamente el brazo de comparación "teleoperación reejecutada en simulación" con la receta y la semilla documentadas, lo que sirve para validar pipelines de evaluación propios antes de comparar con otros conjuntos de datos.
- Ablación de datos sintéticos frente a reales: con los 45 + 22 episodios y la permutación fija (semilla 44), se puede cambiar la proporción TP frente a D0NGTN y medir el efecto en la tasa de éxito del transporte del saggar.
- Evaluación de sim-to-real en MuJoCo: la escena modela un saggar de 400 g y una pared de colisión (pantalla derecha), lo que permite estudiar sensibilidad al contacto antes de transferir la política a un robot físico con brazo y mano de 27 grados de libertad.
- Aprendizaje por imitación de tareas de recogida y colocación: sirve como ejemplo de referencia para entrenar políticas ACT de pick-and-place con objetivo absoluto en articulaciones, reutilizando el script `posco_act_task_train.py`.
- Estudio de variabilidad de fase en demostraciones: al incluir escalado de tiempos de fase por diseño y retornos etiquetados en los datos D0NGTN, el checkpoint es útil para analizar la robustez de la política a latencias y ritmos de ejecución distintos.
- Referencia de coste de entrenamiento: con 80.000 pasos y batch 32 en una B200 y checkpoints cada 10.000 pasos, permite estimar presupuesto de cómputo y tamaño de artefacto (1,4 GB) para proyectos de robótica por imitación de una sola tarea.
- Integración en LeRobot para inferencia online: al contener pesos y estadísticas en `model.pt`, puede cargarse en un bucle de control con las dos cámaras como entrada y emitir objetivos articulares a 30 pasos vista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto pesa 1,4 GB en disco, lo que indica que el tamaño del checkpoint es reducido; sin datos de precisión ni de número de parámetros no puede darse una cifra de VRAM definitiva.
- GPU recomendadas: no disponible. El único hardware documentado es 1 x NVIDIA B200 en entrenamiento; para inferencia no se indica hardware de referencia.
- Cabe en GPU de consumo: no confirmado. Con 1,4 GB de checkpoint es esperable que quepa en tarjetas de consumo, pero no hay medición publicada.
- Opciones de despliegue: LeRobot 0.4.4 cargando `checkpoint-<step>/model.pt` (pesos más estadísticas de normalización). No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que además no aplican a una política robótica.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `act-posco-r2s-v7-...-s44-80k` (este) | no disponible | chunk de 30 pasos | no disponible | no disponible | Hugging Face (repo de 1,4 GB, 0 descargas) |
| Otros checkpoints ACT en LeRobot | no disponible | chunk configurable | no disponible | no disponible | no disponible en la información proporcionada |
| Políticas diffusion/flow-matching para manipulación | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos de modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Tarea única: la política está entrenada exclusivamente para el saggar cuadrado con brazo y mano derechos hacia la bandeja derecha; no se documenta generalización a otros objetos, orientaciones, bandejas ni extremidades.
- Entorno simulado: todos los datos y observaciones provienen de MuJoCo (real2sim) con render de cámara; no hay evidencia publicada de transferencia a robot real.
- Volumen de datos reducido: 45 episodios de TP replay y 22 de MP + GRP, en total 67 episodios sobre 45 diseños, lo que limita la variedad de escenas vistas.
- Riesgo de sobreajuste a la escena: la pantalla derecha se trata como muro de colisión y el saggar tiene masa fija de 400 g; cambios en geometría o masa no están cubiertos.
- Sin licencia declarada: no se especifica licencia, por lo que el uso comercial queda sin autorización explícita y requiere consultar al autor.
- Sin idiomas ni datos de sesgo: al no ser un modelo de lenguaje, no aplica el análisis de sesgos lingüísticos; no hay documentación sobre sesgos físicos o de escena.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin resultados de benchmarks ni evaluación publicada.
- Dependencia de versión: la receta está ligada a LeRobot 0.4.4 y al script `posco_act_task_train.py`; cambios de versión pueden romper la carga de pesos y estadísticas.
- Incertidumbre en el tamaño del modelo: el número de parámetros no está publicado, lo que impide estimar con precisión VRAM y latencia.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-mixtp45d0ngtn22d44-m45-square-joint27-s44-80k
- LeRobot (framework citado en la model card, versión 0.4.4): no se proporciona enlace en la información disponible
- Dataset `posco_r2s_v7_mixtp45d0ngtn22d44_m45_square_joint27` (episode list en `meta/subset.json`): no se proporciona enlace en la información disponible
- Script de entrenamiento `posco_act_task_train.py`: no se proporciona enlace en la información disponible
- Paper o blog del autor: no disponible
