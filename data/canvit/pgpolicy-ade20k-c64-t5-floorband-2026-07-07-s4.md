# canvit/pgpolicy-ade20k-c64-t5-floorband-2026-07-07-s4

## Resumen

`canvit/pgpolicy-ade20k-c64-t5-floorband-2026-07-07-s4` es una política de visión aprendida (learned viewing policy) para CanViT-B, un modelo fundacional de visión activa. No es un modelo de lenguaje ni un modelo generativo de imagen: es un módulo de decisión que, dado el estado de un lienzo (canvas) de 64 × 64 celdas construido por el Vision Transformer CanViT-B, puntúa candidatos de mirada (viewpoints) y selecciona el siguiente punto de la escena que el modelo debe observar. Lo desarrolla el grupo de investigación de Yohaï-Eliel Berreby et al., vinculado al paper CanViT presentado en NeurIPS 2026.

El modelo resuelve un problema concreto dentro del paradigma de visión activa: en lugar de procesar una imagen completa de una sola pasada, CanViT observa una escena mediante una secuencia de vistazos (glimpses) y acumula la información en un canvas de memoria. La política decide qué vistazo aporta más información para la tarea de segmentación semántica ADE20K, minimizando la entropía cruzada de la sonda (probe) de segmentación tras cada mirada.

Es relevante porque demuestra que una política de selección de vistazos entrenada con REINFORCE puede reducir el coste de cómputo por escena manteniendo calidad de segmentación, y porque se publica como checkpoint reproducible (semilla 4, paso 4.000) junto con el registro completo de entrenamiento. El modelo tiene 5.543.447 parámetros, ocupa 0,1 GB en el repositorio y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de selección de viewpoints sobre Vision Transformer (CanViT-B con canvas 64 × 64); no es un transformer generativo |
| Parametros totales | 5.543.447 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica en tokens; escenas de 512 px, vistazos de 128 px, canvas de 64 × 64 |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una política de puntuación de candidatos que opera sobre el estado del canvas de CanViT-B. El observador (CanViT-B preentrenado y su sonda ADE20K) permanece congelado; la política solo aprende a seleccionar viewpoints. Los candidatos son 16 × 16 centros en cada una de dos escalas (0,5 y 0,25), y la política emite una puntuación para cada uno; CanViT-B mira a continuación el candidato de mayor puntuación. El entrenamiento se realizó con REINFORCE sobre episodios de 5 vistazos en las escenas de entrenamiento de ADE20K, con semilla 4, y se seleccionó el paso 4.000 por menor entropía cruzada media de validación en ADE20K tras los vistazos elegidos. Las entropías cruzadas de validación tras cada vistazo fueron 0,7649, 0,7178, 0,6916, 0,6780 y 0,6678. El registro completo del entrenamiento está en `training_run/`, en el formato original del código de entrenamiento.

La innovación técnica principal es el acoplamiento de una política de refuerzo con un modelo fundacional de visión activa congelado: la política no modifica los pesos del observador, sino que aprende una estrategia de muestreo de información. El modelo base CanViT-B se preentrenó por destilación desde DINOv3, lo que condiciona la licencia efectiva del conjunto (ver limitaciones).

## Capacidades

- Selección de viewpoints: puntúa candidatos de mirada y elige el siguiente vistazo de mayor puntuación sobre el canvas de CanViT-B.
- Rollout de políticas: ejecuta episodios de N vistazos (`policy.rollout(scene, num_glimpses=5)`) devolviendo estado, centro y escala de cada vistazo.
- Segmentación semántica indirecta: tras el rollout, el canvas resultante se decodifica con la sonda ADE20K para obtener etiquetas de 64 × 64 clases.
- Integración con CanViT-B congelado: funciona con el modelo observador y la sonda con los que fue entrenado.
- No soporta tool calling, function calling, agentes multi-step, generación de texto, código, matemáticas, visión general, audio ni capacidades multilingües.
- No dispone de modo thinking ni etiquetas think.

## Casos de uso

- Segmentación semántica eficiente en escenas grandes: la política selecciona los vistazos que más reducen la entropía cruzada de la sonda, permitiendo segmentar escenas de 512 px con 5 vistazos de 128 px en lugar de procesar la imagen completa.
- Investigación en visión activa: sirve como referencia reproducible (semilla 4, paso 4.000) para comparar estrategias de selección de vistazos frente a políticas aleatorias o heurísticas.
- Ahorro de cómputo en inferencia de segmentación: al concentrar los vistazos en regiones informativas, reduce el número de píxeles procesados por el observador congelado.
- Evaluación de sondas de segmentación: permite medir cómo evoluciona la entropía cruzada de la sonda ADE20K tras cada vistazo (0,7649 a 0,6678 en cinco pasos).
- Reproducción de experimentos: el registro `training_run/` y la revisión `original-format` permiten reproducir el entrenamiento con el código original.
- Prototipado de políticas de refuerzo sobre modelos fundacionales congelados: el acoplamiento política-observador sirve de plantilla para otras tareas de selección de información.
- Docencia y divulgación: ejemplo compacto (5,5 M de parámetros, 0,1 GB) de REINFORCE aplicado a visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento documentado es la entropía cruzada de validación en ADE20K tras cada vistazo:

| Vistazo | Entropia cruzada de validacion |
|---|---|
| 1 | 0,7649 |
| 2 | 0,7178 |
| 3 | 0,6916 |
| 4 | 0,6780 |
| 5 | 0,6678 |

No se proporcionan comparaciones con políticas aleatorias ni con otros métodos de selección de vistazos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint pesa 0,1 GB y tiene 5,5 M de parámetros, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; el ejemplo de la model card usa `torch.device("cpu")`. Cualquier GPU con suficiente memoria para el modelo CanViT-B observador (no incluido en este checkpoint) es suficiente.
- Cabe en GPU consumer: sí, con margen amplio; el cuello de botella es el observador CanViT-B y la sonda, no la política.
- Opciones de despliegue: librería `canvit-pytorch>=0.3` (instalación con `uv add "canvit-pytorch>=0.3"`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de políticas de visión activa con las mismas características (tamaño, tarea y licencia).

## Limitaciones y advertencias

- Modelo altamente especializado: solo selecciona viewpoints para CanViT-B en segmentación ADE20K; no es reutilizable para otras tareas sin reentrenamiento.
- Dependencia del observador congelado: requiere exactamente el CanViT-B y la sonda ADE20K con los que fue entrenado (`canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02` y `probe-ade20k-40k-s512-c64-in21k`).
- Entrenado con una sola semilla (semilla 4) y un solo paso seleccionado (4.000); no se documenta variabilidad entre semillas.
- Sin datos de benchmarks frente a baselines; el rendimiento relativo frente a políticas aleatorias o heurísticas no está cuantificado en la información disponible.
- Licencia MIT para este checkpoint, pero CanViT se preentrenó por destilación desde DINOv3, liberado bajo la DINOv3 License; conviene revisar las condiciones de esa licencia para uso comercial del conjunto.
- Sin capacidades lingüísticas, de tool calling ni de agentes; no debe evaluarse como modelo de lenguaje.
- Riesgo de alucinación no aplica en el sentido generativo, pero la sonda puede producir etiquetas erróneas en regiones no observadas o ambiguas.
- No se documentan sesgos del dataset ADE20K (composición, dominios, geografía) en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/canvit/pgpolicy-ade20k-c64-t5-floorband-2026-07-07-s4
- Modelo base: https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02
- Sonda ADE20K: https://huggingface.co/canvit/probe-ade20k-40k-s512-c64-in21k
- Paper (NeurIPS 2026): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- Todos los checkpoints: https://huggingface.co/canvit
- Dataset: https://huggingface.co/datasets/zhoubolei/scene_parse_150
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Repositorio DINOv3: https://github.com/facebookresearch/dinov3
