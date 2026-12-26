# karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-3.4bpw

## Resumen

VX-Qwen4-35B-A3B-KO-VTQ-3.4bpw es una cuantizacion GGUF v3 en formato VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664. El objetivo es permitir la ejecucion del modelo en GPU NVIDIA Volta (Tesla V100 y Titan V, sm_70) con un peso de 3.4 bits por parametro en los expertos MoE, un tamano de repositorio de 28,7 GB y 56.376.690.560 parametros totales segun los metadatos del Hub.

La cuantizacion es "calibration-free" (sin imatrix), emplea bloques GGUF de 128 elementos y un diseno de dos capas que permite rebanar el modelo entre varias GPU o repartir pesos en RAM. Incluye ademas una adaptacion al coreano mediante LoRA (factor m=0,15) en las proyecciones densas, un drafter MTP oficial embebido de la actualizacion del 7 de diciembre de 2026 de Qwen4-35B-A3B, y un vocabulario de borrador de 64K que preserva Hangul.

Su relevancia radica en que demuestra que un MoE de 35B (A3B) puede ejecutarse en hardware Volta con decodificacion especulativa y con una fuga reducida de tokens de otros idiomas, a costa de depender de un ecosistema de motores de inferencia propio (CUDAXceed y sus forks por arquitectura) en lugar de los motores convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base: Qwen/Qwen4-35B-A3B; 40 capas de tronco, H=2048, d_ff=512, 256 expertos enrutados, 8 activos + 1 compartido) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre comercial indica 35B con A3B activos |
| Parametros activos | 3B (segun la nomenclatura A3B del nombre del modelo); desglose no disponible |
| Longitud de contexto | No disponible (la model card no indica ventana de contexto; si menciona un vocabulario de borrador de 64K) |
| Tipos de cuantizacion | VTQ 1.0 (VTQ_T3 en gate/up, VTQ_T3P5 en down de expertos enrutados), Q8_0 en proyecciones densas, IQ4_NL en el shard PLE y expertos del MTP, BF16 en routers; 3.4 bits por parametro en el nombre |
| Idiomas soportados | Coreano (ko), ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (safetensors del modelo base no incluido en este repo) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas de tronco, dimension oculta H=2048, 256 expertos enrutados de los cuales se activan 8 mas 1 experto compartido, y dimension de feed-forward d_ff=512. Sobre esta base, el autor aplica una cuantizacion VTQ 1.0 con esquema VTQ_T3 para gate y up de los expertos enrutados y VTQ_T3P5 para down, con unos valores de SQNR declarados de 16,17 y 18,92 dB (superiores, segun la card, a Q3_K_M y Q4_0). Las proyecciones densas permanecen en Q8_0 (sin perdida adicional declarada) y los routers en BF16.

La innovacion tecnica principal es el diseno de layout en dos capas: los bloques en disco GGUF son independientes de fila, de 128 elementos (capa 1), lo que permite distribuirlos entre GPU, pipeline parallelism (PP) y tensor+expert parallelism (TP+EP) con VRAM asimetrica; al cargar, se reordenan en O(1) mediante memcpy a super-tiles de la instruccion mma.sync.aligned.m8n8k4 (Quadpair, forma [M=8 x K=128]) de Volta (capa 2), sin staging en memoria compartida (0 B SMEM), sin __syncwarp y sin IMUL, con residuo central exacto 0.0f en HMMA directo.

En cuanto a adaptacion, la card indica un ajuste LoRA coreano (m=0,15) integrado en las proyecciones densas Q8_0 que reduce la probabilidad de fuga de tokens extranjeros no vigilados en 87,7 veces (de 1,9206 % a 0,0219 %). Incluye el drafter MTP oficial de blk.40 de la actualizacion de Qwen/Qwen4-35B-A3B del 7 de diciembre de 2026, cuantizado en Q8_0 (denso) e IQ4_NL (expertos). No se detalla el numero de tokens ni la composicion del dataset de entrenamiento del modelo base ni del ajuste LoRA.

## Capacidades

- Generacion de texto conversacional multiturno en coreano, ingles y chino.
- Razonamiento y generacion de codigo, heredados del modelo base Qwen4-35B-A3B (sin detalle de capacidades especiales en la card).
- Decodificacion especulativa mediante un drafter MTP embebido (capa blk.40) y soporte opcional de drafters auxiliares como Qwen4-35B-A3B-KO-DMTP-v3 o DFlash2-B16.
- Modo de borrador con vocabulario de 64K que preserva Hangul (qwen4_ko_vocab64k_ids.txt).
- Proteccion de idioma mediante la opcion --lang-guard auto de VoltaXceed: segun la card, se alcanza 0/15 fugas CJK mientras se dejan pasar sin tocar prompts en chino/japones y solicitudes estructuradas JSON/GBNF.
- Ejecucion compatible con endpoints (tag endpoints_compatible) y con motores de la familia CUDAXceed por arquitectura (Volta, Turing, Ampere, Ada, Blackwell).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Servicio de chat en coreano sobre GPU Volta existentes: el modelo puede desplegarse en Tesla V100 (su objetivo nativo) usando VoltaXceed con un nucleo de 17,15 GB en GPU y un shard PLE IQ4_NL de 11,52 GB en RAM, aprovechando el ajuste LoRA coreano y el lang-guard para reducir mezcla de idiomas en respuestas.
- Generacion de codigo y asistencia de programacion en entornos con V100: el tag endpoints_compatible permite exponerlo tras una API compatible con OpenAI; la decodificacion especulativa MTP acelera la generacion de codigo en pipelines interactivos.
- Traduccion y gestion de contenidos trilingues (coreano, chino, ingles): el lang-guard permite fijar el idioma de salida sin bloquear peticiones en otros idiomas de la lista.
- Inferencia distribuida en varios nodos o varias GPU: el layout de bloques de 128 elementos es rebanable (PP, TP+EP y VRAM asimetrica), lo que permite repartir el modelo entre dos V100 de 16 GB o combinar GPU y RAM del host.
- Prototipos de agentes con salida estructurada: la card confirma el paso intacto de peticiones JSON/GBNF, util para llamadas a herramientas y formatos estrictos en produccion.
- Evaluacion de cuantizacion y de motores: el repo sirve como referencia para medir la perdida de calidad de VTQ 1.0 frente a Q3_K_M/Q4_0 y para comparar el rendimiento de CUDAXceed frente a otros motores en tarjetas Volta.
- Reproduccion de investigacion en hardware legado: permite experimentar con un MoE de ~35B (3B activos) en GPUs sm_70 sin adquirir hardware Ampere o superior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La card si aporta mediciones de inferencia: en 2x Tesla V100-SXM2-16GB con TP-2 y DFlash2-B16, una variante VTQ-5.1bpw alcanza hasta 663,5 tok/s en modo exacto sin perdida, entre un 10 % y un 31,7 % mas rapida que FITQ-5.1bpw, con un consumo 20-25 W menor por tarjeta. Estas cifras corresponden a 5.1 bpw y a esa configuracion concreta, no al archivo de 3.4 bpw en solitario.

| Metrica | Valor |
|---|---|
| Calidad (MMLU, HumanEval, GSM8K) | No disponible |
| Throughput (2x V100, VTQ-5.1bpw, TP-2 + DFlash2-B16) | Hasta 663,5 tok/s |
| Comparacion frente a FITQ-5.1bpw | +10 % a +31,7 % |
| Consumo por tarjeta | 20-25 W menos que FITQ-5.1bpw |
| SQNR de expertos (VTQ_T3 / VTQ_T3P5) | 16,17 / 18,92 dB |
| Reduccion de fuga de tokens extranjeros (LoRA coreano) | 87,7x (1,9206 % -> 0,0219 %) |

## Requisitos de hardware

- VRAM estimada: la card indica 17,15 GB de nucleo en GPU mas 11,52 GB de shard PLE IQ4_NL en RAM del host, para el montaje en VoltaXceed. El repositorio completo ocupa 28,7 GB.
- GPU recomendadas: objetivo nativo Tesla V100 y Titan V (sm_70); compatible con Turing (T4, 2080 Ti, Quadro RTX 6000/8000), Ampere (A100, RTX 30), Ada (RTX 40, L40S, RTX 6000 Ada) y Blackwell (B200, RTX PRO 6000, RTX 50, DGX Spark) mediante los forks de CUDAXceed.
- GPU de consumo: si cabe en T4 de 16 GB, 2080 Ti, RTX 30 y RTX 40 con los forks correspondientes y las mismas condiciones de reparto GPU/RAM; en tarjetas con menos de 17 GB dedicados habria que ampliar el offload, aunque no se cuantifica el rendimiento resultante.
- Opciones de despliegue: CUDAXceed (hub unificado, sm_61..sm_121a) y los forks VoltaXceed, TuringXceed, AmpereXceed, AdaXceed y BlackwellXceed; la herramienta VTQ es el cuantizador GGUF v3 de referencia. El tag endpoints_compatible sugiere compatibilidad con endpoints gestionados. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: hasta 663,5 tok/s en 2x V100 con TP-2, DFlash2-B16 y cuantizacion VTQ-5.1bpw (dato de la propia card, no del archivo de 3.4 bpw).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-VTQ-3.4bpw | 56,38B totales (3B activos segun nombre) | No disponible | No disponible (calidad); 663,5 tok/s en VTQ-5.1bpw segun card | Apache 2.0 | GGUF en Hugging Face; motores CUDAXceed |
| Qwen/Qwen4-35B-A3B (base) | 35B (A3B) | No disponible | No disponible | Apache 2.0 (segun este repo) | Pesos originales en Hugging Face |
| Qwen4-35B-A3B-KO-DMTP-v3 | No disponible | No disponible | No disponible | No disponible | Drafter auxiliar en Hugging Face para este mismo ecosistema |
| Alternativas de cuantizacion convencional (Q3_K_M / Q4_0 del mismo base) | Mismas del base | No disponible | SQNR inferior segun la card | Apache 2.0 | Formatos GGUF estandar |

Tabla construida solo con los datos de la card; no hay cifras de calidad publicadas para comparar.

## Limitaciones y advertencias

- No hay datos de calidad (benchmarks de razonamiento, codigo o matematicas) que permitan cuantificar el impacto de la cuantizacion de 3.4 bpw frente al modelo original.
- Dependencia de un ecosistema de inferencia especifico (CUDAXceed y sus forks); no se confirma funcionamiento en vLLM, llama.cpp, Ollama o TGI, lo que complica la integracion en infraestructura estandar.
- El ajuste coreano se ha medido solo con la metrica de fuga de tokens extranjeros; no se detalla su efecto en tareas en ingles o chino ni posibles regresiones.
- Los 87,7x de reduccion de fuga y el 0/15 de fugas CJK dependen de la opcion --lang-guard auto de VoltaXceed: fuera de ese motor, la proteccion idiomatica no se garantiza.
- Riesgo de alucinacion: no se aporta ninguna evaluacion al respecto; es aplicable el riesgo habitual de un modelo Qwen4 cuantizado.
- El rendimiento reportado (663,5 tok/s) corresponde a VTQ-5.1bpw con dos V100 y DFlash2-B16, no al archivo de 3.4 bpw ni a un montaje de una sola tarjeta.
- El nombre comercial indica 35B pero los metadatos del Hub registran 56,38B de parametros totales; hay que verificar la configuracion real antes de dimensionar hardware, porque el impacto en VRAM es significativo.
- Licencia Apache 2.0 aplicada al derivado: el uso comercial es, en principio, permitido, pero debe verificarse con los terminos del modelo base.
- Repositorio con 465 descargas y 0 likes: comunidad pequena, sin validacion independiente; conviene revalidar cifras antes de un despliegue en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-3.4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hub de inferencia CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed (sm_70): https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed (sm_75): https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed (sm_80/86): https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed (sm_89): https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed (sm_100a/120a/121a): https://github.com/wjsghk7664/BlackwellXceed
- Herramienta cuantizadora VTQ: https://github.com/wjsghk7664/VTQ
- Simulador y guia de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X del proyecto: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
- Drafter auxiliar coreano: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
