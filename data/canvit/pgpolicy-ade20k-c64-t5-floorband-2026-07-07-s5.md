# canvit/pgpolicy-ade20k-c64-t5-floorband-2026-07-07-s5

## Resumen

pgpolicy-ade20k-c64-t5-floorband-2026-07-07-s5 es una política de visión aprendida (learned viewing policy) para CanViT-B, el Canvas Vision Transformer, un modelo fundacional de visión activa desarrollado por el grupo CanViT (Yohaï-Eliel Berreby, Sabrina Du, Audrey Durand y B. Suresh Krishna), presentado en NeurIPS 2026. No es un modelo de lenguaje ni un generador de texto: es un módulo de decisión que, dado un canvas de escena y la segmentación que una sonda ADE20K lee de ese canvas, puntúa candidatos de punto de vista y selecciona el siguiente glimpse que maximiza la reducción de entropía cruzada de la sonda.

El modelo resuelve un problema concreto dentro del paradigma de visión activa: decidir dónde mirar a continuación en lugar de procesar la imagen completa a resolución fija. Se entrena mediante REINFORCE sobre episodios de cinco glimpses con escenas de ADE20K, y se selecciona el checkpoint de 6.000 pasos con menor entropía cruzada media de validación tras los glimpses elegidos por la política (0,6661 tras el quinto glimpse).

Con 5.543.447 parámetros y un repositorio de 0,1 GB, es un componente ligero que se acopla a un observador congelado (CanViT-B preentrenado y su sonda ADE20K) y que resulta relevante para quienes investigan eficiencia computacional en visión, segmentación semántica con presupuesto de cómputo limitado y aprendizaje por refuerzo aplicado a políticas de percepción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de selección de puntos de vista sobre Canvas Vision Transformer (CanViT-B); no es un transformer generativo |
| Parametros totales | 5.543.447 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; escenas de 512 px, glimpses de 128 px, canvas de 64 × 64 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería canvit-pytorch) |

## Arquitectura y entrenamiento

La política opera sobre el observador CanViT-B, un Canvas Vision Transformer preentrenado por destilación desde DINOv3 y congelado durante el entrenamiento de la política, junto con su sonda de segmentación ADE20K (canvit/probe-ade20k-40k-s512-c64-in21k), también congelada. El espacio de acciones se define sobre una rejilla de 16 × 16 centros en cada una de dos escalas (0,5 y 0,25), y la política puntúa cada candidato a partir del estado del canvas y de la segmentación leída por la sonda. CanViT-B mira a continuación el candidato de mayor puntuación.

El entrenamiento emplea REINFORCE con episodios de cinco glimpses sobre las escenas de entrenamiento de ADE20K (dataset zhoubolei/scene_parse_150), con semilla 5. La recompensa es la reducción de entropía cruzada de la sonda de segmentación. El checkpoint publicado corresponde al paso 6.000, elegido por menor entropía cruzada media de validación tras los glimpses seleccionados: 0,7649, 0,7161, 0,6886, 0,6758 y 0,6661 para los glimpses primero a quinto. El registro completo del entrenamiento se conserva en el directorio `training_run/` tal como lo escribió el código original, y los ficheros en formato original permanecen en la revisión `original-format`.

## Capacidades

- Selección aprendida de puntos de vista: puntúa candidatos de centro y escala y elige el siguiente glimpse que más reduce la incertidumbre de la sonda de segmentación.
- Segmentación semántica indirecta: tras el rollout, la sonda produce logits de 64 × 64 sobre las clases de ADE20K a partir del canvas final.
- Rollout multi-paso: ejecuta episodios de cinco glimpses (escena completa más las elecciones de la política), exponiendo en cada paso el centro (fila, columna) y la escala del punto de vista.
- Integración con observador congelado: funciona acoplada a CanViT-B y a la sonda ADE20K con los que fue entrenada.
- Visión activa con presupuesto de cómputo: permite procesar escenas mediante un número limitado de glimpses de 128 px en lugar de la imagen completa a alta resolución.
- No soporta tool calling, function calling, agentes de texto, razonamiento lingüístico ni capacidades multilingües.

## Casos de uso

- Segmentación semántica con presupuesto limitado: en escenarios donde procesar la imagen completa a alta resolución es costoso, la política selecciona cinco glimpses de 128 px que maximizan la calidad de la segmentación leída del canvas.
- Investigación en visión activa: sirve como línea base reproducible (semilla 5, paso 6.000) para comparar estrategias de selección de puntos de vista frente a políticas aleatorias o heurísticas.
- Sistemas de percepción embarcada: al ser un módulo de 5,5 millones de parámetros, puede integrarse en pipelines con restricciones de memoria junto a un observador más pesado que se ejecuta de forma intermitente.
- Análisis de estrategias de atención visual: permite registrar la secuencia de centros y escalas elegidos para estudiar qué regiones de la escena prioriza el modelo en tareas de segmentación.
- Evaluación de aprendizaje por refuerzo en percepción: el registro completo de entrenamiento en `training_run/` facilita reproducir curvas de recompensa y entropía cruzada de validación.
- Prototipado de robótica con fóvea: el esquema de glimpses secuenciales sobre un canvas es trasladable a cámaras con campo de visión limitado que deben decidir hacia dónde orientarse.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las entropías cruzadas de validación de ADE20K tras cada glimpse, que miden la calidad de la segmentación inducida por la política:

| Glimpse | Entropia cruzada de validacion |
|---|---|
| 1 | 0,7649 |
| 2 | 0,7161 |
| 3 | 0,6886 |
| 4 | 0,6758 |
| 5 | 0,6661 |

No se han publicado resultados de benchmarks comparativos (mIoU, MMLU, HumanEval, GSM8K ni equivalentes) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,1 GB y la política tiene 5,5 millones de parámetros, por lo que el componente de política es mínimo. El consumo dominante proviene del observador CanViT-B y de la sonda ADE20K congelados, cuyos requisitos no se detallan en la información disponible.
- GPU recomendadas: no disponible. El ejemplo de uso de la model card ejecuta la política en CPU (`torch.device("cpu")`).
- Cabe en GPU de consumo: previsiblemente sí para la política; para el observador completo no hay datos publicados.
- Opciones de despliegue: librería canvit-pytorch (versión >= 0.3, instalable con `uv add`), con clase `LearnedPolicy` y método `rollout`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia |
|---|---|---|---|---|
| pgpolicy-ade20k-c64-t5-floorband-2026-07-07-s5 | 5,5 M | Escenas 512 px, canvas 64 × 64 | Política de visión activa para segmentación ADE20K | MIT |
| CanViT-B (observador base) | no disponible | Escenas 512 px, glimpses 128 px | Modelo fundacional de visión activa | no disponible en la información |
| Sonda ADE20K canvit/probe-ade20k-40k-s512-c64-in21k | no disponible | Canvas 64 × 64 | Segmentación semántica ADE20K | no disponible en la información |

No se dispone de datos de benchmarks comparativos con políticas alternativas (por ejemplo, selección aleatoria de puntos de vista) en la información proporcionada.

## Limitaciones y advertencias

- Dependencia estricta del observador: la política solo es válida acoplada a CanViT-B y a la sonda ADE20K concretos con los que fue entrenada; no es un modelo autónomo.
- Dominio restringido: entrenada exclusivamente sobre escenas de ADE20K (interiores y exteriores cotidianos); el rendimiento fuera de esa distribución no está documentado.
- Sin capacidades de lenguaje: no procesa texto, no soporta tool calling ni agentes conversacionales; su uso en pipelines de lenguaje requeriría un modelo adicional.
- Sesgos: no se documentan análisis de sesgo demográfico, geográfico o de clase de escena en la información disponible.
- Riesgo de selección subóptima: la política puede elegir puntos de vista que reduzcan la entropía cruzada de la sonda sin mejorar necesariamente la calidad semántica percibida por un humano.
- Licencia: MIT para este checkpoint, pero CanViT se preentrenó por destilación desde DINOv3, liberado bajo la DINOv3 License; conviene revisar esa licencia antes de un uso comercial del observador.
- Reproducibilidad: el checkpoint seleccionado corresponde al paso 6.000 con semilla 5; otras semillas o pasos pueden dar resultados distintos no publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/canvit/pgpolicy-ade20k-c64-t5-floorband-2026-07-07-s5
- Observador CanViT-B: https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02
- Sonda ADE20K: https://huggingface.co/canvit/probe-ade20k-40k-s512-c64-in21k
- Todos los checkpoints: https://huggingface.co/canvit
- Paper (NeurIPS 2026, OpenReview): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- DINOv3 (modelo del que se destila CanViT): https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Dataset ADE20K: https://huggingface.co/datasets/zhoubolei/scene_parse_150
