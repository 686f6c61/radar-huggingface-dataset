# 1bit-MONSTER/Inkling-2-Mini-MXFP8-experts

## Resumen

Inkling-2-Mini-MXFP8-experts es un repositorio de datos publicado por el usuario 1bit-MONSTER que contiene un subconjunto byte a byte de los pesos de expertos enrutados (routed experts) de las capas 20 a 23 del modelo base thinkingmachines/Inkling-2-Mini. No es un modelo independiente ni un release ejecutable: es una pieza de entrada para la tarjeta Loom Inkling-2-Mini-NVFP4-MXFP8-loom, que lo fija por repositorio, revisión y sha256 en su archivo model.json.lock. El propio autor lo clasifica como "declined" bajo su puerta de publicación y advierte explícitamente que no se carga ni se sirve por sí solo.

El modelo base Inkling-2-Mini, de Thinking Machines, es un MoE con 26.000 millones de parámetros y licencia Apache-2.0. Este repositorio aísla 16 tensores (4,2 GB) que el checkpoint original publica en formato MXFP8 (pesos E4M3 con una escala UE8M0 por cada 32 valores), sin recuantizar, convertir ni reordenar. Su relevancia es de auditoría y de eficiencia: permite al motor Loom leer esas cuatro capas tal como las publicó el autor original en lugar de la recuantización Q8_0 de los GGUF de Unsloth, y evita descargar los 19,5 GB completos del archivo safetensors original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE enrutado (routed experts) del modelo base Inkling-2-Mini; subconjunto de capas 20-23 |
| Parametros totales | 26 B (modelo base Inkling-2-Mini) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (E4M3 con escala UE8M0 cada 32 valores), byte-identical al checkpoint original |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (sujeto a la Model Acceptable Use Policy de Thinking Machines) |
| Formato de pesos | safetensors (F8_E4M3 y U8 para escalas) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: extrae 16 tensores del archivo model-00001-of-00001.safetensors de thinkingmachines/Inkling-2-Mini (revisión b85c3cfa615fc413cc9af3379f491b963f3b586a, sha256 65e60f51aa1284d4fb022584908c315270334d991828bb774af60584523539d1, 19.526.019.168 bytes). Los tensores corresponden a los expertos enrutados de las capas 20, 21, 22 y 23, con nombres, dtypes y formas idénticos a los del upstream. Por cada capa se incluyen cuatro tensores: w13_weight (F8_E4M3, forma [128, 2304, 2304]), w13_weight_scale (U8, [128, 2304, 72]), w2_weight (F8_E4M3, [128, 2304, 1152]) y w2_weight_scale (U8, [128, 2304, 36]). El archivo resultante, Inkling-2-Mini-MXFP8-experts.safetensors, ocupa 4.204.267.656 bytes con sha256 3ef844b57270b474d15377aff110778f89a69db452bf7644198250adc8688367, y se acompaña de provenance.jsonl con el sha256 de cada tensor en origen y en destino, iguales para los 16.

La arquitectura del modelo base es un MoE en bucle (looped MoE) según la documentación de la familia 1bit; no se dispone de más detalle sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica de este repositorio es la preservación exacta del formato MXFP8 nativo para las capas 20-23, lo que permite al motor Loom ejecutar kernels nativos sin recuantizar a Q8_0.

## Capacidades

- El repositorio no es un modelo ejecutable: no genera texto, no razona y no soporta tool calling por sí mismo.
- Su función es servir como archivo de datos auditable para la tarjeta Loom que lo consume.
- Los tensores son intercambiables con los del checkpoint original allí donde solo se lean esas cuatro capas.
- No dispone de capacidades multilingües, de visión, de audio ni de modo de pensamiento propias.
- Cualquier capacidad de generación, agentes o multi-step reasoning corresponde al modelo base Inkling-2-Mini, no a este subconjunto.

## Casos de uso

- Auditoría de pesos: verificar mediante provenance.jsonl que los 16 tensores de las capas 20-23 son byte a byte idénticos a los del checkpoint original de Thinking Machines, con sha256 coincidente en origen y destino.
- Inferencia con kernels nativos MXFP8: la tarjeta Loom Inkling-2-Mini-NVFP4-MXFP8-loom lee estos expertos tal como se publicaron, evitando la recuantización Q8_0 de los GGUF de Unsloth y reduciendo la pérdida de precisión en esas capas.
- Ahorro de ancho de banda y almacenamiento: descargar 4,2 GB en lugar de los 19,5 GB del safetensors completo cuando solo se necesitan los expertos de las capas 20-23.
- Integración en pipelines de CI de modelos: fijar el repositorio, la revisión y el sha256 en model.json.lock para garantizar reproducibilidad de la tarjeta Loom que lo consume.
- Sustitución directa en herramientas upstream: al conservar nombres, dtypes y formas originales, el archivo puede reemplazar al original en cualquier lector que solo acceda a esos tensores.
- Investigación sobre cuantización MXFP8: estudiar el impacto de E4M3 con escala UE8M0 cada 32 valores en capas concretas de un MoE de 26 B sin tener que manipular el checkpoint completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este repositorio. La model card sí reporta métricas de la tarjeta Loom que lo consume, no de este archivo:

| Metrica | Valor | Contexto |
|---|---|---|
| Decode con drafter (Strix Halo, hrx-loom 0.3.0) | 52-60 tok/s (mediana 53,5; ~91 tok/s en respuestas cortas) | Tarjeta Loom NVFP4-MXFP8 |
| Prefill a 16k tokens | 2.085-2.094 tok/s | Tarjeta Loom NVFP4-MXFP8 |
| KLD medio vs referencia HF bf16 | 0,004583 | Tarjeta Loom NVFP4-MXFP8 |
| KLD medio (variante sin kernels nativos, Q8_0 en capas 20-23) | 0,004571 | Tarjeta Loom base |
| KLD medio (atención y cabeza en NVFP4) | 0,018259 / top-1 95,07 % | Variante opt-in NVFP4-attention |

## Requisitos de hardware

- VRAM estimada para este repositorio: 4,2 GB de almacenamiento para los pesos MXFP8 de las capas 20-23; no es un modelo cargable de forma autónoma.
- GPU recomendadas: el autor indica que corre en HRX GPU con pesos de expertos MXFP8 nativos para la ruta Loom; las mediciones se hicieron en Strix Halo.
- No cabe ni se ejecuta en GPU de consumo por sí solo, porque no incluye el resto del modelo (atención, embeddings, cabeza de salida, resto de capas).
- Opciones de despliegue: únicamente a través de la tarjeta Loom Inkling-2-Mini-NVFP4-MXFP8-loom con hrx-loom 0.3.0; no se soporta carga directa con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para este archivo; las cifras de la tarjeta Loom se recogen en la sección de benchmarks.

## Comparativa con modelos similares

| Repositorio | Contenido | Uso | Tamano |
|---|---|---|---|
| Inkling-2-Mini-MXFP8-experts (este) | Expertos MXFP8 de capas 20-23, byte-identical | No se usa solo; entrada de la tarjeta Loom | 4,2 GB |
| Inkling-2-Mini-NVFP4-MXFP8-loom | Tarjeta Loom completa con kernels nativos y drafter DSpark | Artefacto principal para ejecutar | no disponible |
| Inkling-2-Mini-loom | Tarjeta Loom sin kernels nativos (Q8_0 en capas 20-23) | Alternativa base de la tarjeta | no disponible |
| Inkling-2-Mini-GGUF-quants | GGUF Q8_0, Q5_K, Q4_K_M y asignación mixta con KLD medido | Uso estilo llama.cpp | no disponible |
| Inkling-2-Mini-NVFP4-attention | Atención y cabeza de salida en NVFP4 | Variante opt-in de velocidad | no disponible |

## Limitaciones y advertencias

- No es un release independiente: no se carga ni se sirve por sí solo; el autor lo clasifica como "declined" bajo su puerta de publicación.
- Solo contiene 16 tensores de 4 capas; el resto del modelo (atención, embeddings, cabeza de salida, capas 0-19 y 24 en adelante) no está incluido.
- Uso comercial permitido por Apache-2.0, pero sujeto a la Model Acceptable Use Policy de Thinking Machines, que puede imponer restricciones adicionales.
- Riesgo de alucinación, sesgos y limitaciones de idioma o contexto: no disponibles para este archivo; dependen del modelo base Inkling-2-Mini.
- En HRX, la colocación para esta arquitectura aún no está completa según el issue engine#3491 del motor, lo que afecta al uso de los GGUF asociados.
- Cualquier cifra de rendimiento citada corresponde a la tarjeta Loom que consume este archivo, no a este repositorio de forma aislada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-MXFP8-experts
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Colección Inkling 2: https://huggingface.co/collections/thinkingmachines/inkling-2
- Tarjeta Loom principal: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-NVFP4-MXFP8-loom
- Tarjeta Loom base: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-loom
- GGUF quants: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-GGUF-quants
- Variante NVFP4-attention: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-NVFP4-attention
- GGUF de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
- Issue engine#3158: https://github.com/1bit-MONSTER/engine/issues/3158#issuecomment-7216723223
- Issue engine#3333: https://github.com/1bit-MONSTER/engine/issues/3333
- Issue engine#3491: https://github.com/1bit-MONSTER/engine/issues/3491
