# learner1119/dp-posco-r2s-v7-d3-m45-square-joint27-100k

## Resumen

`dp-posco-r2s-v7-d3-m45-square-joint27-100k` es una política de imitación basada en Diffusion Policy, entrenada con LeRobot 0.4.4 por el usuario `learner1119`. Está especializada en una única tarea de manipulación robótica: colocar un saggar cuadrado con el brazo y la mano derechos sobre la bandeja derecha, en un entorno simulado con MuJoCo.

El modelo consume dos observaciones visuales (cámara de cabeza y muñeca derecha, renderizadas en MuJoCo) y emite objetivos absolutos de articulación para 27 grados de libertad (7 del brazo derecho y 20 de la mano derecha). El dataset de entrenamiento `posco_r2s_v7_d3_m45_square_joint27` combina 45 disposiciones reales con desviaciones aleatorias suaves cuya desviación típica sigue a la de teleoperación según la distancia al punto de agarre, en un modelo real2sim con la pantalla derecha como pared de colisión y un saggar de 400 g.

Su relevancia es acotada: no es un modelo de lenguaje ni un modelo fundacional, sino un checkpoint de política robótica para una tarea concreta, útil como referencia para pipelines de imitación con Diffusion Policy en LeRobot. El repositorio ocupa 1,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot 0.4.4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (horizonte de predicción de 32 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (checkpoint de PyTorch con pesos y estadísticas) |

## Arquitectura y entrenamiento

Se trata de una Diffusion Policy que condiciona la generación de acciones sobre dos observaciones (cámara de cabeza y cámara de muñeca derecha) con un horizonte de predicción de 32 pasos. El estado y la acción se escalan al rango [-1, 1] y corresponden a `joint27`: 7 articulaciones del brazo derecho más 20 de la mano derecha, expresadas como objetivos absolutos de articulación. Las imágenes de entrada tienen resolución 192 x 336 píxeles.

El entrenamiento usó AdamW con tasa de aprendizaje 1e-4 y planificador coseno, batch de 32, semilla 42 y 100.000 pasos, con checkpoints cada 50.000 pasos, sobre una única NVIDIA B200. Los datos provienen del conjunto `posco_r2s_v7_d3_m45_square_joint27`: 45 disposiciones reales (las 45 que conservaron los siete conjuntos de la escalera de datos), ampliadas con una desviación aleatoria suave cuya desviación típica replica la de teleoperación en función de la distancia al agarre (solo posición). El entorno de simulación es un modelo real2sim de MuJoCo con la pantalla derecha como pared de colisión y un saggar de 400 g.

## Capacidades

- Generación de trayectorias de acción para manipulación robótica: produce secuencias de 32 pasos de objetivos articulares absolutos para brazo y mano derechos.
- Condicionamiento multimodal visual: integra dos cámaras (cabeza y muñeca derecha) renderizadas en MuJoCo.
- Control de mano diestra de 20 grados de libertad junto con brazo de 7 grados de libertad (27 en total).
- Ejecución de una única tarea: transporte y colocación de un saggar cuadrado sobre la bandeja derecha.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Investigación en imitación robótica: servir como checkpoint de referencia para reproducir el pipeline de Diffusion Policy en LeRobot 0.4.4 con el dataset `posco_r2s_v7_d3_m45_square_joint27`, comparando curvas de entrenamiento entre los pasos 50.000 y 100.000.
- Simulación real2sim de agarre y colocación: validar en MuJoCo la política antes de transferirla a un brazo físico, aprovechando que el modelo de simulación incluye la pantalla derecha como pared de colisión y el peso del saggar de 400 g.
- Estudio de aumento de datos por desviación aleatoria: analizar cómo la perturbación suave con desviación típica proporcional a la de teleoperación afecta a la robustez de la política en las 45 disposiciones reales.
- Control de mano diestra de alta dimensionalidad: usar el modelo como base para tareas que requieran coordinar 20 articulaciones de mano con 7 del brazo, evaluando la estabilidad de los objetivos absolutos de articulación.
- Benchmark interno de políticas de difusión: medir el coste de inferencia y la tasa de éxito en la tarea del saggar frente a otras políticas entrenadas con el mismo dataset y la misma escalera de datos.
- Docencia y prototipado en robótica: ejemplo autocontenido de entrenamiento de Diffusion Policy con dos cámaras y estado/acción normalizados a [-1, 1], reproducible con un único script (`posco_act_task_train.py`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,1 GB, lo que da una cota superior aproximada del espacio en disco de los pesos, pero no se detalla el desglose entre pesos y estadísticas.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200 durante 100.000 pasos, pero no se especifican requisitos mínimos de inferencia.
- Cabe en GPU de consumo: no disponible; no se indica si el checkpoint cabe en tarjetas como RTX 4090 o similares.
- Opciones de despliegue: LeRobot 0.4.4 (formato nativo del checkpoint `model.pt`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, otras políticas de imitación de LeRobot (por ejemplo, ACT o políticas de difusión de la misma librería) comparten el formato de checkpoint `model.pt`, pero no se aportan datos de parámetros, contexto ni rendimiento para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp-posco-r2s-v7-d3-m45-square-joint27-100k | no disponible | no aplica (horizonte 32) | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de tarea única: solo cubre la colocación del saggar cuadrado con brazo y mano derechos sobre la bandeja derecha; no generaliza a otras tareas ni objetos.
- Entrenado en simulación (MuJoCo real2sim): el rendimiento en un robot físico no está documentado y puede degradarse por la brecha sim-a-real.
- Dependencia de las condiciones del dataset: 45 disposiciones reales y perturbaciones sintéticas; la robustez fuera de esa distribución no está evaluada.
- Licencia no especificada: no se puede asumir uso comercial; conviene contactar con el autor antes de cualquier despliegue.
- Sin datos de benchmarks, descargas ni likes: no hay evidencia pública de calidad ni de validación por terceros.
- Sin información sobre sesgos, alucinación o idiomas: no aplica en el sentido habitual, pero tampoco hay evaluación de fallos de la política (agarres fallidos, colisiones).
- Requisitos de hardware no documentados: el entrenamiento en B200 no implica que la inferencia sea viable en GPU de consumo.
- Checkpoint con estadísticas incluidas: es necesario respetar el escalado a [-1, 1] y el formato de observaciones (192 x 336, dos cámaras) para que la política funcione.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-r2s-v7-d3-m45-square-joint27-100k
- LeRobot 0.4.4 (librería utilizada): no se proporciona enlace en la información disponible
- Script de entrenamiento `posco_act_task_train.py`: no se proporciona enlace en la información disponible
- Dataset `posco_r2s_v7_d3_m45_square_joint27`: no se proporciona enlace en la información disponible
