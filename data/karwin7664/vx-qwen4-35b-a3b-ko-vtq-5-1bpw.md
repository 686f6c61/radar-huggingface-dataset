# karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-5.1bpw

## Resumen

VX-Qwen4-35B-A3B-KO-VTQ-5.1bpw es una cuantizacion GGUF v3 de tipo VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664. El trabajo esta orientado especificamente a GPUs NVIDIA Volta (sm_70, Tesla V100 y Titan V) y se ejecuta mediante el fork VoltaXceed del ecosistema CUDAXceed. La cuantizacion es "calibration-free" (sin imatrix) y emplea un regimen mixto: recetas VTQ_T5 en los expertos MoE enrutados y proyecciones densas Q8_0 sin perdida, con un peso medio declarado de 5,1 bits por peso.

El modelo base es un transformer MoE de 35B parametros totales y 3B activos (40 capas de tronco, H=2048, 256 expertos enrutados con 8 activos y 1 compartido, d_ff=512). La variante anade una adaptacion al coreano (KO-LoRA con m=0.15) integrada en las proyecciones densas y un drafter MTP oficial (blk.40) embebido para decodificacion especulativa. El repositorio ocupa 36,1 GB y admite despliegue con 24,53 GB en GPU mas 11,52 GB en RAM compartida.

Su relevancia radica en que hace viable un MoE de 35B en hardware Volta, historicamente excluido de los stacks de inferencia modernos, con un layout de bloques GGUF de 128 elementos preparado para offload parcial, tensor/pipeline/expert parallelism y VRAM asimetrica. La licencia es Apache 2.0 y los metadatos declaran soporte para coreano, ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (diseno qwen4exp): 40 capas de tronco, H=2048, 256 expertos enrutados (8 activos + 1 compartido), d_ff=512 |
| Parametros totales | 35B en el modelo base (56.376.690.560 segun metadatos del Hub para los pesos completos) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | no disponible en la informacion proporcionada (el vocabulario draft se etiqueta como 64K) |
| Tipos de cuantizacion | VTQ 1.0 (VTQ_T5 para gate/up y down de expertos MoE), Q8_0 en proyecciones densas, BF16 en routers, IQ4_NL en expertos del drafter MTP; media de 5,1 bpw |
| Idiomas soportados | Coreano (ko), ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (bloques en disco de 128 elementos, reordenados a super-tiles [M=8 x K=128] en tiempo de carga) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos: 40 capas de tronco, dimension oculta de 2048, 256 expertos enrutados de los que se activan 8 por token, mas un experto compartido, con d_ff=512. La cuantizacion no se aplica en tiempo de entrenamiento sino como post-procesado sin calibracion: los expertos enrutados usan recetas VTQ_T5 con SQNR declarado de 27,71 dB en gate/up y 27,71 dB en down, un rango que el autor situa entre Q6_K y Q8_0 y que reduce el tamano de los bloques MoE un 39,7% respecto a Q8_0; las proyecciones densas se mantienen en Q8_0 y los routers en BF16.

El diseno clave es un layout de dos capas: los bloques GGUF en disco son independientes por fila y divisibles en segmentos de 128 elementos, lo que permite offload parcial a una sola GPU, pipeline parallelism, tensor+expert parallelism y configuraciones de VRAM asimetrica; al cargar, esos bloques se reorganizan mediante memcpy O(1) en super-tiles Quadpair [M=8 x K=128] adaptados a la instruccion mma.sync.aligned.m8n8k4 de Volta, sin staging en memoria compartida, sin sincronizaciones entre warps y sin multiplicaciones enteras en el camino critico. No se dispone de datos sobre tokens de entrenamiento, composicion del corpus ni fases de RLHF/DPO del modelo base en la informacion proporcionada.

Ademas, la variante integra una adaptacion al coreano (KO-LoRA con m=0.15) en las proyecciones densas que, segun el autor, reduce la probabilidad de fuga de tokens extranjeros de 1,9206% a 0,0219% (factor 87,7x), y embebe la capa MTP oficial blk.40 de Qwen4-35B-A3B (actualizacion oficial de 2026-12-07) para decodificacion especulativa, acompanada de un vocabulario draft de 64K que preserva hangul.

## Capacidades

- Generacion de texto conversacional (pipeline_tag: text-generation, etiqueta conversational).
- Razonamiento en coreano, ingles y chino, con especial atencion a la pureza linguistica en coreano gracias a KO-LoRA y al guard de idioma del motor.
- Decodificacion especulativa mediante capa MTP embebida (blk.40 oficial) y compatibilidad con drafters auxiliares.
- Ejecucion MoE con enrutado por token y experto compartido, apta para paralelismo tensor, pipeline y de expertos.
- Compatibilidad con solicitudes estructuradas JSON/GBNF, que el guard de idioma no altera.
- Compatibilidad con endpoints de inferencia (etiqueta endpoints_compatible).
- No se documentan capacidades de vision, audio, tool calling ni agente en la informacion proporcionada.

## Casos de uso

- Inferencia de un MoE de 35B en Tesla V100: el modelo esta disenado para sm_70 y VoltaXceed, con 24,53 GB de nucleo en GPU y 11,52 GB de shard PLE IQ4_NL en RAM, lo que permite servicio local en hardware Volta cuando los stacks estandar no lo soportan.
- Servicio conversacional en coreano: la adaptacion KO-LoRA y el guard de idioma reducen las fugas de tokens de otros idiomas (de 1,9206% a 0,0219% segun el autor), lo que lo hace adecuado para atencion al usuario en coreano donde se exige texto limpio sin mezcla.
- Despliegue multi-GPU con paralelismo: los bloques GGUF de 128 elementos son divisibles entre GPUs, permitiendo tensor+expert parallelism o pipeline parallelism en configuraciones de 2 o mas V100 con VRAM asimetrica.
- Servicio de baja latencia con decodificacion especulativa: la inclusion de la capa MTP oficial y la compatibilidad con drafters permiten acelerar la generacion; en 2x Tesla V100-SXM2-16GB el autor declara hasta 663,5 tok/s con ganancias del 10% al 31,7% frente a FITQ-5.1bpw.
- Asistentes y aplicaciones que cruzan coreano, ingles y chino: los tres idiomas declarados y la adaptacion coreana permiten aplicaciones multilingues en el eje CJK sin modelos separados.
- Procesamiento con salidas estructuradas: el soporte de JSON/GBNF permite integrar el modelo en extraccion de datos o generacion de campos estructurados, con la ventaja de no ser interceptado por el guard de idioma.
- Entornos con presupuesto de memoria reducido: la cuantizacion de 5,1 bpw reduce los bloques MoE un 39,7% respecto a Q8_0 y mantiene las proyecciones densas en Q8_0, equilibrando tamano y calidad.

## Benchmarks y rendimiento

No se han publicado resultados completos de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento proporcionados son de la cuantizacion y la decodificacion especulativa:

| Metrica | Valor |
|---|---|
| SQNR de expertos MoE (gate/up) | 27,71 dB |
| SQNR de expertos MoE (down) | 27,71 dB |
| Reduccion de bloques MoE frente a Q8_0 | -39,7% |
| Peso medio | 5,1 bpw |
| Velocidad especulativa (2x V100-SXM2, TP-2 + DFlash2-B16) | Hasta 663,5 tok/s |
| Ganancia frente a FITQ-5.1bpw | +10% a +31,7% |
| Ahorro de potencia GPU por tarjeta | 20 a 25 W menos |
| Reduccion de fuga de tokens extranjeros (KO-LoRA) | De 1,9206% a 0,0219% (87,7x) |

## Requisitos de hardware

- Vram estimada: 24,53 GB en GPU para el nucleo mas 11,52 GB de shard PLE IQ4_NL en RAM compartida; el repositorio completo ocupa 36,1 GB en disco. Son cifras del autor para el despliegue de referencia en Volta.
- GPU objetivo: NVIDIA Volta (Tesla V100, Titan V, sm_70). El ecosistema declara compatibilidad nativa o portable con sm_61..sm_121a (Turing, Ampere, Ada y Blackwell) mediante los forks correspondientes.
- Tamanos de tarjeta: el diseno se orienta a V100 de 16 GB, lo que implica repartir entre GPU y RAM o entre varias GPUs; no se especifica si cabe en GPU consumer individual.
- Motores de despliegue: VoltaXceed (objetivo primario en Volta), hub CUDAXceed y forks por arquitectura (TuringXceed, AmpereXceed, AdaXceed, BlackwellXceed). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Aceleracion: decodificacion especulativa via MTP embebido y drafters auxiliares; en 2x V100 se declara hasta 663,5 tok/s con 20-25 W menos por tarjeta frente a FITQ-5.1bpw.
- Latencia: no disponible por separado de los datos de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-VTQ-5.1bpw | 35B totales / 3B activos | no disponible | Hasta 663,5 tok/s en 2x V100 (autor) | Apache 2.0 | GGUF v3; motores CUDAXceed/VoltaXceed |
| FITQ-5.1bpw (variante citada por el autor) | 35B / 3B | no disponible | Referencia mas lenta entre un 10% y un 31,7% que VTQ en 2x V100 | no disponible en la informacion | No disponible |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | no disponible | No disponible | no verificado en la informacion | Pesos del modelo base en Hugging Face |
| karwin7664/Qwen4-35B-A3B-KO-DMTP-v3 (drafter auxiliar) | no disponible | no disponible | Drafter complementario | no disponible | Repositorio en Hugging Face |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos mas alla del riesgo general de los modelos base; el recalibrado KO-LoRA se centra en pureza linguistica, no en sesgos sociales.
- Alucinacion: no se proporcionan evaluaciones especificas; como modelo conversacional de 3B activos, existe riesgo de alucinacion.
- Cobertura de idiomas: solo ko, en y zh; el guard de idioma puede afectar al comportamiento con otros idiomas, aunque no intercepta JSON/GBNF.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repositorio no detalla condiciones adicionales del ecosistema de motores.
- Dependencia de hardware: el rendimiento y las funciones de decodificacion especulativa estan orientados a Volta y a los motores CUDAXceed; fuera de esa combinacion no hay garantias de que se apliquen las optimizaciones de super-tiles y offload.
- Reproducibilidad: la cuantizacion es sin calibracion, por lo que las metricas de calidad dependen de la receta VTQ_T5 y de la version del cuantizador; no hay benchmarks independientes publicados.
- Datos faltantes: no se documentan contexto maximo ni tool calling/agentes, y la validacion de las regiones de VRAM asimetrica depende de la configuracion del motor.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-5.1bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Simulador y configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
- X/Twitter: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Drafter auxiliar: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Forks por arquitectura: https://github.com/wjsghk7664/TuringXceed, https://github.com/wjsghk7664/AmpereXceed, https://github.com/wjsghk7664/AdaXceed, https://github.com/wjsghk7664/BlackwellXceed
