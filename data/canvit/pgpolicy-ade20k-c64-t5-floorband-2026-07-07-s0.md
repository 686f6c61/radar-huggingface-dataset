# canvit/pgpolicy-ade20k-c64-t5-floorband-2026-07-07-s0

## Resumen

pgpolicy-ade20k-c64-t5-floorband-2026-07-07-s0 es una política de visión aprendida (learned viewing policy) para el modelo CanViT-B, un transformer de visión activa desarrollado por el equipo de CanViT (Yohaï-Eliel Berreby, Sabrina Du, Audrey Durand y B. Suresh Krishna), presentado en NeurIPS 2026. No es un modelo de lenguaje: es un módulo de decisión que, dado el canvas de escena que mantiene CanViT-B, puntúa candidatos de viewpoint y selecciona dónde mirar a continuación para maximizar la reducción de entropía cruzada de un probe de segmentación semántica ADE20K.

El modelo resuelve el problema de la selección activa de regiones de interés en visión por computador: en lugar de procesar la imagen completa a resolución fija, CanViT ve la escena mediante una secuencia de glimpses de 128 px sobre escenas de 512 px, recordándolos en un canvas de 64 × 64. Esta política concreta se entrena con REINFORCE para elegir los viewpoints cuyos glimpses reducen más la incertidumbre del probe ADE20K congelado.

Con solo 5.543.447 parámetros y un repositorio de 0,1 GB, es un componente ligero y especializado, no un modelo fundacional autónomo. Su relevancia radica en que demuestra que una política de RL de pequeño tamaño puede guiar eficazmente la percepción activa de un backbone de visión congelado, reduciendo la entropía cruzada de validación de 0,7649 a 0,6647 tras cinco glimpses.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de selección de viewpoints (REINFORCE) sobre canvas de CanViT-B (vision transformer de visión activa) |
| Parametros totales | 5.543.447 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; opera sobre canvas de 64 × 64 y escenas de 512 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La política opera sobre el observer CanViT-B (canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16), un vision transformer de visión activa preentrenado por destilación desde DINOv3, y sobre su probe ADE20K congelado (probe-ade20k-40k-s512-c64-in21k). El espacio de acción consiste en 16 × 16 centros candidatos en cada una de dos escalas (0,5 y 0,25), evaluados sobre escenas de 512 px con glimpses de 128 px y un canvas de 64 × 64.

El entrenamiento usa REINFORCE con episodios de 5 glimpses sobre las escenas de entrenamiento de ADE20K, semilla 0. La recompensa es la reducción de entropía cruzada del probe de segmentación tras cada glimpse. Se seleccionó el paso 7.000 por tener la menor entropía cruzada media de validación tras los glimpses elegidos por la política. El registro completo del entrenamiento se conserva en el directorio `training_run/`, en el formato original del código que lo produjo.

## Capacidades

- Selección activa de viewpoints: puntúa candidatos de centro y escala y elige el de mayor puntuación para el siguiente glimpse.
- Rollout multi-paso: ejecuta secuencias de hasta N glimpses sobre una escena, devolviendo en cada paso el centro (fila, columna) y la escala del viewpoint elegido.
- Guiado de segmentación semántica: tras los glimpses, el canvas resultante se decodifica con el probe ADE20K en 64 × 64 clases.
- Integración con CanViT-B congelado: no modifica los pesos del observer ni del probe.
- Reducción de incertidumbre: optimizada explícitamente para minimizar la entropía cruzada del probe.
- No soporta tool calling, function calling, agentes de texto, razonamiento lingüístico ni capacidades multilingües.

## Casos de uso

- Segmentación semántica eficiente en escenas grandes: la política selecciona solo las regiones informativas de una escena de 512 px, permitiendo segmentar con un número reducido de glimpses en lugar de procesar la imagen completa a alta resolución.
- Investigación en visión activa: sirve como baseline reproducible (semilla 0, paso 7.000 documentado) para comparar estrategias de selección de viewpoints en experimentos académicos.
- Sistemas de percepción con presupuesto computacional limitado: en robótica o drones donde el coste de cada adquisición de imagen es alto, la política decide dónde mirar a continuación maximizando la información obtenida por glimpse.
- Preprocesado para pipelines de segmentación: puede actuar como etapa de selección de regiones antes de un modelo de segmentación más pesado, reduciendo el área a procesar.
- Evaluación de probes congelados: permite estudiar cómo la política de mirada afecta a la calidad de lectura de un probe fijo, aislando el efecto de la selección de viewpoints.
- Docencia y divulgación de RL aplicado a visión: ejemplo compacto (5,5 M de parámetros) de entrenamiento REINFORCE con recompensa basada en entropía cruzada de un probe.

## Benchmarks y rendimiento

La model card reporta la entropía cruzada de validación de ADE20K tras cada glimpse elegido por la política:

| Glimpse | Entropía cruzada de validación |
|---|---|
| 1 | 0.7649 |
| 2 | 0.7135 |
| 3 | 0.6894 |
| 4 | 0.6752 |
| 5 | 0.6647 |

No se han publicado resultados comparativos con otras políticas de viewpoints ni métricas estándar (mIoU, MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint pesa 0,1 GB y la política tiene 5,5 M de parámetros. El consumo dominante proviene del observer CanViT-B y del probe ADE20K congelados que se cargan junto a la política.
- GPU recomendadas: cualquier GPU con suficiente memoria para CanViT-B y el probe; una RTX 4090 o superior es holgada. Para CPU, el ejemplo de la model card usa `torch.device("cpu")`.
- Cabe en GPU de consumo: sí, siempre que el observer y el probe quepan en memoria; la política en sí es negligible.
- Opciones de despliegue: librería `canvit-pytorch>=0.3` (instalable con `uv add`), con `LearnedPolicy.from_pretrained` y `policy.rollout`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otras políticas de viewpoints comparables publicadas con las que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Modelo especializado: no es un modelo de lenguaje ni un modelo fundacional autónomo; solo tiene sentido junto con CanViT-B y el probe ADE20K con los que fue entrenado.
- Dependencia de pesos congelados: cambios en el observer o en el probe invalidan la política, ya que fue entrenada contra esas versiones concretas.
- Dominio restringido: entrenada exclusivamente en escenas de ADE20K; su generalización a otros dominios visuales no está documentada.
- Sin soporte multilingüe ni de texto: no aplica para tareas lingüísticas.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero la política puede elegir viewpoints subóptimos fuera de la distribución de entrenamiento.
- Licencia: MIT para el checkpoint, pero CanViT se preentrenó por destilación desde DINOv3, cuyo uso queda sujeto a la DINOv3 License; conviene revisar esa licencia antes de un uso comercial del pipeline completo.
- Reproducibilidad: el formato original del entrenamiento se conserva en la revisión `original-format`; `canvit-pytorch` lee los archivos de `main`.

## Enlaces

- Hugging Face: https://huggingface.co/canvit/pgpolicy-ade20k-c64-t5-floorband-2026-07-07-s0
- Paper (NeurIPS 2026, OpenReview): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- Checkpoints del proyecto: https://huggingface.co/canvit
- Modelo base (observer): https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02
- Probe ADE20K: https://huggingface.co/canvit/probe-ade20k-40k-s512-c64-in21k
- Dataset: https://huggingface.co/datasets/zhoubolei/scene_parse_150
- DINOv3 (origen del preentrenamiento): https://github.com/facebookresearch/dinov3
