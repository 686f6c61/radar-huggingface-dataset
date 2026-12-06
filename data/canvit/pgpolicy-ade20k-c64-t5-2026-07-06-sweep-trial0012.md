# canvit/pgpolicy-ade20k-c64-t5-2026-07-06-sweep-trial0012

## Resumen

El modelo `pgpolicy-ade20k-c64-t5-2026-07-06-sweep-trial0012` es una política de visión aprendida (learned viewing policy) desarrollada por el usuario canvit, diseñada para operar sobre el modelo base CanViT-B, un Canvas Vision Transformer de visión activa. No es un modelo de lenguaje ni un modelo generativo de propósito general: es un módulo de decisión que, dado un lienzo (canvas) de escena procesado por el observador congelado CanViT-B, puntúa candidatos de puntos de vista y selecciona el siguiente glimpse que maximiza la reducción de la entropía cruzada de una sonda de segmentación semántica ADE20K. El modelo tiene 5.543.447 parámetros totales y se distribuye en formato safetensors bajo licencia MIT.

La relevancia de este checkpoint es acotada y específica: forma parte de un barrido de hiperparámetros (sweep) del proyecto CanViT, presentado en NeurIPS 2026, que propone un paradigma de visión activa donde el modelo percibe una escena a través de una secuencia de vistazos y la memoriza en un lienzo de escena. Esta política concreta fue entrenada con REINFORCE para el conjunto de datos ADE20K (scene_parse_150), con episodios de 5 glimpses, escenas de 512 px, glimpses de 128 px y un canvas de 64 × 64.

Se trata de un artefacto de investigación reproducible (semilla 0, paso 3.000 seleccionado por menor entropía cruzada de validación) más que de un componente listo para producción. Su interés principal reside en demostrar que una política de selección de puntos de vista entrenada por refuerzo puede mejorar la segmentación semántica con un presupuesto fijo de vistazos, y en servir como referencia para quienes investigan visión activa, atención selectiva y eficiencia computacional en percepción visual.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de selección de puntos de vista sobre Canvas Vision Transformer (CanViT-B); puntuación de candidatos y selección del de mayor score |
| Parametros totales | 5.543.447 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre escenas de 512 px con canvas de 64 × 64) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Librería | canvit-pytorch (>= 0.3) |
| Modelo base | canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02 |
| Dataset de entrenamiento | zhoubolei/scene_parse_150 (ADE20K) |
| Pipeline | reinforcement-learning |
| Tamaño del repo | 0.1 GB |
| Descargas | 78 |
| Fecha de creación | 2026-07-06 |
| Última actualización | 2026-11-19 |

## Arquitectura y entrenamiento

La política se apoya en un observador congelado, CanViT-B, un Canvas Vision Transformer que procesa una escena de 512 px mediante una secuencia de glimpses de 128 px y acumula la información en un lienzo de 64 × 64. Sobre ese lienzo opera una sonda de segmentación semántica ADE20K (canvit/probe-ade20k-40k-s512-c64-in21k), también congelada. La política aprendida puntúa candidatos de puntos de vista definidos por 16 × 16 centros en cada una de dos escalas (0,5 y 0,25) y selecciona el candidato de mayor puntuación como siguiente vistazo. El modelo tiene 5.543.447 parámetros, un tamaño coherente con un módulo de puntuación ligero acoplado a un backbone visual mucho mayor que permanece fijo.

El entrenamiento emplea REINFORCE, un algoritmo de gradiente de política, con el objetivo de elegir los puntos de vista cuyos glimpses reduzcan más la entropía cruzada de la sonda. Los episodios constan de 5 glimpses sobre escenas de entrenamiento de ADE20K, con semilla 0. El checkpoint seleccionado corresponde al paso 3.000, escogido por presentar la menor entropía cruzada media de validación tras los glimpses elegidos por la política. La entropía cruzada de validación tras cada glimpse fue de 0,7649, 0,7149, 0,6887, 0,6748 y 0,6664 respectivamente, lo que evidencia una mejora monotónica conforme se acumulan vistazos. El registro completo del entrenamiento se conserva en el directorio `training_run/` tal como lo escribió el código original, y los ficheros en el formato del código de entrenamiento permanecen en la revisión `original-format`.

## Capacidades

- Selección activa de puntos de vista: puntúa candidatos de centro y escala y elige el siguiente glimpse de mayor score sobre el canvas de CanViT-B.
- Segmentación semántica indirecta: la política no segmenta por sí misma, pero su objetivo es reducir la entropía cruzada de la sonda ADE20K que lee del canvas, mejorando la calidad de la segmentación resultante.
- Planificación de secuencia de vistazos: ejecuta rollouts de un número configurable de glimpses (por ejemplo, 5) sobre una escena preprocesada.
- Integración con el ecosistema canvit-pytorch: se carga mediante `LearnedPolicy.from_pretrained` y se usa junto con el modelo y la sonda con los que fue entrenada.
- Reproducibilidad de investigación: incluye el registro de entrenamiento y una revisión en formato original para replicar el pipeline.
- Sin capacidades de lenguaje, tool calling, agentes multi-paso, visión generativa ni audio: es un módulo de política visual especializado.

## Casos de uso

- Investigación en visión activa: permite estudiar cómo una política entrenada por refuerzo selecciona vistazos para maximizar la información adquirida, sirviendo de línea base reproducible (semilla 0, paso 3.000) en experimentos de atención selectiva.
- Segmentación semántica con presupuesto limitado de cómputo: en escenarios donde solo se pueden procesar unos pocos glimpses de alta resolución, la política elige las regiones más informativas para la sonda ADE20K, reduciendo la entropía cruzada de 0,7649 a 0,6664 en cinco pasos.
- Evaluación comparativa de políticas de viewing: al ser un checkpoint de un sweep de hiperparámetros, se usa como referencia frente a otras variantes del barrido para medir el impacto de la configuración en la calidad de segmentación.
- Sistemas de percepción con ancho de banda restringido: en robótica o cámaras con recursos limitados, una política de este tipo podría decidir qué regiones de la escena capturar o procesar primero, aunque requeriría adaptación y validación fuera del dominio ADE20K.
- Docencia y reproducción de experimentos de RL aplicado a visión: el código de ejemplo de la model card permite ejecutar un rollout completo y visualizar centros y escalas de cada vistazo, útil para formación en reinforcement learning y visión por computador.
- Desarrollo de pipelines de segmentación adaptativa: integrada en un sistema que combine CanViT-B con la sonda ADE20K, la política puede orquestar la adquisición de información antes de emitir etiquetas por píxel en un canvas de 64 × 64.

## Benchmarks y rendimiento

La información disponible solo proporciona la entropía cruzada de validación tras cada glimpse elegido por la política, no benchmarks estándar comparativos (MMLU, HumanEval, GSM8K no aplican a este modelo).

| Metrica | Valor |
|---|---|
| Entropía cruzada de validación tras glimpse 1 | 0,7649 |
| Entropía cruzada de validación tras glimpse 2 | 0,7149 |
| Entropía cruzada de validación tras glimpse 3 | 0,6887 |
| Entropía cruzada de validación tras glimpse 4 | 0,6748 |
| Entropía cruzada de validación tras glimpse 5 | 0,6664 |
| Paso de entrenamiento seleccionado | 3.000 |

No se han publicado resultados de benchmarks estándar (mIoU, precisión por clase, comparación con políticas aleatorias o heurísticas) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint de la política ocupa 0,1 GB en safetensors y tiene 5,5 M de parámetros, por lo que la política en sí es trivial en memoria. Sin embargo, el uso real requiere cargar el observador CanViT-B congelado y la sonda ADE20K, cuyo consumo no se detalla en la información disponible.
- GPU recomendadas: no disponible en la información proporcionada; el ejemplo de la model card ejecuta el rollout en CPU (`torch.device("cpu")`), lo que sugiere que la política es ligera, aunque el backbone visual puede beneficiarse de GPU.
- ¿Cabe en GPU de consumo? La política sola sí; el conjunto con CanViT-B y la sonda no está cuantificado en la información disponible.
- Opciones de despliegue: la librería canvit-pytorch (>= 0.3), instalable con `uv add "canvit-pytorch>=0.3"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas de visión activa sobre CanViT u otros backbones), ni datos de rendimiento de alternativas. El propio proyecto CanViT publica otros checkpoints en huggingface.co/canvit, pero no se detallan sus métricas en la información disponible.

## Limitaciones y advertencias

- Modelo de investigación, no de producción: es un checkpoint de un sweep de hiperparámetros (trial0012, semilla 0) y no se ha validado fuera del dominio ADE20K ni con el observador y la sonda distintos a los de entrenamiento.
- Dependencia estricta del observador y la sonda: debe usarse con el CanViT-B y la sonda ADE20K con los que fue entrenado; no es un módulo autónomo ni transferible sin reentrenamiento.
- Sin capacidades lingüísticas ni multimodales generales: no procesa texto, audio ni instrucciones; su alcance es la selección de vistazos para segmentación.
- Riesgo de sobreajuste al conjunto ADE20K: el objetivo se define sobre la entropía cruzada de una sonda concreta, por lo que su generalización a otras tareas o datasets es incierta.
- Idiomas: no aplica; no hay información sobre sesgos lingüísticos ni culturales, pero los sesgos del dataset ADE20K (composición de escenas, anotaciones) pueden propagarse a la política.
- Restricciones de licencia: la política es MIT, pero CanViT se preentrena por destilación de DINOv3, distribuido bajo la DINOv3 License; el uso comercial del conjunto puede estar sujeto a las condiciones de esa licencia, que conviene revisar.
- Sin datos de benchmarks estándar ni de latencia: no es posible estimar su rendimiento comparado con alternativas sin ejecutar los experimentos.
- Número de descargas bajo (78) y sin likes: comunidad pequeña, menor probabilidad de soporte o mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/canvit/pgpolicy-ade20k-c64-t5-2026-07-06-sweep-trial0012
- Modelo base: https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02
- Sonda ADE20K: https://huggingface.co/canvit/probe-ade20k-40k-s512-c64-in21k
- Paper (NeurIPS 2026): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- Todos los checkpoints: https://huggingface.co/canvit
- Dataset: https://huggingface.co/datasets/zhoubolei/scene_parse_150
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
