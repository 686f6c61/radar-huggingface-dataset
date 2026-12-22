# finx11/Muse-Glimmer-1.5-30B-ENCEPTIC-V4-3bit

## Resumen

Muse-Glimmer-1.5-30B-ENCEPTIC-V4-3bit es una cuantizacion post-entrenamiento (PTQ) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario finx11. El checkpoint comprime unicamente el decodificador de texto mediante cuantizacion vectorial 2D de 3,125 bits por peso (bpw) con codebooks aprendidos por capa y refinamiento de escalas por grupo, reduciendo los pesos de texto de 55,72 GB en BF16 a 11,553 GB (factor 4,82x) y quedando un 19,6% por debajo de la release INT4 QAT oficial de Meta (14,365 GB de texto).

La relevancia de esta ficha radica en que demuestra que es posible bajar de 4 bits por peso manteniendo un rendimiento competitivo: en la evaluacion del autor sobre A100-SXM4-80GB, el modelo alcanza una media de 76,77% en cuatro benchmarks, frente al 75,89% del INT4 QAT de Meta, con un tamano un 19,6% menor. El coste es una mayor divergencia de logits respecto al BF16 original (perplejidad en WikiText-2 de 10,572 frente a 10,160 del INT4 QAT).

Se trata de un derivado solo de texto: la torre de vision ViT-G/14 del checkpoint base se ha omitido, por lo que no conserva la capacidad image-text-to-text del modelo original pese a las etiquetas del repo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Muse-Glimmer-1.5-30B); pesos de texto empaquetados con cuantizacion vectorial 2D VEC2-LUT64 |
| Parametros totales | 30B (modelo base; no se detalla el desglose exacto en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3,125 bpw vectorial 2D (VEC2-LUT64, codebooks de 64 entradas, escalas g128 FP16); INT4_Rot GPTQ en lm_head; 6 bits g128 en embed_tokens |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors fragmentados con enceptic_manifest.json; requiere loader propio (enceptic.load_enceptic_v4) |

## Arquitectura y entrenamiento

El checkpoint parte de Muse-Glimmer-1.5-30B y aplica una pipeline de cuantizacion post-entrenamiento denominada ENCEPTIC V4. El esquema combina rotacion de activaciones FWHT(128), empaquetado 2x2 block-LDLQ en un codebook gaussiano 2D de 64 entradas con escalas FP16 g128, GPTQ INT4_Rot para lm_head y 6 bits g128 para embed_tokens (1,009 GB). La calibracion se realizo con 40.960 tokens repartidos en cuatro dominios disjuntos: SciQ, MBPP, GSM8K-train y WikiText-2.

Tras el empaquetado se aplica un refinamiento (EXP-014b) que entrena codebooks 2D por capa (+0,106 MB en total) y escalas multiplicativas por grupo durante 80 pasos (batch_size=4, 131.072 tokens) con forward-KL top-128 agrupada por colas y logsumexp de vocabulario completo del profesor. Las 209 capas de normalizacion 1D permanecen congeladas. La inferencia usa un kernel CUDA propio (enceptic_cuda_v5_vec2.cu) con GEMV split-K para SM80+ y LUTs __half2 en memoria compartida por capa; el prefill por lotes descomprime capa a capa en GPU.

## Capacidades

- Generacion de texto conversacional y continuacion de secuencias en ingles (idiomas no declarados en la model card).
- Razonamiento de un paso con cadena de pensamiento (1-shot CoT en GPQA-D) y resolucion de problemas matematicos (GSM8K).
- Generacion de codigo en Python (HumanEval-164 con ejecucion en subproceso).
- Tool calling / function calling nativo con cadenas de parada: tareas single, con distractores, multi-llamada en paralelo y sin herramienta (ToolCall-40).
- Capacidad de razonamiento cientifico de nivel posgrado en fisica, quimica y biologia (GPQA-D).
- Sin vision: la torre ViT-G/14 del modelo base no esta incluida.
- Sin modo thinking explicito declarado ni soporte de audio.

## Casos de uso

- Generacion de codigo asistida en entornos de desarrollo: el modelo obtiene 58,54% en HumanEval-164 con decodificacion greedy y 0 errores de sintaxis, lo que permite integrarlo en pipelines de autocompletado o revision de parches donde la latencia importa mas que la precision absoluta.
- Agentes con tool calling en produccion: el 100% de validez end-to-end en ToolCall-40 (incluyendo llamadas paralelas y tareas con distractores) lo hace apto para orquestadores que necesitan invocar APIs de forma fiable.
- Razonamiento matematico en tutoria o evaluacion automatica: 94,0% en GSM8K-200 con 188 aciertos sobre 200, util para generar soluciones paso a paso en entornos educativos.
- Analisis cientifico asistido: GPQA-D con 54,55% (fisica 67,4%, quimica 45,2%, biologia 42,1%) permite usarlo como apoyo en preguntas tecnicas de dominio, siempre con verificacion humana.
- Despliegue en GPU de gama alta con restricciones de memoria: al ocupar 11,553 GB de pesos de texto, cabe en una A100-40GB o en una RTX 4090 de 24 GB con margen para KV cache, algo inviable con el BF16 de 55,72 GB.
- Servicio de chat conversacional self-hosted: el pipeline text-generation y la licencia Apache 2.0 permiten ofrecerlo como backend de un asistente interno sin coste de licencia.
- Investigacion en cuantizacion extrema: el repo incluye RESULTS.md con ablaciones y resultados negativos, util como referencia para reproducir esquemas de cuantizacion vectorial por debajo de 4 bpw.

## Benchmarks y rendimiento

Evaluados por el autor en NVIDIA A100-SXM4-80GB con el mismo harness (release EXP-014b):

| Modelo | Tamano texto (GB) | WT2 PPL | OOD KL | GSM8K-200 | HumanEval-164 | ToolCall-40 (E2E / RawStop) | GPQA-D (198) | Media 4-Bench |
|---|---|---|---|---|---|---|---|---|
| BF16 baseline | 55,72 | 9,779 | 0,00000 | 93,5% (187) | 59,15% (97) | 100,0% / 100,0% | 63,13% (125) | 78,95% |
| Meta INT4 QAT | 14,37 | 10,160 | 0,02881 | 93,5% (187) | 55,49% (91) | 100,0% / 100,0% | 54,55% (108) | 75,89% |
| EXP-012 PTQ | 11,55 | 10,694 | 0,06324 | 91,5% (183) | 62,20% (102) | 100,0% / 100,0% | 52,53% (104) | 76,56% |
| EXP-013c Top-64 KL | 11,55 | 11,438 | 0,07755 | 93,0% (186) | 53,66% (88) | 97,5% / 100,0% | 59,60% (118) | 75,94% |
| EXP-014b (esta release) | 11,55 | 10,572 | 0,05847 | 94,0% (188) | 58,54% (96) | 100,0% / 100,0% | 54,55% (108) | 76,77% |

Notas del autor: HumanEval-164 usa prompts de completado en bruto, greedy, max_new_tokens=256 y ejecucion en subproceso con timeout de 3 s; EXP-014b tuvo 0 errores de sintaxis (61 de asercion, 7 de runtime, 0 de timeout). ToolCall-40 cubre 14 tareas simples, 10 con distractores, 10 de multi-llamada en paralelo y 6 sin herramienta; la validez exacta de JSON sin recortar fue 82,5% (Meta INT4 QAT: 95,0%; BF16: 65,0%). GPQA-D usa barajado determinista de opciones, 1-shot CoT y max_new_tokens=512; tasa de parseo 84,8%. En L0.mlp.gate_proj (19968 x 6656, sm_80), el kernel CUDA v5 con LUT64 por capa alcanzo rel_err=0,003291 y latencia mediana de 88,06 us (frente a 90,11 us con LUT compartida).

## Requisitos de hardware

- VRAM estimada para inferencia: 11,553 GB de pesos de texto; con KV cache y activaciones, el total depende de la longitud de contexto (no disponible). Se recomienda un minimo de 16 GB.
- GPU recomendadas: A100-SXM4-80GB (plataforma de evaluacion del autor); el kernel requiere SM80 o superior, por lo que A100, H100 y RTX 3090/4090 son compatibles.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con margen amplio; en GPUs de 16 GB el margen es ajustado.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma directa, porque los tensores VEC2-LUT64 empaquetados no los lee AutoModelForCausalLM.from_pretrained. Requiere el loader enceptic.load_enceptic_v4 incluido en el repo y, para velocidad, compilar enceptic_cuda_v5_vec2.cu con nvcc (15-30 s la primera vez). Existe modo de referencia puro en PyTorch con use_cuda_v5=False.
- Latencia y throughput: la latencia medida por el autor es de 88,06 us medianos en una GEMV concreta (L0.mlp.gate_proj); no se publican cifras de throughput extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano texto | Contexto | WT2 PPL | Media 4-Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B BF16 | 30B | 55,72 GB | no disponible | 9,779 | 78,95% | Apache 2.0 | HF (meta-models) |
| Muse-Glimmer-1.5-30B INT4 QAT | 30B | 14,37 GB | no disponible | 10,160 | 75,89% | Apache 2.0 | HF (meta-models) |
| Muse-Glimmer-1.5-30B-ENCEPTIC-V4-3bit | 30B | 11,55 GB | no disponible | 10,572 | 76,77% | Apache 2.0 | HF (finx11) |

La comparativa se limita a las variantes del mismo modelo base, que son las unicas con datos publicados en la informacion disponible.

## Limitaciones y advertencias

- Solo texto: la torre de vision ViT-G/14 del checkpoint base se ha omitido, por lo que no es util para tareas image-text-to-text pese a las etiquetas del repo.
- Divergencia de logits: el INT4 QAT oficial de Meta mantiene menor divergencia frente a BF16 (WT2 10,160 y OOD KL 0,02881 frente a 10,572 y 0,05847); el top-1 OOD cae al 92,99%.
- Cobertura de evaluacion incompleta: no se han ejecutado pruebas de agentes de largo horizonte ni de contexto largo (DeepSWE, Terminal-Bench 4.1, OSWorld, contexto de 1M).
- Requisito de loader propio: AutoModelForCausalLM.from_pretrained no puede leer los tensores empaquetados; hay que usar enceptic.load_enceptic_v4. Esto complica la integracion con servidores de inferencia estandar.
- Validez de JSON sin recortar en tool calling del 82,5%, inferior al 95,0% del INT4 QAT, lo que exige validacion y reintentos en produccion.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue; los benchmarks son en ingles.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo no ha pasado evaluaciones de seguridad o sesgo.
- El tamano del repo (11,6 GB) y la dependencia de CUDA SM80+ limitan el despliegue en hardware antiguo o en CPU.
- Licencia Apache 2.0 heredada del modelo base, con los ficheros LICENSE y USAGE_POLICY.md incluidos sin modificar; conviene revisar USAGE_POLICY.md antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/finx11/Muse-Glimmer-1.5-30B-ENCEPTIC-V4-3bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Resultados y ablaciones: RESULTS.md dentro del repositorio del autor
- Kernel CUDA: enceptic/cuda_src/enceptic_cuda_v5_vec2.cu (en el repositorio)
- Loader: enceptic/load_enceptic_v4.py (en el repositorio)
