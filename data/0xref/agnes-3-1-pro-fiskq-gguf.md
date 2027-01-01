# 0xref/Agnes-3.1-Pro-FiskQ-GGUF

## Resumen

Agnes-3.1-Pro FiskQ GGUF es una coleccion de cuantizaciones GGUF del modelo base Agnes-AI/Agnes-3.1-Pro, un modelo de tipo Mixture-of-Experts desarrollado por Agnes-AI y empaquetado por el usuario 0xref con la herramienta FiskQ V22.6. El modelo base combina un tronco de 146,5B parametros con una tabla n-gram PLE en BF16 de 51,2B parametros, para un total de 197B parametros. La ficha corresponde a los quants de "stock" (sin forks de llama.cpp), pensados para ejecutarse en llama.cpp y Strata con familia de cuantizacion Qwen4/E ("qwen4exp").

La relevancia de esta publicacion es practica: el modelo se distribuye en niveles de compresion que van de ~58,9 GiB a ~77,1 GiB de tamano de tronco, todos en dos splits, y con la tabla PLE mantenida 100% en BF16 para no degradar la parte n-gram. Esto permite desplegar un modelo de clase 200B en infraestructura de una sola GPU de 80 GB o en configuraciones multi-GPU sin re-entrenar ni perder el componente de memoria n-gram/retrieval que distingue a la familia.

El contexto nativo indicado en la documentacion de ejecucion es de 65.536 tokens, y la publicacion esta activa (actualizada el 1 de enero de 2027). El autor declara que hay mas niveles de cuantizacion en proceso de subida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) con tronco transformer y tabla n-gram PLE ("qwen4exp") |
| Parametros totales | 197B (146,5B tronco + 51,2B tabla PLE en BF16) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (valor usado en el comando de arranque; no se indica el maximo oficial) |
| Tipos de cuantizacion | IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, IQ4_NL, Q8_0, Q6_K (segun nivel) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (safetensors de referencia en el modelo base) |

Detalle de niveles publicados o anunciados:

| Tier | Tronco | Tamano estimado | Estado segun la model card |
|---|---|---:|---|
| NearLossless | IQ4_XS gate/up + IQ4_NL down + Q8_0 attn/GDN/HC/shared + Q6_K head | ~77,1 GiB (2 splits) | Stage 2 + subiendo |
| Compact | IQ3_S gate/up (edge IQ4_XS) + IQ4_NL down + Q8_0 dense + Q6_K head | ~69,0 GiB (2 splits) | Próximamente |
| IQ3_XXS | IQ3_XXS gate/up (edge IQ4_XS) + IQ4_NL down + Q8_0 dense + Q6_K head | ~64,8 GiB (2 splits) | Próximamente |
| IQ2_S | IQ2_S gate/up (edge IQ3_S) + IQ4_NL down + Q8_0 dense + Q6_K head | ~58,9 GiB (2 splits) | Próximamente |

## Arquitectura y entrenamiento

El modelo base es de tipo MoE con un tronco de 146,5B parametros y una tabla n-gram PLE (per-layer/per-lexical embedding) de 51,2B parametros en BF16. La nomenclatura "qwen4exp" de los pesos indica que el formato GGUF sigue el esquema de k-quants/experto del ecosistema Qwen4 habitual en llama.cpp. En el tronco se distinguen gate/up, down, modulos de atencion, GDN, HC, "shared" y la cabeza de salida, lo que permite aplanar el plan de cuantizacion por tipo de tensor en lugar de aplicar un bit-width uniforme.

La cuantizacion la realiza FiskQ V22.6, con cuatro componentes declarados: Hessian Qronos completo, V15 Scale/Code CD, V11 SwiGLU equalization y Stage 2 End-to-End KL Recovery. No se han publicado datos sobre tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones propias del modelo base en la informacion disponible. La tabla PLE se mantiene siempre en BF16 y se empareja en tiempo de inferencia mediante el flag `--ple`, de modo que la cuantizacion solo afecta al tronco.

## Capacidades

- Generacion de texto autoregresiva en formato GGUF, con soporte de chat via plantilla Jinja (`--jinja`).
- Inferencia con la tabla n-gram PLE en BF16, emparejada obligatoriamente al tronco (`--ple`).
- Arquitectura MoE con modulos de atencion y GDN/HC identificados en el plan de tensores, lo que sugiere atencion lineal/hibrida ademas de atencion estandar; no se detalla su comportamiento en la informacion disponible.
- Contexto de trabajo de hasta 65.536 tokens segun el comando de ejemplo.
- Funcionamiento en llama.cpp y Strata (descarga en 2 splits con `-ngl 99 -fa on`).
- Capacidades especificas (tool calling, agentes, vision, audio, multilingueismo): no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en una sola GPU de 80 GB: el nivel IQ2_S (~58,9 GiB) cabe con margen en una A100/H100 de 80 GB y permite servir el modelo completo para evaluacion interna o prototipado sin cluster.
- Evaluacion comparativa de cuantizaciones: al ofrecer varios tiers (IQ2_S, IQ3_XXS, Compact, NearLossless) con el mismo tronco, es util para medir el impacto real de la cuantizacion sobre perplexity en un caso de 197B parametros.
- Inferencia con recuperacion n-gram: la tabla PLE en BF16 se empareja con `--ple` y actua como memoria n-gram, util en tareas con mucho vocabulario repetido o dominios con terminologia consistente (documentacion tecnica, logs, registro legal).
- Servidor de chat con contexto largo: con 65.536 tokens, un `llama-server` permite mantener sesiones multi-turno con documentos extensos, resumenes acumulativos o analisis de carpetas completas de codigo.
- Pipeline offline de generacion masiva: los GGUF con llama.cpp se pueden ejecutar en CPU/multi-GPU sin dependencias de CUDA graficas, util para lotes nocturnos de etiquetado, extraccion de entidades o traduccion/preprocesado de corpus.
- Banco de pruebas de requisitos de memoria: la diferencia de 18 GiB entre IQ2_S y NearLossless permite planificar el hardware necesario antes de comprometerse con un nivel de calidad concreto.
- Investigacion sobre cuantizacion granular: el plan de cuantizacion por tensor (IQ4_XS gate/up, IQ4_NL down, Q8_0 attn/GDN/HC/shared, Q6_K head) sirve como referencia reproducible para comparar tecnicas (Hessian, SwiGLU equalization, KL recovery).

## Benchmarks y rendimiento

La model card publica una evaluacion ciega parcial ("Early Blind Evaluation, Zero-Leak Held-Out Splits") para el tier NearLossless en fase Stage 1 pre-RCO:

| Tier | FineWeb Blind KL↓ | FineWeb PPL (Ref 9,208) | WT2 OOD PPL (Ref 2,931) |
|---|---:|---:|---:|
| NearLossless (Stage 1 pre-RCO) | 0,03811 | 9,199 (Δ -0,009) | 2,954 (Δ +0,023) |

No se han publicado tablas de MMLU, HumanEval, GSM8K u otros benchmarks de capacidades, ni la comparativa completa Stage 1 + Stage 2 de todos los tiers en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: tronco cuantizado de ~58,9 GiB (IQ2_S) a ~77,1 GiB (NearLossless); a ello hay que anadir la tabla PLE en BF16 (51,2B parametros en BF16, equivalente a ~102,4 GiB solo para esa tabla). El peso completo en memoria supera lo que cabe en una unica GPU de 80 GB en la configuracion descrita; se requiere descarga en offload o reparticion entre GPU y RAM.
- GPU recomendadas: multi-GPU de 80 GB (A100/H100/H200) para el tronco; combinaciones de 2x80 GB o 4x48 GB dependiendo del tier y del offload de la tabla PLE.
- GPU de consumo: no cabe de forma practica en RTX 4090 (24 GB) ni en GPUs de gama alta consumer sin offload masivo a sistema; en ese escenario el rendimiento sera muy bajo.
- Despliegue: llama.cpp (`llama-server`, `llama-cli`) y Strata. Los GGUF son "stock" y no requieren forks; el arranque de referencia es `llama-server -m ...gguf --ple ...-ngram-BF16.gguf -ngl 99 -fa on -c 65536 --jinja`.
- Los niveles se distribuyen en 2 splits (`-00001-of-00002`), lo que requiere indicar el primer archivo al cargador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agnes-3.1-Pro FiskQ GGUF (esta ficha) | 197B (146,5B tronco + 51,2B PLE) | 65.536 | GGUF FiskQ (IQ2_S a IQ4_XS) | other | Hugging Face (0xref) |
| Agnes-AI/Agnes-3.1-Pro (base) | 197B | no disponible | safetensors | other | Hugging Face (Agnes-AI) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion disponible otros modelos comparables del mismo rango de parametros y arquitectura MoE con tabla PLE que permitan una comparativa tecnica solida.

## Limitaciones y advertencias

- Licencia "other": las condiciones de uso comercial no estan detalladas en la model card; hay que remitirse al modelo base Agnes-AI/Agnes-3.1-Pro antes de desplegar en produccion.
- El modelo base no publica en esta ficha composicion de datos de entrenamiento, idiomas ni evaluacion de sesgos; no se puede afirmar su comportamiento en dominios sensibles o idiomas distintos del ingles.
- La cuantizacion introduce degradacion: el nivel IQ2_S y IQ3_XXS operan en regimen agresivo; la unica medicion publicada es de NearLossless Stage 1 y solo sobre KL/PPL, sin benchmarks de tarea.
- La tabla PLE en BF16 incrementa el coste de memoria muy por encima del tronco cuantizado; no se puede hablar de un modelo "de 60 GB" en sentido estricto.
- El archivo se distribuye en splits; algunos cargadores y herramientas requieren apuntar al primer fragmento y tener ambos presentes.
- El contexto maximo real (65.536 tokens) no esta respaldado por una ficha de configuracion oficial; conviene validar el comportamiento mas alla de 32k antes de usarlo en produccion.
- Los tiers "Compact", "IQ3_XXS" e "IQ2_S" figuran como "coming soon" en la model card, por lo que el repositorio puede encontrarse incompleto durante la carga.
- No hay informacion sobre tool calling, soporte de agentes o capacidades multimodales; no deben asumirse por el formato GGUF.
- Todas las cifras de perplexity y KL provienen del autor de la cuantizacion, no de una evaluacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/0xref/Agnes-3.1-Pro-FiskQ-GGUF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Pro
- Codigo y metodo FiskQ: https://github.com/daboisadasd/fiskq
- Inspiracion / referencia: https://huggingface.co/ISTA-DASLab
