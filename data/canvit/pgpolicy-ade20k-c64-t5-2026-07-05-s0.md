# canvit/pgpolicy-ade20k-c64-t5-2026-07-05-s0

## Resumen

pgpolicy-ade20k-c64-t5-2026-07-05-s0 es una política de visión aprendida (learned viewing policy) desarrollada por el equipo de CanViT, un grupo de investigación vinculado al paper "CanViT: Toward Active-Vision Foundation Models" presentado en NeurIPS 2026. No es un modelo de lenguaje ni un transformer generativo al uso: es un módulo de decisión que, dado el estado de un canvas visual de CanViT-B, puntúa posibles puntos de vista candidatos y selecciona el siguiente glimpse que debe capturar el modelo base. El objetivo es reducir la entropía cruzada de un probe de segmentación semántica ADE20K leyendo el canvas.

El modelo resuelve un problema concreto dentro del paradigma de visión activa: en lugar de procesar una imagen completa de una vez, CanViT observa la escena mediante una secuencia de vistazos y acumula la información en un canvas de 64×64. La política decide qué mirar a continuación para maximizar la información útil. Se entrena con REINFORCE sobre el conjunto de entrenamiento de ADE20K con episodios de 5 glimpses, y se selecciona el checkpoint de 5.000 pasos por menor entropía cruzada de validación.

Con solo 5.543.447 parámetros y un peso de repositorio de 0,1 GB, es un componente ligero que se acopla a un backbone congelado (CanViT-B) y a un probe ADE20K congelado. Su relevancia actual radica en que ejemplifica una línea de investigación emergente: modelos de percepción que deciden activamente dónde mirar, en lugar de procesar pasivamente la totalidad de la imagen, con aplicaciones en robótica, inspección y análisis de escenas de alta resolución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de selección de viewpoints sobre canvas de CanViT-B (vision transformer con canvas); puntuador de candidatos entrenado con REINFORCE |
| Parametros totales | 5.543.447 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica en el sentido de LLM; escenas de 512 px, glimpses de 128 px, canvas de 64×64, episodios de 5 glimpses |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT (CanViT preentrenado por destilación de DINOv3, sujeto a DINOv3 License) |
| Formato de pesos | safetensors (revisión `main`); formato original del código de entrenamiento en revisión `original-format` |

## Arquitectura y entrenamiento

La política opera sobre el estado del canvas de CanViT-B, un Canvas Vision Transformer que ve la escena mediante una secuencia de glimpses y la memoriza en un canvas de 64×64. Dado ese estado, la política puntúa candidatos definidos como 16×16 centros en cada una de dos escalas (0,5 y 0,25) y el modelo base mira a continuación el candidato de mayor puntuación. El observer (CanViT-B) y el probe ADE20K (`canvit/probe-ade20k-40k-s512-c64-in21k`) permanecen congelados durante el entrenamiento de la política.

El entrenamiento usa REINFORCE con episodios de 5 glimpses sobre las escenas de entrenamiento de ADE20K, semilla 0. La recompensa implícita es la reducción de la entropía cruzada del probe de segmentación tras cada glimpse. El checkpoint seleccionado es el paso 5.000, elegido por menor entropía cruzada media de validación tras los glimpses elegidos por la política. La entropía cruzada de validación tras cada glimpse fue de 0,7649, 0,7157, 0,6886, 0,6764 y 0,6669 respectivamente. El registro completo del entrenamiento se conserva en `training_run/` tal como lo escribió el código original.

## Capacidades

- Selección activa de viewpoints: puntúa candidatos (16×16 centros × 2 escalas) y elige el siguiente glimpse de mayor puntuación.
- Rollout multi-glimpse: ejecuta episodios de 5 glimpses sobre una escena de 512 px, devolviendo la secuencia de viewpoints (centro y escala) y el estado final del canvas.
- Segmentación semántica indirecta: tras el rollout, el probe ADE20K lee del canvas un mapa de 64×64 clases ADE20K.
- Integración con CanViT-B congelado: se acopla al backbone y al probe con los que fue entrenado.
- No soporta tool calling, function calling, agentes de texto ni capacidades multilingües: es un componente puramente visual.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Segmentación semántica eficiente en alta resolución: la política permite a CanViT-B cubrir una escena de 512 px con solo 5 glimpses de 128 px, reduciendo el coste de procesar la imagen completa manteniendo una entropía cruzada de validación de 0,6669 tras el quinto vistazo. Adecuado para pipelines donde el coste por píxel procesado es crítico.
- Inspección visual selectiva: en control de calidad o inspección industrial, la política dirige la atención a las regiones que más reducen la incertidumbre del probe, en lugar de escanear uniformemente la escena.
- Robótica y navegación con fóvea: un agente con cámara de campo limitado puede usar la política para decidir hacia dónde apuntar en cada paso, maximizando la información de segmentación de la escena.
- Preprocesado para modelos de percepción: como módulo de selección de regiones de interés antes de pasar el canvas a un modelo de segmentación o detección posterior.
- Investigación en visión activa: sirve como baseline reproducible (semilla 0, registro de entrenamiento completo) para comparar estrategias de selección de viewpoints.
- Análisis de escenas con recursos limitados: con 5,5 M de parámetros y 0,1 GB de pesos, puede desplegarse en entornos con poca memoria junto al backbone CanViT-B congelado.
- Evaluación de probes de segmentación: permite medir cuánta información recupera un probe ADE20K a partir de un canvas construido con vistazos activos frente a pasivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta la entropía cruzada de validación de ADE20K tras cada glimpse: 0,7649 (glimpse 1), 0,7157 (2), 0,6886 (3), 0,6764 (4) y 0,6669 (5).

## Requisitos de hardware

- VRAM estimada para la política: inferior a 1 GB (5,5 M de parámetros en safetensors, repo de 0,1 GB); el grueso del coste lo determina el backbone CanViT-B y el probe congelados.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente para la política; el backbone CanViT-B condiciona el requisito real.
- Cabe en GPU consumer: sí, la política por sí sola cabe en cualquier GPU con al menos 1-2 GB libres, además del backbone.
- Opciones de despliegue: librería `canvit-pytorch>=0.3` (instalable con `uv add`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles. El coste dominante es la inferencia del backbone CanViT-B por cada glimpse.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada políticas de visión activa comparables con especificaciones publicadas. Como referencia interna del ecosistema CanViT, la política se entrena sobre `canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02` (backbone) y `canvit/probe-ade20k-40k-s512-c64-in21k` (probe), ambos congelados.

## Limitaciones y advertencias

- Ámbito restringido: la política está entrenada específicamente para el probe ADE20K y el backbone CanViT-B indicados; no es transferible sin reentrenamiento a otros probes, datasets o resoluciones.
- Dependencia de componentes congelados: requiere cargar el backbone y el probe con los que fue entrenada; su comportamiento fuera de esa combinación no está garantizado.
- Sin capacidades de lenguaje: no procesa texto, no soporta tool calling ni agentes conversacionales; etiquetarla como "reinforcement-learning" en el pipeline de Hugging Face puede inducir a confusión.
- Sesgos del dataset: hereda los sesgos de ADE20K (scene_parse_150), un dataset de escenas interiores y exteriores con cobertura geográfica y cultural limitada.
- Riesgo de selección subóptima: al ser una política entrenada con REINFORCE y solo 5.000 pasos, puede elegir viewpoints que reduzcan la entropía del probe sin capturar información semánticamente relevante para otras tareas.
- Licencia: el código y los pesos de la política son MIT, pero el backbone CanViT se preentrenó por destilación de DINOv3, sujeto a la DINOv3 License; conviene revisar esa licencia para uso comercial del conjunto.
- Sin datos de benchmarks estándar (MMLU, HumanEval, etc.) al no ser un modelo de lenguaje; la única métrica publicada es la entropía cruzada de validación ADE20K.
- Repositorio de bajo uso (68 descargas, 0 likes) y librería propia (`canvit-pytorch`), lo que implica menor soporte comunitario y mayor dependencia de la documentación del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/canvit/pgpolicy-ade20k-c64-t5-2026-07-05-s0
- Paper (NeurIPS 2026): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- Checkpoints del ecosistema CanViT: https://huggingface.co/canvit
- Modelo base (backbone): https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02
- Probe ADE20K: https://huggingface.co/canvit/probe-ade20k-40k-s512-c64-in21k
- Dataset ADE20K (scene_parse_150): https://huggingface.co/datasets/zhoubolei/scene_parse_150
- DINOv3 (origen del preentrenamiento): https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
