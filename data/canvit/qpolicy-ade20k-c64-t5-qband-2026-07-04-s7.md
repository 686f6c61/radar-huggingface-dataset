# canvit/qpolicy-ade20k-c64-t5-qband-2026-07-04-s7

## Resumen

`qpolicy-ade20k-c64-t5-qband-2026-07-04-s7` es una política de visión aprendida (learned viewing policy) desarrollada por el autor `canvit` para el modelo de visión activa CanViT-B (Canvas Vision Transformer). No es un modelo de lenguaje ni un modelo generativo de imágenes: es un módulo de decisión que, dado el estado de un lienzo (canvas) de 64 × 64 donde CanViT-B va acumulando lo que ha visto, puntúa candidatos de viewpoint y selecciona el siguiente que debe observar el modelo congelado. Se entrenó mediante Q-learning para elegir los viewpoints cuyos glimpses reducen más la entropía cruzada de una sonda (probe) de segmentación semántica ADE20K.

El modelo resuelve un problema concreto dentro del paradigma de visión activa: en lugar de procesar la imagen completa a resolución fija, CanViT observa la escena mediante una secuencia de vistazos (glimpses) y los integra en un canvas de memoria. La política decide dónde mirar a continuación. Con solo 5.674.904 parámetros (5,7 M) y un repo de 0,1 GB, es un componente ligero que se acopla a un backbone congelado, no un modelo autónomo.

Es relevante porque ejemplifica una línea de investigación emergente (paper en NeurIPS 2026) sobre modelos de visión activa como alternativa a los transformers de visión de atención densa. El checkpoint corresponde a la semilla 7 de un barrido, con 5 glimpses por episodio, candidatos de 16 × 16 centros a escalas 0,5 y 0,25, y selección del paso 8.000 por menor entropía cruzada de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de Q-learning sobre Vision Transformer (CanViT-B congelado, active-vision) |
| Parametros totales | 5.674.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (canvas de 64 × 64, escenas de 512 px, glimpses de 128 px) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT (CanViT base destilado de DINOv3, sujeto a DINOv3 License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La política opera sobre el estado del canvas de CanViT-B, un Canvas Vision Transformer que construye una representación de escena completa a partir de una secuencia de glimpses. El backbone observador (`canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02`) y la sonda ADE20K (`probe-ade20k-40k-s512-c64-in21k`) permanecen congelados durante el entrenamiento de la política. La política puntúa candidatos definidos como 16 × 16 centros a cada una de dos escalas (0,5 y 0,25), y CanViT-B observa a continuación el candidato de mayor puntuación.

El entrenamiento se realizó mediante Q-learning, con episodios de 5 glimpses sobre las escenas de entrenamiento de ADE20K, semilla 7. El objetivo es seleccionar los viewpoints cuyos glimpses reducen más la entropía cruzada de la sonda de segmentación. Se seleccionó el paso 8.000 por presentar la menor entropía cruzada media de validación tras los glimpses elegidos por la política. La entropía cruzada de validación tras cada glimpse fue de 0,7649, 0,7149, 0,6888, 0,6756 y 0,6667 respectivamente, lo que muestra una reducción monótona a lo largo de la secuencia. El registro completo del entrenamiento se conserva en `training_run/` en el formato original del código. CanViT se preentrenó por destilación desde DINOv3.

## Capacidades

- Selección de viewpoints: puntúa candidatos de 16 × 16 centros a escalas 0,5 y 0,25 sobre escenas de 512 px.
- Rollout de políticas: ejecuta secuencias de `num_glimpses` vistazos sobre una escena preprocesada.
- Integración con sonda de segmentación: el canvas resultante alimenta una sonda ADE20K que produce un mapa de 64 × 64 clases.
- Visión activa: decide dónde mirar para maximizar la reducción de incertidumbre de la tarea downstream.
- Sin tool calling, sin function calling, sin capacidades de agente en el sentido de LLM.
- Sin capacidades multilingües ni generación de texto.
- Sin modo thinking, visión generativa ni audio.

## Casos de uso

- Segmentación semántica eficiente en resolución: usar la política para seleccionar los 5 glimpses que más reducen la entropía de la sonda ADE20K, obteniendo un mapa de 64 × 64 clases con un coste de observación muy inferior al de procesar la escena completa a alta resolución.
- Investigación en visión activa: servir como baseline reproducible (semilla 7, paso 8.000) para comparar estrategias de selección de viewpoints en el paradigma CanViT.
- Prototipado de pipelines de percepción con presupuesto limitado: en robótica o drones donde el coste de adquirir cada vistazo es alto, la política prioriza las regiones con mayor ganancia de información.
- Evaluación de sondas de segmentación: el canvas resultante permite medir cómo afecta la política de observación a la calidad de la sonda congelada, aislando el efecto de la selección de viewpoints.
- Docencia y reproducción de experimentos: el repo incluye el registro de entrenamiento original en `training_run/`, útil para estudiar el proceso de Q-learning aplicado a visión.
- Integración como componente de un sistema mayor: al ser un módulo de 5,7 M de parámetros, puede incrustarse en pipelines PyTorch existentes que ya usen CanViT-B sin reentrenar el backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la entropía cruzada de validación tras cada glimpse:

| Paso | Entropia cruzada de validacion |
|---|---|
| Tras glimpse 1 | 0,7649 |
| Tras glimpse 2 | 0,7149 |
| Tras glimpse 3 | 0,6888 |
| Tras glimpse 4 | 0,6756 |
| Tras glimpse 5 | 0,6667 |

No se proporcionan comparaciones con otras políticas ni métricas como mIoU, precisión o recall.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint pesa 0,1 GB y tiene 5,7 M de parámetros, por lo que cabe holgadamente en cualquier GPU consumer (incluso en CPU, como muestra el ejemplo de la model card con `torch.device("cpu")`).
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para rollouts por lotes, cualquier GPU moderna (RTX 3060 o superior) es suficiente.
- Cabe en GPU consumer: sí, en todas.
- Opciones de despliegue: librería `canvit-pytorch>=0.3` (instalable con `uv add`), con `LearnedPolicy.from_pretrained`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas de visión activa comparables ni resultados frente a alternativas.

## Limitaciones y advertencias

- Es una política específica para ADE20K y para el backbone CanViT-B congelado con el que fue entrenada; no es un modelo generalista ni transferible sin reentrenamiento.
- Solo produce selección de viewpoints; la segmentación la realiza la sonda ADE20K congelada, no la política.
- Sesgos conocidos: no documentados, pero hereda los del dataset ADE20K (scene_parse_150) y los del backbone destilado de DINOv3.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero la política puede elegir viewpoints subóptimos fuera de la distribución de escenas de entrenamiento.
- Limitaciones de contexto o idioma: no hay contexto lingüístico; el alcance visual está fijado a escenas de 512 px, glimpses de 128 px y canvas de 64 × 64.
- Restricciones de licencia: el checkpoint es MIT, pero el backbone CanViT se destiló de DINOv3, liberado bajo la DINOv3 License; conviene revisar esa licencia para uso comercial del pipeline completo.
- Caveat para producción: el checkpoint corresponde a una sola semilla (7) de un barrido; no hay garantía de que sea la mejor política y no se reportan métricas de robustez.
- El formato original de los archivos de entrenamiento está en la revisión `original-format`; `canvit-pytorch` lee los de `main`.

## Enlaces

- Hugging Face: https://huggingface.co/canvit/qpolicy-ade20k-c64-t5-qband-2026-07-04-s7
- Modelo base (observador): https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02
- Sonda ADE20K: https://huggingface.co/canvit/probe-ade20k-40k-s512-c64-in21k
- Paper (NeurIPS 2026): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- Todos los checkpoints: https://huggingface.co/canvit
- Dataset: https://huggingface.co/datasets/zhoubolei/scene_parse_150
- DINOv3: https://github.com/facebookresearch/dinov3
