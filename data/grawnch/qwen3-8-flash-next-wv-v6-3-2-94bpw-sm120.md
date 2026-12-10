# Grawnch/Qwen3.8-Flash-Next-WV-v6.3-2.94bpw-SM120

## Resumen

Qwen3.8-Flash-Next-WV-v6.3-2.94bpw-SM120 es una cuantizacion de pesos de tipo "wave-quant" (WV-v6.3) del modelo base Qwen/Qwen3.8-Flash-Next, publicada por el usuario Grawnch en Hugging Face. El modelo base es un transformer hibrido de tipo MoE con 180B parametros totales, 48 capas que combinan atencion GDN y QSA, 512 expertos enrutados mas uno compartido y un esquema de 4 flujos mHC. La version cuantizada comprime los pesos a 2.94 bits por peso (bpw), resultando en 50.17 GB de pesos en GPU y 78.97 GB totales al incluir un componente Q4_0 N-Gram PLE de 28.80 GB y un drafter especulativo DFlash2 autocontenido.

El modelo resuelve el problema de desplegar un MoE de 180B parametros en hardware de gama alta pero no de centro de datos masivo, especificamente en GPUs Blackwell con arquitectura sm_120a como la RTX PRO 6000 de 96 GB. La cuantizacion se construye desde pesos BF16 puros mediante una combinacion de VQ-4096 para expertos calientes, VQ8 de 4 cosets para expertos frios, SVD Top-24 y un lm_head PQ-1 en BF16 puro, seguido de una epoca de co-destilacion global E2E de 524K tokens contra el profesor BF16.

La relevancia actual radica en que demuestra que es posible mantener una calidad cercana al BF16 (KLD de 0.116815 y PPL de 2.8633 frente a 2.8962 del BF16) con una reduccion de mas de 20 veces en el espacio de pesos, y ademas integra decodificacion especulativa DFlash2 que multiplica por casi tres el throughput greedy en B=1. El runtime propietario wv_runtime es necesario para cargar el modelo, lo que limita su portabilidad frente a soluciones estandar como llama.cpp o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con 48 capas GDN/QSA, 512 expertos enrutados + 1 compartido, 4 flujos mHC |
| Parametros totales | 180B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K verificado en prefill; max-seq configurable en runtime (ejemplo 8192) |
| Tipos de cuantizacion | 2.94 bpw wave-quant WV-v6.3; componente PLE en Q4_0; lm_head en BF16 puro (PQ-1) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (cuantizado), runtime propietario wv_runtime |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura transformer hibrida con 48 capas que alternan mecanismos de atencion GDN (probablemente una variante de attention lineal o gated) y QSA, organizadas en un esquema MoE con 512 expertos enrutados mas un experto compartido y un diseno de 4 flujos mHC (multi-head communication o similar). La cuantizacion WV-v6.3 se construye end-to-end desde pesos BF16 puros aplicando tecnicas diferenciadas por tipo de experto: VQ-4096 de 4 dimensiones para expertos calientes, VQ8 de 4 cosets para expertos frios, un preludio L00..L07 con al menos 3.00 bpw, SVD Top-24 y un lm_head PQ-1 mantenido en BF16 puro.

Tras la cuantizacion, el autor aplica una epoca de co-destilacion global E2E de 524K tokens contra el profesor BF16 puro, sin anadir overhead adicional de tamano. El resultado es una mejora medible frente al PTQ puro: KLD baja de 0.121953 a 0.116815 (-4.21%) y la PPL en All_Val_16384 pasa de 2.9470 a 2.8633, quedando por debajo del propio BF16 (2.8962). El paquete incluye ademas un drafter especulativo DFlash2 autocontenido que permite decodificacion especulativa greedy con paridad verificada de 96/96 pasos.

## Capacidades

- Generacion de texto conversacional y continuacion de contexto largo, con recall verificado en needle de 16.7K tokens (3/3 PASS).
- Razonamiento matematico: el benchmark de decodificacion especulativa reporta 429.6 tok/s en tareas de matematicas, lo que sugiere buen desempeno en este dominio.
- Generacion de codigo: 260.4 tok/s en modo especulativo y 122.1 tok/s en el escenario simulado de RTX 5090 con DMA hibrido.
- Generacion de JSON estructurado: 352.2 tok/s en modo especulativo, indicando soporte para salidas estructuradas.
- Decodificacion especulativa integrada mediante DFlash2, con paridad greedy verificada frente a la decodificacion estandar.
- Procesamiento por lotes (batched): el bucle C++ especulativo alcanza 967.45 tok/s agregados con B=16.
- Prefill de alta velocidad: 5,706 tok/s a 2K, 6,991 tok/s a 8K, 6,601 tok/s a 16.7K y 6,930 tok/s a 32K en RTX PRO 6000.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un MoE de 180B en una unica GPU Blackwell: la cuantizacion a 2.94 bpw permite cargar los 50.17 GB de pesos en una RTX PRO 6000 de 96 GB, dejando margen para el PLE y el drafter, algo inviable con el BF16 original.
- Servicio de chat conversacional de baja latencia: con 119.23 tok/s en decode greedy B=1 y 317.19 tok/s en modo especulativo, es adecuado para asistentes interactivos donde el tiempo hasta el primer token y la velocidad de generacion son criticos.
- Generacion de codigo en pipelines de CI/CD: el rendimiento de 260.4 tok/s en modo especulativo para codigo y el soporte de salidas JSON lo hacen util para autocompletado, generacion de tests y revision automatizada de parches.
- Procesamiento por lotes de documentos largos: el prefill de 6,601 tok/s a 16.7K tokens y el recall verificado a esa longitud permiten resumir o extraer informacion de contratos, informes o articulos extensos en una sola pasada.
- Razonamiento matematico asistido: los 429.6 tok/s en tareas de matematicas en modo especulativo permiten resolver problemas paso a paso con latencia baja, adecuado para tutoria o verificacion de calculos.
- Generacion de JSON estructurado para APIs: los 352.2 tok/s en modo especulativo con salidas JSON lo hacen apto para rellenar formularios, generar respuestas de API o producir datos sinteticos estructurados.
- Inferencia en estaciones de trabajo con RTX 5090 mediante DMA hibrido: el escenario simulado con 86.2% de hit rate reporta 149.7 tok/s en matematicas y 122.1 tok/s en codigo, lo que abre la puerta a prototipado en hardware consumer de gama alta.

## Benchmarks y rendimiento

Calidad frente a BF16 puro (16,376 tokens no vistos, runtime v22.9.0, sm_120a):

| Metrica | WV-v6.3 2.94 bpw + E2E | WV-v6.3 2.94 bpw PTQ | BF16 |
|---|---:|---:|---:|
| KLD All_Val_16384 | 0.116815 | 0.121953 | 0 (referencia) |
| PPL All_Val_16384 | 2.8633 | 2.9470 | 2.8962 |
| Top-1 token agreement | 91.00% | 90.70% | 100% |
| KLD WT2_2048 | 0.188910 | — | — |
| PPL WT2_2048 | 2.1396 | — | 2.1310 |
| KLD External_HeldOut | 0.071088 | — | — |
| dPPL External_HeldOut | -0.3154 | — | — |
| KLD SelfGen_MathCode | 0.018350 | — | — |
| Top-1 SelfGen_MathCode | 94.94% | — | — |

Throughput medido en RTX PRO 6000 96GB (sm_120a, v22.9.0):

| Benchmark | Resultado |
|---|---|
| Greedy parity (96 pasos) | 96/96 PASS |
| Decode greedy B=1 (CUDA Graph) | 119.23 tok/s (53.78 GiB VRAM residente) |
| Decode especulativo DFlash2 B=1 (media) | 317.19 tok/s |
| — Matematicas | 429.6 tok/s |
| — Contexto 512 tokens | 416.6 tok/s |
| — JSON | 352.2 tok/s |
| — Codigo | 260.4 tok/s |
| — Prosa | 226.6 tok/s |
| Bucle especulativo C++ B=16 | 967.45 tok/s agregados |
| B=8 / B=4 / B=2 | 598.7 / 588.1 / 477.4 tok/s |
| Prefill 2K / 8K / 16.7K / 32K | 5,706 / 6,991 / 6,601 / 6,930 tok/s |
| Needle recall 16.7K | 3/3 PASS |
| Simulacion RTX 5090 32 GiB DMA hibrido (86.2% hit) | Math 149.7 / Code 122.1 / Prose 120.8 tok/s |

## Requisitos de hardware

- VRAM estimada: 53.78 GiB residentes en decode B=1 segun el autor; el paquete completo ocupa 78.97 GB en disco (50.17 GB de pesos GPU + 28.80 GB de PLE Q4_0 + drafter DFlash2).
- GPU recomendadas: NVIDIA RTX PRO 6000 96GB (sm_120a) es el objetivo verificado. El runtime soporta tambien sm_86 y sm_89 (Linux y Windows), aunque no se reportan metricas para esas arquitecturas.
- Cabe en GPU consumer: si, en RTX 5090 32 GiB mediante DMA hibrido simulado (86.2% hit rate), con 149.7 tok/s en matematicas. No se garantiza en GPUs con menos de 32 GiB.
- Opciones de despliegue: exclusivamente mediante wv_runtime (v1.5.11+) del mismo autor, instalable via pip desde Grawnch/wv-runtime-binaries. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 119.23 tok/s greedy B=1, 317.19 tok/s especulativo B=1, 967.45 tok/s agregados B=16, prefill de hasta 6,991 tok/s en 8K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-WV-v6.3-2.94bpw (este) | 180B totales | 32K verificado | 2.94 bpw wave-quant | apache-2.0 | wv_runtime propietario |
| Qwen/Qwen3.8-Flash-Next (BF16) | 180B totales | no disponible | BF16 | apache-2.0 | estandar (vLLM, TGI, etc.) |
| Otras cuantizaciones del mismo base | 180B totales | no disponible | no disponible | apache-2.0 | no disponible |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y runtime. La ventaja principal de esta version es la reduccion de tamano (50.17 GB frente a los aproximadamente 360 GB en BF16) con una perdida de calidad medida muy baja (KLD 0.116815, PPL 2.8633 frente a 2.8962 del BF16). La desventaja es la dependencia del runtime propietario y la ausencia de metricas frente a otras tecnicas de cuantizacion como GPTQ, AWQ o GGUF.

## Limitaciones y advertencias

- Dependencia total del runtime wv_runtime: no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que ata el despliegue al binario del autor y complica la integracion en infraestructuras existentes.
- El modelo solo se ha verificado en sm_120a (Blackwell). El soporte para sm_86 y sm_89 esta declarado pero sin metricas publicadas de rendimiento ni calidad.
- La calidad se ha medido con KLD y PPL sobre 16,376 tokens, no con benchmarks estandar como MMLU, HumanEval o GSM8K, por lo que no hay evidencia publica de rendimiento en tareas downstream.
- Top-1 token agreement del 91.00% frente a BF16 implica que aproximadamente 1 de cada 11 tokens generados difiere del modelo original, con riesgo de divergencia acumulada en generaciones largas.
- El paquete incluye 28.80 GB de PLE en Q4_0 que se suman a los 50.17 GB de pesos, elevando el requisito real de almacenamiento y memoria a 78.97 GB.
- No se documentan sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones de seguridad o alineacion del modelo base.
- Los idiomas soportados no estan declarados; no hay garantia de calidad multilingue mas alla de lo que herede del base.
- No se documenta soporte de tool calling ni de modo thinking, aunque el modelo base podria tenerlos.
- El escenario de RTX 5090 es una simulacion con DMA hibrido (86.2% hit), no una medicion real en esa GPU.
- La licencia apache-2.0 permite uso comercial, pero el runtime propietario puede tener sus propias condiciones no detalladas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Qwen3.8-Flash-Next-WV-v6.3-2.94bpw-SM120
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Runtime wv_runtime (binarios): https://huggingface.co/Grawnch/wv-runtime-binaries
- Requirements del runtime: https://huggingface.co/Grawnch/wv-runtime-binaries/resolve/main/requirements.txt
