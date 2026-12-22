# eugene123tw/asbtqmda

## Resumen

`eugene123tw/asbtqmda` es un checkpoint de robótica de tipo Vision-Language-Action (VLA) obtenido al afinar el modelo base `RLWRLD/RLDX-1.1-PT` sobre el conjunto de datos `eugene123tw/rebot-b601rs-honeycomb-two-blocks-v2`. Lo publica el usuario `eugene123tw` y se entrenó con la herramienta Physical AI Studio (`physicalai-train`). El modelo resuelve una tarea concreta de manipulación: recoger dos bloques de madera de las ranuras exteriores de un tablero de tipo panal y colocarlos en la ranura central, empezando por el bloque más a la izquierda.

Técnicamente es un modelo de flow matching que combina un backbone visión-lenguaje Qwen3-VL-8B con una cabeza de acción Multi-Stream Action Transformer (MSAT) y un módulo de movimiento. A partir de dos vistas de cámara (vista general y muñeca), el estado articular del robot y una instrucción en lenguaje natural, predice un bloque de 40 acciones futuras de posición articular. El checkpoint tiene 6,6 mil millones de parámetros totales, de los cuales 2,7 mil millones son entrenables.

Su relevancia es acotada: se trata de un artefacto de investigación para un brazo concreto (`ReBot_B601_RS_Follower`) y una única tarea, con 100 episodios de entrenamiento y sin tasa de éxito medida en hardware real. Es útil como ejemplo reproducible de fine-tuning de un VLA con Physical AI Studio, no como política generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RLDX-1.1: backbone Qwen3-VL-8B + cabeza de acción MSAT con flow matching + módulo de movimiento |
| Parámetros totales | 6,6 B |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (las instrucciones de entrenamiento están en inglés) |
| Licencia | RLWRLD Model License v1.0 (no comercial) |
| Formato de pesos | checkpoint de PyTorch Lightning, solo pesos (unos 16 GB) |

Datos adicionales del checkpoint:

| Parámetro | Valor |
|---|---|
| Checkpoint base | `RLWRLD/RLDX-1.1-PT` @ `e254e4547cb9b8b7dc580f436b42176dc882a418` |
| Etiqueta de embodiment | `general_embodiment` |
| Tamaño del chunk de acción (`n_action_steps`) | 40 |
| Pasos de inferencia de flow matching | 4 |
| Dimensión máxima de estado / acción | 64 / 64 (se usan 7, rellenadas con ceros) |
| Checkpoint concreto | `rldx1.1-008.ckpt` (fin de la época 8, unas 11,7k iteraciones de optimizador) |
| Tamaño del repositorio | 16,3 GB |

Entradas y salidas:

| Clave | Forma | Descripción |
|---|---|---|
| `observation.images.overview` | 480×640×3 | Cámara general en tercera persona |
| `observation.images.wrist` | 480×640×3 | Cámara de muñeca |
| `observation.state` | 7 | `shoulder_pan`, `shoulder_lift`, `elbow_flex`, `wrist_flex`, `wrist_yaw`, `wrist_roll`, `gripper` (posiciones) |
| `task` | texto | Instrucción en lenguaje natural |
| `action` (salida) | 40×7 | Objetivos absolutos de posición articular, en el mismo orden que el estado |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura RLDX-1.1: un backbone visión-lenguaje Qwen3-VL-8B que procesa las dos imágenes y la instrucción, una cabeza de acción MSAT que genera el chunk de 40 pasos mediante flow matching (con 4 pasos de inferencia) y un módulo de movimiento que en este fine-tuning se inicializó desde cero porque el checkpoint preentrenado no lo incluía. El estado y la acción se representan en vectores de dimensión 64 rellenados con ceros, de los que solo se usan 7 componentes.

El entrenamiento se realizó con la receta `library/configs/physicalai/rldx1/so101/rldx1.1_action_chunk_40.yaml` de Physical AI Studio sobre el dataset `eugene123tw/rebot-b601rs-honeycomb-two-blocks-v2` (formato LeRobot v3.0), con 100 episodios y 92.626 fotogramas a 30 fps, divididos en 90 % entrenamiento y 10 % validación. Se usó AdamW en `bf16` con sumación de Kahan, tasa de aprendizaje 3e-5 con 5 % de calentamiento y decaimiento hasta 3e-6, weight decay 1e-5, tamaño de lote efectivo 64 (8 × 8 de acumulación), recorte de gradiente 1,0, precisión `bf16-mixed` con pesos maestros en fp32 para el backbone entrenable y checkpointing de gradientes activado.

En cuanto a qué se ajustó: la torre de visión quedó congelada (`tune_visual: false`), se ajustaron las 4 capas superiores del LLM (`tune_top_llm_layers: 4`), el proyector, la capa de normalización visión-lenguaje y la cabeza de acción. No se usó LoRA. Se aplicó dropout de estado de 0,3, recorte de valores atípicos y no se activó el color jitter (`color_jitter: null`), pese a que el nombre de la carpeta del experimento incluya `color-aug`. El cómputo fue una NVIDIA A100 80GB PCIe, con unas 5,6 horas por época y 10.427 micro-lotes por época, usando el commit `d410cd48aeb7bacd7fb575725898157f2fcc6d92` de Physical AI Studio.

## Capacidades

- Generación de acciones robóticas: predice un chunk de 40 pasos de posición articular absoluta para 7 articulaciones a partir de dos vistas de cámara y el estado actual.
- Condicionamiento por lenguaje: acepta una instrucción textual (`task`) que guía la política; la instrucción de entrenamiento fue "Pick up both wooden blocks from the outer slots, starting with the leftmost block, and place them into the centre slot. If the blocks are equally far left, pick the uppermost block first."
- Percepción visual multi-cámara: consume simultáneamente una vista general en tercera persona y una vista de muñeca, ambas a 480×640.
- Control a 30 Hz: el brazo se controló a 30 Hz durante la recogida de datos.
- Política de flow matching: genera acciones mediante muestreo de flow matching con 4 pasos de inferencia.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de pensamiento, visión general o audio: no disponible; la visión se limita a las dos cámaras descritas.

## Casos de uso

- Investigación en manipulación robótica: el checkpoint sirve como referencia reproducible de fine-tuning de un VLA RLDX-1.1 con Physical AI Studio sobre un dataset LeRobot v3.0, útil para comparar recetas de entrenamiento y pérdidas de validación.
- Evaluación de políticas de imitación en laboratorio: permite medir, sobre el brazo `ReBot_B601_RS_Follower`, si una política entrenada con 100 demostraciones y 92.626 fotogramas a 30 fps generaliza o sobreajusta a la tarea de los dos bloques.
- Desarrollo de pipelines de exportación a despliegue: el modelo se puede exportar con el runtime `physicalai` (`InferenceModel`) siguiendo la documentación de exportación de Physical AI Studio, lo que permite probar el flujo completo desde el checkpoint PyTorch Lightning hasta la inferencia en robot.
- Prototipado de tareas de pick-and-place con instrucciones en lenguaje: la política acepta una instrucción textual y dos vistas de cámara, por lo que sirve para validar la interfaz de entrada (estado de 7 articulaciones, imágenes 480×640, texto) antes de escalar a tareas más complejas.
- Estudio de la cabeza de acción MSAT y del módulo de movimiento: al haberse inicializado el módulo de movimiento desde cero en este fine-tuning, el checkpoint es un caso de estudio de cómo afecta esa inicialización a la pérdida de flow matching (0,008 en la época 0 y 0,007 en las épocas 1-10).
- Banco de pruebas de cuantización y despliegue en GPU: con 6,6 B de parámetros totales y un checkpoint de unos 16 GB, permite medir requisitos de memoria y latencia de un backbone de clase 8B en inferencia robótica.
- Docencia y formación en VLA: como ejemplo completo de configuración YAML, hiperparámetros y comandos `physicalai fit`, resulta adecuado para explicar el ciclo de vida de un modelo de acción visión-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la pérdida de flow matching sobre acciones normalizadas, extraída del registro de entrenamiento (ejecución de W&B `asbtqmda`):

| Época completada | Pérdida de validación |
|---|---|
| 0 | 0,008 |
| 1–10 | 0,007 |

En la época 7, la pérdida de entrenamiento fue de aproximadamente 0,007. La pérdida de validación dejó de mejorar después de la época 1. No se ha medido ninguna tasa de éxito en robot real para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa unos 16 GB en precisión de entrenamiento y el backbone es de clase 8B, por lo que se requiere una GPU con memoria sustancial, según la propia model card.
- GPU recomendadas: no disponible; el entrenamiento se realizó en 1× NVIDIA A100 80GB PCIe.
- ¿Cabe en GPU de consumo? No disponible; la model card advierte que la inferencia con el backbone completo de clase 8B necesita una GPU con memoria considerable.
- Opciones de despliegue: runtime `physicalai` (`InferenceModel`) mediante exportación desde Physical AI Studio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. Como referencia de control, el brazo operó a 30 Hz y la inferencia de flow matching usa 4 pasos.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada, por lo que la comparativa se limita a características estructurales conocidas del modelo base.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `eugene123tw/asbtqmda` (este checkpoint) | 6,6 B totales, 2,7 B entrenables | no disponible | pérdida de validación 0,007; sin tasa de éxito medida | RLWRLD Model License v1.0 (no comercial) | Hugging Face, 0 descargas, 0 likes |
| `RLWRLD/RLDX-1.1-PT` (base) | no disponible | no disponible | no disponible | RLWRLD Model License v1.0 (no comercial) | Hugging Face |
| Otros VLA de clase 8B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado con solo 100 demostraciones de una única tarea, en un único robot (`ReBot_B601_RS_Follower`) y una única disposición de cámaras; no se espera generalización a otros robots, colocaciones de cámara o tareas sin nuevo fine-tuning.
- La pérdida de validación no mide el éxito de la tarea; hay que evaluar la política en hardware antes de confiar en ella.
- La pérdida de validación dejó de mejorar tras la época 1, lo que sugiere sobreajuste temprano en el conjunto de 100 episodios.
- No se ha medido tasa de éxito en robot real para este checkpoint.
- La inferencia con el backbone completo de clase 8B exige una GPU con memoria sustancial.
- Licencia no comercial: los pesos derivan de `RLWRLD/RLDX-1.1-PT` y quedan bajo RLWRLD Model License v1.0, solo para investigación. El código de Physical AI Studio es Apache-2.0.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; al ser una política de acción, el riesgo relevante es la ejecución de movimientos incorrectos en el robot.
- Limitaciones de contexto o idioma: no disponible; la instrucción de entrenamiento está en inglés y no se documenta soporte multilingüe.
- El nombre de la carpeta del experimento incluye `color-aug`, pero la configuración registrada muestra que el color jitter estaba desactivado en esta ejecución.
- El módulo de movimiento se inicializó desde cero porque el checkpoint preentrenado no lo incluía, lo que introduce una fuente de variabilidad respecto al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eugene123tw/asbtqmda
- Modelo base: https://huggingface.co/RLWRLD/RLDX-1.1-PT
- Dataset de entrenamiento: https://huggingface.co/datasets/eugene123tw/rebot-b601rs-honeycomb-two-blocks-v2
- Physical AI Studio (repositorio): https://github.com/open-edge-platform/physical-ai-studio
- Licencia: https://huggingface.co/RLWRLD/RLDX-1.1-PT
