# naiss-se/nemochonk-nano-95b-culture-v03

## Resumen

NemoChonk-Nano-95B Culture-LoRA v0.3 es un checkpoint de post-entrenamiento en sueco sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, desarrollado por naiss-se. El objetivo es mejorar el conocimiento cultural sueco (literatura, derecho, religion, economia, arte, musica, etc.) sin degradar las capacidades generales en sueco del modelo base. Se distribuye como un adaptador LoRA fusionado en el propio checkpoint, en formato nativo Mistral 5 MXFP4+BF16.

El modelo emplea una arquitectura Mixture-of-Experts (MoE) con 95.000 millones de parametros totales y aproximadamente 7.000 millones activos (A7B). El entrenamiento se ha realizado con LoRA BF16 de rango 32 sobre los 32 modulos FFN puramente BF16 (28 `shared_experts` de capas MoE y 4 `ffn.ffn` densos) distribuidos en 72 capas, dejando congelados los expertos enrutados en MXFP4. El resultado es un ajuste de aproximadamente 1.000 millones de parametros activos afectados.

Es relevante porque demuestra una estrategia eficiente de especializacion cultural sobre un modelo MoE grande: en lugar de reentrenar el modelo completo, se ajustan unicamente los modulos compartidos y densos, logrando mejoras notables en benchmarks de hechos culturales suecos (EuroEval `swedish-facts` sube de 48,44% a 68,75%) manteniendo el rendimiento en tareas linguisticas generales como ScaLA-sv o SUC3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo Mistral 5, 72 capas, con 28 modulos `shared_experts` y 4 modulos `ffn.ffn` densos en BF16; expertos enrutados en MXFP4 |
| Parametros totales | 95B (aproximado, segun nombre del modelo base) |
| Parametros activos | 7B (aproximado, segun nombre del modelo base A7B); ~1,0B activos en los modulos LoRA ajustados |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Nativo MXFP4 + BF16; adaptador LoRA en BF16 (rank 32, alpha 64) |
| Idiomas soportados | Sueco (sv) |
| Licencia | no disponible |
| Formato de pesos | Formato nativo Mistral 5 (MXFP4+BF16), repo de 63,3 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts de Mistral 5 con 72 capas, 95B parametros totales y ~7B activos. Los expertos enrutados estan cuantizados en MXFP4, mientras que los modulos compartidos (`shared_experts`) y los cuatro modulos FFN densos permanecen en BF16. Sobre esta base se ha aplicado un LoRA BF16 de rango 32 y alpha 64 que cubre los 32 modulos FFN puramente BF16 (64 matrices de pesos, mas `qscale_weight` MXFP8 recalculado en el shard 1). Los expertos enrutados MXFP4 permanecen congelados.

El entrenamiento usa `lr = 2.5e-5` con decaimiento coseno, un ancla KL a nivel de token (`kl_beta = 0.12`), `grad_accum = 8` y 350 pasos (2.800 ejemplos), con restauracion del mejor checkpoint por validacion (`exact_val_nll: 1.4743 → 1.3828`, `val_ppl: 4.368 → 3.986`). Los datos provienen de `RenaissanceLabsEU/sv-foundry-culture-sft-v3` (3.200 filas, Grade A 98,9/100), un conjunto SFT disjunto `sv-kulturkanon` (572 filas, basado en SOU 2025:92, CC0-1.0, con peso 4x en dominios debiles) y un 50% de replay de proteccion en sueco on-policy (2.474 filas). Se realizo una auditoria de descontaminacion contra los 1.097 items de `EuroEval/swedish-facts` con 0 coincidencias exactas y solapamientos 5-gram minimos (1/1.097 en dos conjuntos).

## Capacidades

- Generacion de texto en sueco con conocimiento cultural especializado (literatura, derecho, religion, economia, arte, musica, invenciones, medios).
- Razonamiento de bajo esfuerzo ("Low reasoning") con etiquetas think nativas del tokenizador Tekken.
- Named Entity Recognition (SUC3) y analisis linguistico sueco (ScaLA-sv).
- Question answering sobre hechos culturales y datos abiertos suecos (Kolada, SCB).
- Capacidad de seguir instrucciones y mantener coherencia estilistica (comprobaciones deterministas de LIX, ADD y collation).
- Compatible con serving en vLLM usando `--tokenizer-mode mistral`, `--config-format mistral`, `--load-format mistral` y `--reasoning-parser mistral`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente cultural en sueco: responder preguntas sobre literatura, derecho, religion o economia suecas con mayor precision que el modelo base, gracias a la mejora de +20,31 pp en `swedish-facts`.
- Generacion de contenido editorial en sueco: redaccion de articulos o fichas sobre patrimonio cultural con control de estilo (LIX, collation) verificado por las comprobaciones deterministas del modelo.
- Procesamiento de documentos administrativos suecos: extraccion de entidades (NER con F1 79,34% en SUC3) y analisis linguistico (ScaLA-sv Macro F1 86,72%) en pipelines de tramitacion.
- Analisis de datos abiertos suecos: responder preguntas sobre indicadores de Kolada y SCB con un 85,0% de acierto en el conjunto `sv-open-data`.
- Fine-tuning adicional sobre el adaptador: al estar en formato LoRA fusionado sobre modulos FFN BF16, se puede continuar el ajuste en dominios especificos sin tocar los expertos enrutados.
- Despliegue en produccion con vLLM: servir el modelo en infraestructura con GPUs de alta capacidad usando el formato nativo Mistral 5 y el parser de razonamiento integrado.
- Evaluacion comparativa de estrategias LoRA sobre MoE: util como referencia para investigar el ajuste de `shared_experts` frente a expertos enrutados.

## Benchmarks y rendimiento

| Benchmark / Metrica | Base Nano-95B | Culture-LoRA v0.2 | Culture-LoRA v0.3 | v0.3 vs Base |
|---|---|---|---|---|
| EuroEval `swedish-facts` Accuracy (n=64, 1x) | 48,44% | 51,56% | 68,75% | +20,31 pp |
| `sv-kulturkanon-bench-v1` Tier 1 (n=109, 1x) | 39,4% (43/109) | 39,4% (43/109) | 40,4% (44/109) | +1,0 pp |
| EuroEval `SUC3` NER F1 (no MISC) | no disponible | 78,03% | 79,34% | +1,31 pp vs v0.2 |
| EuroEval `ScaLA-sv` Macro F1 | no disponible | 86,71% | 86,72% | preservado |
| EuroEval `MultiWikiQA-sv` F1 / EM | no disponible | 70,42% / 51,32% | 68,69% / 48,68% | -1,73 pp vs v0.2 |
| `sv-open-data` (60 items Kolada & SCB RLVR) | 85,0% (51/60) | 85,0% (51/60) | 85,0% (51/60) | 0,0 pp |
| Comprobaciones deterministas suecas (LIX_MAE / ADD / Collation) | 0,03 / 100% / 100% | 0,03 / 100% / 100% | 0,03 / 100% / 99,0% | preservado |

Desglose por dominio en `sv-kulturkanon-bench-v1` (v0.3 vs Base): Literatura (prosa) 66,7% → 77,8% (+11,1 pp); Lardom & sakprosa 30,0% → 50,0% (+20,0 pp); Offentlighet 20,0% → 30,0% (+10,0 pp); Lag & ratt 50,0%; Religion 50,0%; Uppfinningar 50,0%; Film & scenkonst 40,0%; Bild & form 30,0%; Ekonomi 30,0%; Lyrik 20,0%; Musik 20,0%.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 63,3 GB en formato nativo MXFP4+BF16, por lo que se necesita al menos ~64 GB de VRAM para cargar los pesos completos en precision nativa.
- GPU recomendadas: NVIDIA H100 (80 GB), A100 (80 GB) o configuraciones multi-GPU con A100 40 GB o L40S. No cabe en GPUs consumer de 24 GB (RTX 4090) en precision nativa.
- Opciones de despliegue: vLLM con `--tokenizer-mode mistral --config-format mistral --load-format mistral --reasoning-parser mistral --trust-remote-code`. No se documenta soporte para llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en sueco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B Culture-LoRA v0.3 | 95B totales / ~7B activos | no disponible | `swedish-facts` 68,75%; ScaLA-sv 86,72% | no disponible | Hugging Face (naiss-se) |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / ~7B activos | no disponible | `swedish-facts` 48,44% | no disponible | Hugging Face (mistralai) |
| NemoChonk-Nano-95B Culture-LoRA v0.2 | 95B totales / ~7B activos | no disponible | `swedish-facts` 51,56%; ScaLA-sv 86,71% | no disponible | Hugging Face (naiss-se) |

No se dispone de datos de otros modelos comparables de la misma categoria (MoE ~95B especializados en sueco) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en sueco; no se documenta soporte multilingue.
- Las evaluaciones se han realizado con una sola pasada determinista (`T = 0.0`, `max_tokens = 2048`, Low reasoning); las evaluaciones multi-iteracion (3-5x) y las de AstridBeta/AstridCulture estan pendientes, por lo que los numeros pueden no ser representativos de un uso estocastico.
- El rendimiento en `sv-kulturkanon-bench-v1` Tier 1 solo mejora 1,0 pp sobre el base (40,4% vs 39,4%), lo que indica que el conocimiento cultural general sigue siendo limitado.
- `MultiWikiQA-sv` empeora -1,73 pp en F1 y -2,64 pp en EM respecto a v0.2, lo que sugiere un posible olvido catastrofico leve en tareas de QA abierto.
- La comprobacion de collation baja del 100% al 99,0%, una regresion minima pero detectable.
- La licencia no esta especificada en la model card ni en los metadatos, lo que impide confirmar si el uso comercial esta permitido; es imprescindible consultar con el autor o con la licencia del modelo base.
- Riesgo de alucinacion en hechos culturales: con un 68,75% de acierto en `swedish-facts`, aproximadamente un tercio de las respuestas factuales pueden ser incorrectas.
- El modelo requiere infraestructura de ~64 GB de VRAM en formato nativo, lo que limita su despliegue a entornos con GPUs de gama alta.
- No se documenta el contexto maximo soportado, lo que dificulta planificar aplicaciones con ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/nemochonk-nano-95b-culture-v03
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/RenaissanceLabsEU/sv-foundry-culture-sft-v3
- Benchmark cultural: https://huggingface.co/datasets/naiss-se/sv-kulturkanon-bench-v1
- EuroEval (benchmarks suecos): no disponible como enlace explicito en la informacion proporcionada
