# canvit/probe-ade20k-40k-s1024-c64-in21k

## Resumen

CanViT (Canvas Vision Transformer) es un modelo de visión activa desarrollado por el equipo de investigación de Yohai-Eliel Berreby, Sabrina Du, Audrey Durand y B. Suresh Krishna, presentado en NeurIPS 2026. A diferencia de los vision transformers convencionales que procesan una imagen completa en una sola pasada, CanViT percibe una escena a través de una secuencia de vistazos (glimpses) y acumula la información en un lienzo (canvas) de representación global. Este checkpoint concreto es una sonda lineal (linear probe) de segmentación semántica entrenada sobre las características congeladas del modelo base.

El repositorio `canvit/probe-ade20k-40k-s1024-c64-in21k` contiene una cabeza de segmentación semántica para el dataset ADE20K, montada sobre el canvas de 64 × 64 píxeles del modelo base `canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02`. La sonda se entrena sobre características congeladas siguiendo el protocolo de evaluación del paper, lo que permite medir la calidad de las representaciones aprendidas por el backbone sin reajustar sus pesos.

Este checkpoint es relevante para investigadores que quieran evaluar la calidad de las representaciones de CanViT en tareas densas de segmentación, o reutilizar la cabeza de segmentación sobre el backbone preentrenado. El modelo base se preentrena por destilación desde DINOv3, y este probe se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer de visión activa (CanViT) con sonda lineal de segmentación (LayerNorm, dropout, BatchNorm, convolución 1 × 1) |
| Parametros totales | 159.894 (pesos del probe en safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el canvas es una rejilla de 64 × 64; las escenas de entrenamiento son de 1024 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT (el backbone se destila de DINOv3, sujeto a la DINOv3 License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone CanViT es un vision transformer de visión activa que procesa una escena mediante una secuencia de vistazos de 128 px muestreados en viewpoints R-IID, manteniendo un estado de canvas de 64 × 64 que integra la información a lo largo de la secuencia. El modelo base se preentrena por destilación desde DINOv3 con escenas de 1024 px y una rejilla de canvas de 64 × 64.

La sonda de segmentación añade sobre las características congeladas del canvas una capa LayerNorm, dropout (0,1), BatchNorm y una convolución 1 × 1 que produce 150 canales (las clases de ADE20K). El entrenamiento usa 10 vistazos de 128 px por rollout sobre escenas de 1024 px, 40.000 pasos con batch de 16, optimizador AdamW con learning rate pico de 0,0003 y weight decay de 0,001, calentamiento lineal de 1.500 pasos seguido de decaimiento coseno. Se aplican las transformaciones de segmentación de DINOv3: scale jitter de factor 0,5 a 2, recortes aleatorios de 1024 px con rechazo por ratio de clase, volteos horizontales con probabilidad 0,5 y distorsión fotométrica. Se entrena en bfloat16 con autocast. Los pesos publicados corresponden al paso 38.500, seleccionado por mIoU en validación de ADE20K.

## Capacidades

- Segmentación semántica densa sobre 150 clases de ADE20K a resolución de canvas de 64 × 64.
- Procesamiento de escenas de 1024 px mediante secuencias de vistazos de 128 px con viewpoints R-IID.
- Integración de información a lo largo de múltiples vistazos en un estado de canvas persistente.
- Evaluación de representaciones congeladas del backbone CanViT mediante linear probing.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües.
- No dispone de modo thinking, visión-a-texto ni audio.

## Casos de uso

- Evaluación de representaciones de CanViT: el probe permite medir la calidad de las características del backbone en segmentación semántica sin reentrenar, útil para comparar checkpoints del modelo base.
- Segmentación de escenas interiores y exteriores: la cabeza produce etiquetas ADE20K sobre el canvas de 64 × 64, adecuada para tareas de parsing de escena a baja resolución.
- Investigación en visión activa: sirve como punto de partida para estudiar cómo afecta la política de vistazos a la calidad de la segmentación.
- Baseline para fine-tuning: la sonda puede inicializar cabezas de segmentación en dominios específicos antes de un ajuste completo.
- Análisis de atención y canvas: al operar sobre un canvas de 64 × 64, facilita la inspección de la representación global aprendida por el modelo.
- Prototipado en pipelines de percepción: integrable con la librería `canvit-pytorch>=0.2` para experimentos de segmentación con backbone congelado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el probe tiene 159.894 parámetros, pero requiere cargar el backbone CanViT base para funcionar.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU consumer: no disponible; depende del backbone base, no especificado.
- Opciones de despliegue: librería `canvit-pytorch>=0.2` (instalable con `uv add`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| canvit/probe-ade20k-40k-s1024-c64-in21k | 159.894 (probe) | canvas 64 × 64 | Segmentación semántica ADE20K | MIT | Hugging Face |
| DINOv3 (backbone de destilación) | no disponible | no disponible | Visión general | DINOv3 License | GitHub / Hugging Face |
| Otros probes ADE20K de CanViT | no disponible | canvas variable | Segmentación semántica | MIT | Hugging Face (colección canvit) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de visión: no procesa texto ni soporta tareas de lenguaje.
- La resolución de salida está limitada al canvas de 64 × 64, lo que restringe el detalle espacial de la segmentación.
- El probe se entrena sobre características congeladas; su rendimiento depende enteramente de la calidad del backbone base.
- El backbone se destila de DINOv3, por lo que puede heredar sesgos presentes en los datos de preentrenamiento de DINOv3.
- La licencia del probe es MIT, pero el backbone base está sujeto a la DINOv3 License, con posibles restricciones para uso comercial del modelo completo.
- No se documentan evaluaciones de robustez, sesgos demográficos ni riesgo de alucinación (no aplica generación de texto).
- Los pesos publicados corresponden al paso 38.500, no al paso final de entrenamiento (40.000).
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/canvit/probe-ade20k-40k-s1024-c64-in21k
- Modelo base: https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02
- Paper (NeurIPS 2026): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- Colección de checkpoints: https://huggingface.co/canvit
- DINOv3 (backbone): https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Dataset ADE20K: https://huggingface.co/datasets/zhoubolei/scene_parse_150
