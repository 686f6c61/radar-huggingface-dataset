# canvit/qpolicy-ade20k-c64-t5-qband-2026-07-04-s3

## Resumen

`qpolicy-ade20k-c64-t5-qband-2026-07-04-s3` es una política de visión aprendida (learned viewing policy) para CanViT-B, un modelo fundacional de visión activa desarrollado por el grupo CanViT (Yohaï-Eliel Berreby, Sabrina Du, Audrey Durand y B. Suresh Krishna), presentado en NeurIPS 2026. No es un modelo de lenguaje ni un transformer generativo al uso: es un componente de control que decide qué región de una escena debe observar a continuación un Vision Transformer de canvas congelado, con el objetivo de maximizar la información útil para una tarea de segmentación semántica sobre ADE20K.

El modelo resuelve un problema concreto de visión activa: dado un observador congelado (CanViT-B más una sonda de segmentación ADE20K), la política puntúa candidatos de viewpoint sobre el canvas de 64 × 64 y selecciona el de mayor puntuación para que el observador realice el siguiente glimpse. Se entrena mediante Q-learning para elegir los viewpoints cuyos glimpses reducen más la entropía cruzada de la sonda de segmentación.

Con 5.674.904 parámetros y un repositorio de 0,1 GB, es un modelo muy ligero, pensado como complemento de un backbone mayor (CanViT-B) y no como modelo autónomo. Su relevancia radica en que demuestra que una política de selección de viewpoints puede aprenderse de forma eficiente y desplegarse sobre un observador congelado, reduciendo el coste computacional de la percepción densa al mirar solo las regiones informativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de selección de viewpoints (Q-learning) sobre Vision Transformer de canvas (CanViT-B); no es un transformer generativo |
| Parametros totales | 5.674.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; escenas de 512 px, canvas de 64 × 64, episodios de 5 glimpses |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT (con la salvedad de la licencia DINOv3 del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La política opera sobre el canvas de un CanViT-B congelado (modelo base `canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02`) junto con su sonda ADE20K (`canvit/probe-ade20k-40k-s512-c64-in21k`), también congelada. El observador procesa escenas de 512 px mediante glimpses de 128 px que se integran en un canvas de 64 × 64. La política puntúa candidatos definidos por 16 × 16 centros en cada una de dos escalas (0,5 y 0,25) y selecciona el de mayor puntuación; el observador mira a continuación ese viewpoint.

El entrenamiento se realizó mediante Q-learning, con episodios de 5 glimpses sobre las escenas de entrenamiento de ADE20K y semilla 3. El objetivo es elegir los viewpoints cuyos glimpses reducen más la entropía cruzada de la sonda de segmentación. El checkpoint seleccionado es el paso 5.000, escogido por la menor entropía cruzada media de validación tras los glimpses elegidos por la política. La entropía cruzada de validación tras cada glimpse fue de 0,7649, 0,7142, 0,6870, 0,6731 y 0,6650 respectivamente, lo que muestra una reducción monótona a lo largo de los cinco pasos. El registro completo del entrenamiento se conserva en el directorio `training_run/`, tal como lo escribió el código original.

## Capacidades

- Selección aprendida de viewpoints: puntúa candidatos de centro y escala sobre el canvas y elige el siguiente glimpse.
- Reducción dirigida de incertidumbre: optimiza la entropía cruzada de una sonda de segmentación ADE20K.
- Rollout multi-paso: ejecuta episodios de 5 glimpses sobre una escena de 512 px.
- Integración con observador congelado: funciona con CanViT-B y su sonda ADE20K sin reentrenarlos.
- Segmentación semántica derivada: la salida final se obtiene aplicando la sonda al canvas resultante (64 × 64 clases ADE20K).
- Sin capacidades de texto, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Segmentación semántica eficiente en escenas de alta resolución: la política dirige los glimpses a las regiones informativas, reduciendo el número de píxeles procesados por el backbone frente a un barrido denso.
- Percepción activa en robótica: un agente con cámara de campo limitado puede usar la política para decidir hacia dónde mirar en cada paso, priorizando regiones que reducen la incertidumbre de la segmentación.
- Pretratamiento de imágenes para pipelines de etiquetado: integrada antes de la sonda ADE20K, permite generar máscaras de segmentación con menos cómputo que procesar la escena completa.
- Investigación en visión activa: sirve como referencia reproducible (semilla 3, paso 5.000, registro de entrenamiento incluido) para comparar políticas de selección de viewpoints.
- Prototipado de sistemas de atención visual selectiva: al ser un modelo de 5,7 M de parámetros, puede ejecutarse en CPU y validarse rápidamente antes de escalar a otros backbones.
- Evaluación de políticas de RL sobre observadores congelados: el par política + sonda permite medir el impacto de la selección de viewpoints sobre una métrica densa (entropía cruzada de segmentación) sin reentrenar el backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no aplican a este tipo de modelo. El único dato de rendimiento disponible es la entropía cruzada de validación de la sonda ADE20K tras cada glimpse elegido por la política:

| Glimpse | Entropía cruzada de validación |
|---|---|
| 1 | 0,7649 |
| 2 | 0,7142 |
| 3 | 0,6870 |
| 4 | 0,6731 |
| 5 | 0,6650 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para la política (5,7 M de parámetros en safetensors); el consumo real lo domina el observador CanViT-B congelado y la sonda ADE20K.
- GPU recomendadas: cualquier GPU con suficiente memoria para CanViT-B; la política en sí cabe en CPU (el ejemplo de la model card usa `torch.device("cpu")`).
- Cabe en GPU de consumo: sí, la política por separado; el conjunto con CanViT-B depende del tamaño de este último (no disponible en la información proporcionada).
- Opciones de despliegue: librería `canvit-pytorch` (>= 0.3, instalable con `uv add`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de políticas de visión activa con las mismas características (Q-learning sobre canvas de CanViT-B, ADE20K, 5,7 M de parámetros).

## Limitaciones y advertencias

- Modelo específico de tarea: la política está entrenada para el par CanViT-B + sonda ADE20K congelados; no se garantiza su transferencia a otros observadores, sondas o datasets.
- Dependencia del observador: requiere el modelo base `canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02` y la sonda `canvit/probe-ade20k-40k-s512-c64-in21k`; sin ellos no es funcional.
- Configuración fija: escenas de 512 px, glimpses de 128 px, canvas de 64 × 64 y 16 × 16 centros en escalas 0,5 y 0,25; no se documenta generalización a otras resoluciones o configuraciones.
- Sin capacidades lingüísticas ni multimodales: no procesa texto, audio ni vídeo; los campos de idiomas y contexto no aplican.
- Sesgos y alucinación: no se documentan sesgos específicos; el riesgo de error se manifiesta como selección subóptima de viewpoints y, en consecuencia, peor segmentación, no como alucinación textual.
- Licencia: MIT para el checkpoint, pero CanViT se preentrena por destilación de DINOv3, que se distribuye bajo la DINOv3 License; conviene revisar esa licencia antes de uso comercial del pipeline completo.
- Repositorio pequeño (0,1 GB) y pocas descargas (83 en el momento de la consulta): ecosistema limitado y poca validación externa.
- Los ficheros en el formato del código original están en la revisión `original-format`; `canvit-pytorch` lee los de `main`.

## Enlaces

- Hugging Face: https://huggingface.co/canvit/qpolicy-ade20k-c64-t5-qband-2026-07-04-s3
- Modelo base: https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02
- Sonda ADE20K: https://huggingface.co/canvit/probe-ade20k-40k-s512-c64-in21k
- Paper (NeurIPS 2026): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- Todos los checkpoints: https://huggingface.co/canvit
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Dataset ADE20K (scene_parse_150): https://huggingface.co/datasets/zhoubolei/scene_parse_150
