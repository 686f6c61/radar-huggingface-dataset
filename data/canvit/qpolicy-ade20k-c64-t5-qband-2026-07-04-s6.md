# canvit/qpolicy-ade20k-c64-t5-qband-2026-07-04-s6

## Resumen

qpolicy-ade20k-c64-t5-qband-2026-07-04-s6 es una política de visión aprendida (learned viewing policy) para CanViT-B, el Canvas Vision Transformer desarrollado por el grupo de investigación de Yohaï-Eliel Berreby (paper presentado en NeurIPS 2026). No es un modelo generativo de lenguaje ni un modelo multimodal al uso: es un módulo de decisión que, dado el estado de un canvas visual de 64 × 64 y la segmentación que un probe de ADE20K lee de ese canvas, puntúa candidatos de viewpoint y selecciona el siguiente que debe observar el modelo base.

El problema que resuelve es el de la selección activa de dónde mirar. CanViT procesa escenas de 512 px mediante una secuencia de glimpses de 128 px que va depositando en un canvas de memoria; esta política decide qué glimpse aporta más información para la tarea de segmentación semántica ADE20K. Se entrena con Q-learning para minimizar la entropía cruzada del probe tras cada glimpse, y el checkpoint publicado corresponde al paso 7.000 de la semilla 6.

Con 5.674.904 parámetros y un repo de 0,1 GB, es un componente ligero y desacoplado del backbone congelado. Su relevancia es doble: por un lado ilustra el paradigma de visión activa (no procesar toda la imagen a resolución completa, sino elegir dónde mirar); por otro, demuestra que una política de 5,7 M de parámetros puede reducir de forma medible la incertidumbre de un probe de segmentación con solo cinco glimpses.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de selección de viewpoints (Q-learning) sobre canvas de CanViT-B; backbone observer congelado |
| Parametros totales | 5.674.904 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; episodios de 5 glimpses sobre escenas de 512 px con canvas de 64 × 64 |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT (con la salvedad de la licencia DINOv3 del modelo base) |
| Formato de pesos | safetensors |
| Modelo base | canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02 |
| Probe asociado | canvit/probe-ade20k-40k-s512-c64-in21k (congelado) |
| Dataset de entrenamiento | zhoubolei/scene_parse_150 (ADE20K) |
| Resolución de escena / glimpse | 512 px / 128 px |
| Canvas | 64 × 64 |
| Candidatos por paso | 16 × 16 centros a escalas 0,5 y 0,25 |
| Objetivo de entrenamiento | Q-learning |
| Paso seleccionado | 7.000 (menor entropía cruzada media en validación ADE20K) |
| Librería | canvit-pytorch (>= 0.3) |
| Tamaño del repo | 0,1 GB |

## Arquitectura y entrenamiento

La política opera sobre el estado del canvas de CanViT-B, que actúa como observer congelado junto con su probe de segmentación ADE20K. En cada paso, la política recibe el canvas actual y la lectura del probe, y puntúa un conjunto discreto de candidatos: 16 × 16 centros a escala 0,5 y 16 × 16 a escala 0,25. El candidato de mayor puntuación determina el siguiente glimpse de 128 px que el observer incorpora al canvas. El entrenamiento es de Q-learning, con recompensa implícita en la reducción de la entropía cruzada del probe de segmentación.

Los episodios de entrenamiento constan de 5 glimpses sobre escenas del split de entrenamiento de ADE20K, con semilla 6. El checkpoint publicado es el paso 7.000, elegido por menor entropía cruzada media en validación tras los glimpses seleccionados. Las entropías cruzadas de validación tras cada glimpse son 0,7649, 0,7148, 0,6891, 0,6743 y 0,6658, lo que muestra una mejora monótona y decreciente, coherente con un rendimiento informativo marginal menguante. El registro completo del entrenamiento se conserva en el directorio `training_run/` del repo, en el formato original del código.

El modelo base CanViT se preentrena por destilación desde DINOv3, lo que condiciona la licencia efectiva del conjunto (ver limitaciones).

## Capacidades

- Selección activa de viewpoints: puntúa candidatos de posición y escala y elige el siguiente glimpse a observar.
- Segmentación semántica ADE20K indirecta: el probe congelado lee 150 clases del canvas de 64 × 64; la política optimiza esa lectura.
- Rollout multi-paso: la API `policy.rollout(scene, num_glimpses=5)` ejecuta la secuencia completa de observaciones y devuelve los estados intermedios.
- Razonamiento visual iterativo: cada decisión depende del canvas acumulado, no solo del último glimpse.
- Integración con `canvit-pytorch`: carga mediante `LearnedPolicy.from_pretrained` y funciona en CPU o GPU.
- No soporta tool calling, function calling, agentes textuales, multilingüismo, visión generativa, audio ni modo thinking; es un módulo de control visual, no un modelo de lenguaje.

## Casos de uso

- Segmentación semántica eficiente en edge: en lugar de procesar la imagen completa a alta resolución, la política selecciona cinco regiones de 128 px, reduciendo el coste computacional del observer en escenarios con presupuesto de cómputo limitado.
- Investigación en visión activa: sirve como baseline reproducible (semilla 6, paso 7.000, registro completo) para comparar estrategias de selección de viewpoints en ADE20K.
- Preprocesado para pipelines de percepción robótica: un robot con cámara fija puede usar la política para decidir qué zonas de la escena revisar antes de ejecutar una tarea de segmentación.
- Compresión de atención en modelos de visión: permite estudiar cuánta información de una escena de 512 px se retiene con solo cinco glimpses de 128 px y un canvas de 64 × 64.
- Evaluación de probes de segmentación: al medir la entropía cruzada tras cada glimpse, sirve para diagnosticar la calidad del probe `probe-ade20k-40k-s512-c64-in21k` de forma controlada.
- Docencia y reproducción de Q-learning aplicado a visión: el código de entrenamiento original está incluido en el repo, lo que facilita reproducir el experimento con la misma semilla.
- Generación de datasets de trayectorias visuales: el rollout produce secuencias de centros y escalas que pueden usarse como datos de entrenamiento para otras políticas.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son las entropías cruzadas de validación ADE20K tras cada glimpse para el checkpoint seleccionado:

| Glimpse | Entropía cruzada de validación |
|---|---|
| 1 | 0,7649 |
| 2 | 0,7148 |
| 3 | 0,6891 |
| 4 | 0,6743 |
| 5 | 0,6658 |

No se han publicado resultados comparativos con otras políticas, métricas mIoU ni comparaciones con modelos de segmentación estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para la política: inferior a 1 GB en precisión de entrenamiento (5,7 M de parámetros); el consumo dominante proviene del observer CanViT-B y del probe congelados.
- VRAM estimada para el sistema completo: no disponible con precisión; depende del backbone CanViT-B (ViT-B/16 con canvas de 64 × 64) y del probe ADE20K, ambos congelados.
- GPU recomendadas: cualquier GPU con suficiente memoria para el backbone; para la política sola basta CPU, como muestra el ejemplo de la model card (`torch.device("cpu")`).
- Cabe en GPU de consumo: sí para la política; el sistema completo probablemente también en RTX 4090 y similares, aunque no se dispone de cifras oficiales.
- Opciones de despliegue: `canvit-pytorch >= 0.3` (instalación vía `uv add`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre políticas de visión activa comparables publicadas con métricas equivalentes. Como referencia estructural, el modelo se apoya en el backbone CanViT-B, cuyo tamaño (ViT-B/16) es comparable a otros ViT-B de visión, pero la política en sí (5,7 M de parámetros) no tiene equivalentes directos documentados en la información proporcionada.

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia |
|---|---|---|---|---|
| qpolicy-ade20k-c64-t5-qband-2026-07-04-s6 | 5,7 M (política) | Escenas 512 px, canvas 64 × 64, 5 glimpses | Selección de viewpoints para segmentación ADE20K | MIT |
| CanViT-B (base) | no disponible en la información | Escenas 512 px, glimpses 128 px | Visión activa (backbone) | MIT (con DINOv3) |
| Otras políticas de visión activa | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Específica de ADE20K: la política está entrenada y evaluada únicamente sobre `zhoubolei/scene_parse_150`; su generalización a otros dominios visuales no está documentada.
- Dependencia dura del observer y el probe congelados: debe usarse con `canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02` y `probe-ade20k-40k-s512-c64-in21k`; con otros checkpoints las puntuaciones carecen de sentido.
- Presupuesto fijo de cinco glimpses: el checkpoint seleccionado se optimizó para episodios de 5 pasos; su comportamiento con horizontes distintos no está validado.
- Licencia heredada: aunque el repo declara MIT, el modelo base CanViT se destila de DINOv3, cuya licencia (DINOv3 License) puede imponer restricciones adicionales al uso comercial del conjunto; conviene revisarla antes de producción.
- Sin datos de sesgo, robustez ni alucinación: al no ser un modelo generativo, el riesgo de alucinación textual no aplica, pero no se han publicado análisis de sesgo visual ni de robustez ante distribuciones fuera de dominio.
- Sin benchmarks comparativos: no hay métricas mIoU ni comparaciones con políticas alternativas, lo que limita la evaluación objetiva de su calidad relativa.
- Reproducibilidad dependiente de la semilla: el checkpoint corresponde a la semilla 6 y al paso 7.000; otras semillas pueden dar resultados distintos y no se documenta su variabilidad.
- Idiomas no aplicables: el modelo no procesa texto, por lo que la ausencia de soporte multilingüe no es una limitación funcional sino una característica del dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/canvit/qpolicy-ade20k-c64-t5-qband-2026-07-04-s6
- Modelo base: https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02
- Probe ADE20K: https://huggingface.co/canvit/probe-ade20k-40k-s512-c64-in21k
- Paper (NeurIPS 2026, OpenReview): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- Checkpoints CanViT: https://huggingface.co/canvit
- DINOv3 (modelo del que se destila CanViT): https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
