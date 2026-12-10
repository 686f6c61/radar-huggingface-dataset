# Grawnch/Qwen3.8-Flash-Next-2.45bpw-Weave

## Resumen

Qwen3.8-Flash-Next-2.45bpw-Weave es una cuantizacion extrema de 2,45 bits por peso del modelo Qwen/Qwen3.8-Flash-Next, un transformer MoE hibrido de 180B parametros totales desarrollado originalmente por Alibaba Qwen. La version publicada por el usuario Grawnch aplica una tecnica propia denominada WV-v6.3 (wave-quant) combinada con una fase de co-destilacion global extremo a extremo (Stage-3 Global E2E Co-Distillation) para comprimir los pesos BF16 originales hasta 42,97 GB de pesos en GPU, manteniendo una fidelidad medible frente al profesor en BF16.

El modelo base emplea 48 capas hibridas que alternan atencion GDN y QSA, con 512 expertos enrutados mas 1 compartido y un esquema de 4 flujos mHC. La cuantizacion reduce el peso en GPU a 42,97 GB, a los que se suman 28,80 GB de un N-Gram PLE en Q4_0 y un drafter especulativo DFlash2 autocontenido, resultando en 71,77 GB totales en disco. El repositorio ocupa 71,8 GB.

La relevancia de esta ficha radica en que demuestra que es posible ejecutar un MoE de 180B parametros con calidad cercana al BF16 en una sola GPU Blackwell de 96 GB (RTX PRO 6000), alcanzando 311,5 tok/s en decodificacion especulativa greedy y 1.003 tok/s agregados con lotes de 16. Es, por tanto, un caso practico de cuantizacion agresiva con destilacion y decodificacion especulativa integrada para despliegue en hardware consumer de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con 48 capas GDN/QSA, 512 expertos enrutados + 1 compartido, 4 flujos mHC |
| Parametros totales | 180B (modelo base); cuantizado a 2,45 bpw |
| Parametros activos | no disponible |
| Longitud de contexto | 32K verificados en prefill; 16,7K probados en needle recall (3/3 PASS); max-seq recomendado 8192 en el ejemplo de arranque |
| Tipos de cuantizacion | WV-v6.3 a 2,45 bpw (VQ-4096 4D para expertos calientes, VQ8 4-Coset para expertos frios, preludio L00..L07 >= 3,00 bpw, Top-24 SVD, lm_head PQ-1 en BF16 puro); PLE N-Gram en Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizado), runtime propio wv_runtime |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer MoE hibrido con 48 capas que combinan atencion GDN (probablemente una variante de attention linear o gated) y QSA, 512 expertos enrutados mas un experto compartido, y un esquema de 4 flujos mHC. Esta version cuantizada se construye end-to-end a partir de los pesos BF16 originales aplicando una combinacion de tecnicas: VQ-4096 4D para los expertos calientes, VQ8 4-Coset para los expertos frios, un preludio (capas L00..L07) mantenido a 3,00 bpw o mas, Top-24 SVD para reducir dimensionalidad, y un lm_head PQ-1 mantenido en BF16 puro. Sobre esta base se aplica una fase de co-destilacion global E2E de 1 epoca con 524K tokens contra el profesor BF16, sin overhead adicional de memoria.

El resultado es un artefacto autocontenido que incluye, ademas de los pesos cuantizados, un N-Gram PLE de 28,80 GB en Q4_0 y un drafter especulativo DFlash2, lo que permite decodificacion especulativa greedy sin dependencias externas. La innovacion principal es el pipeline WV-v6.3 (wave-quant), que combina cuantizacion vectorial por experto con destilacion global y un drafter integrado, y que segun el autor reduce el KLD de 0,3125 (version previa WV-v6) a 0,1761 en el conjunto ciego All_Val_16384, una mejora del 43,6%.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y matematicas: el autor reporta 92,62% de Top-1 agreement en SelfGen_MathCode.
- Generacion de codigo: incluido en el benchmark SelfGen_MathCode y en las pruebas de throughput (Code 280,2 tok/s).
- Generacion de JSON estructurado: probado en el benchmark de throughput (JSON 341,8 tok/s).
- Decodificacion especulativa greedy integrada mediante DFlash2 (311,5 tok/s medios).
- Soporte de contexto largo: 32K verificados en prefill, 16,7K en needle recall.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un MoE de 180B en una sola GPU Blackwell de 96 GB: gracias a los 42,97 GB de pesos en GPU y 46,84 GiB residentes en VRAM, cabe en una RTX PRO 6000 96GB, permitiendo servir un modelo de gran escala sin cluster multi-GPU. Es adecuado por la combinacion de cuantizacion 2,45 bpw y drafter integrado.
- Inferencia interactiva de baja latencia: con 311,5 tok/s en decodificacion especulativa greedy (hasta 408,7 tok/s en contextos de 512 tokens), es apto para asistentes conversacionales en tiempo real donde la latencia por token es critica.
- Servicio por lotes de alto rendimiento: el bucle especulativo en C++ con B=16 alcanza 1.003,19 tok/s agregados, adecuado para pipelines de generacion masiva (resumen, clasificacion, extraccion) donde el throughput importa mas que la latencia individual.
- Generacion de codigo en produccion: el modelo muestra 280,2 tok/s en Code y 92,62% de Top-1 agreement en MathCode, por lo que puede integrarse en asistentes de programacion o pipelines de CI/CD que requieran generacion de parches y tests con validacion por muestreo.
- Generacion de JSON estructurado para APIs: con 341,8 tok/s en JSON y paridad greedy 96/96, es util para extraccion de datos, rellenado de formularios y respuestas de API con esquema fijo.
- Procesamiento de documentos largos: los 32K de contexto verificados y el needle recall 3/3 a 16,7K lo hacen adecuado para resumen y QA sobre contratos, informes o articulos extensos en una sola pasada.
- Investigacion en cuantizacion extrema: el artefacto sirve como referencia reproducible para estudiar el impacto de 2,45 bpw con destilacion E2E, comparando KLD, PPL y Top-1 agreement frente al BF16.

## Benchmarks y rendimiento

Calidad (16.376 tokens ciegos de All_Val_16384 frente a BF16 puro):

| Metrica | WV-v6.3 2,45 bpw + E2E | WV-v6 2,45 bpw previo | Unsloth UD-Q2_0 |
|---|---:|---:|---:|
| Tamano GPU / total con PLE | 42,97 GB / 71,77 GB | 50,74 GB / 79,54 GB | ~70+ GB |
| KLD All_Val_16384 | 0,176124 (-43,6% vs v6) | 0,312510 | 0,194990 |
| PPL All_Val_16384 (BF16 = 2,8962) | 2,9672 (dPPL = +0,0710) | no disponible | no disponible |
| Top-1 token agreement | 88,01% | no disponible | no disponible |
| WT2_2048 KLD / Top-1 | 0,274454 / 86,33% | no disponible | no disponible |
| External_HeldOut KLD / dPPL | 0,119304 / -0,2406 | no disponible | no disponible |
| SelfGen_MathCode KLD / Top-1 | 0,036284 / 92,62% | no disponible | no disponible |

Throughput y gates en RTX PRO 6000 96GB (sm_120a, v22.9.0):

| Benchmark | Medido |
|---|---:|
| Greedy parity (96 pasos) | 96/96 PASS |
| Decode B=1 con CUDA Graph | 119,26 tok/s (46,84 GiB VRAM) |
| Decode especulativo greedy B=1 con DFlash2 | 311,50 tok/s medios (Math 389,4; 512-tok 408,7; JSON 341,8; Code 280,2; Prose 234,6) |
| Bucle especulativo C++ B=16 | 1.003,19 tok/s agregados |
| Prefill TC (2K / 8K / 16,7K / 32K) | 5.826 / 7.209 / 6.969 / 7.058 tok/s |
| Needle recall a 16,7K | 3/3 PASS |
| RTX 5090 32 GiB hibrido DMA simulado (96,5% hit) | Math 284,9; Code 221,0; Prose 162,3 tok/s |

## Requisitos de hardware

- VRAM estimada: 46,84 GiB residentes en GPU para pesos y buffers en el caso medido (42,97 GB de pesos + overhead). El total en disco es 71,77 GB incluyendo PLE Q4_0 y drafter.
- GPU recomendadas: RTX PRO 6000 96GB (Blackwell, sm_120a) es el objetivo verificado. Tambien soporta sm_86 y sm_89 mediante el runtime wv_runtime (Linux y Windows).
- Cabe en GPU consumer: si, en RTX 5090 de 32 GiB mediante el modo hibrido DMA simulado, con throughput reducido (Math 284,9; Code 221,0; Prose 162,3 tok/s). En GPUs de 24 GiB o menos no hay datos disponibles.
- Opciones de despliegue: exclusivamente el runtime propio wv_runtime v1.5.11+ (instalable via pip desde Grawnch/wv-runtime-binaries). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 119,26 tok/s en decode plano B=1; 311,50 tok/s medios en especulativo greedy; 1.003,19 tok/s agregados en B=16; prefill entre 5.826 y 7.209 tok/s segun longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en GPU | Calidad (KLD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-2.45bpw-Weave (esta ficha) | 180B (MoE) | 32K | 42,97 GB | 0,176124 | Apache 2.0 | Hugging Face, runtime propio |
| WV-v6 2,45 bpw previo | 180B (MoE) | no disponible | 50,74 GB | 0,312510 | Apache 2.0 | Hugging Face |
| Unsloth UD-Q2_0 | 180B (MoE) | no disponible | ~70+ GB | 0,194990 | Apache 2.0 | Hugging Face |
| Qwen3.8-Flash-Next (BF16) | 180B (MoE) | 32K | no disponible | 0 (referencia) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion a 2,45 bpw introduce degradacion medible: PPL 2,9672 frente a 2,8962 del BF16 (dPPL +0,0710) y Top-1 agreement del 88,01%, por lo que no es equivalente al modelo original.
- El repositorio tiene 218 descargas y 0 likes; es un artefacto de investigacion de un autor individual, no una release oficial de Qwen. La validacion independiente es limitada.
- Requiere el runtime propietario wv_runtime; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad y la integracion en stacks existentes.
- El modelo esta pensado para sm_86, sm_89 y sm_120a; GPUs fuera de esas arquitecturas no estan soportadas segun la informacion disponible.
- Los benchmarks de calidad se miden contra el profesor BF16 en conjuntos internos (All_Val_16384, WT2_2048, External_HeldOut, SelfGen_MathCode); no hay resultados en benchmarks academicos estandar como MMLU, HumanEval o GSM8K.
- El throughput en RTX 5090 32 GiB es simulado (hibrido DMA con 96,5% hit), no medido en hardware real.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; al ser una cuantizacion agresiva, es previsible un aumento de errores en tareas de razonamiento largo, aunque no se cuantifica.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/Qwen3.8-Flash-Next-2.45bpw-Weave
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Runtime wv_runtime (binarios): https://huggingface.co/Grawnch/wv-runtime-binaries
