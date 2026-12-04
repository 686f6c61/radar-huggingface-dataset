# Grawnch/Qwen3.8-Flash-Next-WV-v6.3-2.94bpw-SM120

## Resumen

Qwen3.8-Flash-Next-WV-v6.3-2.94bpw-SM120 es una cuantizacion de precision mixta del modelo base Qwen/Qwen3.8-Flash-Next, publicada por el usuario Grawnch bajo licencia Apache 2.0. El modelo base es un transformer MoE de 180B parametros totales con 48 capas hibridas GDN/QSA, 512 expertos enrutados mas 1 compartido y arquitectura de 4 flujos mHC. La cuantizacion emplea la tecnica propietaria "wave-quant" WV-v6.3 combinada con una fase de co-destilacion global E2E Stage-3 contra el profesor en BF16 puro, alcanzando 2.94 bits por peso.

El resultado ocupa 50.17 GB de pesos en GPU y 78.97 GB en total (incluyendo 28.80 GB de N-Gram PLE en Q4_0 y un drafter especulativo DFlash2 autocontenido). La relevancia principal es que comprime un modelo de 180B parametros en un formato que cabe en una unica GPU Blackwell de 96 GB (RTX PRO 6000), con perdida de calidad medida muy contenida: KLD de 0.116815 y perplejidad de 2.8633 frente a 2.8962 del BF16 en el conjunto ciego All_Val_16384.

Se distribuye en safetensors cuantizados y requiere el runtime propietario wv_runtime v1.5.3, que soporta NVIDIA sm_86, sm_89 y sm_120a en Linux y Windows. No es un modelo nuevo entrenado desde cero, sino un artefacto de compresion y despliegue del modelo base, por lo que hereda sus capacidades y limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido GDN/QSA, 48 capas, 512 expertos enrutados + 1 compartido, 4 flujos mHC |
| Parametros totales | 180B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K verificado en prefill; max-seq configurable en runtime (ejemplo con 8192) |
| Tipos de cuantizacion | 2.94 bpw (WV-v6.3: 4D VQ-4096 expertos calientes, 4-Coset VQ8 expertos frios, preludio L00..L07 >= 3.00 bpw, Top-24 SVD, lm_head PQ-1 en BF16 puro); PLE N-Gram en Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors cuantizados (runtime wv_runtime propietario) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 48 capas hibridas que combinan atencion linear GDN y QSA, 512 expertos enrutados mas uno compartido y una arquitectura de 4 flujos mHC. La cuantizacion WV-v6.3 se construye end-to-end desde pesos BF16 puros y aplica un esquema de precision mixta por componente: los expertos calientes usan VQ-4096 en 4 dimensiones, los frios usan VQ8 de 4 cosets, las capas iniciales L00..L07 mantienen al menos 3.00 bpw, la matriz lm_head se conserva en BF16 puro con PQ-1 y se aplica una descomposicion Top-24 SVD.

Sobre esa base se ejecuta una fase de co-destilacion global E2E Stage-3 de 1 epoca con 524K tokens contra el profesor BF16 puro, sin anadir overhead de almacenamiento adicional. El paquete incluye tambien un drafter especulativo DFlash2 autocontenido y una representacion N-Gram PLE de 28.80 GB en Q4_0, lo que eleva el total a 78.97 GB. La innovacion principal es la decodificacion especulativa integrada que triplica el throughput en modo greedy.

## Capacidades

- Generacion de texto y conversacion multi-turno en el pipeline text-generation.
- Razonamiento y matematicas: el benchmark SelfGen_MathCode reporta 94.94% de acuerdo top-1 con el BF16.
- Generacion de codigo: incluido en el benchmark SelfGen_MathCode y en las mediciones de throughput por dominio (Code 260.4 tok/s especulativo).
- Generacion de JSON estructurado: medido a 352.2 tok/s en decodificacion especulativa.
- Decodificacion especulativa DFlash2 con paridad greedy 96/96 en 96 pasos.
- Recuperacion en contexto largo: needle recall 3/3 PASS a 16.7K tokens.
- Capacidades multilingues: no disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un modelo de 180B en una unica GPU Blackwell de 96 GB: la cuantizacion a 2.94 bpw permite servir el modelo completo en una RTX PRO 6000 con 53.78 GiB de VRAM residente, algo inviable en BF16.
- Inferencia interactiva de baja latencia: con decodificacion especulativa DFlash2 se alcanzan 317.19 tok/s medios en B=1, adecuado para asistentes conversacionales en tiempo real.
- Generacion de matematicas y codigo en produccion: el acuerdo top-1 del 94.94% en SelfGen_MathCode y los 429.6 tok/s en dominio Math lo hacen apto para pipelines de sintesis de codigo y resolucion de problemas.
- Serving por lotes de alto rendimiento: el bucle especulativo C++ alcanza 967.45 tok/s agregados con B=16, util para procesamiento masivo de documentos o generacion de datasets sinteticos.
- Analisis de documentos largos: el prefill TC a 32K rinde 6,930 tok/s y el needle recall 3/3 a 16.7K permite tareas de resumen y QA sobre contexto extenso.
- Generacion de JSON estructurado para APIs: los 352.2 tok/s en dominio JSON y la paridad greedy 96/96 facilitan la integracion en backends que requieren salidas estrictamente formateadas.
- Despliegue en GPUs consumer de gama alta: el modo hibrido DMA simulado en RTX 5090 de 32 GiB con 86.2% de hit rate alcanza 149.7 tok/s en Math y 120.8 tok/s en prosa, abriendo el modelo a estaciones de trabajo con menos VRAM.

## Benchmarks y rendimiento

Calidad frente a BF16 puro (16,376 tokens ciegos de All_Val_16384):

| Metrica | WV-v6.3 2.94 bpw + E2E | WV-v6.3 2.94 bpw PTQ | BF16 |
|---|---|---|---|
| KLD All_Val_16384 | 0.116815 (-4.21%) | 0.121953 | referencia |
| PPL All_Val_16384 | 2.8633 (dPPL -0.0329) | 2.9470 (+0.0509) | 2.8962 |
| Top-1 token agreement | 91.00% | 90.70% | 100% |
| KLD WT2_2048 | 0.188910 | no disponible | referencia |
| PPL WT2_2048 | 2.1396 (dPPL +0.0087) | no disponible | 2.1310 |
| KLD External_HeldOut | 0.071088 (dPPL -0.3154) | no disponible | referencia |
| KLD SelfGen_MathCode | 0.018350 | no disponible | referencia |
| Top-1 SelfGen_MathCode | 94.94% | no disponible | 100% |

Throughput medido en RTX PRO 6000 96GB (sm_120a):

| Benchmark | Resultado |
|---|---|
| Greedy parity (96 pasos) | 96/96 PASS |
| Decode B=1 CUDA Graph plano | 119.23 tok/s (53.78 GiB VRAM) |
| Decode B=1 DFlash2 especulativo | 317.19 tok/s medio (Math 429.6, 512-tok 416.6, JSON 352.2, Code 260.4, Prose 226.6) |
| Bucle especulativo C++ B=16 | 967.45 tok/s agregados (B=8 598.7, B=4 588.1, B=2 477.4) |
| TC-Prefill 2K / 8K / 16.7K / 32K | 5,706 / 6,991 / 6,601 / 6,930 tok/s |
| Needle recall 16.7K | 3/3 PASS |
| Simulacion RTX 5090 32 GiB DMA hibrido (86.2% hit) | Math 149.7 / Code 122.1 / Prose 120.8 tok/s |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM de inferencia: 53.78 GiB residentes medidos en RTX PRO 6000; el paquete completo ocupa 78.97 GB en disco.
- GPU recomendadas: NVIDIA RTX PRO 6000 96GB (sm_120a) como plataforma de referencia; soporte de runtime para sm_86 y sm_89.
- GPU consumer: viable en RTX 5090 32 GiB mediante modo hibrido DMA simulado con 86.2% de hit rate, a costa de menor throughput (120-150 tok/s).
- Opciones de despliegue: exclusivamente el runtime wv_runtime v1.5.3 (instalacion via wheel, comandos `wv_runtime.cli install` y `wv_runtime.serve`). No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 119.23 tok/s en decode plano B=1, 317.19 tok/s con especulacion, 967.45 tok/s agregados en B=16, prefill de 5,706 a 6,991 tok/s segun longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-WV-v6.3 2.94bpw | 180B totales | 32K verificado | 2.94 bpw WV-v6.3 | Apache 2.0 | wv_runtime propietario |
| Qwen3.8-Flash-Next (BF16) | 180B totales | no disponible | BF16 | Apache 2.0 | ecosistema estandar |
| Alternativas de 180B en 2-3 bpw | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de runtime propietario: requiere wv_runtime v1.5.3 y no es compatible con herramientas estandar como vLLM, llama.cpp u Ollama, lo que limita la portabilidad y el soporte comunitario.
- Perdida de calidad medible: 91.00% de acuerdo top-1 con BF16 en tokens ciegos implica un 9% de divergencia en la siguiente prediccion de token.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la ficha, sin validacion independiente de los resultados reportados.
- Idiomas soportados no declarados: no hay informacion sobre cobertura multilingue.
- Capacidades de tool calling, vision, audio y modo thinking no documentadas.
- Riesgo de alucinacion inherente al modelo base, no caracterizado en la informacion disponible.
- Sesgos conocidos no documentados.
- La licencia Apache 2.0 permite uso comercial, pero el runtime necesario es un binario separado cuyo licenciamiento no se detalla en la model card.
- Los benchmarks de throughput estan medidos exclusivamente en RTX PRO 6000 96GB sm_120a; el rendimiento en sm_86 y sm_89 no se reporta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Qwen3.8-Flash-Next-WV-v6.3-2.94bpw-SM120
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Binarios del runtime: https://huggingface.co/Grawnch/wv-runtime-binaries
