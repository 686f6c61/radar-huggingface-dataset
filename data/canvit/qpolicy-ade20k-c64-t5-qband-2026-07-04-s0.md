# canvit/qpolicy-ade20k-c64-t5-qband-2026-07-04-s0

## Resumen

`qpolicy-ade20k-c64-t5-qband-2026-07-04-s0` es una política de visión aprendida (learned viewing policy) para CanViT-B, el Canvas Vision Transformer desarrollado por el grupo de investigación de Yohaï-Eliel Berreby (paper en NeurIPS 2026). No es un modelo de lenguaje ni un modelo generativo: es un módulo de decisión que, dado el estado de un canvas visual de 64 × 64 celdas construido por CanViT-B, puntúa candidatos de viewpoint y selecciona el siguiente glimpse que más reduce la entropía cruzada del probe de segmentación ADE20K. El modelo resuelve el problema de la selección activa de regiones a observar en un paradigma de visión activa, donde el modelo no procesa la imagen completa de una vez sino que la recorre mediante una secuencia de parches.

El checkpoint contiene 5.674.904 parámetros (aproximadamente 5,7 M), se distribuye en safetensors con un tamaño de repo de 0,1 GB y se entrenó mediante Q-learning sobre escenas de entrenamiento de ADE20K (dataset `zhoubolei/scene_parse_150`), con episodios de 5 glimpses y semilla 0. La relevancia actual radica en que forma parte de la línea de investigación de modelos fundacionales de visión activa, una alternativa a los ViT estándar que procesan la imagen completa y que busca reducir el coste computacional mediante la selección inteligente de regiones informativas.

El modelo se publica bajo licencia MIT, aunque hereda las restricciones del DINOv3 License a través del modelo base CanViT-B, que se preentrenó por destilación desde DINOv3. Es un artefacto de investigación orientado a reproducibilidad y experimentación, no un modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de Q-learning sobre estado de canvas de CanViT-B (Vision Transformer con canvas de 64 × 64) |
| Parametros totales | 5.674.904 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el "contexto" es el canvas de 64 × 64 celdas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT (con restricciones heredadas de DINOv3 License vía modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La política es un módulo de decisión que opera sobre el estado del canvas de CanViT-B, un Vision Transformer de visión activa que construye una representación de escena completa a partir de una secuencia de glimpses. El observer (CanViT-B, `canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02`) y el probe de segmentación ADE20K (`probe-ade20k-40k-s512-c64-in21k`) permanecen congelados durante el entrenamiento de la política. La configuración de viewing usa escenas de 512 px, glimpses de 128 px y un canvas de 64 × 64. Los candidatos se definen como 16 × 16 centros en cada escala de 0,5 y 0,25.

El entrenamiento se realizó mediante Q-learning con episodios de 5 glimpses sobre las escenas de entrenamiento de ADE20K, semilla 0. La política aprende a elegir los viewpoints cuyos glimpses reducen más la entropía cruzada del probe. El step seleccionado es el 5.000, escogido por tener la menor entropía cruzada media de validación ADE20K tras los glimpses elegidos por la política. La evolución de la entropía cruzada de validación tras cada glimpse fue: 0,7649, 0,7149, 0,6886, 0,6742 y 0,6654. El registro completo del entrenamiento se conserva en `training_run/` tal como lo escribió el código original. Los ficheros en el formato del código original están en la revisión `original-format`; `canvit-pytorch` lee los de `main`.

## Capacidades

- Selección activa de viewpoints: puntúa candidatos de centro y escala sobre el canvas y elige el de mayor score para el siguiente glimpse.
- Rollout de políticas de visión: ejecuta secuencias de `num_glimpses` pasos sobre una escena preprocesada de 512 × 512.
- Integración con segmentación semántica ADE20K: el estado final del canvas se decodifica a 64 × 64 etiquetas de clase mediante el probe congelado.
- Optimización de información: la política está entrenada para minimizar la entropía cruzada del probe, es decir, para maximizar la información útil adquirida por glimpse.
- Ejecución en CPU: el ejemplo de la model card usa `torch.device("cpu")`, lo que sugiere que la inferencia es viable sin GPU.
- No soporta tool calling, agentes multi-step en el sentido de LLM, ni capacidades multilingües: es un módulo de visión especializado.

## Casos de uso

- Investigación en visión activa: reproducir los experimentos del paper CanViT (NeurIPS 2026) evaluando cómo una política aprendida selecciona regiones informativas frente a políticas heurísticas o aleatorias.
- Segmentación semántica con presupuesto limitado de cómputo: usar la política para decidir qué 5 regiones de 128 px observar en una escena de 512 px, reduciendo el coste frente a procesar la imagen completa, y decodificar el canvas resultante con el probe ADE20K.
- Estudio de estrategias de exploración visual: comparar la política Q-learning con baselines (barrido, aleatorio, centro) midiendo la entropía cruzada de validación tras cada glimpse (0,7649 → 0,6654 en 5 pasos).
- Prototipado de sistemas de percepción embebida: el tamaño reducido (5,7 M de parámetros, repo de 0,1 GB) y la viabilidad en CPU permiten desplegar el pipeline en entornos con recursos limitados para experimentación.
- Generación de datasets de trayectorias visuales: el rollout produce secuencias de viewpoints (centro fila/columna y escala) que pueden usarse como datos de entrenamiento para otras políticas o para análisis de atención visual.
- Educación y divulgación: ejemplo didáctico de cómo se combina un modelo fundacional de visión con una política de RL para resolver una tarea downstream concreta (segmentación ADE20K).

## Benchmarks y rendimiento

La model card no reporta métricas estándar de benchmarks (MMLU, HumanEval, GSM8K, etc.), ya que no es un modelo de lenguaje. El único dato de rendimiento publicado es la evolución de la entropía cruzada media de validación ADE20K tras cada glimpse elegido por la política:

| Glimpse | Entropia cruzada de validacion ADE20K |
|---|---|
| 1 | 0,7649 |
| 2 | 0,7149 |
| 3 | 0,6886 |
| 4 | 0,6742 |
| 5 | 0,6654 |

No se han publicado resultados comparativos frente a otras políticas (aleatoria, barrido, centro) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,7 M de parámetros en fp32 el peso ocupa aproximadamente 23 MB, más el observer CanViT-B y el probe congelados (tamaño no especificado en la información disponible).
- GPU recomendadas: no se especifican; el ejemplo oficial usa CPU (`torch.device("cpu")`).
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU, siempre que el observer CanViT-B y el probe quepan en memoria.
- Opciones de despliegue: librería `canvit-pytorch>=0.3` (instalable con `uv add`), con la clase `LearnedPolicy` y el método `rollout`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre políticas de visión activa comparables en la documentación proporcionada. La model card referencia el ecosistema CanViT (checkpoints en `huggingface.co/canvit`), pero no ofrece comparativas con otras políticas aprendidas ni con alternativas de la misma categoría.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qpolicy-ade20k-c64-t5-qband-2026-07-04-s0 | 5,67 M | canvas 64 × 64 | CE validación 0,6654 tras 5 glimpses | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo de visión especializado, no un LLM: no genera texto, no razona en lenguaje natural ni soporta tool calling.
- La política está entrenada exclusivamente para el observer CanViT-B concreto y su probe ADE20K congelados; no es transferible a otros observers o tareas sin reentrenamiento.
- El dominio de entrenamiento es ADE20K (escenas interiores y exteriores de `zhoubolei/scene_parse_150`); el rendimiento fuera de esa distribución no está documentado.
- El rendimiento se mide únicamente por entropía cruzada del probe, no por métricas de segmentación estándar (mIoU, pixel accuracy) en la información disponible.
- Aunque la licencia del checkpoint es MIT, el modelo base CanViT-B se preentrenó por destilación desde DINOv3, sujeto a la DINOv3 License; el uso comercial puede requerir revisar dicha licencia.
- El registro de entrenamiento se conserva en `training_run/` y los ficheros originales en la revisión `original-format`; la compatibilidad con `canvit-pytorch` depende de la revisión `main`.
- No hay información sobre sesgos, robustez ante dominios adversos ni comportamiento en producción a gran escala.
- Los resultados de búsqueda web proporcionados no son relevantes para este modelo (tratan sobre agregadores DEX de criptomonedas) y no se han utilizado.

## Enlaces

- Hugging Face: https://huggingface.co/canvit/qpolicy-ade20k-c64-t5-qband-2026-07-04-s0
- Modelo base (observer): https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02
- Probe ADE20K: https://huggingface.co/canvit/probe-ade20k-40k-s512-c64-in21k
- Paper (NeurIPS 2026, OpenReview): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- Checkpoints CanViT: https://huggingface.co/canvit
- DINOv3 License: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
