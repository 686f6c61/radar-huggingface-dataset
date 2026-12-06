# canvit/probe-ade20k-40k-s512-c10-in21k

## Resumen

CanViT (Canvas Vision Transformer) es un modelo fundacional de visión activa desarrollado por Yohaï-Eliel Berreby, Sabrina Du, Audrey Durand y B. Suresh Krishna, presentado en NeurIPS 2026. En lugar de procesar una imagen completa de una sola pasada, CanViT observa una escena mediante una secuencia de "vistazos" (glimpses) y acumula la información en un lienzo (canvas) de memoria de tamaño fijo. Este repositorio concreto no contiene el modelo fundacional completo, sino una sonda lineal (linear probe) de segmentación semántica entrenada sobre las características congeladas del backbone CanViT-B/16.

El checkpoint `canvit/probe-ade20k-40k-s512-c10-in21k` implementa una cabeza de segmentación semántica sobre un canvas de 10 × 10 celdas, con 150 clases del dataset ADE20K (SceneParse150). Se entrenó durante 40.000 pasos con lote de 16 sobre rollouts de 10 vistazos de 128 píxeles en escenas de 512 píxeles, y se liberan los pesos del paso 37.500, seleccionados por mIoU en validación de ADE20K.

Su relevancia es metodológica: sirve como referencia reproducible para evaluar la calidad de las representaciones aprendidas por el backbone CanViT-B/16 preentrenado, y permite a desarrolladores e investigadores incorporar segmentación semántica de 150 clases sobre el paradigma de visión activa sin reentrenar el backbone. La licencia es MIT, aunque el backbone subyacente se destila de DINOv3, cuyos términos deben respetarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer con vision activa (Canvas ViT); sonda lineal sobre backbone congelado |
| Parametros totales | 159.894 (solo la sonda; el backbone CanViT-B/16 se carga por separado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa vistazos de 128 px sobre canvas de 10 × 10) |
| Tipos de cuantizacion | No disponible (pesos en bfloat16 durante entrenamiento) |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | image-segmentation |
| Dataset de entrenamiento | zhoubolei/scene_parse_150 (ADE20K) |
| Clases de salida | 150 |
| Resolucion de entrada | 512 × 512 px (escena), vistazos de 128 px |
| Libreria | canvit-pytorch >= 0.2 |
| Modelo base | canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02 |

## Arquitectura y entrenamiento

La sonda es una cabeza ligera compuesta por LayerNorm, dropout (0,1), BatchNorm y una convolución 1 × 1 que proyecta las características del canvas de 10 × 10 a 150 clases semánticas. El backbone CanViT-B/16 procesa la escena como una secuencia de 10 vistazos de 128 px muestreados con viewpoints R-IID sobre escenas de 512 px, manteniendo un estado de canvas de tamaño fijo entre pasos. El backbone permanece congelado durante el entrenamiento de la sonda, siguiendo el protocolo de probing del paper.

El entrenamiento se realizó durante 40.000 pasos con AdamW (lr pico 0,0003, weight decay 0,001), warmup lineal de 1.500 pasos y decaimiento coseno, en precisión bfloat16 autocast. Se aplicaron las transformaciones de segmentación de DINOv3: scale jitter de factor 0,5 a 2, recortes aleatorios de 512 px con rechazo por ratio de clases, volteos horizontales con probabilidad 0,5 y distorsión fotométrica. Los pesos liberados corresponden al paso 37.500, elegido por mIoU de validación.

## Capacidades

- Segmentación semántica densa de 150 clases ADE20K sobre un canvas de 10 × 10.
- Procesamiento de escenas de 512 × 512 mediante secuencias de vistazos de 128 px con viewpoints configurables.
- Mantenimiento de estado de canvas persistente entre llamadas, lo que permite acumular información de múltiples vistazos.
- Inferencia en modo eval con `torch.inference_mode()` y precisión bfloat16.
- Integración con la API `CanViTForSemanticSegmentation.from_pretrained_with_probe` de canvit-pytorch.
- No soporta tool calling, agentes, texto, audio ni capacidades multilingües: es exclusivamente un modelo de visión.

## Casos de uso

- Evaluación de representaciones del backbone CanViT: la sonda sirve como referencia reproducible (mIoU en validación ADE20K) para comparar variantes del backbone o del protocolo de vistazos sin reentrenar.
- Segmentación semántica de escenas interiores y exteriores: el modelo cubre las 150 clases de ADE20K (paredes, suelo, muebles, vegetación, vehículos), útil en pipelines de comprensión de escenas.
- Investigación en visión activa: permite estudiar cómo afecta el número y la distribución de vistazos a la calidad de la segmentación, manteniendo el canvas de 10 × 10 como estado explícito.
- Preprocesado para robótica o conducción asistida: la segmentación por clases puede alimentar módulos de planificación o detección de obstáculos cuando el robot opera con cámaras de baja resolución y vistazos parciales.
- Prototipado académico: al ser una sonda ligera (159.894 parámetros) sobre un backbone congelado, se puede desplegar en entornos de investigación con requisitos modestos de VRAM.
- Análisis de atención espacial: el canvas de 10 × 10 permite inspeccionar la distribución espacial de activaciones por clase, útil para estudiar sesgos del backbone.
- Baseline para comparación con segmentadores densos clásicos (DeepLab, SegFormer, Mask2Former) en el mismo dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de mIoU ni comparaciones numéricas con otros segmentadores; solo indica que el paso 37.500 fue seleccionado por mIoU de validación ADE20K.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; la sonda es minúscula (159.894 parámetros), pero el backbone CanViT-B/16 debe cargarse adicionalmente y domina el consumo.
- GPU recomendadas: no especificadas en la información disponible; por el tamaño del backbone (ViT-B/16) se espera que quepa en GPUs consumer modernas, pero no se confirma.
- Cabe en GPU consumer: probablemente sí para el backbone B/16, aunque no hay confirmación en la model card.
- Opciones de despliegue: librería `canvit-pytorch >= 0.2` con `CanViTForSemanticSegmentation`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de segmentación semántica ni con otras sondas del ecosistema CanViT. Como referencia cualitativa, el modelo se posiciona frente a segmentadores densos como SegFormer o Mask2Former, pero no se aportan datos numéricos para una comparación rigurosa.

## Limitaciones y advertencias

- La sonda está entrenada exclusivamente sobre ADE20K (150 clases); no generaliza a otras taxonomías sin reentrenamiento.
- El backbone subyacente se destila de DINOv3, cuya licencia (DINOv3 License) debe respetarse además de la MIT de la sonda.
- El canvas de 10 × 10 limita la resolución espacial de la salida: la segmentación es de baja granularidad y puede perder detalles finos.
- Depende de la política de vistazos (R-IID, 10 vistazos de 128 px); cambiar el número o la distribución puede degradar el rendimiento.
- No se han publicado métricas de sesgo, robustez ni comportamiento fuera de distribución.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí de asignaciones erróneas de clase en regiones ambiguas.
- No soporta texto, audio ni instrucciones en lenguaje natural.
- La versión de la librería importa: con canvit-pytorch < 0.2 es necesario pasar `revision="canvit-pytorch-0.1"`.
- Solo 92 descargas y 0 likes en el momento de la consulta: ecosistema pequeño, poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/canvit/probe-ade20k-40k-s512-c10-in21k
- Modelo base: https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02
- Paper (NeurIPS 2026): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Project page: https://m2b3.github.io/CanViT/
- Todos los checkpoints: https://huggingface.co/canvit
- DINOv3 (backbone de destilación): https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Dataset ADE20K: https://huggingface.co/datasets/zhoubolei/scene_parse_150
