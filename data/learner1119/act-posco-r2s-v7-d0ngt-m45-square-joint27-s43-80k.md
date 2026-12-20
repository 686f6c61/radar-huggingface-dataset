# learner1119/act-posco-r2s-v7-d0ngt-m45-square-joint27-s43-80k

## Resumen

`act-posco-r2s-v7-d0ngt-m45-square-joint27-s43-80k` es un checkpoint de política robótica basada en ACT (Action Chunking Transformer) publicado por el usuario `learner1119` en Hugging Face. No es un modelo de lenguaje: es un modelo de control para una única tarea de manipulación ("square saggar con el brazo y la mano derechos sobre la bandeja derecha"), entrenado sobre el conjunto de datos sintético `posco_r2s_v7_d0ngt_m45_square_joint27`.

El modelo se entrenó con LeRobot 0.4.4 sobre 45 layouts reales escalados temporalmente por fase y renderizados en MuJoCo con un modelo real2sim que incluye la pantalla derecha como muro de colisión y un saggar de 400 g. La observación combina cámaras de cabeza y muñeca derecha (render MuJoCo) con estado articular; la acción es un vector `joint27` (7 articulaciones del brazo derecho + 20 de la mano derecha) en objetivos absolutos.

Su relevancia es acotada: se trata de un artefacto de investigación reproducible (80 000 pasos, semilla 43, checkpoints cada 10 000 pasos) para estudiar escalado de datos y sim2real en una tarea concreta, no de un modelo de propósito general. El repositorio ocupa 0,4 GB y no declara licencia, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; chunk de acción de 30 pasos) |
| Tipos de cuantizacion | no disponible (pesos `model.pt` en punto flotante; no se documenta cuantización) |
| Idiomas soportados | no aplica (modelo de robótica, sin entrada/salida de texto) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, incluye pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es un transformer de chunking de acciones: predice una secuencia de 30 acciones futuras a partir de observaciones (imágenes de cámara de cabeza y muñeca derecha a 192 x 336 píxeles, más estado articular) y las ejecuta de forma recedente. El entrenamiento usó normalización media/desviación típica, optimizador AdamW con tasa de aprendizaje 5e-5 y tamaño de lote 32, durante 80 000 pasos con semilla 43, guardando un checkpoint cada 10 000 pasos. Todo el entrenamiento se ejecutó en una única NVIDIA B200.

El dato de entrenamiento es `posco_r2s_v7_d0ngt_m45_square_joint27`, de la escalera de datos POSCO v7: la variante D0NGT toma D0NG y escala el tiempo de cada fase según el layout sin modificar la trayectoria espacial, sobre los 45 layouts que conservaron los siete conjuntos de la escalera. El entorno es un modelo real2sim de MuJoCo con la pantalla derecha como pared de colisión y un saggar de 400 g. La acción es un vector `joint27` (7 del brazo derecho + 20 de la mano derecha) expresado como objetivos articulares absolutos. El script de entrenamiento citado es `posco_act_task_train.py`.

## Capacidades

- Política de manipulación de una sola tarea: colocar un saggar cuadrado con brazo y mano derechos sobre la bandeja derecha.
- Entrada multimodal: dos vistas de cámara (cabeza y muñeca derecha) más estado articular de 27 grados de libertad.
- Salida de acciones en chunk de 30 pasos con objetivos articulares absolutos.
- Control de brazo derecho (7 DoF) y mano derecha (20 DoF) de forma conjunta.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no procesa texto.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Evaluación de sim2real en manipulación: el checkpoint sirve para medir la brecha entre la política entrenada en MuJoCo (con la pantalla como muro de colisión) y su ejecución en el robot real con el mismo `joint27`.
- Estudio de escalado de datos (data ladder): al estar etiquetado como `s43-80k` dentro de la escalera POSCO v7, permite comparar curvas de éxito frente a otros tamaños de dataset y otras semillas.
- Reproducción de experimentos de ACT con LeRobot: el `model.pt` incluye pesos y estadísticas de normalización, de modo que se puede cargar directamente en LeRobot 0.4.4 para repetir la inferencia.
- Análisis de checkpoints intermedios: los checkpoints cada 10 000 pasos permiten estudiar sobreajuste, estabilidad y degradación de la política a lo largo del entrenamiento.
- Validación de modelos de colisión y parámetros físicos: útil para comprobar si el saggar de 400 g y la pared de la pantalla derecha reproducen fielmente el comportamiento observado en el robot.
- Generación de datos sintéticos de imitación: la política puede rodar en el simulador para producir trayectorias adicionales o detectar layouts problemáticos antes de probar en hardware.
- Referencia para ingeniería de control articular: el formato de acción absoluta en 27 articulaciones sirve como plantilla para integrar el modelo en un bucle de control de bajo nivel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 0,4 GB, lo que sugiere que la inferencia cabe holgadamente en GPU de consumo, aunque el tamaño exacto de los pesos no se documenta.
- GPU de entrenamiento: una NVIDIA B200 para 80 000 pasos con lote 32 e imágenes de 192 x 336.
- GPU recomendadas para inferencia: no disponible; por el tamaño del artefacto, cualquier GPU con varios GB de VRAM debería ser suficiente.
- Cabe en GPU de consumo: probablemente sí, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: carga mediante LeRobot 0.4.4 (formato `model.pt`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros checkpoints de la escalera POSCO v7 ni de políticas ACT comparables con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explícita no hay autorización clara para uso comercial ni redistribución; conviene contactar con el autor antes de cualquier uso fuera de investigación.
- Ámbito extremadamente estrecho: una única tarea, un único objeto (saggar de 400 g) y una única configuración de brazo y mano derechos; no generaliza a otras tareas ni objetos.
- Dependencia del simulador: las observaciones son renders de MuJoCo con un modelo real2sim concreto; el rendimiento en el robot real no está documentado en la información disponible.
- Sin métricas publicadas: no hay tasas de éxito, curvas de aprendizaje ni comparaciones con baselines, por lo que no se puede evaluar su calidad objetivamente.
- Riesgo de sobreajuste a los 45 layouts de entrenamiento: la variante D0NGT escala tiempos por layout sin cambiar la trayectoria, lo que reduce la diversidad espacial del dataset.
- Sin soporte de texto ni de herramientas: no debe emplearse como modelo de lenguaje ni integrarse en pipelines que esperen entrada textual.
- Fecha de creación del repositorio (2026-12-20) y ausencia de descargas y likes: artefacto reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0ngt-m45-square-joint27-s43-80k
- LeRobot (framework citado en la model card): no se proporciona enlace en la información disponible.
- Script de entrenamiento `posco_act_task_train.py`: mencionado en la model card, sin enlace disponible.
- Dataset `posco_r2s_v7_d0ngt_m45_square_joint27`: mencionado en la model card, sin enlace disponible.
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
