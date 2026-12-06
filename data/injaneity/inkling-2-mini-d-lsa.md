# injaneity/Inkling-2-Mini-D-LSA

## Resumen

Inkling-2-Mini-D-LSA es un adaptador de atención dispersa (router) para el modelo base thinkingmachines/Inkling-2-Mini, desarrollado por el usuario injaneity. No se trata de un modelo completo, sino de un conjunto de 8 módulos `InklingIndexMap` (2.105.728 parámetros en BF16, un 0,008% del backbone) que se aplican sobre las pasadas globales lógicas 5, 11, 17, 23, 29, 35, 41 y 47 del transformer subyacente para sustituir la atención densa por una atención dispersa subcuadrática.

El adaptador implementa Latent Sparse Attention (D-LSA), una técnica descrita por Prefrontal AI y ETH Zurich, combinada con ideas de Subquadratic Sparse Attention de SubQ. Se destiló en 3,1 minutos sobre una sola GPU H200 usando 36 documentos sin etiquetar de FineWeb-Edu, con todos los pesos del modelo base congelados. El resultado es un router de 4,21 MB que reduce el coste computacional de la atención global en contextos largos sin reentrenar el backbone.

La relevancia del proyecto radica en que demuestra que es posible obtener mejoras medibles en tareas de contexto largo (hasta 3,45x más rápido en atención global a 128K tokens y 11,97x a 1M tokens) mediante un adaptador minúsculo y un proceso de destilación de apenas minutos. El modelo base es multimodal, y el adaptador se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de atención dispersa (router) sobre transformer multimodal con MoE y pasadas globales/locales |
| Parametros totales | 2.105.728 (BF16, 4,21 MB); 0,008% del backbone |
| Parametros activos | No aplica al adaptador (el modelo base es MoE; el número de parámetros activos del backbone no está disponible) |
| Longitud de contexto | Hasta 1M tokens evaluados en el escalado; el modelo base define el contexto máximo (no disponible) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en BF16; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`router.safetensors`) + `config.json` |

## Arquitectura y entrenamiento

El adaptador no modifica la arquitectura del backbone: inserta 8 módulos `InklingIndexMap` que actúan como routers de atención dispersa en las pasadas globales lógicas 5, 11, 17, 23, 29, 35, 41 y 47 de Inkling-2-Mini. Cada router selecciona un presupuesto fijo de `k = 4096` tokens clave para la atención global, sustituyendo la atención densa cuadrática por una agregación dispersa subcuadrática. Los kernels están implementados en Triton y se distribuyen en el repositorio `injaneity/inkling-dlsa`.

El entrenamiento consistió en una destilación de 3,1 minutos en una H200 con los pesos del modelo base congelados, usando 36 documentos sin etiquetar de HuggingFaceFW/fineweb-edu. La innovación técnica se apoya en dos trabajos previos: Latent Sparse Attention (D-LSA) de Prefrontal AI y ETH Zurich, y Subquadratic Sparse Attention (SSA) de SubQ. El adaptador se integra mediante la función `patch_inkling_model(model, router=..., budget_tokens=4096)`.

## Capacidades

- Aceleración de la atención global en contextos largos: reduce el tiempo de atención global hasta 3,45x a 128K tokens y 11,97x a 1M tokens frente a PyTorch FlashAttention.
- Mejora de precisión en tareas de contexto largo: gana en 4 de 4 benchmarks evaluados (BABILong 32K/64K/128K y LongBench-v2).
- Recuperación multi-aguja: 96/96 (100%) en RULER-MK-8 a 32K y 64K.
- Generalización a dominios no vistos: 8/8 documentos de 32K no vistos con perplejidad inferior a la densa (media -0,95%).
- Compatibilidad con el pipeline de transformers y con endpoints compatibles.
- Hereda las capacidades del modelo base Inkling-2-Mini (multimodal, MoE), aunque el adaptador solo afecta a la atención.

## Casos de uso

- Procesamiento de documentos largos: análisis de contratos, informes o expedientes de más de 100K tokens donde la atención global densa domina el coste; el adaptador reduce el tiempo de atención global entre 2,2x y 3,45x en ese rango.
- RAG sobre corpus extensos: recuperación multi-aguja verificada al 100% en RULER-MK-8 a 32K y 64K, adecuada para pipelines que insertan varios fragmentos relevantes en un contexto largo.
- Inferencia a 1M tokens: escenarios de resumen o QA sobre libros completos o bases de código, donde el adaptador logra 11,97x de aceleración en atención global y reduce el tiempo total de prefill un 40,5% a 256K.
- Despliegue con presupuesto de GPU ajustado: al ser un adaptador de 4,21 MB, se puede aplicar sobre un Inkling-2-Mini ya desplegado sin reentrenar ni duplicar el backbone.
- Evaluación de técnicas de atención dispersa: útil como referencia reproducible para investigadores que comparen D-LSA frente a atención densa en tareas de contexto largo.
- Servicios de chat con historial largo: conversaciones multi-turno con contexto de decenas de miles de tokens donde el coste de atención global es el cuello de botella.

## Benchmarks y rendimiento

Resultados publicados en la model card (1x H200, BF16, modelo base congelado):

| Benchmark (n) | Densa exacta | Inkling-D-LSA | Aciertos/fallos | Tiempo tarea | Atención global |
|---|---|---|---|---|---|
| BABILong 32K (30) | 50,0% | 56,7% | +4 / -2 | 10,55s -> 10,60s | 1,25s -> 0,97s (1,29x) |
| BABILong 64K (24) | 50,0% | 58,3% | +5 / -3 | 23,22s -> 20,09s (-13,5%) | 4,70s -> 2,11s (2,23x) |
| BABILong 128K (16) | 43,8% | 50,0% | +3 / -2 | 53,46s -> 39,03s (-27,0%) | 17,14s -> 4,97s (3,45x) |
| LongBench-v2 (36) | 38,9% | 44,4% | +2 / -0 | 19,48s -> 17,43s (-10,5%) | 4,67s -> 1,93s (2,42x) |
| Total (106) | 45,3% | 51,9% | +14 / -7 | hasta -27,0% | hasta 3,45x |
| BABILong 256K (5, media) | 60,0% | 60,0% | — | 131,6s -> 78,3s prefill (-40,5%) | 65,91s -> 12,90s (5,11x) |

Escalado a 1M tokens (8 pasadas globales frente a PyTorch FlashAttention): 107,43s -> 8,97s (11,97x más rápido, 0,49% de lectura de KV).

## Requisitos de hardware

- VRAM: el adaptador ocupa 4,21 MB en BF16; la VRAM total depende del modelo base Inkling-2-Mini (no disponible en la información proporcionada). La memoria de la caché KV sigue siendo O(T).
- GPU: la destilación se realizó en 1x H200. Los benchmarks se ejecutaron en 1x H200.
- GPU de consumo: no se documenta compatibilidad con GPUs de consumo; los kernels Triton requieren soporte CUDA.
- Despliegue: transformers con `AutoModelForMultimodalLM`, más el paquete `inkling-dlsa` instalado desde GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: la atención global se acelera hasta 3,45x a 128K y 11,97x a 1M; el tiempo total de tarea mejora hasta un 27% a 128K y el prefill un 40,5% a 256K.
- Punto de cruce: el adaptador supera a FlashAttention sin `rel_bias`/`sink` a partir de ~90K tokens.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Inkling-2-Mini-D-LSA | Adaptador de atención dispersa | 2,1M (0,008% del backbone) | Hasta 1M evaluado | Apache 2.0 | D-LSA + SSA sobre Inkling-2-Mini |
| Inkling-2-Mini (base) | Modelo multimodal MoE | No disponible | No disponible | Apache 2.0 | Atención densa |
| SubQ-1.1-Small | Modelo con SSA | No disponible | No disponible | No disponible | Subquadratic Sparse Attention |
| Latent Sparse Attention (referencia) | Técnica de atención | No aplica | No disponible | No disponible | D-LSA (Prefrontal AI / ETH) |

## Limitaciones y advertencias

- La memoria de la caché KV sigue siendo O(T): el adaptador ahorra cómputo de atención y ancho de banda de KV, no VRAM.
- Solo es más rápido que FlashAttention sin `rel_bias`/`sink` a partir de ~90K tokens; por debajo puede no compensar.
- El presupuesto fijo `k = 4096` no permite agregar ni contar uniformemente sobre más de 500K tokens a la vez.
- Las ganancias de extremo a extremo están limitadas por las 40/48 pasadas locales y MoE restantes del backbone.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de terceros.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas específicas; se heredan los del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base Inkling-2-Mini.

## Enlaces

- Hugging Face: https://huggingface.co/injaneity/Inkling-2-Mini-D-LSA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Código y kernels Triton: https://github.com/injaneity/inkling-dlsa
- Paper D-LSA: https://arxiv.org/abs/2610.42147
- Repo D-LSA: https://github.com/Prefrontal-AI/latent-sparse-attention
- Informe técnico SubQ: https://subq.ai/subq-1-1-small-technical-report
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Benchmark BABILong: https://huggingface.co/datasets/RMT-team/babilong
- Benchmark LongBench-v2: https://huggingface.co/datasets/zai-org/LongBench-v2
