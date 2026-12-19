# learner1119/act-posco-r2s-v7-d5-m45-square-joint27-s43-80k

## Resumen

`act-posco-r2s-v7-d5-m45-square-joint27-s43-80k` es una política robótica de una sola tarea entrenada con el algoritmo ACT (Action Chunking Transformer) sobre la librería LeRobot 0.4.4. El autor, identificado en Hugging Face como `learner1119`, la entrena para una tarea concreta de manipulación: trasladar una "square saggar" (bandeja cuadrada de 400 g) con el brazo y la mano derechos hasta una bandeja situada a la derecha, en un entorno simulado con MuJoCo.

El modelo forma parte de una escalera de datos denominada POSCO v7 (conjunto `posco_r2s_v7_d5_m45_square_joint27`), donde el nivel D5 añade al nivel D4 excursiones de hasta 0,075 rad con etiquetas que retornan a la trayectoria de la demostración (estilo DART), excluyendo perturbaciones en los 0,5 s previos al cierre y apertura de la pinza. Se entrenó durante 80.000 pasos con semilla 43 en una NVIDIA B200, y el repositorio ocupa 0,2 GB.

Su relevancia es acotada pero representativa: es un ejemplo de política visuomotora "real2sim" de muy bajo coste computacional (dos cámaras renderizadas, 27 articulaciones, imágenes de 192 x 336) que sirve como referencia para pipelines de imitación con LeRobot y para estudiar el efecto de la ampliación de datos mediante perturbaciones etiquetadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de imitación por chunk; chunk size = 30 pasos de acción) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (checkpoint-<step>/model.pt con pesos y estadísticas) |
| Entradas | 2 cámaras: head + right wrist (render MuJoCo), imágenes 192 x 336 |
| Espacio de estado/acción | joint27 = brazo derecho 7 + mano derecha 20, objetivos articulares absolutos |
| Normalización | media/desviación estándar |
| Entrenamiento | AdamW, lr 5e-5, batch 32, 80.000 pasos, semilla 43, 1x NVIDIA B200 |
| Checkpoints | cada 10.000 pasos |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder para imitación visuomotora que predice un "chunk" de acciones futuras (aquí 30 pasos) a partir de observaciones de imagen y del estado articular. En esta configuración, el estado y la acción son objetivos articulares absolutos de 27 grados de libertad (7 del brazo derecho y 20 de la mano derecha), con normalización por media y desviación estándar. Las observaciones visuales provienen de dos cámaras renderizadas en MuJoCo: una cámara de cabeza y otra en la muñeca derecha, con resolución de 192 x 336 píxeles.

El entrenamiento se realizó sobre el conjunto `posco_r2s_v7_d5_m45_square_joint27`, dentro de la escalera de datos POSCO v7. El nivel D5 parte de D4 y añade excursiones de hasta 0,075 rad con etiquetas que retornan a la trayectoria de la demostración (enfoque tipo DART), sin aplicar perturbaciones en la ventana de 0,5 s alrededor de las acciones de cierre y apertura. El dataset incluye 45 layouts reales que las siete configuraciones de la escalera conservaron. El entorno simulado es un modelo real2sim de MuJoCo con la pantalla derecha como muro de colisión y una bandeja de 400 g. Se ejecutaron 80.000 pasos de optimización con AdamW (lr 5e-5, batch 32), guardando un checkpoint cada 10.000 pasos, con semilla 43, en una única NVIDIA B200. No se documentan fases de RLHF, DPO ni ajuste por refuerzo.

## Capacidades

- Generación de acciones de manipulación para una única tarea: mover la bandeja cuadrada con el brazo y la mano derechos a la bandeja derecha.
- Predicción de chunks de acción de 30 pasos con objetivos articulares absolutos (joint27).
- Política visuomotora bimodal: combina cámara de cabeza y cámara de muñeca derecha.
- Operación en bucle cerrado sobre observaciones renderizadas en MuJoCo (real2sim).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de pensamiento, visión genérica, audio ni generación de texto.

## Casos de uso

- Investigación en imitación visuomotora con LeRobot: el modelo sirve como referencia reproducible (semilla 43, 80.000 pasos) para comparar variantes del algoritmo ACT y del pipeline de entrenamiento.
- Estudio del efecto de la ampliación de datos con perturbaciones etiquetadas: al pertenecer al nivel D5 de la escalera POSCO v7, permite aislar la contribución de las excursiones de 0,075 rad frente a los niveles D1-D4.
- Validación de transferencia real2sim: el uso de un modelo MuJoCo con la pantalla derecha como muro de colisión y una bandeja de 400 g permite evaluar la robustez frente a colisiones antes de trasladar la política a hardware físico.
- Benchmark interno de políticas de manipulación con 27 grados de libertad (brazo de 7 + mano de 20), útil para fijar una línea base de una sola tarea.
- Prototipado de control de manos articuladas de 20 DoF: el espacio de acción conjunto brazo-mano permite probar estrategias de agarre y liberación sobre la bandeja.
- Docencia y demostraciones de ACT: el checkpoint es lo bastante pequeño (repositorio de 0,2 GB) para ejecutarse en un portátil con GPU modesta y mostrar el ciclo completo observación-render-acción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 0,2 GB, por lo que un único checkpoint cabe holgadamente en cualquier GPU con 4 GB o más.
- GPU recomendadas para entrenamiento: NVIDIA B200 (configuración usada por el autor); para inferencia basta una GPU consumer.
- Cabe en GPU consumer: sí, previsiblemente en cualquier RTX con 4 GB o más de VRAM, dado el tamaño del checkpoint y las imágenes de 192 x 336.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt` con pesos y estadísticas); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d5-m45-square-joint27-s43-80k | ACT, una tarea, joint27 | no disponible | chunk de 30 pasos | no disponible | Hugging Face (0 descargas, 0 likes) |
| Otros checkpoints de la escalera POSCO v7 (D1-D4) | ACT, misma tarea | no disponible | chunk de 30 pasos | no disponible | no verificada en la información disponible |
| Políticas ACT genéricas de LeRobot | ACT, tareas diversas | no disponible | chunk configurable | según repositorio | ecosistema LeRobot |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas de manipulación ni a otros objetos distintos de la bandeja cuadrada.
- Entrenado íntegramente en simulación (MuJoCo real2sim); el rendimiento en hardware físico no está documentado y puede degradarse por la brecha sim-a-real.
- Depende de dos cámaras renderizadas (cabeza y muñeca derecha) con resolución fija de 192 x 336; cambios de cámara o de resolución invalidan la política.
- El espacio de acción está fijado a 27 articulaciones (brazo derecho 7 + mano derecha 20); no controla el brazo izquierdo.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de acciones fuera de distribución ante perturbaciones mayores de 0,075 rad o layouts no vistos.
- Repositorio con 0 descargas y 0 likes: no hay evidencia comunitaria de validación ni de reproducibilidad independiente.
- No se documentan métricas de éxito (success rate) ni curvas de entrenamiento en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d5-m45-square-joint27-s43-80k
- LeRobot 0.4.4 (librería utilizada): no se proporciona enlace en la información disponible
- Script de entrenamiento `posco_act_task_train.py`: mencionado en la model card, sin enlace disponible
- Paper de ACT (Action Chunking Transformer): no se proporciona enlace en la información disponible
