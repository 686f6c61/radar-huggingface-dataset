# Grawnch/Qwen3.8-Flash-Next-2.94bpw-Weave

## Resumen

Qwen3.8-Flash-Next-2.94bpw-Weave es una cuantizacion de precision mixta (2,94 bits por peso) del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario Grawnch bajo licencia Apache 2.0. Se trata de un transformer MoE hibrido de 180 000 millones de parametros totales con 48 capas que alternan GDN y QSA, 512 expertos enrutados mas 1 compartido y un esquema de atencion multi-cabecera en 4 flujos (mHC). El resultado pesa 50,17 GB en pesos de GPU y 78,97 GB contando el componente N-Gram PLE en Q4_0 y el drafter especulativo DFlash2 embebido.

El modelo resuelve el problema de desplegar un MoE de gran tamano en hardware Blackwell de gama alta (RTX PRO 6000 de 96 GB) manteniendo una calidad cercana al BF16 original. La cuantizacion combina VQ-4096 en 4D para expertos calientes, VQ8 de 4 cosets para expertos frios, un preludio de capas L00..L07 a 3,00 bpw o mas, SVD Top-24 y un lm_head PQ-1 en BF16 puro, seguido de una epoca de co-destilacion global E2E de 524 000 tokens contra el profesor BF16.

Es relevante porque demuestra que la cuantizacion agresiva por debajo de 3 bpw puede superar al BF16 en perplejidad sobre validacion ciega (2,8633 frente a 2,8962) cuando se acompana de destilacion, y porque incluye un runtime propio (wv_runtime) con decodificacion especulativa que triplica el throughput en modo greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con 48 capas GDN/QSA y atencion mHC de 4 flujos |
| Parametros totales | 180 000 millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa max-seq 8192; se han probado prellenos de hasta 32K) |
| Tipos de cuantizacion | 2,94 bpw con precision mixta: VQ-4096 4D, VQ8 4 cosets, SVD Top-24, PQ-1 en BF16 para lm_head, Q4_0 para N-Gram PLE |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (runtime propietario wv_runtime) |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido de 180 000 millones de parametros con 48 capas que combinan mecanismos GDN y QSA, 512 expertos enrutados mas uno compartido y atencion multi-cabecera en 4 flujos (mHC). La version cuantizada no reentrena el modelo desde cero: parte de los pesos BF16 puros y aplica un pipeline de compresion por etapas. Los expertos con mayor frecuencia de activacion se codifican con cuantizacion vectorial VQ-4096 en 4 dimensiones; los expertos frios usan VQ8 de 4 cosets; las ocho primeras capas mantienen al menos 3,00 bpw; se aplica una descomposicion SVD de rango Top-24; y el lm_head se conserva en BF16 puro con cuantizacion PQ-1.

Sobre esa base PTQ se ejecuta una epoca de co-destilacion global E2E de 524 000 tokens contra el profesor BF16, sin anadir overhead de almacenamiento. El autor reporta que esta etapa reduce la KLD ciega de 0,121953 a 0,116815 (-4,21 %) y lleva la perplejidad por debajo del BF16 de referencia (2,8633 frente a 2,8962). El paquete incluye ademas un drafter especulativo DFlash2 autocontenido y un componente N-Gram PLE en Q4_0 de 28,80 GB.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas no especificados en la model card.
- Razonamiento y matematicas: el autor reporta agreement Top-1 del 94,94 % en el conjunto SelfGen_MathCode frente al BF16.
- Generacion de codigo y JSON: se incluyen pruebas de throughput especifico para prompts de codigo y JSON.
- Decodificacion especulativa integrada mediante DFlash2, con paridad greedy verificada en 96 de 96 pasos.
- Recuperacion en contexto largo: prueba needle-in-a-haystack superada 3 de 3 a 16,7K tokens.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un MoE de 180B en una sola GPU Blackwell de 96 GB: el modelo ocupa 53,78 GiB residentes en VRAM durante la decodificacion, lo que permite servir el modelo completo en una RTX PRO 6000 sin paralelismo de tensor.
- Generacion de codigo en produccion con baja latencia: con decodificacion especulativa DFlash2 alcanza 260,4 tok/s en prompts de codigo, adecuado para autocompletado en IDE o pipelines de CI/CD que necesiten respuestas rapidas.
- Razonamiento matematico interactivo: los 429,6 tok/s en prompts de matematicas permiten sesiones de resolucion de problemas paso a paso con tiempos de respuesta de un segundo para respuestas de varios cientos de tokens.
- Generacion de JSON estructurado para APIs: los 352,2 tok/s en modo JSON lo hacen viable para extraccion de datos y formateo de respuestas en servicios backend.
- Analisis de documentos largos: la recuperacion needle-in-a-haystack a 16,7K tokens y los prellenos de 6 601 tok/s a esa longitud permiten procesar contratos o informes extensos en una sola pasada.
- Servicio por lotes de alto rendimiento: el bucle especulativo en C++ alcanza 967,45 tok/s agregados con B=16, apropiado para procesamiento offline de grandes volumenes de texto.
- Despliegue en hardware consumer de gama alta: la simulacion en RTX 5090 de 32 GiB con DMA hibrido y 86,2 % de acierto reporta 149,7 tok/s en matematicas, lo que abre la puerta a estaciones de trabajo con GPU consumer.

## Benchmarks y rendimiento

Calidad frente a BF16 puro (16 376 tokens ciegos de validacion):

| Metrica | WV-v6.3 2,94 bpw + E2E | WV-v6.3 2,94 bpw PTQ | BF16 |
|---|---:|---:|---:|
| KLD All_Val_16384 | 0,116815 | 0,121953 | 0 |
| PPL All_Val_16384 | 2,8633 | 2,9470 | 2,8962 |
| Top-1 agreement | 91,00 % | 90,70 % | 100 % |
| KLD WT2_2048 | 0,188910 | no disponible | 0 |
| PPL WT2_2048 | 2,1396 | no disponible | 2,1310 |
| KLD External_HeldOut | 0,071088 | no disponible | 0 |
| KLD SelfGen_MathCode | 0,018350 | no disponible | 0 |
| Top-1 SelfGen_MathCode | 94,94 % | no disponible | 100 % |

Throughput medido en RTX PRO 6000 96 GB (sm_120a), runtime v22.9.0:

| Benchmark | Resultado |
|---|---|
| Paridad greedy (96 pasos) | 96/96 PASS |
| Decodificacion B=1 CUDA Graph | 119,23 tok/s (53,78 GiB VRAM) |
| Decodificacion especulativa DFlash2 B=1 | 317,19 tok/s de media (Math 429,6; 512-tok 416,6; JSON 352,2; Code 260,4; Prose 226,6) |
| Bucle especulativo C++ B=16 | 967,45 tok/s agregados (B=8 598,7; B=4 588,1; B=2 477,4) |
| Prelleno TC a 2K / 8K / 16,7K / 32K | 5 706 / 6 991 / 6 601 / 6 930 tok/s |
| Needle recall a 16,7K | 3/3 PASS |
| Simulacion RTX 5090 32 GiB (DMA hibrido, 86,2 % hit) | Math 149,7; Code 122,1; Prose 120,8 tok/s |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia completa: 53,78 GiB residentes en decodificacion; el repo completo ocupa 78,97 GB en disco.
- GPU recomendada: NVIDIA RTX PRO 6000 de 96 GB (sm_120a) es el objetivo verificado.
- Compatibilidad del runtime: soporta sm_86, sm_89 y sm_120a en Linux y Windows.
- GPU consumer: la simulacion en RTX 5090 de 32 GiB con DMA hibrido funciona a 120-150 tok/s, pero requiere el mecanismo de offload descrito por el autor.
- Opciones de despliegue: exclusivamente wv_runtime v1.5.11 o superior, instalable via pip desde Grawnch/wv-runtime-binaries. No hay soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 119,23 tok/s en decodificacion plana B=1 y 317,19 tok/s con especulacion; 967,45 tok/s agregados en B=16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-2.94bpw-Weave | 180B (MoE) | no disponible | 2,94 bpw mixta | Apache 2.0 | wv_runtime |
| Qwen/Qwen3.8-Flash-Next (BF16) | 180B (MoE) | no disponible | BF16 | Apache 2.0 | Generico (vLLM, TGI) |
| Alternativas de 180B MoE en 3 bpw | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible en la informacion proporcionada es contra el modelo base BF16, donde la version cuantizada iguala o mejora la perplejidad (2,8633 frente a 2,8962) con un 72 % menos de peso. No se dispone de datos de otras cuantizaciones comparables del mismo modelo base.

## Limitaciones y advertencias

- Dependencia total del runtime propietario wv_runtime: no es compatible con ecosistemas estandar como llama.cpp, vLLM u Ollama, lo que limita la portabilidad y crea un riesgo de dependencia del mantenedor.
- La model card no especifica la longitud de contexto oficial del modelo base; el ejemplo de despliegue usa max-seq 8192 y las pruebas llegan a 32K, pero no se confirma el limite real.
- No se declaran los idiomas soportados; la evaluacion se ha hecho aparentemente en ingles.
- La cuantizacion a 2,94 bpw, aunque compensada con destilacion, puede degradar tareas especificas no cubiertas por los conjuntos de validacion del autor (KLD de 0,1168 y agreement Top-1 del 91 % implican divergencia respecto al BF16).
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos del modelo base no documentados en la model card.
- El autor no publica resultados en benchmarks academicos estandar, lo que dificulta la comparacion con otros modelos.
- El modelo tiene solo 256 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el runtime wv_runtime tiene su propia licencia no especificada en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Qwen3.8-Flash-Next-2.94bpw-Weave
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Runtime wv_runtime: https://huggingface.co/Grawnch/wv-runtime-binaries
- Requirements del runtime: https://huggingface.co/Grawnch/wv-runtime-binaries/resolve/main/requirements.txt
