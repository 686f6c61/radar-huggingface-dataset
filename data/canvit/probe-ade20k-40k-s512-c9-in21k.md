# canvit/probe-ade20k-40k-s512-c9-in21k

## Resumen

Este repositorio contiene una sonda lineal (linear probe) de segmentación semántica sobre el dataset ADE20K, construida sobre las características congeladas del modelo CanViT (Canvas Vision Transformer) en su configuración de lienzo de 9 × 9. No es un modelo generativo ni un modelo de lenguaje: es un checkpoint de evaluación que demuestra qué información semántica codifica el estado interno de CanViT tras procesar una escena mediante una secuencia de vistazos. Lo desarrolla el equipo de CanViT (Berreby, Du, Durand y Krishna) y se publica junto al artículo "CanViT: Toward Active-Vision Foundation Models" presentado en NeurIPS 2026.

CanViT es un modelo fundacional de visión activa: en lugar de procesar una imagen completa de una sola pasada, observa la escena a través de una secuencia de glimpses (recortes de 128 px) y acumula la información en un lienzo (canvas) de ámbito global. Esta sonda entrena únicamente una cabeza de segmentación sobre esas representaciones congeladas, siguiendo el protocolo de probing del paper, para medir la calidad de las features sin reentrenar el backbone.

El interés práctico es doble: por un lado sirve como referencia reproducible para evaluar representaciones de visión activa frente a ViT estándar; por otro, permite usar CanViT como extractor de segmentación semántica de 150 clases con un coste de entrenamiento mínimo, ya que el backbone permanece congelado. El checkpoint liberado corresponde al paso 34.500 de 40.000, seleccionado por mIoU en validación de ADE20K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer con canvas global (CanViT), backbone ViT-B/16 con vistazos de 128 px sobre escenas de 512 px; sonda lineal sobre lienzo 9 × 9 |
| Parametros totales | 159.894 (solo la sonda; el backbone CanViT-B/16 se carga aparte desde el repo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); lienzo de 9 × 9 posiciones y 10 vistazos de 128 px por rollout |
| Tipos de cuantizacion | no disponible (pesos en bfloat16/safetensors) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades linguisticas) |
| Licencia | MIT (el backbone deriva de DINOv3, sujeto a la licencia de DINOv3) |
| Formato de pesos | safetensors (libreria canvit-pytorch >= 0.2) |

## Arquitectura y entrenamiento

La sonda se compone de LayerNorm, dropout (0,1), BatchNorm y una convolución 1 × 1 que proyecta las features del lienzo de CanViT a las 150 clases de ADE20K. El backbone es un ViT-B/16 preentrenado por destilación desde DINOv3, con vistazos de 128 px y un lienzo de 9 × 9; durante el probing el backbone permanece completamente congelado y solo se optimiza la cabeza.

El entrenamiento de la sonda consistió en 40.000 pasos con batch de 16, AdamW con learning rate pico de 0,0003 y weight decay de 0,001, calentamiento lineal de 1.500 pasos seguido de decaimiento coseno, precisión bfloat16 con autocast. Los rollouts de entrenamiento usan 10 vistazos de 128 px con viewpoints R-IID sobre escenas de 512 px. Como aumentación se aplican las transformaciones de segmentación de DINOv3: scale jitter entre 0,5 y 2, recortes aleatorios de 512 px con rechazo por ratio de clases, volteos horizontales con probabilidad 0,5 y distorsión fotométrica. El checkpoint publicado es el paso 34.500, elegido por mIoU en validación.

## Capacidades

- Segmentación semántica densa de 150 clases sobre escenas de 512 px, con salida de logits de forma [1, 150, 9, 9] que se remuestrea a la resolución de la imagen.
- Procesamiento de escenas mediante visión activa: secuencia de vistazos con viewpoints arbitrarios y estado de lienzo persistente entre pasos.
- Evaluación de representaciones: sirve como sonda reproducible para medir la calidad de las features de CanViT frente a otros backbones.
- Integración con el ecosistema `canvit-pytorch` (clase `CanViTForSemanticSegmentation`, utilidades `Viewpoint`, `sample_at_viewpoint`, `preprocess`).
- No soporta generación de texto, tool calling, agentes, matemáticas ni capacidades multilingües: es exclusivamente un modelo de visión.

## Casos de uso

- Segmentación semántica de interiores y escenas urbanas: el modelo etiqueta cada región de una imagen de 512 px en una de las 150 clases de ADE20K (pared, suelo, cielo, mobiliario, vegetación), útil para pipelines de anotación automática o preetiquetado en datasets de robótica e interiorismo.
- Preetiquetado para anotación humana: al generar máscaras densas de 150 clases, reduce el coste de etiquetado en proyectos de percepción; el revisor solo corrige errores en lugar de dibujar desde cero.
- Investigación en visión activa: la sonda permite comparar la calidad de las representaciones de CanViT con las de un ViT estándar bajo el mismo protocolo de probing, aislando el efecto del mecanismo de canvas y vistazos.
- Evaluación de modelos fundacionales de visión: sirve como benchmark interno para decidir si merece la pena adoptar CanViT frente a DINOv3 u otros backbones en una tarea de segmentación concreta.
- Prototipado rápido de segmentación sin reentrenamiento: al cargar el backbone congelado y la sonda en un solo paso (`from_pretrained_with_probe`), se obtiene un segmentador funcional con muy poco código y sin GPU de gran capacidad.
- Análisis de escenas en sistemas embebidos o de bajo consumo: al procesar vistazos de 128 px en lugar de la imagen completa, el coste por paso es menor y encaja en flujos con presupuesto computacional ajustado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el checkpoint se seleccionó por mIoU en validación de ADE20K, pero no incluye la cifra concreta ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el backbone es un ViT-B/16 (unos 86 M de parámetros) más una sonda de 159.894 parámetros, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para escenas de 512 px en bfloat16; A100/H100 no son necesarias para inferencia, solo para reentrenar la sonda a gran escala.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 en adelante; no se especifican requisitos mínimos exactos.
- Opciones de despliegue: la librería oficial `canvit-pytorch` (>= 0.2) con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| canvit/probe-ade20k-40k-s512-c9-in21k | 159.894 (sonda) + ViT-B/16 congelado | Escenas 512 px, lienzo 9 × 9, 10 vistazos de 128 px | Segmentación semántica ADE20K (150 clases) | MIT (backbone DINOv3) | Hugging Face |
| DINOv3 (ViT-B/16) | ~86 M | Imagen completa, resolución variable | Backbone de propósito general; requiere sonda propia | DINOv3 License | Hugging Face / GitHub |
| Segment Anything (SAM) | ~90 M (ViT-B) | Imagen completa, prompts de punto/caja | Segmentación promptable, no semántica por clase | Apache 2.0 | Meta AI |

La comparación con DINOv3 es la más directa porque CanViT se destila de él; la diferencia clave es el mecanismo de visión activa con canvas. SAM resuelve una tarea distinta (segmentación promptable sin etiquetas de clase), por lo que no es sustituible directamente. No se dispone de cifras de mIoU comparativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no soporta tool calling ni agentes; cualquier uso conversacional es un error de categoría.
- Solo cubre las 150 clases de ADE20K; las categorías fuera de ese vocabulario se asignarán a la clase más próxima, con riesgo de errores semánticos.
- La sonda se entrenó sobre features congeladas, por lo que su techo de rendimiento está acotado por la calidad del backbone CanViT; no se debe esperar una segmentación de estado del arte en dominios muy distintos de ADE20K.
- Riesgo de degradación fuera de distribución: escenas médicas, satelitales o industriales no representadas en ADE20K probablemente produzcan máscaras poco fiables.
- La licencia MIT de la sonda no exime del cumplimiento de la licencia de DINOv3 sobre el backbone; conviene revisar sus términos para uso comercial.
- El repositorio es muy pequeño (0,0 GB) y tiene pocas descargas (76) y ningún like, lo que sugiere poca validación externa; trátese como un artefacto de investigación.
- La API cambió entre `canvit-pytorch` 0.1 y 0.2; con versiones antiguas hay que pasar `revision="canvit-pytorch-0.1"` a `from_pretrained`, lo que puede romper scripts copiados de la model card.
- No se documentan sesgos demográficos ni geográficos específicos, pero al entrenarse sobre ADE20K (escenas mayoritariamente de interiores y exteriores de ciertos países) es esperable un sesgo hacia ese tipo de entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/canvit/probe-ade20k-40k-s512-c9-in21k
- Modelo base (CanViT-B/16): https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02
- Paper en OpenReview (NeurIPS 2026): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- Todos los checkpoints: https://huggingface.co/canvit
- Dataset ADE20K (scene_parse_150): https://huggingface.co/datasets/zhoubolei/scene_parse_150
- DINOv3 (backbone de destilación): https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
