# canvit/qpolicy-ade20k-c64-t5-qband-2026-07-04-s4

## Resumen

qpolicy-ade20k-c64-t5-qband-2026-07-04-s4 es una política de visión aprendida (learned viewing policy) para CanViT-B, un modelo fundacional de visión activa desarrollado por el grupo de investigación de Yohaï-Eliel Berreby (CanViT, presentado en NeurIPS 2026). No es un modelo de lenguaje ni un modelo generativo: es un módulo de decisión que, dado el canvas de escena que mantiene un CanViT-B congelado, puntúa posibles puntos de vista candidatos y selecciona el siguiente glimpse que más reduce la entropía cruzada del probe de segmentación ADE20K.

El modelo resuelve un problema concreto de visión activa: dónde mirar a continuación. CanViT observa una escena a través de una secuencia de recortes (glimpses) de 128 px sobre escenas de 512 px, acumulando la información en un canvas de 64 × 64. Esta política, entrenada mediante Q-learning, aprende a elegir los viewpoints que maximizan la reducción de error del probe de segmentación semántica, en lugar de usar una heurística fija.

Con 5.674.904 parámetros y un tamaño de repo de 0,1 GB, es un componente ligero que se ejecuta sobre el modelo observador congelado. Su relevancia radica en que demuestra que una política de RL puede superar a estrategias de muestreo uniforme en tareas de percepción activa con presupuesto limitado de glimpses, un área emergente dentro de los modelos fundacionales de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de Q-learning sobre el canvas de un Vision Transformer (CanViT-B); no es un transformer generativo |
| Parametros totales | 5.674.904 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; opera sobre canvas de 64 × 64 y escenas de 512 px con 5 glimpses por episodio |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La política opera como un módulo de decisión acoplado a un observador congelado: CanViT-B (canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16) y su probe de segmentación ADE20K (probe-ade20k-40k-s512-c64-in21k). El espacio de acciones son viewpoints candidatos definidos por 16 × 16 centros a cada escala de 0,5 y 0,25, es decir, 512 candidatos por paso. La política puntúa cada candidato a partir del estado del canvas y selecciona el de mayor Q-value; CanViT-B mira a continuación ese recorte de 128 px y actualiza el canvas de 64 × 64.

El entrenamiento se realizó mediante Q-learning con episodios de 5 glimpses sobre las escenas de entrenamiento de ADE20K (dataset zhoubolei/scene_parse_150), con semilla 4. El objetivo es elegir los viewpoints cuyos glimpses reducen más la entropía cruzada del probe de segmentación. Se seleccionó el checkpoint del paso 4.000, el de menor entropía cruzada media de validación tras los glimpses elegidos por la política. La entropía cruzada de validación tras cada glimpse fue de 0,7649, 0,7130, 0,6871, 0,6742 y 0,6648 respectivamente, lo que muestra una reducción monótona del error a medida que se acumulan observaciones. El registro completo del entrenamiento se conserva en el directorio `training_run/` del repositorio, en el formato original del código de entrenamiento.

## Capacidades

- Selección activa de viewpoints: puntúa 512 candidatos por paso (16 × 16 centros × 2 escalas) y elige el siguiente glimpse de mayor Q-value.
- Segmentación semántica indirecta: al alimentar el canvas del CanViT-B congelado, el probe ADE20K produce etiquetas de 64 × 64 sobre las clases de ADE20K.
- Razonamiento multi-paso sobre percepción: planifica una secuencia de 5 glimpses por episodio, acumulando información en el canvas.
- Operación sobre modelo congelado: no requiere reentrenar el observador ni el probe; solo la política es entrenada.
- Ejecución en CPU: la model card muestra un ejemplo de inferencia con `torch.device("cpu")`, lo que indica viabilidad sin GPU.
- No soporta tool calling, function calling, agentes de lenguaje, capacidades multilingües ni modos de thinking: es un componente puramente visual y de decisión.

## Casos de uso

- Segmentación semántica con presupuesto limitado de observaciones: en escenarios donde solo se pueden capturar 5 recortes de una escena (sensores con ancho de banda restringido, drones, cámaras de bajo consumo), la política elige los recortes más informativos para maximizar la calidad de la segmentación ADE20K.
- Investigación en visión activa: sirve como baseline reproducible (semilla 4, paso 4.000) para comparar estrategias de selección de viewpoints frente a muestreo uniforme o heurísticas de saliencia.
- Prototipado de pipelines de percepción eficiente: al ejecutarse en CPU y con 5,7 M de parámetros, permite integrar la política en prototipos sin infraestructura GPU dedicada.
- Evaluación de probes sobre modelos fundacionales congelados: permite medir cuánto mejora la entropía cruzada de un probe de segmentación cuando la observación es guiada por RL en lugar de aleatoria.
- Sistemas de inspección visual por etapas: en inspección industrial o agrícola, la política puede decidir qué región de una imagen de 512 px revisar en cada paso para refinar la segmentación de clases ADE20K (vegetación, suelo, estructuras).
- Docencia y divulgación de RL aplicado a visión: el repositorio incluye el registro completo de entrenamiento, lo que lo hace útil para estudiar Q-learning sobre espacios de acciones estructurados (viewpoints) con un observador congelado.
- Ablación de políticas de muestreo: comparar la política aprendida con políticas aleatorias o de barrido sistemático para cuantificar la ganancia de la selección guiada por Q-values.

## Benchmarks y rendimiento

La model card solo publica la evolución de la entropía cruzada de validación de ADE20K tras cada glimpse para el checkpoint seleccionado (paso 4.000, semilla 4):

| Glimpse | Entropía cruzada de validación |
|---|---|
| 1 | 0,7649 |
| 2 | 0,7130 |
| 3 | 0,6871 |
| 4 | 0,6742 |
| 5 | 0,6648 |

No se han publicado resultados comparativos frente a otras políticas (aleatoria, uniforme, basada en saliencia) ni métricas de segmentación (mIoU) en la información disponible. No se han publicado resultados de MMLU, HumanEval ni GSM8K, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para la política; el consumo dominante corresponde al CanViT-B congelado y su probe, cuyos requisitos no se detallan en la información disponible.
- GPU recomendadas: no disponible; la model card demuestra ejecución en CPU con `torch.device("cpu")`.
- Cabe en GPU consumer: sí, por el tamaño de la política (5,7 M de parámetros); el observador CanViT-B también es de escala B (ViT-B), por lo que debería caber en GPUs consumer con memoria suficiente, aunque no se especifica.
- Opciones de despliegue: librería `canvit-pytorch>=0.3` (instalable con `uv add`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qpolicy-ade20k-c64-t5-qband-2026-07-04-s4 | 5,7 M | Canvas 64 × 64, escenas 512 px, 5 glimpses | Política de visión activa para segmentación ADE20K | MIT | Hugging Face |
| CanViT-B (observador base) | no disponible en la información | Escenas 512 px, glimpses 128 px | Modelo fundacional de visión activa | MIT (con dependencia de DINOv3 License) | Hugging Face |
| Políticas aleatorias o de barrido uniforme | no aplica | Mismo espacio de viewpoints | Selección de viewpoints sin aprendizaje | no aplica | Implementación propia |

No se dispone de datos de rendimiento de las alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Especialización estrecha: la política está entrenada exclusivamente para el probe ADE20K y el observador CanViT-B concretos; no es transferible sin reentrenamiento a otros datasets, probes o resoluciones.
- Dependencia del observador congelado: cualquier cambio en el checkpoint de CanViT-B o del probe invalida la política.
- Sesgos del dataset: ADE20K (scene_parse_150) tiene una distribución concreta de escenas y clases; la política hereda los sesgos de ese dataset y puede degradarse en dominios distintos (imágenes médicas, satelitales, etc.).
- Riesgo de selección subóptima: al ser una política de Q-learning con 5,7 M de parámetros, puede converger a estrategias miopes que no exploran regiones informativas poco representadas en entrenamiento.
- Sin capacidades de lenguaje: no procesa texto, no soporta tool calling ni agentes conversacionales; no debe presentarse como un modelo de propósito general.
- Restricciones de licencia: la licencia del repositorio es MIT, pero CanViT se preentrena por destilación de DINOv3, liberado bajo la DINOv3 License; el uso comercial debe verificar el cumplimiento de esa licencia adicional.
- Idiomas: no aplica; no hay soporte multilingüe.
- Reproducibilidad: el checkpoint seleccionado corresponde a la semilla 4 y al paso 4.000; otras semillas pueden dar resultados distintos no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/canvit/qpolicy-ade20k-c64-t5-qband-2026-07-04-s4
- Modelo observador base: https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02
- Probe ADE20K: https://huggingface.co/canvit/probe-ade20k-40k-s512-c64-in21k
- Colección de checkpoints CanViT: https://huggingface.co/canvit
- Paper (NeurIPS 2026, OpenReview): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- Dataset ADE20K (scene_parse_150): https://huggingface.co/datasets/zhoubolei/scene_parse_150
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
