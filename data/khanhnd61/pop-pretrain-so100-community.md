# khanhnd61/pop-pretrain-so100-community

## Resumen

PoP (Pointer Policy) es una política de imitación para brazos robóticos de bajo coste SO-100 y SO-101, desarrollada por el usuario khanhnd61 y publicada en Hugging Face. A diferencia de las políticas condicionadas por lenguaje, PoP recibe la instrucción como referentes espaciales: un punto 2D sobre el objeto, otro punto 2D sobre el destino y un pequeño código de habilidad. El repositorio contiene un checkpoint de preentrenamiento sobre datos comunitarios de SO-100 sin condicionamiento, junto con los checkpoints de una comparativa en robot real sobre cuatro tareas de SO-101 frente a una política baseline condicionada por frases.

El modelo se construye sobre el tronco de visión `facebook/dinov2-small` y se entrenó con LeRobot 0.7.0 sobre datasets de `tmhoanggg` y `HuggingFaceVLA/community_dataset_v2`. El repositorio ocupa 2,0 GB y se distribuye bajo licencia Apache 2.0. Es relevante porque propone una interfaz de condicionamiento más precisa y ligera que el lenguaje natural para tareas de manipulación robótica de precisión, y porque publica la comparativa completa con la baseline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de imitación basada en tronco DINOv2-small con condicionamiento por referentes (puntos 2D y código de habilidad) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones de imagen y estado articular) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin salida textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) |
| Tamano del repositorio | 2,0 GB |
| Modelo base | `facebook/dinov2-small` |
| Libreria | PyTorch / LeRobot 0.7.0 |
| Pipeline | robotics |

## Arquitectura y entrenamiento

PoP es una política de imitación que combina un tronco de visión DINOv2-small con un cabezal de acción que predice chunks de 16 pasos de acciones normalizadas. La condición de tarea no es texto sino referentes: un punto 2D sobre el objeto a manipular, un punto 2D sobre el destino y un código de habilidad. En el entrenamiento, cada punto corresponde a la posición del punto medio entre los dedos del gripper en el momento de cerrar (objeto) o abrir (destino).

El preentrenamiento se realizó sobre datos comunitarios de SO-100 sin condicionamiento. El ajuste fino se hizo sobre cuatro tareas de SO-101 grabadas por `tmhoanggg` (plegar toalla, abrir cajón, apilar vasos y empujar), con 293 episodios de entrenamiento, de los cuales 287 tienen etiquetas de referentes. La comparativa incluye dos semillas por configuración y una baseline condicionada por frases con la misma red, inicialización, datos y pasos. Se reporta error L1 de validación sobre 20 demostraciones retenidas (5 por tarea), no tasa de éxito en robot.

## Capacidades

- Generación de acciones de manipulación robótica en chunks de 16 pasos a partir de observaciones de cámara fija y de muñeca.
- Condicionamiento por referentes espaciales (puntos 2D sobre objeto y destino) y código de habilidad, sin lenguaje natural.
- Ejecución de cuatro tareas concretas en SO-101: plegar toalla, abrir cajón, apilar vasos y empujar.
- Integración con LeRobot 0.7.0 mediante el script `scripts/rollout.py` y el robot `SO101Follower`.
- Soporte de cámaras OpenCV a 640 × 480 (vista fija `front` y vista de muñeca `wrist`).
- Ejecución en CPU (0,15 s por llamada en i5-12400F) y en GPU (0,03 s en RTX 3090).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Manipulación robótica de precisión en laboratorio: el modelo permite indicar exactamente dónde agarrar y dónde depositar mediante clics sobre la imagen en vivo, lo que resulta adecuado para tareas donde el lenguaje natural es ambiguo.
- Plegado de toallas con SO-101: el checkpoint `261121-so101-pop-s0` ejecuta la tarea `towel` con un error L1 de validación de 0,281, y el script de rollout permite repetir trials con los mismos puntos mediante `--points`.
- Apertura de cajones: la tarea `drawer` se ejecuta con el checkpoint entrenado, con error L1 de 0,354 en la semilla 0.
- Apilado de vasos: la tarea `cups` obtiene el menor error L1 del conjunto (0,205 en la semilla 0), lo que la convierte en el caso más favorable para validar el pipeline completo.
- Empuje de objetos: la tarea `push` se ejecuta con error L1 de 0,414, útil para estudiar los límites de la política en tareas de contacto.
- Investigación comparativa de interfaces de condicionamiento: el repositorio incluye la baseline condicionada por frases con la misma red e inicialización, lo que permite reproducir la comparativa PoP frente a lenguaje en igualdad de condiciones.
- Reentrenamiento en otro montaje: el repositorio documenta que otro rig necesita sus propias demostraciones, ajuste de cámaras y fine-tuning, lo que sirve como plantilla para adaptar la política a nuevos brazos.

## Benchmarks y rendimiento

Error L1 de los pesos EMA sobre chunks de acción normalizados de 16 pasos, evaluado en 20 demostraciones retenidas (5 por tarea). Es un error de imitación, no una tasa de éxito en robot.

| Run | Modelo | Inicialización | Frames | Semilla | Val L1 paso 40k | drawer | towel | push | cups | Mejor Val L1 (paso) |
|---|---|---|---|---|---|---|---|---|---|---|
| `261121-so101-pop-s0` | PoP | preentrenamiento | labelled | 0 | 0,298 | 0,354 | 0,281 | 0,414 | 0,205 | 0,278 (4k) |
| `261121-so101-pop-s1` | PoP | preentrenamiento | labelled | 1 | 0,292 | 0,349 | 0,272 | 0,390 | 0,206 | 0,276 (6k) |
| `261121-so101-pop-scratch-s0` | PoP sin preentrenamiento | solo tronco DINOv2 | labelled | 0 | 0,284 | 0,310 | 0,289 | 0,423 | 0,198 | 0,271 (4k) |
| `261121-so101-sent-lab-s0` | Baseline frase | preentrenamiento | labelled | 0 | 0,292 | 0,335 | 0,288 | 0,406 | 0,205 | 0,277 (4k) |
| `261121-so101-sent-lab-s1` | Baseline frase | preentrenamiento | labelled | 1 | 0,294 | 0,328 | 0,301 | 0,414 | 0,208 | 0,277 (6k) |
| `261121-so101-sent-s0` | Baseline frase | preentrenamiento | all | 0 | 0,294 | 0,341 | 0,286 | 0,409 | 0,205 | 0,276 (4k) |
| `261121-so101-sent-s1` | Baseline frase | preentrenamiento | all | 1 | 0,298 | 0,337 | 0,283 | 0,419 | 0,217 | 0,277 (4k) |

Latencia medida: 0,15 s por llamada de política en CPU de 6 núcleos (i5-12400F) y 0,03 s en RTX 3090 (mediana de 20 mediciones).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,0 GB y el tronco es DINOv2-small, por lo que cabe en GPUs de consumo.
- GPU recomendadas: RTX 3090 (0,03 s por llamada de política, medido). No se han publicado mediciones para A100, H100 ni otras GPUs.
- Cabe en GPU de consumo: sí, el modelo se ejecuta en RTX 3090 y también en CPU.
- CPU: 0,15 s por llamada en i5-12400F de 6 núcleos, con opción `--device cpu`.
- Opciones de despliegue: script `scripts/rollout.py` con LeRobot 0.7.0 y robot `SO101Follower`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,15 s por llamada en CPU y 0,03 s en RTX 3090.
- Requisitos de entorno: Python 3.12, `lerobot[feetech]==0.7.0`, OpenCV con build GUI (`opencv-python<4.14`) para la ventana de selección de puntos; en SSH sin display usar `--no-window`.

## Comparativa con modelos similares

| Modelo | Condicionamiento | Tronco | Error L1 val (paso 40k) | Licencia |
|---|---|---|---|---|
| PoP (este modelo) | Puntos 2D y código de habilidad | DINOv2-small | 0,292–0,298 | Apache 2.0 |
| Baseline condicionada por frases | Frase en lenguaje natural | DINOv2-small | 0,292–0,298 | Apache 2.0 |
| PoP sin preentrenamiento | Puntos 2D y código de habilidad | DINOv2-small | 0,284 | Apache 2.0 |

La comparativa incluida en el repositorio muestra errores L1 muy próximos entre PoP y la baseline condicionada por frases, y un resultado ligeramente mejor para PoP sin preentrenamiento en la semilla 0. No se dispone de comparación con políticas de terceros en la información proporcionada.

## Limitaciones y advertencias

- Los checkpoints no se han ejecutado en robot real: los números publicados son error de imitación (L1), no tasa de éxito.
- El montaje esperado es muy específico: un SO-101, cámara fija `front` a unos 40 cm detrás y 60 cm por encima de la base, cámara de muñeca `wrist`, ambas a 640 × 480, y los objetos de las grabaciones de `tmhoanggg`. Otro rig requiere demostraciones propias, ajuste de cámaras y fine-tuning.
- La calibración de las articulaciones debe coincidir con la del brazo de grabación; un cero distinto desplaza todas las articulaciones que ve la política.
- Los puntos deben colocarse donde estaba el punto medio entre los dedos al cerrar o abrir el gripper, no en el centro del objeto.
- No se seleccionó checkpoint por pérdida de validación; se usa el paso 40k como final.
- El script de rollout es independiente y no es una política `lerobot-rollout`, porque esa orden espera políticas condicionadas por cadena de tarea.
- No hay datos sobre sesgos, alucinación o comportamiento fuera de las cuatro tareas entrenadas.
- La licencia Apache 2.0 permite uso comercial, pero la validez del modelo fuera del montaje documentado no está demostrada.
- Al desconectar, LeRobot desactiva el par del brazo; el repositorio indica sujetar el brazo antes de pulsar Enter.

## Enlaces

- Hugging Face: https://huggingface.co/khanhnd61/pop-pretrain-so100-community
- Repositorio de rollout (referenciado en la model card): `khanhnd61/pop-so101`
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Datasets citados: `HuggingFaceVLA/community_dataset_v2`, `tmhoanggg/so101-fold-towel`, `tmhoanggg/so101-drawer-v3`, `tmhoanggg/so101-stack-cup-v4`, `tmhoanggg/so101-push`
