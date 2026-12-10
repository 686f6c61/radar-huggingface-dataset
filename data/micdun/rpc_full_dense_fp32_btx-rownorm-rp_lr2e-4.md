# micdun/rpc_full_dense_fp32_btx-rownorm-rp_lr2e-4

## Resumen

`micdun/rpc_full_dense_fp32_btx-rownorm-rp_lr2e-4` es un checkpoint experimental derivado de Qwen2.5-VL-3B-Instruct, publicado por el usuario micdun en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un post-entrenamiento de solo enrutadores (router-only post-training) sobre una arquitectura Mixture-of-Experts de tres expertos construida a partir de los pesos densos del modelo base. El checkpoint parte de los finetunes densos en fp32 sobre datos completos de los conjuntos RexGradient, PadChest y CheXpert, todos ellos corpus de radiología torácica.

El modelo resuelve un problema muy concreto: explorar si un enrutador MoE inicializado con filas de longitud unitaria y entrenado únicamente en float32 puede aprender a especializar tres expertos entre dominios de imagen médica sin tocar el resto de pesos. Todos los pesos quedan congelados salvo las puertas MoE de texto y visión, lo que convierte este checkpoint en un artefacto de investigación más que en un modelo listo para producción.

Es relevante ahora porque documenta una receta reproducible de post-entrenamiento de enrutadores sobre un VLM de 3B con contexto multimodal, y porque el repositorio incluye el script de lanzamiento exacto (`scripts/modal_mm_tuning/router_posttraining/cxr_router_posttune_fp32.py` dentro de FlexBagel). El número real de parámetros en safetensors es de 9.465.572.864, muy superior a los 3B del modelo base, lo que refleja la expansión de los expertos MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL) con capas MoE de 3 expertos en texto y visión (BTX) |
| Parametros totales | 9.465.572.864 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-VL-3B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (los pesos del repo se distribuyen en safetensors; el entrenamiento se hizo en fp32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct, un transformer multimodal con torre de visión y decoder de lenguaje. Sobre esa base se construye una variante MoE de tres expertos (denominada BTX en la model card) tanto en las puertas de texto como en las de visión. El punto de partida son los finetunes densos en fp32 entrenados con los datos completos de RexGradient-8bit, PadChest y CheXpert, tres conjuntos de radiografía de tórax.

El post-entrenamiento es estrictamente router-only: todos los pesos quedan congelados excepto las puertas MoE de texto y visión, que se mantienen en float32 durante el entrenamiento. El conjunto de datos son 15.000 filas agrupadas, 5.000 muestreadas con semilla 42 de cada uno de los tres corpus. Se realiza una época con batch efectivo de 192 (79 pasos de optimizador), schedule lineal con 10% de warmup, weight decay 0 y todos los expertos activos durante el entrenamiento. El enrutamiento es producto escalar plano sin normalización top-k. Los learning rates son 2e-4 para las puertas del decoder y 1e-4 para las de visión, partiendo de filas de enrutador de longitud unitaria.

## Capacidades

- Generación de texto y razonamiento multimodal heredados de Qwen2.5-VL-3B-Instruct.
- Comprensión de imágenes, incluyendo radiografías de tórax de los dominios RexGradient, PadChest y CheXpert.
- Enrutamiento MoE especializado por dominio médico a través de tres expertos en texto y visión.
- Capacidades del modelo base (tool calling, agentes, multilingüismo) potencialmente preservadas al no modificarse los pesos, aunque no verificadas en la model card.
- No se documentan capacidades adicionales específicas (thinking mode, audio, etc.).

## Casos de uso

- Investigación sobre enrutamiento MoE: el checkpoint permite analizar cómo un enrutador entrenado solo en puertas distribuye tokens entre tres expertos cuando los dominios de entrada son radiógrafos de distintos orígenes. Es adecuado porque la receta de entrenamiento está documentada paso a paso.
- Estudio de especialización por dominio en imagen médica: comparar la asignación de expertos entre RexGradient, PadChest y CheXpert permite evaluar si el enrutador aprende sesgos de dominio sin supervisión explícita.
- Reproducibilidad de experimentos: el script `cxr_router_posttune_fp32.py` del repositorio FlexBagel permite replicar el entrenamiento con los mismos hiperparámetros (LR 2e-4/1e-4, batch 192, 79 pasos).
- Base para ablaciones de inicialización de enrutadores: al partir de filas de longitud unitaria, sirve como línea base para comparar otras inicializaciones o normalizaciones top-k.
- Prototipado de asistentes de radiología: con las cautelas oportunas, el modelo puede generar descripciones de estudios de tórax, aunque sin validación clínica publicada.
- Docencia y divulgación: ejemplo práctico de post-entrenamiento selectivo en un VLM de 3B con arquitectura MoE, útil para explicar congelación de pesos y ajuste de puertas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 18,9 GB en safetensors, por lo que en fp32 se necesitan al menos ~19 GB solo para pesos, más overhead de activaciones y caché KV. En fp16/bf16 bajaría a ~19 GB teóricos si se convierte, aunque no se documenta conversión.
- GPU recomendadas: A100 40GB/80GB, H100, o GPUs consumer de 24 GB (RTX 3090/4090) solo si se aplica cuantización o se reduce precisión, no confirmado por el autor.
- Cabe en consumer GPU: probablemente no en fp32 con 24 GB; requeriría cuantización no documentada.
- Opciones de despliegue: vLLM y TGI requerirían soporte para la arquitectura MoE modificada, no confirmado; llama.cpp/Ollama no soportan de forma nativa esta variante sin conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rpc_full_dense_fp32_btx-rownorm-rp_lr2e-4 | 9.465.572.864 | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-VL-3B-Instruct | ~3B | 32k (según model card oficial) | Apache 2.0 (según model card oficial) | Hugging Face |
| Qwen2.5-VL-7B-Instruct | ~7B | 32k (según model card oficial) | Apache 2.0 (según model card oficial) | Hugging Face |

La comparación con el modelo base es la más directa: este checkpoint multiplica por más de tres el número de parámetros al expandir a tres expertos, pero solo entrena las puertas, por lo que su rendimiento efectivo dependerá de la calidad de los finetunes densos de partida. No se dispone de benchmarks que permitan comparar capacidades reales frente a Qwen2.5-VL-3B-Instruct o Qwen2.5-VL-7B-Instruct.

## Limitaciones y advertencias

- Modelo de investigación: no hay benchmarks, licencia declarada ni idiomas documentados; no debe usarse en producción sin validación adicional.
- Sesgos conocidos: los corpus de radiología (RexGradient, PadChest, CheXpert) tienen sesgos demográficos y de adquisición que pueden propagarse al enrutador y a las respuestas.
- Riesgo de alucinación: al ser un VLM médico sin validación clínica, puede generar hallazgos inexistentes o interpretaciones erróneas de imágenes.
- Limitaciones de contexto e idioma: no confirmadas en la model card; se heredan del modelo base pero no se verifican.
- Restricciones de licencia: al no declararse licencia, no se puede asumir uso comercial permitido; el modelo base Qwen2.5-VL-3B-Instruct es Apache 2.0 según su model card oficial, pero este checkpoint no lo especifica.
- Caveat de producción: el entrenamiento solo afecta a las puertas MoE; cualquier cambio en el enrutamiento puede degradar el comportamiento del modelo base de forma impredecible.
- El número de parámetros (9,46B) y el tamaño del repo (18,9 GB) implican requisitos de hardware superiores a los del modelo base de 3B.

## Enlaces

- Hugging Face: https://huggingface.co/micdun/rpc_full_dense_fp32_btx-rownorm-rp_lr2e-4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Repositorio FlexBagel (referenciado en la model card, ruta del script): `scripts/modal_mm_tuning/router_posttraining/cxr_router_posttune_fp32.py` (no se proporciona URL directa en la informacion disponible)
