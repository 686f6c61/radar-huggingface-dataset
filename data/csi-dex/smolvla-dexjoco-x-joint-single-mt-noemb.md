# CSI-Dex/smolvla-dexjoco-x-joint-single-mt-noemb

## Resumen

SmolVLA DexJoCo-X single, joint, mt (no hand name) es un modelo de política visuolingüística para manipulación robótica diestra, desarrollado por CSI-Dex. Se trata de un fine-tune completo del modelo base `lerobot/smolvla_base` de Hugging Face LeRobot, orientado a controlar siete manos robóticas distintas (Allegro, Inspire, Leap, LinkerHand L20, Sharpa Wave, Wuji y XHand) mediante un espacio de acciones en el espacio de articulaciones (joint space) de 32 dimensiones por brazo.

El modelo se entrena sobre el conjunto de datos DexJoCo-X (training_v1), con 50 demostraciones por celda, cubriendo tres tareas (hammer_nail, pick_bucket y single_hand_hanoi) en las siete manos, lo que da un total de 21 celdas multitarea. La particularidad principal es que el prompt de instrucción no incluye el nombre de la mano: el prefijo `Embodiment: <hand>.` de las instrucciones públicas de DexJoCo-X se elimina mediante la función `clean()` de `training/dexjoco_prompt.py`, tanto en entrenamiento como en evaluación, de modo que la política debe inferir la morfología de la mano a partir de la observación visual.

Con 450 millones de parámetros y un tamaño de repositorio de 0,9 GB, es un modelo compacto pensado para investigación en manipulación diestra multitarea y para experimentación con transferencia entre morfologías. Su relevancia radica en la combinación de un VLM ligero con un experto de acciones, fine-tuneado de forma completa (VLM y experto de acciones) durante 30 000 pasos con batch global de 128 sobre una GPU B200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (VLM + experto de acciones), fine-tune completo del base `lerobot/smolvla_base` |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tareas | hammer_nail, pick_bucket, single_hand_hanoi |
| Manos soportadas | allegro, inspire, leap, linkerhand_l20, sharpa_wave, wuji, xhand |
| Espacio de acciones | joint space, 32-D por brazo (`single_right32`) |
| Pasos de entrenamiento | 30.000 (seed 42, batch global 128, 1x B200) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA, que combina un modelo de visión-lenguaje (VLM) compacto con un experto de acciones que genera comandos motores a partir de las representaciones del VLM y del estado del robot. El fine-tune es completo: se actualizan tanto el VLM como el experto de acciones (`FULLFT=1`), partiendo de `lerobot/smolvla_base`.

El entrenamiento se realizó sobre DexJoCo-X training_v1, con 50 demostraciones por celda y 21 celdas multitarea (3 tareas x 7 manos). Se ejecutaron 30 000 pasos con semilla 42 y batch global de 128 sobre una GPU B200. El checkpoint incluye `latent_stats.json` y `prompt.json` con la opción `strip_embodiment`, que documenta la eliminación del prefijo de morfología en los prompts. El código de entrenamiento está disponible en el repositorio `HyeonseokE/cross_dex`, con scripts copiados en `training/`.

La innovación principal es la eliminación del nombre de la mano del prompt, lo que obliga al modelo a condicionar la acción sobre la observación visual de la morfología en lugar de sobre una etiqueta textual. Esto facilita potencialmente la generalización entre manos y evita dependencias de etiquetado en tiempo de inferencia.

## Capacidades

- Generación de acciones de manipulación diestra en espacio de articulaciones (32-D por brazo).
- Control multitarea: una sola política cubre tres tareas (martilleo de clavo, recogida en cubo, torre de Hanoi con una mano).
- Transferencia entre morfologías: soporta siete manos robóticas distintas sin indicar el nombre de la mano en el prompt.
- Condicionamiento visuolingüístico: usa instrucciones en lenguaje natural (sin prefijo de morfología) junto con observaciones visuales.
- Inferencia de morfología a partir de la observación, al haberse eliminado la etiqueta textual de la mano.
- No se documentan capacidades de tool calling, agentes, visión general, audio ni modo de razonamiento explícito; el modelo está especializado en control robótico.

## Casos de uso

- Investigación en manipulación diestra multitarea: permite evaluar una única política sobre tres tareas y siete manos, reduciendo el coste de entrenar un modelo por morfología.
- Estudio de generalización entre morfologías: al eliminar el nombre de la mano del prompt, sirve para analizar hasta qué punto la política infiere la morfología desde la imagen.
- Benchmark de referencia para DexJoCo-X: útil como línea base reproducible (seed 42, 30k pasos) en comparaciones de métodos de imitación.
- Prototipado de control en espacio de articulaciones: el espacio `single_right32` facilita la integración con controladores que operan directamente sobre joints.
- Evaluación de fine-tune completo frente a adaptadores: al ser un full fine-tune, permite comparar con variantes LoRA o congeladas sobre el mismo dataset.
- Reproducción de experimentos: el checkpoint incluye `latent_stats.json` y `prompt.json`, lo que facilita replicar la inferencia con el mismo preprocesado de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 0,9 GB en safetensors (450 M parámetros en precisión de entrenamiento); en fp16/bf16 cabría en torno a 1 GB de pesos, más overhead de activaciones y del VLM.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia, cualquier GPU con al menos unos pocos GB de VRAM debería ser suficiente, aunque no se especifican requisitos oficiales.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 8 GB o más, dado el tamaño del checkpoint, aunque no se confirma en la información disponible.
- Opciones de despliegue: no se documentan explícitamente; al ser un modelo LeRobot/SmolVLA, se espera integración con el ecosistema LeRobot, pero no se confirma vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CSI-Dex/smolvla-dexjoco-x-joint-single-mt-noemb | 450 M | no disponible | 3 tareas x 7 manos | no disponible | Hugging Face |
| lerobot/smolvla_base (modelo base) | no disponible | no disponible | política general SmolVLA | no disponible | Hugging Face |
| Otros fine-tunes de SmolVLA | no disponible | no disponible | variable | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en control robótico diestro; no es un modelo de propósito general para texto, código o visión.
- Requiere replicar el preprocesado de prompts: hay que aplicar `clean()` para eliminar el prefijo `Embodiment: <hand>.` tanto en entrenamiento como en evaluación; de lo contrario, el comportamiento puede degradarse.
- El espacio de acciones está fijado a `single_right32` (32-D por brazo); no cubre configuraciones bimanuales ni otros espacios de acción.
- Entrenado solo con 50 demostraciones por celda y tres tareas; la generalización a tareas u objetos fuera de distribución no está garantizada.
- Licencia no especificada: no se puede confirmar el uso comercial sin consultar al autor.
- Riesgo de sobreajuste a las condiciones visuales y a las siete manos del dataset; el rendimiento en morfologías no vistas es incierto.
- Sin benchmarks publicados que permitan validar el rendimiento frente a alternativas.
- Fecha de creación del repositorio (2026-12-04) y ausencia de descargas o likes: modelo muy reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/CSI-Dex/smolvla-dexjoco-x-joint-single-mt-noemb
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Código de entrenamiento: https://github.com/HyeonseokE/cross_dex
