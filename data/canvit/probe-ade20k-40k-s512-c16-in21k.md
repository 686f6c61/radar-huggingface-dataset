# canvit/probe-ade20k-40k-s512-c16-in21k

## Resumen

`canvit/probe-ade20k-40k-s512-c16-in21k` es una sonda lineal (linear probe) de segmentación semántica sobre ADE20K construida encima de las características congeladas del modelo base CanViT-B/16. CanViT, o Canvas Vision Transformer, es un modelo fundacional de visión activa desarrollado por investigadores del Mila (Yohaï-Eliel Berreby, Sabrina Du, Audrey Durand y B. Suresh Krishna) y presentado en NeurIPS 2026: en lugar de procesar la imagen completa de una vez, observa la escena mediante una secuencia de "glimpses" y acumula la información en un canvas de 16 × 16.

Este checkpoint concreto no es un modelo generativo ni un backbone generalista, sino un artefacto de evaluación: una cabeza de segmentación ligera (LayerNorm, dropout, BatchNorm y una convolución 1 × 1) entrenada sobre las features congeladas del backbone para producir logits de 150 clases ADE20K sobre una rejilla de 16 × 16. Su interés es doble: por un lado, permite reproducir el protocolo de probing del paper; por otro, sirve como referencia para comparar la calidad de las representaciones de CanViT frente a otros backbones en segmentación semántica de escenas.

El modelo se distribuye con licencia MIT, con la salvedad de que el backbone subyacente se destila de DINOv3, cuyos pesos originales están bajo la DINOv3 License. El repo es muy ligero (0,0 GB) y acumula 86 descargas desde su publicación en marzo de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer con canvas de 16 × 16 y atención sobre glimpses (CanViT-B/16) + sonda lineal de segmentación |
| Parametros totales | 159.894 (solo la sonda; el backbone se carga aparte) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa escenas de 512 × 512 px en 10 glimpses de 128 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT (backbone derivado de DINOv3, bajo DINOv3 License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La sonda se compone de LayerNorm, dropout (0,1), BatchNorm y una convolución 1 × 1 que proyecta las features del canvas de 16 × 16 a las 150 clases de ADE20K. El backbone CanViT-B/16 procesa la escena en 10 glimpses de 128 px con viewpoints R-IID sobre imágenes de 512 px, manteniendo un estado de canvas de 16 × 16. Las features del backbone permanecen congeladas durante todo el entrenamiento de la sonda.

El entrenamiento se realizó durante 40.000 pasos con batch size 16, optimizador AdamW (learning rate pico 0,0003, weight decay 0,001), warmup lineal de 1.500 pasos seguido de decaimiento coseno, y precisión bfloat16 con autocast. Se aplicaron las transformaciones de segmentación de DINOv3: scale jitter de factor 0,5 a 2, recortes aleatorios de 512 px con rechazo por ratio de clases, volteos horizontales con probabilidad 0,5 y distorsión fotométrica. Los pesos publicados corresponden al paso 34.000, seleccionado por mIoU en el split de validación de ADE20K. El dataset utilizado es `zhoubolei/scene_parse_150`.

## Capacidades

- Segmentación semántica de escenas interiores y exteriores con 150 clases ADE20K sobre una rejilla de salida de 16 × 16.
- Extracción de representaciones visuales a través del backbone CanViT-B/16 congelado.
- Procesamiento de escenas de 512 × 512 px mediante secuencias de 10 glimpses de 128 px.
- Evaluación reproducible del protocolo de probing del paper CanViT.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión generativa, audio ni otras modalidades.

## Casos de uso

- Reproducción de resultados del paper: cargar el checkpoint con `from_pretrained_with_probe` y evaluar mIoU sobre ADE20K val para verificar las cifras publicadas por los autores.
- Baseline para investigación en visión activa: comparar las representaciones de CanViT frente a otros backbones (DINOv3, ViT clásicos) bajo un protocolo de probing idéntico y controlado.
- Segmentación de escenas en prototipos: usar la salida de 150 clases para etiquetar regiones gruesas en imágenes de interiores o exteriores en aplicaciones de análisis de escena.
- Estudio de eficiencia de muestreo: evaluar cómo afecta el número y la distribución de glimpses (R-IID, foveados, etc.) a la calidad de la segmentación, ya que el canvas de 16 × 16 permite barridos sistemáticos.
- Docencia y divulgación: ejemplo didáctico de linear probing sobre features congeladas con un pipeline mínimo en `canvit-pytorch`.
- Investigación en destilación: analizar la transferencia de DINOv3 a un modelo de visión activa mediante la calidad de las features en una tarea densa como la segmentación.
- Validación de pipelines de despliegue: servir como test de integración para verificar que la librería `canvit-pytorch>=0.2` carga correctamente pesos y estado del canvas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de mIoU ni comparaciones numéricas con otros métodos; únicamente indica que el checkpoint publicado (paso 34.000) fue seleccionado por mIoU en validación de ADE20K.

## Requisitos de hardware

- VRAM estimada: la sonda en sí ocupa menos de 1 MB (159.894 parámetros en bfloat16), pero el backbone CanViT-B/16 debe cargarse adicionalmente; el consumo dominante proviene del backbone, no de la sonda.
- GPU recomendadas: cualquier GPU con al menos 8-16 GB de VRAM para inferencia del backbone a 512 px; A100 o H100 para entrenamiento o evaluación por lotes a gran escala.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, siempre que el backbone quepa en memoria.
- Opciones de despliegue: la librería oficial `canvit-pytorch>=0.2` (instalable con `uv add`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| canvit/probe-ade20k-40k-s512-c16-in21k | 159.894 (sonda) + backbone CanViT-B/16 | Escenas 512 × 512 px, canvas 16 × 16 | Segmentación semántica ADE20K (150 clases) | MIT (backbone DINOv3 License) | Hugging Face |
| Backbone base canvit/canvitb16-add-vpe-pretrain-... | no disponible en la informacion | Escenas 512 × 512 px, canvas 16 × 16 | Representaciones visuales generales | MIT (DINOv3 License) | Hugging Face |
| Sondas lineales sobre DINOv3 (referencia del paper) | no disponible | Depende del backbone | Segmentación semántica ADE20K | DINOv3 License | GitHub / Hugging Face |

No se dispone de cifras comparativas de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- La salida es de baja resolución espacial (16 × 16 para una escena de 512 × 512), adecuada para evaluación de representaciones pero no para segmentación de alta fidelidad.
- Es una sonda de evaluación, no un modelo listo para producción: no debe usarse como segmentador final sin un backbone y un pipeline adicionales.
- El backbone se destila de DINOv3; el uso comercial debe revisar la DINOv3 License además de la licencia MIT del checkpoint.
- Riesgo de sesgos heredados del dataset ADE20K (escenas predominantemente de interiores y exteriores de ciertas regiones) y de DINOv3.
- No hay información sobre robustez ante dominios fuera de distribución, imágenes médicas, satelitales o de baja iluminación.
- La model card advierte de un cambio de API entre `canvit-pytorch` 0.1 y 0.2: con versiones antiguas debe pasarse `revision="canvit-pytorch-0.1"` a `from_pretrained`.
- Solo se publican pesos en safetensors; no se documentan cuantizaciones ni formatos alternativos.
- No apto para tareas lingüísticas, multimodales texto-imagen ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/canvit/probe-ade20k-40k-s512-c16-in21k
- Modelo base: https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02
- Paper (NeurIPS 2026, OpenReview): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- Colección de checkpoints: https://huggingface.co/canvit
- Dataset ADE20K (scene_parse_150): https://huggingface.co/datasets/zhoubolei/scene_parse_150
- DINOv3 (repositorio y licencia): https://github.com/facebookresearch/dinov3
