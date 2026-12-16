# allenai/maniflow-tb

## Resumen

ManiFlow-tb es el modelo de acciones de bajo nivel del proyecto ToyBlocks de AI2 (Allen Institute for AI), un sistema de manipulacion robotica para apilar bloques sobre una mesa con un brazo Franka en simulacion. No es un modelo de lenguaje: es una politica visuomotora que recibe imagenes RGB (o RGBD), el estado del robot y el nombre de la tarea, y emite una secuencia de acciones absolutas de 9 dimensiones que el servidor de politicas de ToyBlocks ejecuta en bucle cerrado.

Tecnicamente es un ManiFlowMultiModal con cabeza de accion DiTX (transformer de 12 capas, 8 cabezas, anchura 768) entrenado con flow matching y consistency training, con 12 pasos de integracion en inferencia. El repositorio publica dos checkpoints: uno RGB de 322,5 M de parametros y otro RGBD de 324,0 M que anade mapas de puntos de profundidad. Ambos se distribuyen en bf16 en formato safetensors bajo licencia Apache 2.0.

Su relevancia radica en que expone una receta completa y reproducible de politica de manipulacion (pesos, configuracion de entrenamiento, estadisticas de normalizacion y codigo de entrenamiento) para una tarea de apilado de tres bloques con habilidades de pick-and-place, flip y rotate, lo que lo convierte en una referencia util para investigacion en robotica de manipulacion y en modelos de accion basados en flow matching.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ManiFlowMultiModal con cabeza de accion DiTX (12 capas, 8 cabezas, anchura 768); encoder visual CLIP ViT-B/16 compartido; encoder de texto T5-small |
| Parametros totales | 322,5 M (variante RGB); 324,0 M (variante RGBD) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; entrada multimodal fija: imagenes 224 x 224, estado del robot de 9 dimensiones, nombre de tarea y token de heatmap objetivo) |
| Tipos de cuantizacion | no disponible; pesos almacenados en bf16 |
| Idiomas soportados | no disponible (el condicionamiento textual usa T5-small con `language_mode: action_only`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es una politica de difusion por flow matching con consistency training. La entrada combina dos imagenes RGB de 224 x 224 (camara frontal y camara de la pinza) codificadas por un CLIP ViT-B/16 compartido, un vector de estado del robot de 9 dimensiones, el nombre de la tarea codificado con T5-small en modo `action_only` y un token de heatmap objetivo procedente de la politica de alto nivel, que se inyecta como token y se codifica con el mismo encoder RGB (`heatmap_encoder_type: shared_rgb`, `target_injection_mode: token`). La salida es un chunk de 25 acciones ejecutadas sobre un horizonte de prediccion de 50, con acciones absolutas de 9 dimensiones; la ultima dimension codifica el modo de reproduccion (1 play, 0 pausa, -1 habilidad terminada), ya que el entrenamiento uso `pause_on_attempt: true`, y debe realimentarse al modelo cuando vale 1 o 0.

La variante RGBD anade profundidad de ambas camaras: cada imagen de profundidad se convierte en un mapa de puntos de 224 x 224 usando las intrinsecas de camara (`use_ptmap: true`), normalizado a limites fijos (`ptmap_norm_mode: bounds`), codificado por el encoder RGB compartido (`ptmap_encoder_type: shared_rgb`) e inyectado como tokens (`ptmap_injection_mode: token`). Su entrenamiento difiere en aumentos por camara con intrinsecas corregidas por recorte (`per_camera_augment: true`, `crop_correct_k: true`), 1 % de ruido en las intrinsecas, 10 % de dropout de profundidad por camara y sin rotacion aleatoria; optimizador, schedule y numero de pasos son identicos.

El entrenamiento se realizo sobre tres datasets LeRobot generados por ToyBlocks de manipulacion de bloques en mesa: `Easy/Train` (inicios legibles), `Medium/Train` (inicios que requieren volteo) y `Hard/Train` (orientaciones aleatorias). Se ejecutaron 200 000 pasos en 8 GPU con batch por dispositivo de 128, AdamW (lr 1e-4, betas 0.9/0.95, weight decay 1e-3), schedule coseno con 500 pasos de warmup y precision mixta bf16. Los pesos publicados son los del paso final sin EMA. Los pesos RGB se actualizaron en diciembre de 2026 y sustituyen a la primera release de noviembre de 2026 (revision `1e8385f`), entrenada sobre versiones anteriores de los mismos conjuntos y con dos filtros de muestras (saltos articulares y rotaciones pequenas) que el modelo nuevo no aplica.

## Capacidades

- Generacion de acciones roboticas de bajo nivel para manipulacion de bloques sobre mesa: apilado de tres bloques con habilidades de pick-and-place, flip y rotate.
- Condicionamiento multimodal: imagenes RGB frontales y de pinza, estado del robot de 9 dimensiones, nombre de tarea en texto y token de heatmap objetivo de una politica de alto nivel.
- Variante RGBD con mapas de puntos de profundidad e intrinsecas de camara como entrada adicional.
- Prediccion en chunk: 25 acciones ejecutadas por inferencia sobre un horizonte de 50.
- Codificacion explicita del modo de reproduccion (play, pausa, habilidad terminada) en la ultima dimension de la accion, con realimentacion obligatoria cuando vale 1 o 0.
- Inferencia por flow matching con consistency training en 12 pasos de integracion.
- No dispone de generacion de texto, razonamiento linguistico, codigo, matematicas, tool calling ni capacidades de agente conversacional: es un modelo de accion, no un modelo de lenguaje.

## Casos de uso

- Evaluacion en bucle cerrado en simulacion: ejecutar el checkpoint con `scripts/launch_eval.py --policy maniflow` de ToyBlocks sobre conjuntos de validacion como el RA validation set (128 episodios con bloques no vistos e inicios legibles), partiendo del estado inicial de cada episodio grabado. Es el uso previsto por el autor y el que permite reproducir sus resultados.
- Linea base para investigacion en politicas de manipulacion: al publicar pesos, `config.yaml`, `stats.json` y codigo de entrenamiento (`scripts/train_maniflow.py`), el modelo sirve como referencia cuantitativa frente a nuevas arquitecturas de accion o esquemas de flow matching en tareas de apilado.
- Integracion en una arquitectura jerarquica de dos niveles: el modelo consume el token de heatmap de una politica de alto nivel y devuelve acciones de bajo nivel, de modo que puede usarse como capa de control en pipelines donde un planificador de alto nivel elige objetivos y ManiFlow-tb ejecuta la motricidad fina.
- Comparativa RGB frente a RGBD: el repositorio permite entrenar y evaluar ambas variantes con la misma receta, lo que resulta util para medir el aporte de la profundidad en tareas de agarre y apilado con oclusiones.
- Estudio de estrategias de pausa y terminacion de habilidad: la dimension de modo de reproduccion entrenada con `pause_on_attempt: true` permite analizar como un modelo de accion gestiona la pausa y la senal de fin de habilidad en lugar de ejecutar chunks ciegos.
- Prototipado de despliegue con servidor de politicas: el layout del repositorio (checkpoints, configuracion y estadisticas de normalizacion en la misma jerarquia que espera ToyBlocks) facilita cargar el modelo en un policy server para pruebas de integracion antes de pasar a un robot fisico.
- Analisis de robustez a calibracion de camara: la variante RGBD se entreno con ruido de intrinsecas y dropout de profundidad, por lo que es adecuada para experimentos sobre sensibilidad a errores de calibracion y a la perdida de la modalidad de profundidad.

## Benchmarks y rendimiento

La model card describe una evaluacion en bucle cerrado de la variante RGB en simulacion con `scripts/launch_eval.py --policy maniflow`, sobre 128 episodios del RA validation set (bloques no vistos, inicios legibles, cada episodio iniciado desde el estado inicial de una grabacion). El texto disponible se interrumpe antes de ofrecer las cifras de exito, por lo que no se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 322,5 M (RGB) y 324,0 M (RGBD) de parametros en bf16, el peso de los tensores ronda los 0,65 GB, a lo que hay que sumar los encoders CLIP ViT-B/16 y T5-small, el estado de inferencia y los buffers de imagen.
- GPU recomendadas: no disponible en la documentacion. El entrenamiento se realizo en 8 GPU con batch por dispositivo de 128 y precision mixta bf16, lo que indica GPU de centro de datos, pero no se especifica el modelo concreto.
- Encaje en GPU de consumo: no disponible. El tamano de pesos es compatible con GPU de consumo de gama media-alta, pero no hay datos publicados de latencia ni de memoria pico que lo confirmen.
- Opciones de despliegue: servidor de politicas de ToyBlocks, que carga los pesos safetensors junto con `config.yaml` y `stats.json`; el codigo de entrenamiento de `allenai/maniflow-tb` se usa ademas como paquete `baselines/hvla` para cargar el modelo. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de accion.
- Latencia y throughput: no disponible. Solo se conoce el coste de inferencia en terminos de pasos de integracion (12 pasos de flow matching con consistency training) y el tamano del chunk de acciones (25 acciones ejecutadas sobre horizonte 50).

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de politica de manipulacion en la informacion disponible. La unica comparacion interna documentada es entre las dos variantes del propio repositorio:

| Modelo | Parametros | Entradas | Licencia | Disponibilidad |
|---|---|---|---|---|
| ManiFlow-tb RGB | 322,5 M | RGB frontal y de pinza, estado 9-dim, tarea, token de heatmap | Apache 2.0 | Hugging Face (`checkpoints/`) |
| ManiFlow-tb RGBD | 324,0 M | Lo anterior mas profundidad como mapas de puntos e intrinsecas | Apache 2.0 | Hugging Face (`rgbd_checkpoints/`) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: entrenado solo con datos simulados de un brazo Franka manipulando bloques sobre una mesa en tareas de apilado de tres bloques; no hay evidencia de transferencia a robot fisico ni a otras tareas.
- Depende de una politica de alto nivel: necesita el token de heatmap objetivo como entrada, por lo que no es autonomo sin el resto del sistema ToyBlocks.
- Requiere realimentar la dimension de modo de reproduccion cuando vale 1 o 0; omitirla altera el comportamiento esperado del chunk de acciones.
- La variante RGBD se entreno con `crop_correct_k`; si se evalua con `--center-crop-ratio` es obligatorio pasar tambien `--crop-correct-k`, de lo contrario la evaluacion no coincide con el entrenamiento.
- Los pesos RGB cambiaron en diciembre de 2026 respecto a la release inicial (revision `1e8385f`), con datos de entrenamiento actualizados y sin los filtros de saltos articulares y rotaciones pequenas; resultados de la version anterior no son directamente comparables.
- No hay datos publicados de sesgos, tasas de alucinacion ni de comportamiento fuera de distribucion; en un modelo de accion el riesgo equivalente es la ejecucion de trayectorias erroneas ante entradas visuales no vistas.
- No se especifican idiomas soportados; el condicionamiento textual se limita al nombre de tarea en modo `language_mode: action_only`, sin comprension de lenguaje general.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero no hay garantia del autor sobre el rendimiento en produccion.
- El repo ocupa 1,9 GB y contiene dos checkpoints mas configuraciones y estadisticas; conviene descargar solo la variante necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/maniflow-tb
- Blog de ToyBlocks: https://allenai.org/blog/toyblocks
- Codigo de ToyBlocks: https://github.com/allenai/toyblocks
- Codigo de entrenamiento de ManiFlow: https://github.com/allenai/maniflow-tb
- Dataset ToyBlocks: https://huggingface.co/datasets/allenai/toyblocks-data
- Logo de ToyBlocks (referenciado en la model card): https://raw.githubusercontent.com/allenai/ToyBlocks/main/ToyBlocksLogo_latest.svg
