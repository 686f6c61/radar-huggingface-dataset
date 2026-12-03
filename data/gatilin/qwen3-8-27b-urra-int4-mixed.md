# gatilin/Qwen3.8-27B-URRA-int4-mixed

## Resumen

Qwen3.8-27B-URRA-int4-mixed es una version cuantizada del modelo multimodal Qwen3.8-27B, publicada por el usuario gatilin bajo licencia Apache 2.0. Se trata de una cuantizacion AWQ de precision mixta guiada por sensibilidad arquitectonica, generada con la herramienta URRA (https://github.com/isLinXu/urra). El modelo base es de tipo `Qwen3_5ForConditionalGeneration`, es decir, un modelo de generacion condicionada imagen-texto con arquitectura hibrida que combina capas Gated DeltaNet con capas de atencion completa y un codificador visual ViT.

El objetivo de esta publicacion es reducir el peso en disco y en memoria del modelo original sin degradar de forma apreciable la calidad. Segun los datos del autor, el checkpoint pasa de 51,75 GiB en BF16 a 18,88 GiB, una reduccion del 63,5 por ciento, con un incremento de perplejidad de solo 0,097 puntos (de 6,756 a 6,853 en WikiText-103, ventana de 4x128), lo que supone un 1,4 por ciento de degradacion. El modelo conserva capacidades multimodales y mantiene ciertas partes en BF16 exacto para proteger la estabilidad numerica.

Es relevante porque demuestra una estrategia de cuantizacion selectiva por rol de capa, en lugar de aplicar un unico esquema uniforme a todo el modelo. Esto permite desplegar un modelo multimodal de casi 28 mil millones de parametros en entornos con menos memoria, incluyendo Apple Silicon via MPS, manteniendo una fidelidad alta respecto al original. El repositorio cuenta con 85 descargas y ningun like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 48 capas Gated DeltaNet + 16 capas Full-Attention, ViT de 27 capas, modulo MTP; `Qwen3_5ForConditionalGeneration` |
| Parametros totales | 16.636.965.616 segun safetensors del checkpoint cuantizado; 27,78B segun la model card para el modelo base |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AWQ INT4 simetrico zero-centered (g128) en capas mlp y linear_attn; W8A16 INT8 en proyecciones full_attention; BF16 exacto en capas protegidas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (6 shards, 18,88 GiB) |

## Arquitectura y entrenamiento

El modelo base presenta una arquitectura hibrida poco convencional: 48 capas Gated DeltaNet (un tipo de capa de estado recurrente lineal) combinadas con 16 capas de atencion completa, mas un codificador visual ViT de 27 capas y un modulo MTP (multi-token prediction). Esta mezcla busca combinar la eficiencia de las capas lineales con la capacidad de recuperacion de las capas de atencion completa, algo que el autor del checkpoint cuantizado aprovecha explicitamente al asignar precision por rol: las proyecciones de "retrieval anchor" de las capas full_attention se mantienen en INT8 para preservar la recuperacion de informacion, mientras que las capas mlp y linear_attn se cuantizan a INT4.

La cuantizacion se realizo con URRA aplicando AWQ simetrico zero-centered con grupo de 128 en 192 capas mlp y 144 proyecciones principales de linear_attn, y W8A16 en 64 proyecciones de full_attention. Se mantienen en BF16 exacto los elementos sensibles: 96 puertas de decaimiento DeltaNet (`in_proj_a/b`), `conv1d`, `A_log`, `dt_bias`, las normas, el ViT visual completo, `embed_tokens`, `lm_head` y `mtp`. El autor reporta un "integrity gate" superado con verificacion `sha256` y `causality=0.0`. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3.8-27B.
- Procesamiento de imagen y texto de entrada (pipeline `image-text-to-text`), con codificador ViT de 27 capas preservado en BF16.
- Razonamiento y generacion de codigo: capacidades esperables del modelo base, aunque no se detallan en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking (etiquetas think): no disponible en la informacion proporcionada.
- Prediccion multi-token (MTP) preservada en BF16, potencialmente util para decodificacion especulativa.

## Casos de uso

- Despliegue multimodal en Apple Silicon: el checkpoint esta pensado para ejecutarse en MPS con aproximadamente 18,21 GiB de RAM viva, lo que permite usar un modelo de 27,78B parametros con vision en equipos Mac con memoria unificada suficiente (32 GB o mas).
- Prototipado rapido de asistentes vision-lenguaje: al reducir el peso en disco a 18,88 GiB, es viable descargar y probar el modelo en estaciones de trabajo sin GPU de datacenter, usando el loader `urra_loader` incluido en el repositorio.
- Investigacion sobre cuantizacion selectiva: sirve como referencia reproducible de la estrategia AWQ por rol de capa, con metricas de perplejidad e integridad documentadas, para comparar con otras tecnicas de compresion.
- Inferencia en GPU consumer: con 18,88 GiB de pesos, cabe en GPUs de 24 GB (RTX 3090, RTX 4090) si se gestiona el espacio de activaciones y el contexto con cuidado, aunque no hay datos oficiales de VRAM pico.
- Evaluacion comparativa de calidad tras cuantizacion: util para equipos que necesiten medir el impacto real de INT4 mixto frente a BF16 en tareas de recuperacion de informacion, dado que el autor preserva en mayor precision las capas de atencion completa.
- Fine-tuning o adaptacion ligera sobre una base ya comprimida: el formato safetensors y la libreria transformers permiten cargar el modelo con el loader proporcionado y aplicar tecnicas de adaptacion, siempre que se respete la licencia Apache 2.0.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son de perplejidad e integridad, no de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Qwen3.8-27B BF16 | Qwen3.8-27B-URRA-int4-mixed | Variacion |
|---|---|---|---|
| Tamano en disco | 51,75 GiB (18 shards) | 18,88 GiB (6 shards) | -63,5% |
| RAM viva (MPS) | ~51,8 GiB | 18,21 GiB | -64,8% |
| Perplejidad WT103 (4x128) | 6,756 | 6,853 | +0,097 (+1,4%) |
| Integrity gate | no aplica | PASS (sha256, causality=0.0) | no aplica |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 18,21 GiB de memoria viva en MPS segun el autor; en CUDA se desconoce el pico exacto, pero los pesos ocupan 18,88 GiB.
- GPU recomendadas: no hay recomendaciones oficiales. Por tamano, encaja en A100 40/80 GB, H100, L40S y GPUs consumer de 24 GB como RTX 3090 o RTX 4090, con margen limitado para activaciones y contexto.
- Cabe en GPU consumer: si, en tarjetas de 24 GB o mas, siempre que se controle la longitud de contexto y el tamano de lote.
- Opciones de despliegue: el autor proporciona un loader propio (`urra_loader`) sin dependencia obligatoria de URRA, con despacho automatico a CUDA Triton W4A16 si `urra` y `triton` estan instalados. No se mencionan vLLM, llama.cpp, Ollama ni TGI como soportados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-URRA-int4-mixed | 27,78B (16,64B en safetensors) | no disponible | AWQ INT4/INT8 mixto | apache-2.0 | Hugging Face (85 descargas) |
| Qwen3.8-27B (BF16) | 27,78B | no disponible | BF16 | apache-2.0 (segun base) | Referenciado por el autor |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones especificas de fidelidad factual tras la cuantizacion.
- La degradacion medida es de +1,4 por ciento en perplejidad sobre WikiText-103; el impacto en tareas de razonamiento, codigo o vision no esta cuantificado y podria ser mayor.
- Idiomas soportados no documentados; no se puede garantizar un comportamiento multilingue equilibrado.
- Longitud de contexto no disponible; el uso con contextos largos puede requerir mas memoria de la estimada y no hay validacion publicada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B podria tener sus propias condiciones; conviene verificar la licencia del modelo original antes de produccion.
- El repositorio tiene muy poca traccion (85 descargas, 0 likes) y fue publicado en noviembre de 2026; no hay validacion independiente de las metricas reportadas.
- El loader `urra_loader` es propio del autor; no se garantiza compatibilidad con ecosistemas estandar como vLLM o TGI.
- El checkpoint cuantizado declara 16,64B parametros en safetensors frente a los 27,78B del modelo base, lo que puede deberse a la compresion de pesos; conviene revisar la integridad al cargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatilin/Qwen3.8-27B-URRA-int4-mixed
- Repositorio URRA: https://github.com/isLinXu/urra
