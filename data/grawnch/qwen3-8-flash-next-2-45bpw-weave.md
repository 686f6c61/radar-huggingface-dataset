# Grawnch/Qwen3.8-Flash-Next-2.45bpw-Weave

## Resumen

Qwen3.8-Flash-Next-2.45bpw-Weave es una cuantizacion de 2,45 bits por peso (bpw) del modelo base Qwen/Qwen3.8-Flash-Next, publicada por el usuario Grawnch. Se trata de un modelo MoE de 180.000 millones de parametros totales con 48 capas hibridas GDN/QSA, 512 expertos enrutados mas 1 compartido y una arquitectura de flujo multiple mHC de 4 vias. La cuantizacion emplea el esquema propietario WV-v6.3 (wave-quant) con co-destilacion global end-to-end de etapa 3, y se distribuye como checkpoint safetensors autocontenido que incluye un drafter especulativo DFlash2 y una tabla N-Gram PLE en Q4_0.

El objetivo de esta release es reducir el peso en GPU a 42,97 GB (71,77 GB totales con PLE) manteniendo una fidelidad alta frente al modelo BF16 original: KLD de 0,176124 en el conjunto ciego All_Val_16384, con un 88,01 % de acuerdo top-1 y un dPPL de +0,0710. Es relevante porque permite ejecutar un MoE de 180B en GPUs de gama profesional como la RTX PRO 6000 de 96 GB, o incluso de forma simulada en una RTX 5090 de 32 GB con DMA hibrida, con throughput de hasta 311,5 tok/s en modo especulativo.

La ficha se centra en la informacion publicada en la model card; los datos no disponibles se indican explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido GDN/QSA, 48 capas, 512 expertos enrutados + 1 compartido, flujo multiple mHC de 4 vias |
| Parametros totales | 180B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (max-seq soportado por el runtime; recall verificado a 16,7K) |
| Tipos de cuantizacion | 2,45 bpw WV-v6.3 (wave-quant); hot experts en 4D VQ-4096, cold experts en 4-Coset VQ8, preludio L00..L07 >= 3,00 bpw, Top-24 SVD, lm_head en BF16 PQ-1; PLE en Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint autocontenido con drafter DFlash2) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer MoE de 180B parametros con 48 capas hibridas que combinan atencion GDN (Gated Delta Network) y QSA, 512 expertos enrutados mas un experto compartido, y un mecanismo de flujo multiple mHC (multi-Hyper-Connection) de 4 vias. Sobre esos pesos en BF16 se aplico el pipeline de cuantizacion WV-v6.3: los expertos "calientes" se cuantizan con VQ-4096 en 4 dimensiones, los "frios" con VQ8 de 4 cosets, las primeras ocho capas (L00..L07) se mantienen a 3,00 bpw o mas como preludio de alta fidelidad, se aplica una descomposicion SVD Top-24 y el lm_head permanece en BF16 con cuantizacion PQ-1.

Tras la cuantizacion se ejecuto una fase de co-destilacion global end-to-end de etapa 3 de 1,00 epoca sobre 524K tokens contra el profesor BF16, con un sobrecoste adicional de 0 B en el checkpoint. El resultado se empaqueta junto a un drafter especulativo DFlash2 autocontenido y una tabla N-Gram PLE en Q4_0 (28,80 GB), lo que permite decodificacion especulativa sin componentes externos. El runtime asociado (wv_runtime v1.5.24) soporta NVIDIA sm_70 y sm_75..sm_120a en Linux y Windows, con prefix caching y un guard de colapso de etiquetas think activado por defecto.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline text-generation).
- Razonamiento multi-paso con modo de pensamiento (etiquetas think) y guard de colapso activado por defecto en el runtime.
- Generacion de codigo y matematicas: el conjunto SelfGen_MathCode alcanza un 92,62 % de acuerdo top-1 con el BF16.
- Decodificacion especulativa integrada mediante el drafter DFlash2 incluido en el checkpoint.
- Soporte de contexto largo: recall de aguja verificado 3/3 a 16,7K tokens y max-seq de 32.768 en wv-serve.
- Prefix caching en el runtime wv-serve.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible; la model card no las menciona.

## Casos de uso

- Inferencia de un MoE de 180B en una unica GPU profesional: con 42,97 GB de pesos en GPU y 46,84 GiB de VRAM residente, el modelo cabe en una RTX PRO 6000 de 96 GB y permite servir un modelo de escala 180B sin sharding, algo inviable con pesos BF16.
- Servicio de chat de baja latencia en produccion: el modo especulativo DFlash2 alcanza 311,50 tok/s de media en B=1 (389,4 en matematicas, 408,7 en generacion de 512 tokens, 341,8 en JSON, 280,2 en codigo, 234,6 en prosa), adecuado para asistentes interactivos con requisitos de tiempo real.
- Procesamiento por lotes de alto rendimiento: el bucle especulativo en C++ con B=16 logra 1.003,19 tok/s agregados, util para pipelines de generacion masiva (resumenes, clasificacion, extraccion estructurada) donde el coste por token es critico.
- Analisis de documentos largos: con 32.768 tokens de contexto y recall 3/3 a 16,7K, el modelo sirve para preguntas y respuestas sobre contratos, informes tecnicos o bases de codigo extensas en una sola pasada.
- Generacion de codigo asistida: el alto acuerdo top-1 en MathCode (92,62 %) y el throughput de 280,2 tok/s en codigo lo hacen apto para autocompletado y generacion de funciones dentro de un IDE o pipeline de CI/CD, siempre que se valide con tests.
- Despliegue en estaciones de trabajo con GPU de consumo: la simulacion de DMA hibrida en una RTX 5090 de 32 GiB con 96,5 % de acierto proyecta 284,9 tok/s en matematicas, 221,0 en codigo y 162,3 en prosa, lo que abre la ejecucion local de un modelo de 180B en hardware de gama alta de consumo.
- Evaluacion comparativa de tecnicas de cuantizacion: investigadores pueden reproducir las metricas de KLD, PPL y acuerdo top-1 frente al BF16 usando el runtime y los conjuntos de validacion citados, como referencia para nuevos esquemas wave-quant.

## Benchmarks y rendimiento

Calidad verificada (v22.9.0, sm_120a, All_Val_16384 ciego frente a BF16 puro, 16.376 tokens no vistos):

| Metrica | WV-v6.3 2,45 bpw + E2E | WV-v6 2,45 bpw previo | Unsloth UD-Q2_0 |
|---|---:|---:|---:|
| Tamano (GPU / total con PLE) | 42,97 GB / 71,77 GB | 50,74 GB / 79,54 GB | ~70+ GB |
| KLD All_Val_16384 ciego | 0,176124 (-43,6 % vs v6) | 0,312510 | 0,194990 |
| PPL All_Val_16384 ciego (BF16 = 2,8962) | 2,9672 (dPPL = +0,0710) | no disponible | no disponible |
| Acuerdo top-1 | 88,01 % | no disponible | no disponible |
| WT2_2048 KLD / top-1 | 0,274454 / 86,33 % | no disponible | no disponible |
| External_HeldOut KLD / dPPL | 0,119304 / -0,2406 | no disponible | no disponible |
| SelfGen_MathCode KLD / top-1 | 0,036284 / 92,62 % | no disponible | no disponible |

Rendimiento verificado en Blackwell (RTX PRO 6000 96 GB, sm_120a):

| Benchmark | Medido (v22.9.0) |
|---|---|
| Paridad greedy (96 pasos) | 96/96 PASS |
| Decode B=1 con CUDA Graph | 119,26 tok/s (46,84 GiB VRAM residente) |
| Decode especulativo DFlash2 B=1 | 311,50 tok/s de media (Math 389,4; 512-tok 408,7; JSON 341,8; Code 280,2; Prose 234,6) |
| Bucle especulativo C++ B=16 | 1.003,19 tok/s agregados |
| Prefill TC (2K / 8K / 16,7K / 32K) | 5.826 / 7.209 / 6.969 / 7.058 tok/s |
| Recall de aguja a 16,7K | 3/3 PASS |
| RTX 5090 32 GiB con DMA hibrida simulada (96,5 % hit) | Math 284,9 / Code 221,0 / Prose 162,3 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores son de fidelidad frente al profesor BF16 y de rendimiento del runtime.

## Requisitos de hardware

- VRAM estimada para inferencia: 42,97 GB de pesos en GPU; 46,84 GiB residentes medidos en la RTX PRO 6000 96 GB. El total del repositorio es de 71,77 GB incluyendo la tabla N-Gram PLE en Q4_0 (28,80 GB) y el drafter DFlash2.
- GPU recomendadas: RTX PRO 6000 96 GB (Blackwell, sm_120a) para ejecucion completa verificada; RTX 5090 32 GiB con DMA hibrida simulada (96,5 % de acierto) para ejecucion local parcial.
- Cabe en GPU de consumo: si, de forma simulada en RTX 5090 de 32 GiB mediante DMA hibrida; no cabe en GPUs de 24 GB o menos segun los datos disponibles.
- Opciones de despliegue: runtime wv_runtime v1.5.24 con binario wv-serve (sin Python, con DFlash2, prefix caching y guard think), compatible con NVIDIA sm_70 y sm_75..sm_120a en Linux y Windows. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 119,26 tok/s en decode B=1 sin especulacion; 311,50 tok/s con DFlash2; 1.003,19 tok/s agregados con B=16; prefill entre 5.826 y 7.209 tok/s segun longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD All_Val_16384 | Tamano GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-2.45bpw-Weave (esta ficha) | 180B MoE | 32.768 | 0,176124 | 42,97 GB | apache-2.0 | Hugging Face (228 descargas) |
| WV-v6 2,45 bpw previo | 180B MoE | no disponible | 0,312510 | 50,74 GB | no disponible | no disponible |
| Unsloth UD-Q2_0 | 180B MoE | no disponible | 0,194990 | ~70+ GB | no disponible | no disponible |
| Qwen/Qwen3.8-Flash-Next (BF16) | 180B MoE | no disponible | referencia (PPL 2,8962) | no disponible | no disponible | Hugging Face |

La comparativa se limita al mismo modelo base y a cuantizaciones alternativas del mismo; no se dispone de datos de modelos comparables de otros desarrolladores.

## Limitaciones y advertencias

- Es una cuantizacion agresiva a 2,45 bpw: el dPPL frente al BF16 es de +0,0710 y el acuerdo top-1 es del 88,01 %, por lo que hay una degradacion medible aunque contenida.
- El rendimiento y las metricas se han verificado exclusivamente en GPUs Blackwell sm_120a; en arquitecturas anteriores (sm_70, sm_75) el runtime declara compatibilidad pero no se publican cifras de throughput ni de calidad.
- El despliegue depende del runtime propietario wv_runtime y de wv-serve; no hay soporte documentado para ecosistemas estandar como vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- La ejecucion en RTX 5090 de 32 GiB es simulada con DMA hibrida y un 96,5 % de acierto; no es una ejecucion nativa completa y el rendimiento real puede variar.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad del modelo base en la documentacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la model card; al tratarse de una cuantizacion de 2,45 bpw, la fidelidad reducida puede incrementar errores en tareas sensibles.
- Licencia apache-2.0 declarada en el repositorio de la cuantizacion; deben verificarse las condiciones del modelo base Qwen/Qwen3.8-Flash-Next antes de uso comercial.
- El checkpoint incluye un guard de colapso de etiquetas think activado por defecto en wv-serve; su desactivacion puede afectar a la estabilidad del modo de razonamiento.
- La model card no documenta el numero de parametros activos ni el contexto maximo nativo del modelo base; el limite de 32.768 tokens corresponde al runtime.
- El repositorio tiene 0 likes y 228 descargas, por lo que la validacion por parte de la comunidad es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Qwen3.8-Flash-Next-2.45bpw-Weave
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Binarios del runtime: https://huggingface.co/Grawnch/wv-runtime-binaries
- Requisitos del runtime: https://huggingface.co/Grawnch/wv-runtime-binaries/resolve/main/requirements.txt
