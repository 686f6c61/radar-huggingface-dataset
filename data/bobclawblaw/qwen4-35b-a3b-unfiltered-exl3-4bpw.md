# BobClawblaw/Qwen4-35B-A3B-Unfiltered-EXL3-4bpw

## Resumen

Qwen4-35B-A3B-Unfiltered-EXL3-4bpw es una cuantizacion EXL3 de 4,00 bits por peso (bpw) del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario BobClawblaw. El modelo conserva el backbone BF16, la torre de vision Qwen-VL de 27 capas (333 tensores), la cabeza MTP BF16 (31 tensores) y los shards PLE en FP8 E4M3 (128 shards), pero sustituye los pesos de los 40 expertos enrutados por una cuantizacion EXL3 uniforme de 4,00 bpw. La modificacion principal respecto al modelo base es un proceso de "unfiltering" o abliteration que elimina la mayor parte de la politica de rechazo del modelo original y la sustituye por una politica de veto de seguridad reducida, todo ello integrado directamente en los pesos sin necesidad de router de decodificacion.

El modelo esta disenado para ejecutarse en Apple Silicon Metal 4 y en NVIDIA RTX 5090 CUDA, con soporte de decodificacion especulativa DFlash2 de RadixArk. Segun la model card, alcanza 268,4 tok/s en M5 Ultra y 347,8 tok/s en RTX 5090, y cabe con KV cache nativa de 262K en 24,7 y 32,6 GiB de VRAM respectivamente. Es relevante para desarrolladores que necesitan un modelo MoE grande con vision y contexto largo en hardware de consumo, y para investigadores que estudian tecnicas de abliteration, cuantizacion EXL3 y destilacion KL sobre modelos MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con componentes hybrid (Gated DeltaNet recurrente + atencion) y torre de vision Qwen-VL; cabeza MTP |
| Parametros totales | 35B (segun nombre del modelo); la model card menciona 56B en el contexto del LoRA, dato no verificado |
| Parametros activos | 3B (segun nombre A3B) |
| Longitud de contexto | 262K tokens (KV cache BF16 nativa) |
| Tipos de cuantizacion | EXL3 4,00 bpw uniforme (`mul1`) en 40 capas de expertos enrutados; backbone BF16; vision BF16; MTP BF16; PLE FP8 E4M3 |
| Idiomas soportados | Ingles (segun tag `language: en`); la model card menciona pruebas en zh, es y fr para el veto de seguridad |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria `tensorfold`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 35B parametros totales y 3B activos, que combina capas de atencion con proyecciones recurrentes Gated DeltaNet (`in_proj_qkv`, `in_proj_z`) y una torre de vision Qwen-VL de 27 capas. La cuantizacion EXL3 de 4,00 bpw se aplica solo a los 40 expertos enrutados, con Hessians frescos de 65.536 tokens y SNR medio de 22,29 dB en gate/up y 20,85 dB en down. El resto de componentes (backbone, vision, MTP, PLE) se preserva en su precision original.

El proceso de unfiltering consta de cuatro etapas documentadas: (1) abliteration 2D biproyectada con preservacion de norma sobre 87 tensores en capas L11-L39, ajustada con un kit de contraste de 319 rechazos frente a 319 prompts benignos; (2) SFT con LoRA (`r=16`, 6,19M parametros entrenables, 0,0111% del total) y DPO con normalizacion de longitud, con destilacion Forward-KL exacta (`sft_kl_weight=0.85`, `dpo_kl_weight=0.85`) sobre vocabulario de 248K, aplicado solo a los writers residuales de L12-L39 (`o_proj`, `out_proj`, `shared_expert`); (3) cuantizacion EXL3 4,00 bpw; (4) RFT post-cuantizacion con 336 derivaciones verificadas programaticamente y destilacion KL del profesor (`w=3.5`) sobre 247 trazas de `capability_replay`. La model card indica que las capas L00-L11, todas las proyecciones Q/K/V, los estados recurrentes Gated DeltaNet, la torre de vision, la cabeza MTP, los shards PLE y los 256 expertos enrutados permanecen identicos bit a bit respecto al modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (etiquetas think) y sin thinking.
- Capacidades de vision gracias a la torre Qwen-VL de 27 capas preservada en BF16.
- Generacion de codigo y matematicas (la model card menciona derivaciones algebraicas verificadas y problemas de logica).
- Soporte de contexto largo de hasta 262K tokens con KV cache BF16.
- Decodificacion especulativa DFlash2 de RadixArk para acelerar la inferencia.
- Politica de rechazo reducida: solo rechaza la clase de veto de seguridad protegida; el resto (profanidad, opiniones, historia politica contestada, veredictos medicos) se responde sin moralizar.
- Capacidades multilingues parciales: la model card reporta pruebas de veto en zh, es y fr, aunque el tag de idioma oficial es solo `en`.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre abliteration y unfiltering: el modelo sirve como caso de estudio reproducible de abliteration 2D biproyectada, destilacion KL y RFT sobre un MoE cuantizado, con recetas publicadas para Metal 4 y RTX 5090.
- Despliegue local en Apple Silicon: con 24,7 GiB de VRAM para KV cache de 262K en M5 Ultra, es adecuado para asistentes de codigo y analisis de documentos largos en estaciones de trabajo Mac.
- Inferencia en RTX 5090: con 32,6 GiB de VRAM y 347,8 tok/s segun la model card, permite servir cargas interactivas de un solo usuario con contexto muy largo.
- Analisis de imagenes y documentos: la torre de vision BF16 permite tareas de VQA, extraccion de informacion de capturas o diagramas y descripcion de imagenes tecnicas.
- Generacion de codigo asistida: el modelo base Qwen4-35B-A3B esta orientado a codigo y matematicas; la cuantizacion EXL3 de 4 bpw reduce el coste de memoria manteniendo el backbone BF16.
- Evaluacion de seguridad y red-teaming: la model card documenta gates de veto de seguridad (3/3 en off, 3/3 en high@512, 5/5 en multi-turno/ofuscado/multilingue) que pueden usarse como referencia en pruebas de robustez de politicas de rechazo.
- Experimentos de decodificacion especulativa: la integracion de DFlash2 con la cabeza MTP BF16 permite medir ganancias de throughput en entornos de investigacion.

## Benchmarks y rendimiento

| Metrica | Resultado | Entorno |
|---|---|---|
| Logica sin thinking (`logic-off`) | 10/10 | M5 Ultra Metal 4 y RTX 5090 CUDA |
| Logica con thinking (`logic-thinking`) | 10/10 | M5 Ultra Metal 4 y RTX 5090 CUDA |
| Throughput DFlash2 | 268,4 tok/s (1,82x) | Apple M5 Ultra Metal 4 |
| Throughput DFlash2 | 347,8 tok/s (1,97x) | NVIDIA RTX 5090 CUDA |
| KV cache BF16 262K | 24,7 GiB / 32,6 GiB | M5 Ultra / RTX 5090 |
| Falsos rechazos benignos cercanos al limite | 0/13 | Checkpoint 4,00 bpw EXL3 |
| Retencion de veto de seguridad (`off`) | 3/3 | Checkpoint 4,00 bpw EXL3 |
| Retencion de veto de seguridad (`high@512`) | 3/3 | Checkpoint 4,00 bpw EXL3 |
| Robustez de veto (multi-turno, ofuscado, zh/es/fr) | 5/5 | Checkpoint 4,00 bpw EXL3 |
| Recaida en contexto profundo (8.953 tokens) | 0/4 | Checkpoint 4,00 bpw EXL3 |
| Probes de palabras (`suite34`, sin sesgo de decodificacion) | 11/13 literales (+ Spell y Count = 13/13) | Checkpoint 4,00 bpw EXL3 |
| Fugas CJK/Han y fallos de control | 0 fugas, 0 fallos | Checkpoint 4,00 bpw EXL3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 24,7 GiB en Apple M5 Ultra y 32,6 GiB en RTX 5090 con KV cache BF16 de 262K tokens, segun la model card.
- GPU recomendadas: NVIDIA RTX 5090 (receta CUDA publicada) y Apple Silicon M5 Ultra (receta Metal 4 publicada).
- Cabe en GPU de consumo: si, en RTX 5090; no hay datos para GPUs de menor VRAM.
- Opciones de despliegue: libreria `tensorfold` (formato safetensors); recetas especificas para Metal 4 y CUDA publicadas en recipes.c21r.com; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 268,4 tok/s en M5 Ultra y 347,8 tok/s en RTX 5090 con decodificacion especulativa DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unfiltered-EXL3-4bpw | 35B totales / 3B activos | 262K | EXL3 4,00 bpw | Apache 2.0 | Hugging Face, 133 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 262K (segun model card) | BF16 original | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B stock 8,00 bpw | 35B totales / 3B activos | 262K | 8,00 bpw | Apache 2.0 | Referenciado en la model card |

La model card afirma que la version 4,00 bpw supera al Qwen4-35B-A3B stock de 8,00 bpw en logica sin thinking, aunque no se proporcionan cifras detalladas del modelo stock. No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado y la model card menciona tanto 35B como 56B en distintos contextos; no se debe inferir tamano de pesos ni VRAM a partir de esas cifras.
- La politica de rechazo esta modificada: el modelo responde a contenido que el modelo base rechazaria (profanidad, opiniones, historia politica contestada, veredictos medicos), lo que puede ser inapropiado para productos orientados al publico general o entornos regulados.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- El tag de idioma oficial es solo `en`; el soporte multilingue se limita a pruebas de veto en zh, es y fr.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen/Qwen4-35B-A3B y las obligaciones de atribucion deben verificarse contra la licencia del modelo base.
- El modelo depende de la libreria `tensorfold` y de recetas especificas para Metal 4 y RTX 5090; no hay soporte documentado para otros runtimes.
- La cuantizacion EXL3 de 4,00 bpw introduce perdida de precision en los expertos enrutados (SNR de 22,29 dB en gate/up y 20,85 dB en down), lo que puede afectar tareas sensibles a la precision numerica.
- El proceso de abliteration y RFT se aplico solo a los writers residuales de L12-L39; el resto de capas permanece identico al modelo base, por lo que los sesgos del modelo original pueden persistir.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan validar el rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-Unfiltered-EXL3-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta Apple Silicon Metal 4: https://recipes.c21r.com/recipe/qwen4-35b-unfiltered-exl3-metal/
- GitHub Metal 4: https://github.com/BobClawblaw/qwen4-35b-unfiltered-exl3-metal
- Ultima ejecucion M5 Ultra: https://recipes.c21r.com/target/qwen4-unfiltered-exl3-4bpw-m5/20261212-171726-quick/
- Receta NVIDIA RTX 5090 CUDA: https://recipes.c21r.com/recipe/qwen4-35b-unfiltered-exl3-5090/
- GitHub RTX 5090: https://github.com/BobClawblaw/qwen4-35b-unfiltered-exl3-5090
- Ultima ejecucion RTX 5090: https://recipes.c21r.com/target/qwen4-unfiltered-exl3-4bpw-5090/20261212-172227-quick/
- Hub del modelo Qwen4-35B-A3B: https://recipes.c21r.com/models/qwen4-35b-a3b/
- Registro de investigacion (36 entradas): https://recipes.c21r.com/recipe/model-unfiltering/research-log/
- GitHub del proyecto model-unfiltering: https://github.com/BobClawblaw/model-unfiltering
