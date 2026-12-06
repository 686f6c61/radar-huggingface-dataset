# canvit/pgpolicy-ade20k-c64-t5-floorband-2026-07-07-s1

## Resumen

pgpolicy-ade20k-c64-t5-floorband-2026-07-07-s1 es una política de visión aprendida (learned viewing policy) para el modelo CanViT-B, un transformer de visión de tipo "canvas" orientado a visión activa. La desarrolla el equipo CanViT (autores: Berreby, Du, Durand y Krishna, vinculados a la publicación en NeurIPS 2026). No es un modelo generativo de lenguaje: su función es decidir, dado el estado actual del canvas y la segmentación leída por una sonda ADE20K congelada, qué región de la escena observar a continuación. El modelo resuelve el problema de selección secuencial de puntos de vista en visión activa, donde un agente debe elegir qué "glimpse" (vista parcial) aporta más información para reducir la incertidumbre de la tarea.

Técnicamente es un módulo pequeño (5.543.447 parámetros, unos 0.1 GB en safetensors) que se apoya en dos componentes congelados: el backbone CanViT-B preentrenado (canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16) y la sonda de segmentación ADE20K (probe-ade20k-40k-s512-c64-in21k). La política opera sobre escenas de 512 px, con glimpses de 128 px y un canvas de 64×64, eligiendo entre candidatos de 16×16 centros en dos escalas (0.5 y 0.25). Se entrena mediante REINFORCE para maximizar la reducción de la entropía cruzada de la sonda.

Su relevancia es metodológica: demuestra que una política de selección de vistas entrenada por refuerzo puede mejorar de forma medible la segmentación semántica sobre ADE20K con solo cinco glimpses, reduciendo la entropía cruzada de validación de 0.7649 a 0.6651. Es un checkpoint de investigación (semilla 1) pensado para reproducibilidad y para integrarse en el ecosistema canvit-pytorch, no un modelo de producción generalista.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de visión sobre canvas (CanViT); backbone Vision Transformer con canvas y sonda de segmentación congelados |
| Parametros totales | 5.543.447 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre escenas de 512 px con canvas de 64×64) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT (el backbone CanViT se destila de DINOv3, sujeto a DINOv3 License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La política se construye sobre CanViT, un "Canvas Vision Transformer" de visión activa: el modelo percibe una escena mediante una secuencia de glimpses y acumula la información en un canvas de ámbito global. El observador (CanViT-B preentrenado) y la sonda ADE20K están congelados durante el entrenamiento de la política; solo se entrena el módulo de selección de puntos de vista. La entrada es una escena RGB de 512 px; los glimpses son de 128 px y el canvas resultante es de 64×64. El espacio de acciones son 16×16 centros candidatos en cada una de dos escalas (0.5 y 0.25).

El entrenamiento usa REINFORCE con episodios de cinco glimpses sobre las escenas de entrenamiento de ADE20K (dataset zhoubolei/scene_parse_150), con semilla 1. La recompensa se define implícitamente como la reducción de la entropía cruzada de la sonda de segmentación tras cada glimpse. El paso seleccionado es el 6.000, elegido por la menor entropía cruzada media de validación tras los glimpses elegidos por la política. La evolución de la entropía cruzada de validación tras cada glimpse es 0.7649, 0.7151, 0.6882, 0.6751 y 0.6651. El registro completo del entrenamiento se conserva en el directorio `training_run/` tal como lo escribió el código original.

## Capacidades

- Selección secuencial de puntos de vista (viewpoint selection) sobre escenas de 512 px con canvas de 64×64.
- Planificación de hasta cinco glimpses por episodio, eligiendo centro y escala de cada vista.
- Segmentación semántica ADE20K indirecta: la sonda congelada produce etiquetas de 64×64 clases tras el rollout.
- Integración con el ecosistema canvit-pytorch mediante `LearnedPolicy` y `policy.rollout(...)`.
- No soporta generación de texto, tool calling, agentes conversacionales ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking mode), visión general, audio ni otras modalidades más allá de la visión activa.

## Casos de uso

- Investigación en visión activa: permite reproducir y comparar políticas de selección de vistas sobre ADE20K usando el backbone CanViT-B congelado, sirviendo como línea base para nuevas políticas de refuerzo.
- Segmentación semántica con presupuesto limitado de cómputo: en escenarios donde solo se pueden observar cinco regiones de una imagen, la política elige las más informativas para reducir la entropía de la sonda.
- Robótica con percepción selectiva: un agente con cámara móvil puede usar la política para decidir hacia dónde apuntar en cada paso, priorizando regiones que maximicen la información de segmentación.
- Evaluación de estrategias de muestreo visual: sirve para comparar políticas aprendidas frente a heurísticas (barrido, muestreo aleatorio, cobertura uniforme) en tareas de parsing de escenas.
- Docencia y divulgación sobre RL aplicado a visión: el modelo es pequeño (5,5 M de parámetros) y el código de entrenamiento está disponible, lo que facilita experimentos reproducibles en entornos académicos.
- Prototipado de pipelines de segmentación eficiente: permite integrar un módulo de selección de vistas en sistemas existentes de segmentación ADE20K sin reentrenar el backbone ni la sonda.
- Estudio de robustez y sesgos de políticas de refuerzo: al ser un checkpoint con semilla fija, facilita análisis de varianza entre semillas y de sensibilidad a la recompensa.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Entropía cruzada de validación tras glimpse 1 | 0.7649 |
| Entropía cruzada de validación tras glimpse 2 | 0.7151 |
| Entropía cruzada de validación tras glimpse 3 | 0.6882 |
| Entropía cruzada de validación tras glimpse 4 | 0.6751 |
| Entropía cruzada de validación tras glimpse 5 | 0.6651 |
| Paso de entrenamiento seleccionado | 6.000 |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) ni métricas de segmentación como mIoU.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint pesa unos 0.1 GB en safetensors y el modelo tiene 5,5 M de parámetros. El backbone CanViT-B y la sonda congelados añaden memoria adicional según su tamaño, que no se especifica en la información disponible.
- GPU recomendadas: cualquier GPU con suficiente memoria para el backbone CanViT-B; el ejemplo de la model card ejecuta la política en CPU (`torch.device("cpu")`), lo que sugiere que la inferencia es viable sin GPU dedicada.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo moderna (RTX 3060 o superior), aunque el requisito real depende del backbone congelado.
- Opciones de despliegue: librería canvit-pytorch (>=0.3), instalable con `uv add "canvit-pytorch>=0.3"`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de política de visión activa comparables ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Modelo de investigación: es un checkpoint de una sola semilla (seed 1) y un único paso de entrenamiento (6.000), no validado para producción.
- Dependencia de componentes congelados: requiere el backbone CanViT-B y la sonda ADE20K concretos con los que fue entrenado; no es un modelo autónomo.
- Dominio restringido: entrenado exclusivamente sobre ADE20K (scene_parse_150); su comportamiento fuera de ese dominio no está caracterizado.
- Sin capacidades de lenguaje: no procesa texto, no soporta tool calling ni agentes conversacionales; no debe evaluarse con benchmarks de NLP.
- Licencia: el checkpoint es MIT, pero el backbone CanViT se destila de DINOv3, liberado bajo la DINOv3 License, cuyos términos pueden imponer restricciones adicionales al uso comercial del conjunto.
- Riesgo de sesgos: no documentado en la información disponible; al entrenarse sobre ADE20K hereda los sesgos de ese dataset (escenas interiores y exteriores con distribución concreta).
- Riesgo de alucinación: no aplica en el sentido generativo, pero la sonda puede producir etiquetas erróneas en regiones no observadas del canvas.
- Idiomas: no aplica; el modelo no procesa lenguaje natural.

## Enlaces

- Hugging Face: https://huggingface.co/canvit/pgpolicy-ade20k-c64-t5-floorband-2026-07-07-s1
- Modelo base (CanViT-B): https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02
- Sonda ADE20K: https://huggingface.co/canvit/probe-ade20k-40k-s512-c64-in21k
- Paper (NeurIPS 2026): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- Todos los checkpoints: https://huggingface.co/canvit
- DINOv3 License: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Dataset ADE20K: https://huggingface.co/datasets/zhoubolei/scene_parse_150
