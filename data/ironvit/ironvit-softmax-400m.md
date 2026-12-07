# IRONVIT/IronViT-Softmax-400M

## Resumen

IronViT-Softmax-400M es un codificador visual (vision encoder) de 421 millones de parámetros desarrollado por IRONVIT, presentado como parte de la familia IronViT. Se trata de un transformer de visión puro con atención softmax en sus 27 bloques, destilado mediante múltiples profesores (clasificación, segmentación, profundidad y backbones de VLM) sobre la torre de un Qwen3-VL. El modelo está pensado como backbone visual de propósito general para percepción multitarea y como torre de visión de un modelo visión-lenguaje.

El problema que resuelve es la fragmentación de encoders especializados: en lugar de mantener un backbone para clasificación, otro para segmentación y otro para profundidad, IronViT-Softmax-400M concentra esas capacidades en un único encoder de 1152 dimensiones ocultas y 27 capas. Su contexto visual se define por número de parches: por defecto trabaja con imágenes de 384×384 con parches de 16×16, y admite secuencias más largas hasta un máximo de 576 parches preservando la relación de aspecto.

Es relevante ahora porque ofrece resultados competitivos frente a SigLIP2 NaFlex SO400M, DINOv3-L y el propio Qwen3-ViT 400M en tareas densas (segmentación y profundidad) con licencia Apache 2.0, lo que facilita su uso comercial e integración en pipelines de transformers. Su read-out combina 8 registros con atención de pooling aprendida (MAP), lo que lo hace directamente utilizable tanto para extracción de características globales como para tareas densas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (ViT) con atención softmax no causal, QK-RMSNorm y 2-D RoPE |
| Parametros totales | 421.223.472 (421M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 576 parches máximo (por defecto 384×384, parche 16×16) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo visual, sin capacidades linguisticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (custom_code en transformers) |

| Parametro adicional | Valor |
|---|---|
| Dimension oculta | 1152 |
| Profundidad | 27 bloques |
| Cabezas de atención | 16 |
| MLP | 4304, activación `gelu_pytorch_tanh` |
| Tamano de parche / temporal / merge | 16 / 2 / 2 |
| Posiciones | rejilla aprendida 48×48 + RoPE 2-D |
| Read-out | 8 registros + atención de pooling aprendida (MAP) |
| Tamano del repo | 0.9 GB |

## Arquitectura y entrenamiento

IronViT-Softmax-400M es un transformer de visión con 27 bloques, dimensión oculta de 1152 y 16 cabezas de atención. Emplea atención softmax no causal con normalización QK-RMSNorm, un MLP de 4304 unidades con activación `gelu_pytorch_tanh`, parches de 16×16 con factor temporal 2 y merge 2, y codificación posicional híbrida mediante una rejilla aprendida de 48×48 combinada con RoPE 2-D. El read-out utiliza 8 registros más atención de pooling aprendida (MAP) para producir un resumen global de la imagen, además de las características por parche.

El entrenamiento se basa en destilación multi-profesor: se transfieren capacidades desde profesores de clasificación, segmentación, profundidad y backbones de VLM hacia un único backbone con la torre de Qwen3-VL como base. El autor no detalla en la model card el número de tokens de entrenamiento ni la composición exacta del dataset. La innovación destacable es la unificación de tareas densas y globales en un solo encoder con atención softmax, frente a variantes híbridas de la misma familia (IronViT-Hybrid-400M). El modelo no genera texto: es un extractor de características visuales.

## Capacidades

- Extracción de características visuales globales mediante MAP pooling (`global_features`, dimensión 1152).
- Extracción de características densas por parche (`patch_features`, `[num_patches, 1152]`) en orden bloqueado, reordenable a rejilla raster con `to_raster_order`.
- Clasificación de imágenes (linear probe, kNN y zero-shot mediante adaptador a espacio de texto de PE-Core-G14-448).
- Segmentación semántica densa (evaluada en ADE20K).
- Estimación de profundidad (evaluada en NYUv2).
- Uso como torre de visión de un modelo visión-lenguaje.
- Soporte de resolución fija (384×384 por defecto) o con preservación de aspecto limitada a `max_patches` (576).
- Soporte de secuencias visuales más largas con coste cuadrático en atención softmax.
- No soporta tool calling, function calling, agentes ni generación de texto.

## Casos de uso

- Segmentación semántica en producción: el modelo produce características por parche que, tras reordenarlas a rejilla raster, alimentan cabezas de segmentación ligeras; sus 52,97 mIoU en ADE20K lo hacen adecuado para pipelines de percepción de escenas.
- Estimación de profundidad monocular: con 0,339 RMSE en NYUv2, sirve como backbone para módulos de profundidad en robótica o conducción asistida.
- Torre de visión de un VLM: al derivar de la torre de Qwen3-VL, se integra como encoder visual en arquitecturas visión-lenguaje que requieran un backbone Apache 2.0.
- Búsqueda y recuperación de imágenes: las `global_features` de 1152 dimensiones permiten indexar imágenes para similitud vectorial en motores de búsqueda visual.
- Clasificación zero-shot: mediante el adaptador `pe_zeroshot_head.pt` incluido, se puede clasificar en categorías arbitrarias sin reentrenar, útil para etiquetado automático de catálogos.
- Preentrenamiento de cabezas downstream: congelar el encoder y entrenar cabezas específicas (detección, atributos, calidad) con pocos datos, aprovechando su linear probe de 87,35 en IN-1k.
- Percepción multitarea en robótica: un único backbone que cubre clasificación, segmentación y profundidad reduce el coste de despliegue en sistemas embebidos con requisitos de latencia moderados.

## Benchmarks y rendimiento

| Benchmark | IronViT-Softmax-400M | SigLIP2 NaFlex SO400M | DINOv3-L | Qwen3-ViT 400M |
|---|---|---|---|---|
| IN-1k linear probe | 87,35 | 87,45 | 87,07 | 78,28 |
| IN-1k kNN | 85,82 | 85,28 | 85,42 | 80,22 |
| IN-1k zero-shot | 83,27 | no disponible | no disponible | no disponible |
| ADE20K mIoU | 52,97 | 44,48 | 52,86 | 33,81 |
| NYUv2 RMSE (menor es mejor) | 0,339 | 0,459 | 0,320 | 0,503 |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 0,9-1,1 GB para los pesos (421M parámetros), más memoria de activaciones según resolución y número de parches.
- GPU recomendadas: A100, H100 o L40S para lotes grandes y resoluciones altas; RTX 4090 y RTX 3090 para inferencia interactiva.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bfloat16; con cuantización no documentada se podría reducir, pero el autor no publica tipos de cuantización.
- Opciones de despliegue: transformers con `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles en la información proporcionada; el coste crece de forma cuadrática con la longitud de secuencia por la atención softmax.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto visual | IN-1k linear | ADE20K mIoU | Licencia |
|---|---|---|---|---|---|
| IronViT-Softmax-400M | 421M | 576 parches | 87,35 | 52,97 | Apache 2.0 |
| SigLIP2 NaFlex SO400M | ~400M | flexible (NaFlex) | 87,45 | 44,48 | no disponible en la información |
| DINOv3-L | no disponible | no disponible | 87,07 | 52,86 | no disponible en la información |
| Qwen3-ViT 400M | ~400M | no disponible | 78,28 | 33,81 | no disponible en la información |

IronViT-Softmax-400M iguala o supera a SigLIP2 y DINOv3-L en clasificación kNN y segmentación, y queda por detrás de DINOv3-L en profundidad (0,339 frente a 0,320 RMSE). Su ventaja principal es la licencia Apache 2.0 explícita y su disponibilidad en Hugging Face con código de transformers.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- El contexto visual está limitado a 576 parches por defecto; secuencias mayores encarecen la atención de forma cuadrática.
- Los sesgos del modelo dependen de los profesores y del dataset de destilación, no detallados en la model card; pueden aparecer sesgos demográficos o de dominio en clasificación y segmentación.
- Riesgo de degradación fuera del dominio de entrenamiento (imágenes médicas, satelitales, industriales) sin ajuste fino.
- El uso de `trust_remote_code=True` implica ejecutar código del autor; conviene auditar el repositorio antes de desplegar.
- La evaluación zero-shot depende de un adaptador y un clasificador de texto fijos (`pe_zeroshot_head.pt`), lo que limita la flexibilidad de categorías.
- No se documentan tipos de cuantización ni métricas de latencia/throughput, lo que dificulta planificar despliegues con requisitos estrictos.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las licencias de los profesores y datasets subyacentes si se redistribuye el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IRONVIT/IronViT-Softmax-400M
- Variante híbrida: https://huggingface.co/IRONVIT/IronViT-Hybrid-400M
- Paper (arXiv): https://arxiv.org/abs/2609.29252
- Página del proyecto: https://xpeng-robotics.github.io/iron-fm/?model=vit
- Repositorio GitHub: https://github.com/xpeng-robotics-foundation/IronViT
