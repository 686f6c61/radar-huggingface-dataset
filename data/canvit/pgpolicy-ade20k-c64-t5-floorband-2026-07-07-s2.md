# canvit/pgpolicy-ade20k-c64-t5-floorband-2026-07-07-s2

## Resumen

pgpolicy-ade20k-c64-t5-floorband-2026-07-07-s2 es una política de visión aprendida (learned viewing policy) para CanViT-B, el Canvas Vision Transformer, un modelo fundacional de visión activa desarrollado por el grupo de investigación de Yohaï-Eliel Berreby (publicado en NeurIPS 2026). No es un modelo de lenguaje ni un transformer generativo al uso: es un módulo de decisión que, dado el lienzo (canvas) de 64 × 64 que mantiene CanViT-B y la segmentación que su sonda ADE20K lee de ese lienzo, puntúa candidatos de punto de vista y selecciona el siguiente glimpse que debe observar el modelo base congelado.

El problema que resuelve es el de la selección eficiente de dónde mirar en visión activa: en lugar de procesar la escena completa a resolución alta, CanViT la recorre mediante una secuencia de glimpses de 128 px sobre escenas de 512 px, acumulando información en un lienzo de memoria. Esta política aprende, mediante REINFORCE, qué viewpoints reducen más la entropía cruzada de la sonda de segmentación ADE20K tras cada glimpse, con lo que se maximiza la información adquirida por observación.

Es relevante porque demuestra que una política de RL de pequeño tamaño (5,5 millones de parámetros) puede orquestar un modelo fundacional congelado y mejorar de forma medible la calidad de la segmentación con solo cinco glimpses. El checkpoint corresponde a la semilla 2 del entrenamiento y al paso 8.000, seleccionado por menor entropía cruzada de validación media en ADE20K.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de puntuación de viewpoints sobre el lienzo de CanViT-B (vision transformer de visión activa); entrenada con REINFORCE |
| Parámetros totales | 5.543.447 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre escenas de 512 px y lienzo de 64 × 64) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería canvit-pytorch) |

## Arquitectura y entrenamiento

La política opera sobre el modelo observador CanViT-B (canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16), un vision transformer con atención sobre un lienzo de memoria de 64 × 64, preentrenado por destilación desde DINOv3 sobre ImageNet-21k a 128 px de glimpse y 512 px de escena. La sonda de segmentación ADE20K (probe-ade20k-40k-s512-c64-in21k) también permanece congelada durante el entrenamiento de la política. Los candidatos de viewpoint son 16 × 16 centros a cada una de dos escalas, 0,5 y 0,25, y la política puntúa cada uno para que CanViT observe a continuación el de mayor puntuación.

El entrenamiento usa REINFORCE con episodios de cinco glimpses sobre las escenas de entrenamiento de ADE20K (dataset zhoubolei/scene_parse_150), con semilla 2. El objetivo es elegir los viewpoints cuyos glimpses reduzcan más la entropía cruzada de la sonda. El checkpoint seleccionado es el paso 8.000, el de menor entropía cruzada de validación media tras los glimpses elegidos por la política. La entropía cruzada de validación tras cada glimpse fue de 0,7649, 0,7149, 0,6870, 0,6740 y 0,6651 para los glimpses 1 a 5, lo que muestra una mejora monótona de la segmentación a medida que la política acumula observaciones.

## Capacidades

- Selección de viewpoints: puntúa candidatos de centro y escala sobre el lienzo de CanViT-B y elige el siguiente glimpse de mayor puntuación.
- Rollout de episodios de visión activa: ejecuta secuencias de cinco glimpses (escena completa más las elecciones de la política) mediante `policy.rollout(scene, num_glimpses=5)`.
- Segmentación semántica indirecta: tras el rollout, los logits de la sonda ADE20K sobre el lienzo final producen un mapa de 64 × 64 con las clases de ADE20K.
- Integración con modelos congelados: funciona con el CanViT-B y la sonda ADE20K con los que fue entrenada, sin reentrenarlos.
- No soporta tool calling, function calling, agentes de texto, razonamiento multi-paso lingüístico ni capacidades multilingües: es un módulo de política visual, no un modelo de lenguaje.
- No dispone de modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Segmentación semántica eficiente en escenas de alta resolución: la política selecciona cinco glimpses de 128 px sobre escenas de 512 px, lo que permite obtener un mapa de clases ADE20K con un coste de cómputo muy inferior al de procesar la escena completa a alta resolución.
- Investigación en visión activa: sirve como referencia reproducible (semilla 2, paso 8.000, registro completo en `training_run/`) para comparar estrategias de selección de viewpoints en CanViT.
- Sistemas de percepción con presupuesto de observación limitado: en robótica o drones donde cada captura tiene un coste, la política decide dónde mirar para maximizar la información de segmentación con pocos glimpses.
- Preprocesado para pipelines de anotación: el mapa de 64 × 64 clases ADE20K puede usarse como propuesta inicial de segmentación que después se refina con modelos más pesados.
- Evaluación de sondas congeladas: permite medir cómo cambia la entropía cruzada de una sonda de segmentación según la política de observación, útil para estudiar la calidad de las representaciones de CanViT-B.
- Docencia y experimentación con RL: al ser un modelo de 5,5 millones de parámetros con licencia MIT, es un ejemplo compacto de REINFORCE aplicado a un modelo fundacional congelado, ejecutable en CPU según el ejemplo de la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado es la entropía cruzada de validación de ADE20K tras cada glimpse elegido por la política:

| Glimpse | Entropía cruzada de validación |
|---|---|
| 1 | 0,7649 |
| 2 | 0,7149 |
| 3 | 0,6870 |
| 4 | 0,6740 |
| 5 | 0,6651 |

No se dispone de comparaciones con otras políticas ni con métricas estándar como mIoU en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,5 millones de parámetros, los pesos de la política ocupan del orden de decenas de MB, aunque el consumo real depende del CanViT-B y la sonda ADE20K con los que se ejecuta.
- GPU recomendadas: no disponible; el ejemplo de la model card ejecuta la política en CPU (`torch.device("cpu")`).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna, dado el reducido tamaño de la política; el coste dominante es el del modelo observador congelado.
- Opciones de despliegue: librería canvit-pytorch (versión >= 0.3, instalable con `uv add "canvit-pytorch>=0.3"`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas de visión activa ni modelos comparables de la misma categoría con los que establecer una comparación de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- La política está entrenada específicamente para el CanViT-B y la sonda ADE20K indicados; no es un módulo genérico y no se garantiza su funcionamiento con otros observadores o sondas.
- El dominio de entrenamiento es ADE20K (segmentación de escenas interiores y exteriores); el rendimiento fuera de esa distribución no está documentado.
- Solo se evalúa con episodios de cinco glimpses; el comportamiento con otros números de glimpses no está documentado.
- No procesa lenguaje: no debe emplearse en tareas de texto, tool calling o agentes conversacionales.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero la segmentación derivada de la sonda puede producir clases erróneas en regiones poco observadas.
- Licencia MIT para la política, pero CanViT se preentrena por destilación desde DINOv3, publicado bajo la DINOv3 License; conviene revisar esa licencia para usos comerciales del modelo base.
- El checkpoint corresponde a una única semilla (semilla 2) y a un paso concreto (8.000); la variabilidad entre semillas no se documenta.
- Los ficheros en el formato original del código de entrenamiento quedan en la revisión `original-format`; canvit-pytorch lee los de `main`.

## Enlaces

- Hugging Face: https://huggingface.co/canvit/pgpolicy-ade20k-c64-t5-floorband-2026-07-07-s2
- Modelo observador CanViT-B: https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02
- Sonda ADE20K: https://huggingface.co/canvit/probe-ade20k-40k-s512-c64-in21k
- Todos los checkpoints: https://huggingface.co/canvit
- Paper (NeurIPS 2026): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- DINOv3 (modelo del que se destila CanViT): https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
