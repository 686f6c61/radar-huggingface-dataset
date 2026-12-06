# canvit/pgpolicy-ade20k-c64-t5-floorband-2026-07-07-s7

## Resumen

pgpolicy-ade20k-c64-t5-floorband-2026-07-07-s7 es una política de visión aprendida para CanViT-B, el Canvas Vision Transformer, un modelo fundacional de visión activa desarrollado por el equipo de CanViT (Yohaï-Eliel Berreby, Sabrina Du, Audrey Durand y B. Suresh Krishna) y presentado en NeurIPS 2026. No es un modelo de lenguaje ni un segmentador autónomo: es un módulo de decisión que puntúa puntos de vista candidatos sobre el lienzo (canvas) de un CanViT-B congelado y selecciona el siguiente lugar donde mirar, de modo que la sonda de segmentación ADE20K reduzca su entropía cruzada con el menor número de vistazos posible.

El modelo resuelve un problema concreto de visión activa: dado un observador con recursos de cómputo limitados por paso, decidir de forma adaptativa qué región de la escena observar a continuación en lugar de procesar la imagen completa de una vez. Se entrena mediante REINFORCE sobre episodios de cinco vistazos con escenas de 512 px, parches de 128 px y un lienzo de 64 × 64, empleando el conjunto de entrenamiento de ADE20K (zhoubolei/scene_parse_150).

Con solo 5.543.447 parámetros y un tamaño de repositorio de 0,1 GB, es un componente ligero que se acopla a un backbone CanViT-B preentrenado por destilación desde DINOv3. Su relevancia actual radica en que demuestra que una política de selección de vistazos entrenada con aprendizaje por refuerzo puede mejorar de forma medible la segmentación semántica con presupuesto reducido de observación, y se publica con licencia MIT y código de entrenamiento original incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de selección de vistazos sobre Canvas Vision Transformer (CanViT-B) congelado; puntuación de candidatos y REINFORCE |
| Parametros totales | 5.543.447 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; escenas de 512 px, vistazos de 128 px, lienzo de 64 × 64, episodios de 5 vistazos |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT (CanViT preentrenado por destilación desde DINOv3, sujeto a DINOv3 License) |
| Formato de pesos | safetensors (librería canvit-pytorch; revisión `original-format` con el formato del código de entrenamiento) |

## Arquitectura y entrenamiento

La política opera sobre el canvas de un CanViT-B congelado y su sonda ADE20K (`canvit/probe-ade20k-40k-s512-c64-in21k`), también congelada. CanViT es un modelo de visión activa que percibe una escena mediante una secuencia de vistazos y la memoriza en un lienzo de alcance global. La política puntúa candidatos definidos por 16 × 16 centros en cada una de dos escalas (0,5 y 0,25), y el observador mira a continuación el candidato de mayor puntuación. El objetivo es elegir los vistazos cuyos fragmentos reduzcan más la entropía cruzada de la sonda de segmentación.

El entrenamiento usa REINFORCE con episodios de cinco vistazos sobre las escenas de entrenamiento de ADE20K, semilla 7, y el registro completo del entrenamiento se conserva en `training_run/` tal como lo escribió el código original. El checkpoint seleccionado es el paso 6.000, el de menor entropía cruzada media de validación en ADE20K tras los vistazos elegidos por la política. La entropía cruzada de validación tras cada vistazo es 0,7649, 0,7152, 0,6878, 0,6747 y 0,6657, lo que muestra una mejora monótona decreciente a lo largo del episodio.

## Capacidades

- Selección adaptativa de vistazos: puntúa candidatos de viewpoint (centro y escala) y decide el siguiente lugar a observar.
- Rollout de episodios completos de cinco vistazos sobre escenas de 512 px con vistazos de 128 px.
- Soporte de segmentación semántica ADE20K a través de la sonda acoplada, leyendo las etiquetas del canvas final (64 × 64 clases).
- Integración con el ecosistema canvit-pytorch mediante la clase `LearnedPolicy`.
- No soporta tool calling, function calling ni razonamiento multi-paso en lenguaje natural.
- No dispone de capacidades multilingües, de generación de texto, de código, de matemáticas ni de audio.
- No incorpora modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Segmentación semántica con presupuesto de observación limitado: la política permite que un CanViT-B obtenga etiquetas ADE20K mirando solo cinco regiones de 128 px en lugar de procesar la escena completa, útil en sistemas con cómputo por paso restringido.
- Robótica de percepción activa: un agente con cámara móvil puede usar la política para decidir hacia dónde orientar la siguiente captura y maximizar la información obtenida sobre la escena.
- Exploración de imágenes de alta resolución: en lugar de reescalar una imagen grande, la política selecciona las regiones informativas a escala 0,5 y 0,25 para su análisis detallado.
- Investigación en visión activa: sirve como línea base reproducible (semilla 7, checkpoint en el paso 6.000) para comparar estrategias de selección de vistazos entrenadas con RL.
- Evaluación de arquitecturas de atención eficiente: permite medir cuánta calidad de segmentación se conserva cuando se reduce el número de vistazos, con la curva de entropía cruzada de validación como referencia.
- Docencia y prototipado: al ocupar 0,1 GB y requerir solo la librería canvit-pytorch, se puede ejecutar en CPU para demostrar el bucle percepción-decisión en visión activa.
- Preprocesado inteligente en pipelines de etiquetado: la política puede priorizar regiones de una escena antes de pasarlas a un segmentador más costoso.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estándar (MMLU, HumanEval, GSM8K ni métricas de segmentación tipo mIoU). El único dato de rendimiento proporcionado es la entropía cruzada media de validación en ADE20K tras cada vistazo del episodio:

| Vistazo | Entropía cruzada de validación (ADE20K) |
|---|---|
| 1 | 0,7649 |
| 2 | 0,7152 |
| 3 | 0,6878 |
| 4 | 0,6747 |
| 5 | 0,6657 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint pesa aproximadamente 0,1 GB y la política tiene 5,5 M de parámetros, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch es suficiente. El ejemplo de la model card se ejecuta explícitamente en CPU (`torch.device("cpu")`).
- Cabe en GPU consumer: sí, en cualquier modelo actual (RTX 3060, RTX 4090, etc.), ya que el cuello de botella es el CanViT-B congelado y su sonda, no la política.
- Opciones de despliegue: librería canvit-pytorch (instalación con `uv add "canvit-pytorch>=0.3"`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de políticas de visión activa entrenadas con RL en la documentación proporcionada. Como referencia del ecosistema, la política se apoya en el CanViT-B preentrenado (`canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02`) y en la sonda ADE20K (`canvit/probe-ade20k-40k-s512-c64-in21k`), pero no se ofrecen métricas comparativas frente a otras políticas.

| Modelo | Parámetros | Contexto / configuración | Licencia | Disponibilidad |
|---|---|---|---|---|
| pgpolicy-ade20k-c64-t5-floorband-2026-07-07-s7 | 5,5 M | 5 vistazos, lienzo 64 × 64, escenas 512 px | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo específico de visión: no procesa texto ni lenguaje natural; no debe evaluarse con benchmarks de LLM.
- Dependencia del observador congelado: la política solo funciona acoplada al CanViT-B y a la sonda ADE20K concretos con los que fue entrenada; no es transferible a otros backbones sin reentrenamiento.
- Dominio restringido: entrenada exclusivamente con escenas de ADE20K (interiores y exteriores cotidianos); su comportamiento fuera de esa distribución no está caracterizado.
- Configuración fija: episodios de cinco vistazos, dos escalas (0,5 y 0,25) y rejilla de 16 × 16 centros; no se documenta generalización a otros presupuestos.
- Riesgo de selección subóptima de vistazos: al ser una política estocástica entrenada con REINFORCE, puede elegir viewpoints poco informativos en escenas atípicas.
- Licencia: el checkpoint se publica bajo MIT, pero el CanViT subyacente se preentrenó por destilación desde DINOv3, cuya licencia (DINOv3 License) puede imponer condiciones adicionales al uso comercial del conjunto.
- Sin datos de sesgos, robustez ni evaluación de seguridad publicados.
- No se han publicado métricas de segmentación (mIoU) ni comparativas con otras políticas, lo que limita la evaluación objetiva de su rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/canvit/pgpolicy-ade20k-c64-t5-floorband-2026-07-07-s7
- Modelo base CanViT-B: https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02
- Sonda ADE20K: https://huggingface.co/canvit/probe-ade20k-40k-s512-c64-in21k
- Todos los checkpoints: https://huggingface.co/canvit
- Paper (NeurIPS 2026, OpenReview): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- Dataset ADE20K: https://huggingface.co/datasets/zhoubolei/scene_parse_150
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
