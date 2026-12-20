# learner1119/dp-posco-r2s-v7-d5-m45-square-joint27-100k

## Resumen

`dp-posco-r2s-v7-d5-m45-square-joint27-100k` es un checkpoint de política de imitación basada en Diffusion Policy, entrenado por el usuario `learner1119` y publicado en Hugging Face. No es un modelo de lenguaje: es una política robótica de una sola tarea ("one-task policy") que controla un brazo robótico de 7 articulaciones y una mano de 20 articulaciones (espacio conjunto `joint27`) para manipular una "saggar" cuadrada de 400 g y colocarla sobre la bandeja derecha.

El modelo forma parte de la "POSCO v7 data ladder" y se entrenó con el conjunto `posco_r2s_v7_d5_m45_square_joint27`, que combina 45 disposiciones reales con excursiones sintéticas de hasta 0,075 rad etiquetadas con retorno a la trayectoria de demostración (estilo DART). Utiliza un modelo real2sim en MuJoCo con la pantalla derecha como muro de colisión y observaciones de cámara de cabeza y muñeca derecha renderizadas en MuJoCo.

Su relevancia es acotada: se trata de un artefacto de investigación con 0 descargas y 0 likes, sin licencia ni idiomas declarados, orientado a reproducir un pipeline de entrenamiento de políticas de difusión con aumento de datos. El repositorio ocupa 1,1 GB y contiene pesos en formato `model.pt` (PyTorch), no safetensors ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot 0.4.4) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte de predicción de 32 pasos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (política robótica, no modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, pesos + estadísticas) |
| Observaciones | 2 cámaras (cabeza + muñeca derecha), 192 x 336 píxeles |
| Espacio de estado/acción | `joint27` = brazo derecho 7 + mano derecha 20, objetivos articulares absolutos |
| Escalado de estado/acción | [-1, 1] |
| Entrenamiento | AdamW, lr 1e-4, scheduler coseno, batch 32, semilla 42 |
| Pasos de entrenamiento | 100.000 (checkpoint cada 50.000) |
| Hardware de entrenamiento | 1 x NVIDIA B200 |

## Arquitectura y entrenamiento

El modelo es una Diffusion Policy implementada sobre LeRobot 0.4.4. Genera trayectorias de acción mediante un proceso de difusión condicionado por dos observaciones visuales (cámara de cabeza y cámara de muñeca derecha) y por el estado articular actual. El horizonte de predicción es de 32 pasos y las acciones son objetivos articulares absolutos en el espacio `joint27`, normalizados a [-1, 1]. Las imágenes de entrada tienen resolución 192 x 336 píxeles.

El entrenamiento se realizó durante 100.000 pasos con AdamW (learning rate 1e-4, scheduler coseno, batch 32, semilla 42) sobre una única NVIDIA B200, guardando checkpoints cada 50.000 pasos. El conjunto de datos `posco_r2s_v7_d5_m45_square_joint27` corresponde al nivel D5 de la "data ladder" de POSCO v7: parte de D4 y añade excursiones de hasta 0,075 rad (ninguna dentro de los 0,5 s previos a las fases de cierre y apertura) con una etiqueta que devuelve la trayectoria a la demostración, en estilo DART. Cubre 45 disposiciones reales (las 45 que conservaron los siete conjuntos de la ladder). La simulación real2sim en MuJoCo modela la pantalla derecha como muro de colisión y una saggar de 400 g.

## Capacidades

- Control de una única tarea: llevar una saggar cuadrada de 400 g a la bandeja derecha con brazo y mano derechos.
- Generación de trayectorias de acción por difusión condicionadas por imágenes (cabeza y muñeca derecha) y estado articular.
- Salida en espacio de 27 articulaciones (7 del brazo + 20 de la mano) como objetivos articulares absolutos.
- Robustez ante desviaciones de trayectoria gracias al aumento de datos con excursiones etiquetadas estilo DART.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Reproducción de experimentos de Diffusion Policy: sirve como referencia para validar el pipeline de entrenamiento de LeRobot 0.4.4 con el dataset POSCO v7 y comparar curvas de pérdida entre checkpoints de 50.000 y 100.000 pasos.
- Evaluación de aumento de datos DART: permite medir el efecto de las excursiones de hasta 0,075 rad sobre la tasa de éxito en la tarea de colocación de la saggar en simulación MuJoCo.
- Simulación real2sim en MuJoCo: el checkpoint se puede cargar en el entorno con la pantalla derecha como muro de colisión y la saggar de 400 g para estudiar transferencia sim-a-sim antes de probar en hardware.
- Estudio de escalado de datos ("data ladder"): al pertenecer al nivel D5, se puede comparar con los niveles D1-D4 para analizar cómo escala el rendimiento con el número de disposiciones reales (45 en este nivel).
- Benchmark de políticas de manipulación bimanual/una mano: útil como línea base en experimentos académicos sobre control de mano de 20 articulaciones con objetivos articulares absolutos.
- Depuración de pipelines de inferencia con observaciones duales: permite validar la sincronización de las cámaras de cabeza y muñeca y el preprocesado a 192 x 336 píxeles en LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,1 GB, por lo que el checkpoint completo cabe con holgura en GPUs de consumo, aunque el requisito real depende del tamaño del modelo de difusión y de las dos cámaras de entrada.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una NVIDIA B200, pero la inferencia de una Diffusion Policy de este tamaño es viable en GPUs muy inferiores.
- Cabe en GPU de consumo: previsiblemente sí (el tamaño del repo es de 1,1 GB), aunque no se especifican modelos concretos.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt` con pesos y estadísticas); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la información recibida; como referencia de categoría, otras políticas de difusión de LeRobot o Diffusion Policy de otros autores serían los comparables naturales, pero no se dispone de sus especificaciones para esta ficha.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas, objetos ni configuraciones de cámara distintas de las descritas.
- Sin licencia declarada: no se especifican términos de uso comercial; debe tratarse como uso exclusivamente de investigación hasta que el autor aclare la licencia.
- Sin idiomas ni pipeline declarados: no es un modelo de lenguaje ni de visión general; no debe evaluarse con métricas de NLP.
- Dependencia fuerte del entorno de simulación: las observaciones son renders de MuJoCo y el modelo real2sim incluye supuestos (pantalla derecha como muro, saggar de 400 g) que pueden no transferir a hardware real.
- Sin métricas publicadas: no hay tasas de éxito, benchmarks ni curvas de evaluación, por lo que no es posible verificar su rendimiento.
- Artefacto con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa.
- Restricciones de contexto: el horizonte de predicción es de 32 pasos; planificaciones más largas requieren re-planificación iterativa.
- Riesgo de sobreajuste a las 45 disposiciones reales del conjunto D5, mitigado parcialmente por el aumento de datos DART.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-r2s-v7-d5-m45-square-joint27-100k
- LeRobot (framework): https://github.com/huggingface/lerobot
- MuJoCo (simulador): https://github.com/google-deepmind/mujoco
