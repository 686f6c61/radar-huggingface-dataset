# canvit/probe-ade20k-40k-s512-c12-in21k

## Resumen

`canvit/probe-ade20k-40k-s512-c12-in21k` es una sonda lineal (linear probe) de segmentación semántica sobre ADE20K, construida encima de las características congeladas del modelo base CanViT-B/16. CanViT (Canvas Vision Transformer) es un modelo fundacional de visión activa desarrollado por Yohaï-Eliel Berreby, Sabrina Du, Audrey Durand y B. Suresh Krishna, presentado en NeurIPS 2026. En lugar de procesar una imagen completa de una sola pasada, CanViT observa la escena mediante una secuencia de vistazos (glimpses) y acumula la información en un lienzo (canvas) de 12 × 12 posiciones.

Este checkpoint no es un modelo generativo ni un clasificador general: es un artefacto de evaluación que demuestra la calidad de las representaciones aprendidas por el backbone. La sonda añade una capa de normalización, dropout, BatchNorm y una convolución 1 × 1 sobre el canvas de 12 × 12, y produce logits de 150 clases ADE20K con resolución de mapa de 12 × 12. Su relevancia es metodológica: permite verificar de forma reproducible cuánta información semántica de segmentación retiene el canvas congelado de CanViT.

El modelo base subyacente es `canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16`, un ViT-B/16 con vistazos de 128 px y escenas de 512 px, preentrenado por destilación desde DINOv3. El probe se entrenó durante 40 000 pasos con batch de 16 y se libera el checkpoint del paso 31 000, seleccionado por mIoU en validación de ADE20K.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal sobre Canvas Vision Transformer (ViT-B/16 con canvas 12 × 12); capa LayerNorm + dropout + BatchNorm + convolución 1 × 1 |
| Parametros totales | 159 894 (según safetensors; corresponde a los pesos de la sonda, no al backbone) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; canvas de 12 × 12 posiciones, escenas de 512 px y vistazos de 128 px |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT (backbone preentrenado por destilación de DINOv3, sujeto a la DINOv3 License) |
| Formato de pesos | safetensors |
| Pipeline | image-segmentation |
| Dataset de entrenamiento | zhoubolei/scene_parse_150 (ADE20K) |
| Resolución de entrada | escenas de 512 px, vistazos de 128 px |
| Número de clases | 150 (ADE20K) |
| Pasos de entrenamiento | 40 000 (checkpoint liberado: paso 31 000) |
| Optimizador | AdamW, lr pico 0,0003, weight decay 0,001 |
| Precisión | autocast bfloat16 |

## Arquitectura y entrenamiento

El backbone CanViT es un transformer de visión con un mecanismo de visión activa: recibe vistazos individuales de 128 px muestreados en viewpoints concretos y actualiza un estado persistente (el canvas) de 12 × 12 posiciones que representa la escena completa de 512 px. El preentrenamiento del backbone se realizó por destilación desde DINOv3-B/16 sobre un conjunto de datos no especificado en la información disponible (el sufijo `in21k` sugiere ImageNet-21k, aunque no se confirma explícitamente).

La sonda aquí publicada entrena únicamente los parámetros añadidos (LayerNorm, dropout 0,1, BatchNorm y convolución 1 × 1) sobre características congeladas del canvas, siguiendo el protocolo de probing del paper. El entrenamiento usa rollouts de 10 vistazos con viewpoints R-IID, aumento de datos heredado de DINOv3 (scale jitter de factor 0,5 a 2, recortes aleatorios de 512 px con rechazo por ratio de clases, flips horizontales con probabilidad 0,5 y distorsión fotométrica), calentamiento lineal de 1 500 pasos y decaimiento coseno. No se menciona RLHF ni DPO, lo cual es esperable en un modelo puramente visual.

## Capacidades

- Segmentación semántica de 150 clases ADE20K sobre el canvas de 12 × 12, con mapas de baja resolución (12 × 12) que requieren postprocesado para resolución completa.
- Evaluación de representaciones: mide la calidad de las features congeladas de CanViT sin reentrenar el backbone.
- Procesamiento de escenas de 512 px mediante agregación de vistazos de 128 px en un estado recurrente.
- Integración con la librería `canvit-pytorch` (>= 0.2) mediante `CanViTForSemanticSegmentation.from_pretrained_with_probe`.
- No soporta tool calling, function calling, agentes, generación de texto, código, matemáticas, visión generativa, audio ni modo thinking.
- Capacidades multilingües: no aplica (modelo sin componente lingüístico).

## Casos de uso

- Evaluación de modelos fundacionales de visión: sirve como referencia reproducible para medir cuánta semántica de segmentación retiene el canvas de CanViT frente a otros backbones (DINOv3, ViT clásicos) bajo el mismo protocolo de probing.
- Investigación en visión activa: permite analizar cómo la política de viewpoints (R-IID, 10 vistazos) afecta a la calidad de la segmentación, comparando checkpoints intermedios del entrenamiento.
- Prototipado rápido de segmentación de bajo coste: al ser una sonda lineal sobre features congeladas, el coste de entrenamiento y de inferencia de la cabeza es mínimo, útil para validar pipelines antes de invertir en fine-tuning completo.
- Segmentación aproximada de escenas interiores y exteriores: con 150 clases ADE20K (pared, suelo, cielo, vegetación, mobiliario, vehículos), adecuada para tareas de comprensión de escena a baja resolución.
- Baseline en benchmarks de segmentación semántica: punto de comparación para nuevos métodos de probing o de adaptación de features congeladas.
- Docencia y reproducción de experimentos: el código de ejemplo de la model card permite ejecutar el pipeline completo en pocas líneas, útil para cursos o tutoriales sobre evaluación de representaciones visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que el checkpoint se seleccionó por mIoU en validación de ADE20K en el paso 31 000, pero no se proporciona el valor numérico de mIoU ni comparaciones con otros métodos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. La sonda en sí es minúscula (159 894 parámetros), pero requiere cargar el backbone CanViT-B/16 (~86 M de parámetros en ViT-B/16) más el estado del canvas.
- GPU recomendadas: cualquier GPU con al menos ~4-8 GB de VRAM debería bastar para el backbone ViT-B/16 en bfloat16 a 512 px; A100, H100 o RTX 4090 ofrecen margen holgado.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 o superiores, aunque no se confirma en la información disponible.
- Opciones de despliegue: `canvit-pytorch` (>= 0.2) como librería principal; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| probe-ade20k-40k-s512-c12-in21k (este) | Sonda lineal sobre CanViT-B/16 | 159 894 (sonda) + backbone ViT-B/16 | Canvas 12 × 12, escenas 512 px | MIT | Hugging Face |
| DINOv3 (backbone base) | ViT auto-supervisado | ~86 M (ViT-B/16) | Imagen completa, parches | DINOv3 License | GitHub / pesos públicos |
| Segmentadores ADE20K clásicos (p. ej. UperNet + backbone) | Segmentación densa supervisada | Variable (decenas a cientos de M) | Imagen completa | Variable | Amplia |

La comparación directa con otros probes ADE20K de CanViT u otros backbones no está disponible en la información proporcionada; la model card remite a la página de checkpoints de CanViT para el resto de variantes.

## Limitaciones y advertencias

- La salida es un mapa de 12 × 12, muy inferior a la resolución de entrada (512 px); requiere interpolación o postprocesado para uso práctico y pierde detalle fino.
- Es una sonda lineal sobre features congeladas: no es un modelo de segmentación de propósito general ni compite con segmentadores densos entrenados de extremo a extremo.
- Entrenado exclusivamente con el protocolo de probing del paper (10 vistazos, viewpoints R-IID); el rendimiento puede degradarse con otras políticas de muestreo o números de vistazos.
- Riesgo de sesgo heredado de ADE20K y de DINOv3: las 150 clases y la distribución de escenas condicionan fuertemente lo que el modelo reconoce.
- No hay datos publicados de mIoU ni de benchmarks en la información disponible, por lo que no se puede verificar su rendimiento real.
- Licencia MIT para la sonda, pero el backbone se preentrenó por destilación desde DINOv3, sujeto a la DINOv3 License; conviene revisar las condiciones de uso comercial del backbone antes de desplegarlo en producción.
- No apto para tareas de texto, agentes, tool calling ni generación; cualquier uso en esos dominios es inadecuado.
- El repositorio tiene 82 descargas y 0 likes, lo que sugiere adopción muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/canvit/probe-ade20k-40k-s512-c12-in21k
- Modelo base: https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02
- Paper (NeurIPS 2026, OpenReview): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- Todos los checkpoints: https://huggingface.co/canvit
- DINOv3 (repositorio y licencia): https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Dataset ADE20K: https://huggingface.co/datasets/zhoubolei/scene_parse_150
