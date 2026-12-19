# learner1119/act-posco-r2s-v7-d5-m45-square-joint27-s44-80k

## Resumen

`act-posco-r2s-v7-d5-m45-square-joint27-s44-80k` es un checkpoint de política robótica de una sola tarea entrenado con el algoritmo ACT (Action Chunking with Transformers, implementado en LeRobot 0.4.4) por el usuario `learner1119`. El modelo aprende una tarea concreta de manipulación: colocar un saggar cuadrado (una bandeja refractaria) con el brazo y la mano derechos sobre la bandeja derecha, dentro de un entorno simulado en MuJoCo que reproduce una celda real ("real2sim") con una pantalla derecha modelada como muro de colisión.

No es un modelo de lenguaje: es un policy de imitación que mapea observaciones (imágenes de cámara de cabeza y de muñeca derecha más estado articular) a objetivos articulares absolutos de 27 grados de libertad (7 del brazo derecho y 20 de la mano derecha). El checkpoint corresponde al paso 80.000 de un entrenamiento de 80.000 pasos con semilla 44, sobre el conjunto de datos `posco_r2s_v7_d5_m45_square_joint27`, que combina 45 disposiciones reales con excursiones sintéticas de hasta 0,075 rad etiquetadas para volver a la trayectoria de la demostración (estilo DART).

Su relevancia es acotada: se trata de un artefacto de investigación reproducible (tamaño de repo 1,4 GB, sin descargas ni likes, sin licencia declarada) útil para quien trabaje en aprendizaje por imitación con ACT, aumento de datos con etiquetas de retorno y transferencia real2sim, no como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) sobre LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; horizonte de chunk de 30 pasos) |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch; incluye pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT: un transformer que consume observaciones multimodales (imágenes de cámara de cabeza y de muñeca derecha, renderizadas en MuJoCo a 192 x 336 píxeles) junto con el estado articular y predice un chunk de 30 acciones futuras, expresadas como objetivos articulares absolutos sobre 27 grados de libertad (7 del brazo derecho y 20 de la mano derecha). La normalización de entradas y salidas es media/desviación típica.

El entrenamiento se realizó con AdamW a tasa de aprendizaje 5e-5, batch de 32, semilla 44 y 80.000 pasos, guardando un checkpoint cada 10.000 pasos, en una única NVIDIA B200. El conjunto de datos `posco_r2s_v7_d5_m45_square_joint27` parte de 45 disposiciones reales (las 45 que conservaron los siete conjuntos de la escalera de datos) y añade la variante D5: sobre D4 se incorporan excursiones de hasta 0,075 rad, ninguna dentro de los 0,5 s previos al cierre o apertura de la pinza, con etiquetas que devuelven la trayectoria a la demostración (enfoque tipo DART). El entorno MuJoCo modela el saggar con masa de 400 g y la pantalla derecha como muro de colisión.

## Capacidades

- Ejecución de una única tarea de manipulación: trasladar un saggar cuadrado con el brazo y la mano derechos hasta la bandeja derecha.
- Predicción de chunks de 30 acciones articulares absolutas (27 DoF) a partir de imágenes y estado.
- Fusión de dos vistas de cámara (cabeza y muñeca derecha) con estado propioceptivo.
- Generalización limitada a las 45 disposiciones de entrenamiento y a las excursiones sintéticas de hasta 0,075 rad.
- No soporta tool calling, ni razonamiento multi-paso, ni capacidades multilingües, ni modos de pensamiento, ni visión genérica fuera del pipeline de política.
- No es un modelo de propósito general: no genera texto, código ni respuestas conversacionales.

## Casos de uso

- Investigación en aprendizaje por imitación con ACT: usar el checkpoint como línea base reproducible (semilla 44, 80.000 pasos) para comparar variantes de arquitectura o de aumento de datos en la misma tarea del saggar.
- Evaluación de aumento de datos con etiquetas de retorno: medir el efecto de las excursiones D5 (hasta 0,075 rad, fuera de los 0,5 s previos al cierre/apertura) frente a D4 en la tasa de éxito de la tarea.
- Transferencia real2sim: el modelo se entrenó sobre renders de MuJoCo con la pantalla derecha como muro de colisión; sirve para estudiar la brecha sim-a-real antes de desplegar en el robot físico.
- Estudio de robustez a perturbaciones articulares: las excursiones sintéticas permiten analizar si la política recupera la trayectoria de la demostración tras desviaciones pequeñas.
- Integración en pipelines LeRobot: el checkpoint `model.pt` incluye pesos y estadísticas de normalización, por lo que puede cargarse directamente en LeRobot 0.4.4 para reproducción de experimentos.
- Análisis de planificación por chunks: el horizonte de 30 pasos permite estudiar latencia de control y frecuencia de replanificación en un lazo cerrado simulado.
- Docencia y formación en robótica: ejemplo completo de extremo a extremo (dataset, entrenamiento en B200, checkpoint y entorno MuJoCo) para ilustrar un flujo ACT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error articular ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,4 GB y contiene múltiples checkpoints (uno cada 10.000 pasos hasta 80.000), por lo que el peso de un checkpoint individual es sustancialmente menor que el total del repo; no se detalla el tamaño exacto por checkpoint.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia no se especifican requisitos, aunque el tamaño del modelo (ACT con dos cámaras a 192 x 336) es compatible con GPUs de gama media.
- GPU de consumo: no disponible; no hay datos publicados sobre si cabe en RTX 4090, 3090 u otras.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `model.pt` con pesos y estadísticas). No se han publicado versiones GGUF, ONNX ni TensorRT, ni integración con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otras políticas ACT comparables ni métricas que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explícita, no hay autorización clara para uso comercial ni redistribución; debe contactarse con el autor antes de cualquier uso fuera de investigación.
- Tarea única: la política solo cubre el traslado del saggar cuadrado con el brazo y la mano derechos a la bandeja derecha; no generaliza a otras tareas, objetos ni configuraciones.
- Dominio restringido: entrenada sobre renders de MuJoCo (real2sim) con 45 disposiciones; el rendimiento en el robot físico no está documentado.
- Dependencia de la simulación: el modelo asume la pantalla derecha como muro de colisión y un saggar de 400 g; cambios en la celda o en el objeto invalidan las condiciones de entrenamiento.
- Sin métricas publicadas: no hay tasas de éxito ni curvas de aprendizaje que permitan estimar fiabilidad en producción.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por terceros.
- Sin soporte multilingüe ni de texto: no debe evaluarse con criterios de modelos de lenguaje.
- Riesgo de sobreajuste a las 45 disposiciones: las excursiones sintéticas de hasta 0,075 rad acotan el régimen de perturbaciones cubierto.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d5-m45-square-joint27-s44-80k
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
