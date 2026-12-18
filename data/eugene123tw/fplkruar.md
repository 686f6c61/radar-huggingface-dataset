# eugene123tw/fplkruar

## Resumen

`eugene123tw/fplkruar` es un modelo de vision-language-action (VLA) obtenido por ajuste fino de RLDX-1.1-PT, desarrollado por el usuario eugene123tw con el framework Physical AI Studio (`physicalai-train`). La política controla un brazo robótico reBot B601-RS de 7 grados de libertad (6 articulaciones más pinza) para ejecutar una tarea concreta de manipulación: recoger dos bloques de madera de los huecos exteriores de un tablero de tipo panal y colocarlos en el hueco central.

El modelo se basa en el backbone Qwen3-VL-8B, con 6,6 mil millones de parámetros totales y 2,7 mil millones entrenables. Incorpora un módulo de movimiento (`use_motion: true`) añadido como bloque nuevo sobre el checkpoint preentrenado, y utiliza flow matching con 4 pasos de denoising para predecir bloques de 16 acciones. El checkpoint publicado corresponde al epoch 14 de un entrenamiento de 15 épocas (19.604 pasos de optimizador) sobre 100 episodios de teleoperación real.

Su relevancia es acotada: se trata de un fine-tune experimental y de nicho, con 0 descargas y 0 likes en el momento de la consulta, pensado como ejemplo reproducible de entrenamiento de políticas robóticas con Physical AI Studio más que como un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) sobre backbone Qwen3-VL-8B con módulo de movimiento y cabeza de acciones por flow matching |
| Parametros totales | 6,6 B |
| Parametros activos | No aplica (no es MoE); 2,7 B entrenables |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint en fp32 para pesos entrenables) |
| Idiomas soportados | No disponibles (instrucción en inglés en la model card) |
| Licencia | `rlwrld-model-license-v2.0` (etiquetada como `other`) |
| Formato de pesos | Checkpoint Lightning (`.ckpt`) con pesos únicamente, ~16 GB |
| Clase de política | `physicalai.policies.Rldx1` |
| Variante | Fine-tune de vídeo con módulo de movimiento (`use_motion: true`) |
| Etiqueta de embodiment | `general_embodiment` |
| Chunk de acción | 16 pasos (`n_action_steps: 16`), 4 pasos de denoising por flow matching |
| Estado / acción | 7 posiciones articulares absolutas en grados, rellenadas a 64 internamente |
| Cámaras | `overview` y `wrist` (RealSense D405), 640x480 RGB |
| Articulaciones | `shoulder_pan`, `shoulder_lift`, `elbow_flex`, `wrist_flex`, `wrist_yaw`, `wrist_roll`, `gripper` |

## Arquitectura y entrenamiento

La política se construye sobre RLDX-1.1-PT (commit `e254e4547cb9b8b7dc580f436b42176dc882a418`), cuyo backbone es Qwen3-VL-8B. El fine-tune añade un módulo de movimiento como bloque nuevo, ya que el checkpoint preentrenado no lo incluía, y entrena la cabeza de acciones de difusión por flow matching con 4 pasos de denoising. Los módulos entrenables son las 4 capas superiores del LLM, el proyector, la capa VL LayerNorm, la cabeza de acciones de difusión y el módulo de movimiento; la torre de visión permanece congelada.

El entrenamiento se realizó con Physical AI Studio (`physicalai-train` 0.3.0, `torch` 2.15.0+cu132, `lightning` 2.6.6, `transformers` 5.22.2, `lerobot` 0.7.0) usando el recetario `rldx1.1.yaml` del commit `ca02226`. Hiperparámetros principales: optimizador AdamW con BF16 y sumación de Kahan, weight decay 1e-5, learning rate 3e-5 con 5 % de warmup y decaimiento hasta 3e-6, batch efectivo 64 (8 x 8 de acumulación de gradiente), clipping de gradiente 1.0, precisión `bf16-mixed` con pesos maestros en fp32 para el backbone entrenable. Se aplicó aumento de datos con color jitter (0.3, 0.4, 0.5, 0.08) y state dropout de 0.3, además de gradient checkpointing, atención SDPA y clipping de outliers. El entrenamiento se ejecutó en 1x NVIDIA A100 80GB a unas 5 horas por época; el plan era de 20 épocas y se detuvo manualmente durante la época 16.

Los datos proceden del dataset `eugene123tw/rebot-b601rs-honeycomb-two-blocks-v2` en formato LeRobot v3.0: 100 episodios de teleoperación real con 92.626 frames a 30 fps, grabados con el robot `ReBot_B601_RS_Follower`. Se usó el 90 % para entrenamiento y el 10 % para validación (`val_split: 0.1`).

## Capacidades

- Generación de acciones robóticas de manipulación: predice secuencias de 16 posiciones articulares absolutas (en grados) condicionadas por observación visual e instrucción en lenguaje natural.
- Percepción visual multi-cámara: consume dos vistas RGB de 640x480 (`overview` y `wrist`) a través del backbone Qwen3-VL-8B.
- Comprensión de instrucciones en lenguaje natural: la política sigue una instrucción textual que describe la tarea de pick-and-place y el orden de recogida de los bloques.
- Control de un brazo de 7 DoF: 6 articulaciones más pinza, con acciones representadas como posiciones articulares absolutas.
- Flow matching para generación de acciones: 4 pasos de denoising por chunk de acción.
- Módulo de movimiento activado (`use_motion: true`) como bloque adicional sobre el checkpoint preentrenado.
- Soporte de exportación a OpenVINO mediante `policy.export(..., backend="openvino")` para despliegue con Physical AI Runtime.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general fuera del dominio robótico ni soporte multilingüe.

## Casos de uso

- Automatización de pick-and-place en línea de montaje: el modelo ejecuta la tarea de recoger dos bloques de los huecos exteriores de un tablero de panal y depositarlos en el hueco central, usando las cámaras `overview` y `wrist` para localizar los bloques y la pinza.
- Banco de pruebas reproducible para Physical AI Studio: el repositorio incluye el recetario `rldx1.1.yaml`, los ficheros de la ejecución de W&B y el checkpoint, lo que permite reproducir el pipeline de entrenamiento de una política VLA sobre un robot real.
- Evaluación de flow matching en robótica: el checkpoint sirve para estudiar el comportamiento de una cabeza de acciones de difusión con 4 pasos de denoising y chunks de 16 acciones en una tarea de manipulación acotada.
- Despliegue en borde con OpenVINO: la exportación a OpenVINO y la carga con `InferenceModel` de Physical AI Runtime permiten llevar la política a hardware de inferencia en el propio robot.
- Investigación sobre ajuste fino parcial de VLAs: el modelo documenta qué módulos se entrenan (4 capas superiores del LLM, proyector, LayerNorm VL, cabeza de difusión y módulo de movimiento) con la torre de visión congelada, útil como referencia de configuración.
- Generación de datos sintéticos de evaluación offline: las métricas teacher-forced por articulación permiten comparar checkpoints intermedios y analizar qué articulaciones concentran el error (la pinza, con ~3,4 grados de MAE frente a ~0,6-1,1 en el resto).
- Prototipado de tareas de manipulación con tableros de tipo panal: la instrucción textual incluye reglas de desempate (empezar por el bloque más a la izquierda; si están igual de lejos, el más alto), lo que permite probar variantes de política de selección.

## Benchmarks y rendimiento

Métricas offline teacher-forced sobre los episodios de validación retenidos. El error de acción es el error absoluto medio en grados.

| Epoch | Step | val/loss | Mean | shoulder_pan | shoulder_lift | elbow_flex | wrist_flex | wrist_yaw | wrist_roll | gripper |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 1.306 | 0,00397 | 1,539 | 0,791 | 1,734 | 1,516 | 1,041 | 0,767 | 0,643 | 4,279 |
| 5 | 7.841 | 0,00317 | 1,222 | 0,748 | 1,170 | 1,119 | 1,008 | 0,656 | 0,570 | 3,283 |
| 10 | 14.376 | 0,00322 | 1,220 | 0,750 | 1,109 | 1,138 | 0,959 | 0,669 | 0,568 | 3,349 |
| 14 (este ckpt) | 19.604 | 0,00336 | 1,228 | 0,761 | 1,107 | 1,095 | 0,965 | 0,704 | 0,585 | 3,382 |
| 15 | 20.911 | 0,00342 | 1,230 | 0,762 | 1,083 | 1,097 | 0,987 | 0,716 | 0,589 | 3,375 |

El error de validación deja de mejorar a partir de la época 5 aproximadamente. No se informa de tasa de éxito en bucle cerrado para este checkpoint. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El checkpoint ocupa ~16 GB en disco con pesos entrenables en fp32; el backbone es Qwen3-VL-8B, por lo que la inferencia en fp32 requeriría del orden de decenas de GB y en BF16/FP16 aproximadamente 13-16 GB solo para pesos, más activaciones y buffers de visión.
- GPU recomendadas: el entrenamiento se realizó en 1x NVIDIA A100 80GB (~5 h por época). No se documentan GPUs de inferencia recomendadas.
- Cabe en GPU de consumo: no disponible. Con 6,6 B de parámetros totales y checkpoint fp32 de ~16 GB, una GPU de consumo de 24 GB podría alojar los pesos en precisión reducida, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: `physicalai-train` para carga con `Rldx1.load_from_checkpoint`; exportación a OpenVINO con `policy.export("./fplkruar_ov", backend="openvino")` y carga con `InferenceModel` de Physical AI Runtime (`openvinotoolkit/physicalai`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se conoce el chunk de 16 acciones con 4 pasos de denoising, pero no se publican tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `eugene123tw/fplkruar` | 6,6 B totales, 2,7 B entrenables | No disponible | VLA para pick-and-place en reBot B601-RS | `rlwrld-model-license-v2.0` | Público en Hugging Face, 0 descargas |
| `RLWRLD/RLDX-1.1-PT` | No disponible (backbone Qwen3-VL-8B) | No disponible | Política VLA preentrenada base | `rlwrld-model-license-v2.0` | Público en Hugging Face |
| Otros VLA de manipulación (p. ej. familias OpenVLA, pi0) | No disponible en la información proporcionada | No disponible | Manipulación robótica generalista | No disponible | No disponible |

La comparación con alternativas de la misma categoría no está disponible en la información proporcionada; el único punto de referencia documentado es su modelo base RLDX-1.1-PT.

## Limitaciones y advertencias

- El modelo se entrenó con un único robot, una única disposición de tablero y una única tarea; no se espera generalización a otros embodiments, colocaciones de cámara ni escenas.
- Los mayores errores se concentran en la pinza (MAE de ~3,4 grados frente a ~0,6-1,1 en el resto de articulaciones); la profundidad de agarre y el momento de cierre de la pinza son las partes más sensibles de la tarea.
- La validación emplea teacher forcing, por lo que los errores offline no reflejan el rendimiento en bucle cerrado; no se informa de tasa de éxito real.
- El error de validación deja de mejorar a partir de la época 5; el checkpoint publicado (época 14) no es el de menor error de validación.
- El entrenamiento se detuvo manualmente durante la época 16 de un plan de 20 épocas.
- Licencia `rlwrld-model-license-v2.0` (etiquetada como `other`): es necesario revisar el texto enlazado antes de cualquier uso comercial; no se detallan aquí las restricciones concretas.
- Idiomas soportados no disponibles; la instrucción de ejemplo está en inglés.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (18 de diciembre de 2026), lo que indica que no ha sido validado por la comunidad.
- El modelo base RLDX-1.1-PT impone sus propias condiciones heredadas a través de la licencia.
- No se documentan sesgos conocidos más allá de la especialización extrema en una tarea y un robot concretos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eugene123tw/fplkruar
- Modelo base RLDX-1.1-PT: https://huggingface.co/RLWRLD/RLDX-1.1-PT
- Licencia del modelo base: https://huggingface.co/RLWRLD/RLDX-1.1-PT/blob/main/LICENSE.md
- Dataset de entrenamiento: https://huggingface.co/datasets/eugene123tw/rebot-b601rs-honeycomb-two-blocks-v2
- Physical AI Studio: https://github.com/open-edge-platform/physical-ai-studio
- Commit del recetario usado: https://github.com/open-edge-platform/physical-ai-studio/commit/ca022262768c6209361566bd84e7b84715ba5af7
- Physical AI Runtime: https://github.com/openvinotoolkit/physicalai
