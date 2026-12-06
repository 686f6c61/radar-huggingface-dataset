# canvit/qpolicy-ade20k-c64-t5-qband-2026-07-04-s1

## Resumen

`qpolicy-ade20k-c64-t5-qband-2026-07-04-s1` es una política de visión aprendida (learned viewing policy) para CanViT-B, el Canvas Vision Transformer desarrollado por el grupo de investigación de Yohaï-Eliel Berreby (paper presentado en NeurIPS 2026). No es un modelo de lenguaje ni un modelo generativo: es un módulo de refuerzo que decide dónde mirar a continuación dentro de una escena, puntuando candidatos de viewpoint sobre el canvas congelado de CanViT-B y la segmentación que su sonda ADE20K lee de dicho canvas.

El modelo resuelve un problema concreto de visión activa: dado un observador congelado (CanViT-B preentrenado por destilación de DINOv3) y una sonda de segmentación semántica ADE20K, la política aprende mediante Q-learning a seleccionar los viewpoints cuyos glimpses reducen más la entropía cruzada de la sonda. Con solo 5.674.904 parámetros, es un componente ligero que orquesta el proceso de percepción, no el modelo perceptual en sí.

Su relevancia actual radica en que ejemplifica el paradigma de visión activa: en lugar de procesar la imagen completa a alta resolución, el sistema ve la escena a través de una secuencia de glimpses de 128 px sobre escenas de 512 px, acumulando información en un canvas de 64 × 64. La política entrenada con semilla 1 alcanza una entropía cruzada de validación de 0,6644 tras cinco glimpses, frente a 0,7649 tras el primero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de Q-learning sobre observador CanViT-B (vision transformer con canvas) congelado |
| Parametros totales | 5.674.904 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; escenas de 512 px, glimpses de 128 px, canvas de 64 × 64 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La política opera sobre un observador congelado compuesto por CanViT-B (variante `canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02`, preentrenada por destilación de DINOv3 sobre ImageNet-21k) y su sonda ADE20K (`probe-ade20k-40k-s512-c64-in21k`). El espacio de acciones consiste en 16 × 16 centros candidatos en cada una de dos escalas (0,5 y 0,25), y la política puntúa cada candidato para que CanViT-B realice el siguiente glimpse en el de mayor puntuación.

El entrenamiento emplea Q-learning con episodios de 5 glimpses sobre las escenas de entrenamiento de ADE20K (dataset `zhoubolei/scene_parse_150`), con semilla 1. El objetivo es elegir los viewpoints cuyos glimpses reducen más la entropía cruzada de la sonda de segmentación. El checkpoint seleccionado corresponde al paso 5.000, el de menor entropía cruzada media de validación ADE20K tras los glimpses elegidos por la política. El registro completo del entrenamiento se conserva en el directorio `training_run/` del repositorio.

## Capacidades

- Selección de viewpoints: puntúa candidatos de center y scale sobre el canvas del observador congelado y elige el de mayor score Q.
- Rollout multi-glimpse: ejecuta secuencias de percepción de N glimpses (5 en el ejemplo de la model card) sobre escenas de 512 px.
- Soporte de segmentación semántica: la salida final se obtiene aplicando `argmax` sobre los logits del canvas (64 × 64) para las clases ADE20K.
- Integración con CanViT-B: requiere el observador y la sonda con los que fue entrenada; no funciona de forma autónoma.
- No soporta tool calling, function calling, agentes de texto, capacidades multilingües ni generación de lenguaje.
- No dispone de modo thinking, visión generativa, audio ni otras modalidades.

## Casos de uso

- Segmentación semántica eficiente en escenas de alta resolución: la política dirige los glimpses a las regiones que más reducen la incertidumbre de la sonda, permitiendo segmentar con un presupuesto fijo de 5 observaciones de 128 px en lugar de procesar la imagen completa.
- Sistemas de percepción con presupuesto computacional limitado: al sustituir el procesamiento denso por una secuencia corta de glimpses, resulta adecuada para robótica embebida o drones donde el cómputo por frame es crítico.
- Investigación en visión activa: sirve como baseline reproducible (semilla 1, paso 5.000) para comparar estrategias de selección de viewpoints en el benchmark ADE20K.
- Evaluación de políticas de atención visual: permite estudiar qué regiones prioriza una política entrenada por Q-learning frente a heurísticas de barrido o center-bias.
- Prototipado de pipelines de segmentación jerárquica: combinada con la sonda ADE20K, produce mapas de 64 × 64 clases que pueden refinarse con el canvas acumulado.
- Reproducción de experimentos del paper CanViT: el registro `training_run/` y la revisión `original-format` facilitan replicar el entrenamiento y auditar la curva de entropía cruzada por glimpse.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las entropías cruzadas de validación ADE20K tras cada glimpse para el checkpoint seleccionado (paso 5.000, semilla 1):

| Glimpse | Entropia cruzada de validacion ADE20K |
|---|---|
| 1 | 0,7649 |
| 2 | 0,7154 |
| 3 | 0,6876 |
| 4 | 0,6736 |
| 5 | 0,6644 |

No se han publicado resultados comparativos con otras políticas (mMLU, HumanEval, GSM8K u otros benchmarks estándar) en la información disponible, dado que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para la política (5,67 M de parámetros en safetensors, repo de 0,1 GB), aunque el observador CanViT-B y la sonda ADE20K congelados requieren memoria adicional no especificada en la información disponible.
- GPU recomendadas: cualquier GPU con soporte PyTorch; el ejemplo de la model card ejecuta el rollout en CPU (`torch.device("cpu")`).
- Cabe en GPU de consumo: sí, la política por sí sola; el observador CanViT-B es la carga principal y su requisito exacto no está disponible.
- Opciones de despliegue: librería `canvit-pytorch>=0.3` (instalable con `uv add`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / escena | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qpolicy-ade20k-c64-t5-qband-2026-07-04-s1 | 5,67 M | 512 px, 5 glimpses, canvas 64 × 64 | Política de visión activa para segmentación ADE20K | MIT | Hugging Face |
| CanViT-B (observador base) | no disponible | 512 px, glimpses 128 px | Vision transformer con canvas | MIT (destilado de DINOv3) | Hugging Face |
| Sonda ADE20K (`probe-ade20k-40k-s512-c64-in21k`) | no disponible | canvas 64 × 64 | Segmentación semántica ADE20K | MIT | Hugging Face |

No se dispone de información sobre políticas de visión activa alternativas comparables en la búsqueda web realizada.

## Limitaciones y advertencias

- Dependencia estricta del observador y la sonda con los que fue entrenada: no es un modelo autónomo y no puede usarse sin CanViT-B y `probe-ade20k-40k-s512-c64-in21k`.
- Sesgos conocidos: al entrenarse sobre ADE20K, hereda la distribución y los sesgos de dicho dataset (escenas interiores y exteriores de 150 clases); no se documentan análisis de sesgo adicionales.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la política puede seleccionar viewpoints subóptimos en escenas fuera de distribución, degradando la segmentación.
- Limitaciones de contexto o idioma: no procesa lenguaje; el ámbito es exclusivamente visual y limitado a escenas de 512 px con canvas de 64 × 64 y presupuesto de 5 glimpses.
- Restricciones de licencia: la política es MIT, pero CanViT se preentrenó por destilación de DINOv3, liberado bajo la DINOv3 License; el uso comercial del conjunto debe revisar dicha licencia.
- Caveat para producción: el checkpoint seleccionado es el paso 5.000 de una única semilla (semilla 1); no se documenta variabilidad entre semillas ni robustez frente a otros datasets.

## Enlaces

- Hugging Face: https://huggingface.co/canvit/qpolicy-ade20k-c64-t5-qband-2026-07-04-s1
- Paper (NeurIPS 2026, OpenReview): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- Checkpoints CanViT: https://huggingface.co/canvit
- Modelo base (observador): https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02
- Sonda ADE20K: https://huggingface.co/canvit/probe-ade20k-40k-s512-c64-in21k
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Repositorio DINOv3: https://github.com/facebookresearch/dinov3
