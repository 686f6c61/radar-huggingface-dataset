# eidonix/GLM-5.4-BVT-PAIR8K-3.30bpw

## Resumen

GLM-5.4-BVT-PAIR8K-3.30bpw es una cuantizacion standalone en safetensors del modelo base zai-org/GLM-5.4, publicada por eidonix el 25 de diciembre de 2026. Se trata de una arquitectura MoE de tipo GlmLoop con 78 capas fisicas (106 pasadas logicas) y 256 expertos enrutados por capa MoE, comprimida a una tasa efectiva de 3.299997 bits por peso mediante el codebook BVT v3.3 PAIR8K (e4m3_pair8k) con PTQ de Hessian de rango completo.

El modelo resuelve el problema de servir un MoE de gran tamano en hardware Blackwell (SM120/SM121) con un presupuesto de memoria reducido: el checkpoint ocupa 303,4 GiB (310 shards safetensors) frente al peso completo del modelo base en FP8. Su relevancia radica en la mejora de calidad respecto a la build previa BVT v3.2 a igual tasa de bits (reduccion del 12,42 % de KL en el set sellado de confirmacion), un aumento del 9,2 % en velocidad de decodificacion con MTP-5 y una reduccion del tiempo de codificacion de 7,77 h a 3,21 h.

La cuantizacion solo afecta a los pesos de expertos: las 76 capas MoE (L03-L77 mas el MTP L78) se cuantizan, mientras que embeddings, capas densas L0-L2, atencion MLA/DSA, routers, normas, lm_head y la espina del MTP se conservan verbatim.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con arquitectura GlmLoop (78 capas fisicas, 106 pasadas logicas, 256 expertos enrutados por capa MoE) |
| Parametros totales | no disponible (la model card no declara el recuento; el repo pesa 325,8 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (si se documenta KV puro en VRAM: 310.080 tokens sin MTP y 306.880 con MTP-5 en 4x RTX PRO 6000 sin DCP) |
| Tipos de cuantizacion | BVT v3.3 PAIR8K (`e4m3_pair8k`), tasa objetivo 3,30 bpw, distribucion de tasas entre 2,00 y 4,00 bpw por matriz (P8K_R200 a P8K_R400) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (310 shards) + `bvt_manifest.json` + `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo GlmLoop con 78 capas fisicas que ejecuta 106 pasadas logicas (reutilizacion de capas tipo loop) y 256 expertos enrutados en cada capa MoE. La cuantizacion se aplica sobre 76 capas MoE (L03-L77 y el MTP L78), segmentadas en TP=4 con 304 shards BVT. El codebook PAIR8K opera en un espacio e4m3 (8 bits exponente 4, mantisa 3) emparejando pesos en pares, con cinco niveles de tasa (2,00 / 2,50 / 3,00 / 3,50 / 4,00 bpw) asignados por sensibilidad de capa.

El proceso de cuantizacion es PTQ v2 con Hessian de rango completo, codificacion Viterbi WAVA de coste O(S) y priorizacion de la bitrate en la `down_proj` (W2) de SwiGLU. La matriz de tasas cubre 19.456 matrices por proyeccion y 76 capas: en `gate_up_proj` (W1) se concentran en 3,00-3,50 bpw (6.906 y 7.990 matrices), mientras que en `down_proj` (W2) son 5.999 matrices a 4,00 bpw, lo que eleva la tasa media de W2. El QC de asignacion reporta Spearman r = 0,9973, Pearson r = 0,8402, cero capas subasignadas y rango de 2,4243 bpw (L10) a 4,0044 bpw (L09). La salud del enrutamiento muestra cero expertos muertos y Gini = 0,269.

No se aportan datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO del modelo base; la model card solo documenta la cuantizacion del checkpoint FP8 de zai-org/GLM-5.4 contra el que se valida.

## Capacidades

- Generacion de texto autoregresiva con decodificacion especulativa MTP (5 tokens de borrador, aceptacion media de 1,285 borradores por ronda en velocidad y 1,876 en GPQA; profundidades d4 35,8 %, d5 27,2 %).
- Razonamiento cientifico de dominio: 87,37 % en GPQA Diamond (173/198; fisica 96,51 %, quimica 81,72 %, biologia 73,68 %).
- Matematicas y codigo: supera Gate B con 9/9 PASS en el conjunto Math/Code/32K Needle bajo MTP-5.
- Razonamiento sobre contextos largos: la evaluacion 32K Needle se pasa y el sistema soporta 310.080 tokens de KV puro en VRAM.
- Soporte MoE con 256 expertos: el checkpoint conserva routers y normas sin cuantizar.
- Etiquetas think: la model card no menciona modo thinking; no disponible.
- Tool calling, function calling y agentes: no disponibles en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Idiomas: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia en cluster de 4x RTX PRO 6000 Blackwell (77,72 GiB/GPU residentes): el checkpoint encaja en 4 GPUs con TP=4 y permite atender conversaciones de hasta 310.080 tokens de KV sin MTP o 306.880 con MTP-5, lo que habilita ventanas de contexto de decenas de miles de tokens con pesos ya cuantizados a 3,30 bpw.
- Razonamiento cientifico en produccion: el 87,37 % en GPQA Diamond y los 96,51 % en fisica lo hacen adecuado para asistentes de investigacion sobre papers y problemas de dominio, siempre que se validen respuestas en bioquimica (81,72 % y 73,68 %), donde la precision es menor.
- Generacion de codigo y matemáticas: supera Gate B 9/9 en Math/Code/32K Needle, por lo que puede integrarse en pipelines de evaluacion de soluciones y generacion de embeddings de codigo en contexto largo, con validacion por tests automaticos.
- Decodificacion especulativa de alta velocidad: con MTP-5 y C=1 alcanza 107,6 tok/s en `real_chat_384`, lo que permite atender chat interactivo en tiempo real con baja latencia por token en 4 GPUs Blackwell.
- Investigacion en QAD (quantization-aware distillation): el repo es la etapa Stage 1 canonica del flujo de tres etapas BVT, de modo que investigadores pueden descomprimir cualquier capa MoE a tensores PyTorch y exportar codigos actualizados sin perder el formato.
- Integracion en motores de inferencia: mediante eidonix-ai/bvt se puede descomprimir o integrar el checkpoint en vLLM, SGLang o PyTorch, y con el exportador ignition hacia FLARE cuando se fusionen los PRs de FlashInfer para SM120/SM121.
- Evaluacion comparativa de cuantizacion: el par BVT v3.2 vs v3.3 PAIR8K a igual tasa de bits (KLD 0,03167 vs 0,02860 en OOD-15) sirve como punto de referencia para medir el impacto de nuevos codebooks en MoE de gran escala.

## Benchmarks y rendimiento

Datos publicados por el autor contra el profesor FP8 de zai-org/GLM-5.4 y frente a BVT-E4M3 v2, ambos a 3,30 bpw, en 4x RTX PRO 6000 Blackwell con TP=4 y `--verify-weights` en flare 0.7.10:

| Benchmark / metrica | BVT-E4M3 v2 (3,30 bpw) | BVT v3.3 PAIR8K (3,30 bpw) | Diferencia |
|---|---:|---:|---|
| Tiempo de codificacion (2x PRO 6000) | 7,77 h | 3,21 h | 2,49x mas rapido |
| VRAM residente | 78,12 GiB/GPU | 77,72 GiB/GPU | -0,40 GiB/GPU |
| KV puro no-MTP / MTP-5 (sin DCP) | 303.680 / 297.280 tok | 310.080 / 306.880 tok | +6.400 / +9.600 tok |
| OOD-15 KLD (960 pos, 0 spec) | 0,03167 (94,90 % Top-1) | 0,02860 (95,83 % Top-1) | -9,68 % KL, +0,93 pp |
| EidoCal eval_dev_384 (6.510 pos) | 0,07775 (91,80 % Top-1) | 0,07374 (93,30 % Top-1) | -5,16 % KL, +1,50 pp |
| eval_confirm_1152 (19.504 pos) | 0,08069 (91,53 %, TV95 0,3110) | 0,07067 (93,24 %, TV95 0,2904) | -12,42 % KL, +1,71 pp |
| GPQA Diamond (198, MTP-5, C=8, T=1,0) | 87,88 % (174/198) | 87,37 % (173/198) | -1 pregunta |
| Gate B (MTP-5, Math/Code/32K Needle) | 9/9 PASS | 9/9 PASS | PASS |
| MTP-5 C=1 decode (real_chat_384) | 98,5 tok/s | 107,6 tok/s | +9,2 % |
| Aceptacion MTP-5 (speed / GPQA) | 1,132 / 1,865 | 1,285 / 1,876 borradores/ronda | +13,5 % en speed |

Calidad por capa: NSE ponderado medio de W1 = 0,02108 (mediana 0,01782) y W2 = 0,01303 (mediana 0,01098). No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K o similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 77,72 GiB por GPU en configuracion TP=4 (4x RTX PRO 6000 Blackwell), segun `flare inspect`; checkpoint total de 303,4 GiB en 310 shards.
- GPUs recomendadas: 4x NVIDIA RTX PRO 6000 Blackwell (SM120) para el despliegue validado con FLARE; no se ha validado en A100, H100 ni consumer GPU, y el soporte de kernels PAIR8K es especifico de SM120/SM121.
- Cabe en consumer GPU: no, los 77,72 GiB/GPU y el particionado obligado TP=4 lo descartan.
- Opciones de despliegue: FLARE 0.7.10 mediante `ignition export glm54 --gpus 4 --mtp-draft-tokens 5 --include-no-mtp --dcp`; soporte en curso en FlashInfer (`local-inference-lab/flashinfer#767` y `#787`) y hyperflare (`local-inference-lab/hyperflare-blackwell-recipes#730` y `#747`); descompresion o integracion en vLLM/SGLang/PyTorch via eidonix-ai/bvt.
- Latencia y throughput: 107,6 tok/s con MTP-5 y C=1 en `real_chat_384`; 98,5 tok/s en la build previa; aceptacion media de 1,285 borradores por ronda; 110 CUDA graphs por rango y cero simbolos externos en la evaluacion de FLARE.
- Codificacion: 3,21 h en 2x RTX PRO 6000 para generar el checkpoint.

## Comparativa con modelos similares

| Modelo | Arquitectura y tamano | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BVT v3.3 PAIR8K 3,30 bpw (este) | MoE GlmLoop cuantizado, 3,30 bpw, 303,4 GiB | 310.080 tok KV puro en 4x PRO 6000 | KLD 0,02860 en OOD-15, GPQA 87,37 % | MIT | Hugging Face, safetensors + BVT |
| BVT-E4M3 v2 3,30 bpw | MoE GlmLoop cuantizado, 3,30 bpw | 303.680 tok KV puro | KLD 0,03167 en OOD-15, GPQA 87,88 % | MIT | Repo `eidonix/GLM-5.4-BVT32-E4M3-3.30bpw-TP4` |
| zai-org/GLM-5.4 FP8 (profesor) | MoE GlmLoop, 78 capas, 256 expertos/capa | no disponible | Referencia de cuantizacion | no disponible | Hugging Face |

## Limitaciones y advertencias

- La validacion de calidad se limita a los conjuntos del autor (OOD-15, EidoCal, eval_confirm_1152) y a GPQA Diamond; no hay MMLU, HumanEval ni GSM8K publicados, lo que limita la comparabilidad con terceros.
- La evaluacion exige hardware Blackwell SM120/SM121 y FLARE 0.7.10; los kernels PAIR8K no estan aun integrados en FlashInfer upstream, por lo que el despliegue fuera de FLARE requiere descomprimir o exportar cores manualmente.
- El modelo es una cuantizacion PTQ con KLD de 0,02860 frente al profesor; la deriva acumulada en tareas generativas largas no esta medida mas alla de los conjuntos citados.
- Riesgo de alucinacion propio de un modelo de razonamiento de gran tamano; no se reportan tasas de calibracion ni de citacion.
- La salud del enrutamiento asume el comportamiento medido (Gini 0,269), pero puede degradarse en distribuciones de entrada OOD distintas a las usadas en el QC.
- La licencia MIT del repo de cuantizacion no cubre necesariamente la del modelo base zai-org/GLM-5.4, cuyo termino no se detalla aqui; conviene verificar la licencia del modelo base antes de uso comercial.
- El repo es de 325,8 GB y 310 shards: la descarga y el almacenamiento requieren planificacion; ademas, las descargas registradas (76) y los likes (1) indican poca validacion comunitaria.
- No hay datos de idiomas soportados; el soporte multilingue del base no esta confirmado por esta ficha.
- Exportar a runtime cores puede alterar el estado: el repo es Stage 1 del flujo PTQ -> QAD -> Runtime Cores, y no debe tratarse como un despliegue directo sin esa conversion o descompresion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eidonix/GLM-5.4-BVT-PAIR8K-3.30bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Repo de cuantizacion y codificador BVT: https://github.com/eidonix-ai/bvt
- Build previa: `eidonix/GLM-5.4-BVT32-E4M3-3.30bpw-TP4` (repo en Hugging Face, sin URL explicita en la informacion proporcionada)
- FlashInfer: https://github.com/local-inference-lab/flashinfer (PRs #767 y #787)
- Hyperflare Blackwell recipes: https://github.com/local-inference-lab/hyperflare-blackwell-recipes (PRs #730 y #747)
