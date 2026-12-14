# khanhnd61/pop-so101

## Resumen

PoP (Pointer Policy) es una política de imitación para robótica manipulativa que se condiciona mediante *referentes*: un punto 2D sobre el objeto, un punto 2D sobre el destino y un pequeño código de habilidad, en lugar de una instrucción en lenguaje natural. El repositorio `khanhnd61/pop-so101` publica el checkpoint de preentrenamiento (datos comunitarios SO-100, sin condicionamiento) y los checkpoints de un experimento comparativo en robot real sobre cuatro tareas con el brazo SO-101, frente a una política condicionada por frase con la misma red, inicialización, datos y pasos.

El modelo se apoya en un tronco visual `facebook/dinov2-small` afinado y se distribuye en formato PyTorch (`.pt`), con un tamaño de repositorio de 2,0 GB. La licencia es Apache 2.0. No es un modelo de lenguaje: no tiene ventana de contexto textual ni soporte multilingüe; su "entrada" son imágenes de cámara más coordenadas de puntos y un código de skill.

Su relevancia es metodológica: documenta de forma transparente que el preentrenamiento no mejora el error de imitación frente a entrenar solo desde el tronco DINOv2, y que la condicionación por puntos iguala o supera ligeramente a la condicionación por frase en pérdida L1 de validación. Ningún checkpoint se ha ejecutado todavía en el robot, por lo que no hay tasas de éxito de tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de imitación sobre tronco visual DINOv2-small (transformer ViT) con cabeza de predicción de acciones; no disponible el detalle exacto de la cabeza |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es modelo de lenguaje); horizonte de acción de 16 pasos (chunks de acción normalizados) |
| Tipos de cuantizacion | no disponible (checkpoints en punto flotante PyTorch `.pt`) |
| Idiomas soportados | no disponible (sin entrada de texto; condicionamiento por puntos 2D y código de skill) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (`step_020000.pt`, `step_040000.pt`), más `config.json` y `train.log` |

## Arquitectura y entrenamiento

La política toma como entrada una vista fija de cámara (`front`) y una cámara de muñeca (`wrist`), ambas a 640 × 480, y se condiciona con referentes: un punto 2D sobre el objeto, un punto 2D sobre el destino y un código de skill. El tronco visual es `facebook/dinov2-small`, afinado desde ese checkpoint. La salida es un chunk de 16 pasos de acción normalizados; la pérdida reportada es L1 sobre esos chunks.

El preentrenamiento usa datos comunitarios SO-100 sin condicionamiento. El ajuste fino se realizó sobre cuatro tareas SO-101 grabadas por `tmhoanggg` (doblar toalla, cajón, apilar vasos y empujar), con 293 episodios de entrenamiento, de los cuales 287 tienen etiquetas de referente. Se comparan varias configuraciones: PoP con preentrenamiento (semillas 0 y 1), PoP sin preentrenamiento (solo tronco DINOv2), y una línea base condicionada por frase con y sin preentrenamiento, entrenada con los fotogramas etiquetados o con todos los episodios. Cada ejecución guarda checkpoints en los pasos 20k y 40k; no se seleccionó checkpoint por pérdida de validación.

## Capacidades

- Predicción de acciones robóticas en chunks de 16 pasos para un brazo SO-101 (seguidor) mediante LeRobot 0.7.0.
- Condicionamiento por referentes visuales: punto 2D del objeto, punto 2D del destino y código de skill, sin instrucción en lenguaje natural.
- Política alternativa condicionada por frase incluida en el repositorio como línea base (`261121-so101-sent-*`).
- Percepción visual con dos cámaras: vista fija (`front`) y de muñeca (`wrist`).
- Ejecución de roll-out mediante script independiente `code/scripts/rollout.py` con interfaz de ventana para seleccionar puntos sobre la imagen en vivo.
- No soporta tool calling, agentes, razonamiento multi-paso textual ni capacidades multilingües.

## Casos de uso

- Manipulación de objetos en mesa con SO-101: el modelo ejecuta tareas de pick-and-place (apilar vasos, empujar, abrir cajón, doblar toalla) a partir de dos puntos clicados sobre la imagen y un código de skill, adecuado porque el condicionamiento por puntos evita depender de instrucciones textuales ambiguas.
- Investigación en imitación visual: sirve como referencia reproducible para comparar condicionamiento por puntos frente a condicionamiento por frase con idéntica red, inicialización y presupuesto de entrenamiento.
- Evaluación de preentrenamiento en robótica: el repositorio incluye la ablación con y sin preentrenamiento (solo tronco DINOv2), útil para estudiar si el preentrenamiento aporta en políticas visuomotoras de pocos datos.
- Prototipado con LeRobot: el script `rollout.py` permite probar checkpoints en un SO-101 real con calibración estándar de LeRobot (`lerobot-calibrate`), útil en laboratorios con ese hardware.
- Selección interactiva de objetivos: la ventana en vivo permite colocar un objeto en su destino, clicar y devolverlo, lo que facilita definir referentes sin anotación offline.
- Reproducción de experimentos: los checkpoints en los pasos 20k y 40k más `train.log` y `config.json` permiten reproducir curvas de validación y comparar semillas.
- Despliegue en CPU para pruebas: una llamada a la política tarda 0,15 s en un i5-12400F de 6 núcleos, suficiente para validación offline sin GPU.

## Benchmarks y rendimiento

Los datos publicados son errores L1 de validación (EMA) sobre chunks de acción normalizados de 16 pasos, medidos en 20 demostraciones retenidas (5 por tarea). Es un error de imitación, no una tasa de éxito en robot.

| Run | Modelo | Inicialización | Fotogramas | Semilla | Val L1 paso 40k | drawer | towel | push | cups | Mejor Val L1 (paso) |
|---|---|---|---|---|---|---|---|---|---|---|
| `261121-so101-pop-s0` | PoP | preentrenamiento | etiquetados | 0 | 0.298 | 0.354 | 0.281 | 0.414 | 0.205 | 0.278 (4k) |
| `261121-so101-pop-s1` | PoP | preentrenamiento | etiquetados | 1 | 0.292 | 0.349 | 0.272 | 0.390 | 0.206 | 0.276 (6k) |
| `261121-so101-pop-scratch-s0` | PoP sin preentrenamiento | solo tronco DINOv2 | etiquetados | 0 | 0.284 | 0.310 | 0.289 | 0.423 | 0.198 | 0.271 (4k) |
| `261121-so101-sent-lab-s0` | Línea base por frase | preentrenamiento | etiquetados | 0 | 0.292 | 0.335 | 0.288 | 0.406 | 0.205 | 0.277 (4k) |
| `261121-so101-sent-lab-s1` | Línea base por frase | preentrenamiento | etiquetados | 1 | 0.294 | 0.328 | 0.301 | 0.414 | 0.208 | 0.277 (6k) |
| `261121-so101-sent-s0` | Línea base por frase | preentrenamiento | todos | 0 | 0.294 | 0.341 | 0.286 | 0.409 | 0.205 | 0.276 (4k) |
| `261121-so101-sent-s1` | Línea base por frase | preentrenamiento | todos | 1 | 0.298 | 0.337 | 0.283 | 0.419 | 0.217 | 0.277 (4k) |

Observaciones: "etiquetados" corresponde a los 287 de 293 episodios de entrenamiento con etiquetas de referente; "todos" usa los 293 episodios. La mejor pérdida de validación se alcanza en los pasos 4k–6k, muy por debajo del paso 40k que se distribuye como checkpoint final, lo que sugiere sobreajuste posterior.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tronco es DINOv2-small y el repositorio ocupa 2,0 GB, por lo que la inferencia cabe holgadamente en GPU de consumo.
- GPU recomendadas: el autor reporta 0,03 s por llamada a la política en una RTX 3090 (mediana de 20 mediciones); no se publican recomendaciones adicionales.
- CPU: 0,15 s por llamada en un i5-12400F de 6 núcleos; el script admite `--device cpu`.
- Cabe en GPU de consumo: sí, por el tamaño del tronco y la latencia medida en RTX 3090; no se publican mediciones en tarjetas de gama inferior.
- Opciones de despliegue: script `code/scripts/rollout.py` con LeRobot 0.7.0 (`lerobot[feetech]`), Python 3.12, OpenCV con soporte GUI (`opencv-python<4.14`) o `--no-window` en SSH sin display. No es una política `lerobot-rollout` estándar porque requiere puntos sobre la imagen en lugar de una cadena de tarea.
- Latencia y throughput: 0,03 s por llamada en RTX 3090 y 0,15 s en CPU; no se publica throughput.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros modelos en la información disponible. La única comparación interna es frente a la línea base condicionada por frase del mismo repositorio, con idéntica red, inicialización, datos y pasos.

| Modelo | Condicionamiento | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PoP (`pop-so101`) | Puntos 2D + código de skill | no disponible | no aplica (chunks de 16 pasos) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Línea base por frase (`sent-*`) | Frase de tarea | no disponible | no aplica (chunks de 16 pasos) | Apache 2.0 | Incluida en el mismo repositorio |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ningún checkpoint se ha ejecutado en el robot: las cifras son error de imitación (L1 de validación), no tasas de éxito de tarea.
- El mejor error de validación se obtiene en los pasos 4k–6k (0,271–0,278), mientras que el checkpoint distribuido es el de 40k (0,284–0,298); no se seleccionó checkpoint por validación.
- El preentrenamiento no mejora el error de validación frente a entrenar solo desde el tronco DINOv2 (0,284 sin preentrenamiento frente a 0,292–0,298 con preentrenamiento).
- Dependencia estricta del montaje: un SO-101, cámara fija a unos 40 cm detrás y 60 cm por encima de la base del robot, cámara de muñeca, ambas a 640 × 480, y los objetos de las grabaciones `tmhoanggg`. Otro montaje requiere demostraciones propias, ajuste de cámaras y reentrenamiento.
- La calibración de las articulaciones debe coincidir con la del brazo de grabación (lectura en grados, `use_degrees=True`); un cero distinto desplaza todas las articulaciones que ve la política.
- Los puntos deben clicarse donde estaba el punto medio entre las pinzas al cerrar (objeto) o al abrir (destino), no en el centro del objeto.
- No se publican sesgos, tasas de alucinación ni evaluación multilingüe porque el modelo no procesa texto.
- Licencia Apache 2.0: permite uso comercial, pero la validez fuera del montaje de entrenamiento no está demostrada.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia externa de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/khanhnd61/pop-so101
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset comunitario: https://huggingface.co/datasets/HuggingFaceVLA/community_dataset_v2
- Dataset doblar toalla: https://huggingface.co/datasets/tmhoanggg/so101-fold-towel
- Dataset cajón: https://huggingface.co/datasets/tmhoanggg/so101-drawer-v3
- Dataset apilar vasos: https://huggingface.co/datasets/tmhoanggg/so101-stack-cup-v4
- Dataset empujar: https://huggingface.co/datasets/tmhoanggg/so101-push
- LeRobot (dependencia de despliegue): https://github.com/huggingface/lerobot
