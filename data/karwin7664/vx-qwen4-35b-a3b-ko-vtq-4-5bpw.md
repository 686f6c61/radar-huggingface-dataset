# karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-4.5bpw

## Resumen

VX-Qwen4-35B-A3B-KO-VTQ-4.5bpw es una cuantizacion GGUF v3 de tipo VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664 dentro del ecosistema Xceed (CUDAXceed, VoltaXceed y la herramienta VTQ). El objetivo es ejecutar un MoE de 35B parametros nominales en GPUs NVIDIA Volta (sm_70, como la Tesla V100) aprovechando los Tensor Cores mediante un formato de bloques de 128 elementos con un esquema de cuantizacion por capas sin calibracion (zero-imatrix).

La variante KO incorpora una adaptacion para coreano (KO-LoRA m=0.15) y un borrador MTP oficial incrustado (blk.40) para decodificacion especulativa, junto con un vocabulario de borrador de 64K que preserva hangul. Segun la model card, la fuga de tokens extranjeros sin guardia se reduce de 1,9206% a 0,0219% (87,7x) y, con el guardia de idioma de VoltaXceed en modo auto, las fugas CJK llegan a 0/15 sin afectar a peticiones en chino/japones ni a solicitudes estructuradas JSON/GBNF.

Es relevante ahora porque permite desplegar un modelo MoE relativamente grande en hardware Volta, que historicamente ha quedado excluido de los formatos optimizados para Tensor Cores modernos, y porque incluye decodificacion especulativa nativa sin GPU adicional. Segun la model card, en 2x Tesla V100-SXM2-16GB con TP-2 y DFlash2-B16, la version VTQ-5.1bpw alcanza hasta 663,5 tok/s exactos sin perdida, entre un 10% y un 31,7% mas rapido que FITQ-5.1bpw y con 20-25 W menos por tarjeta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4exp), 40 capas de tronco, H = 2048, 256 expertos enrutados / 8 activos + 1 compartido, d_ff = 512 |
| Parametros totales | 56.376.690.560 (metadatos del Hub); denominacion comercial "35B-A3B" |
| Parametros activos | 8 expertos enrutados + 1 compartido (el desglose exacto de parametros activos no esta disponible) |
| Longitud de contexto | no disponible (la model card menciona un vocabulario de borrador de 64K, que no equivale a contexto) |
| Tipos de cuantizacion | VTQ 1.0 (VTQ_T4 para gate/up y VTQ_T5 para down en expertos MoE enrutados), Q8_0 sin perdida en proyecciones densas, BF16 en routers, IQ4_NL en el shard PLE y en expertos del MTP; bloque de 128 elementos con cuantizacion escalar 4.5 bpw |
| Idiomas soportados | coreano (ko), ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (repo de 33,4 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 40 capas, dimension oculta 2048 y 256 expertos enrutados con 8 activos mas 1 experto compartido por token, con d_ff = 512. La cuantizacion VTQ 1.0 aplica un esquema de dos capas: en disco, bloques GGUF independientes de fila de 128 elementos sliceables (compatibles con offload a 1 GPU, pipeline parallelism, TP+EP y repartos asimetricos de VRAM); en carga, un swizzle O(1) con memcpy convierte esos bloques en super-tiles [M=8 x K=128] que encajan con mma.sync.aligned.m8n8k4 de Volta. La model card reporta 0 B de staging en SMEM, 0 __syncwarp, 0 IMUL y un residuo de centro exacto de 0,0f mediante Direct-HMMA 0x6000.

La receta de cuantizacion es sin calibracion (zero-imatrix) y usa VTQ_T4 en gate/up y VTQ_T5 en down de los expertos enrutados, con SQNR de 22,31 dB y 28,36 dB respectivamente (grado equivalente a Q5_K_M), proyecciones densas en Q8_0 sin perdida con KO-LoRA m=0,15 y routers en BF16. Ademas, el repositorio incrusta la capa MTP oficial blk.40 de Qwen/Qwen4-35B-A3B (revision e45bb95 del 7-12-2026) con proyecciones densas Q8_0 y expertos IQ4_NL, lo que permite decodificacion especulativa sin GPUs adicionales. No se detalla en la informacion disponible el numero de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento general, heredados del modelo base (etiqueta conversational en el Hub).
- Soporte multilingue en coreano, ingles y chino, con guardia de idioma opcional en VoltaXceed (--lang-guard auto) para evitar fugas CJK en respuestas en coreano.
- Decodificacion especulativa con MTP embebido (blk.40) y, opcionalmente, con borradores externos como karwin7664/Qwen4-35B-A3B-KO-DMTP-v3.
- Salidas estructuradas mediante JSON/GBNF segun la model card, sin interferencia del guardia de idioma.
- Capacidad de ejecucion en Tensor Cores Volta (sm_70) y en todos los formatos de paralelismo GPU recorridos por CUDAXceed (TP, EP, PP), incluida la offload asimetrica.
- Hardware y software del ecosistema Xceed: motores para sm_61 a sm_121a (Ampere, Ada, Blackwell, Turing, Volta).
- Capacidades de tool calling y agentes: no se documenta explicitamente en la informacion proporcionada.

## Casos de uso

- Despliegue en servidores legacy con Tesla V100: permite ejecutar un MoE de 35B con calidad equivalente a Q5_K_M en GPUs que carecen de soporte de formatos modernos (AWQ/GPTQ optimizados para sm_80+), gracias a los super-tiles m8n8k4.
- Atencion al cliente en coreano con contexto largo: el modelo incluye adaptacion KO-LoRA y guardia de idioma para reducir fugas a chino o japones en conversaciones mixtas, con un reduccion reportada de 87,7x en fuga de tokens extranjeros.
- Generacion de codigo y consultas estructuradas: el soporte GBNF/JSON permite integraciones con pipelines que requieren salidas validables (por ejemplo, llamadas a APIs con esquemas JSON).
- Decodificacion especulativa en produccion: al incluir el MTP oficial en Q8_0/IQ4_NL, se puede obtener un incremento de throughput sin desplegar un segundo modelo borrador; util en entornos de alta concurrencia sobre V100.
- Prototipado e investigacion en modelos MoE: permite estudiar el comportamiento de un MoE de 256 expertos con 8 activos en un entorno controlado y reproducible con una cuantizacion determinista sin calibracion.
- Evaluacion de cuantizacion VTQ frente a alternativas (FITQ, Q5_K_M): el repositorio publica benchmarks comparativos y ofrece un esquema de sustitucion directa para experimentos de calidad/latencia.
- Fine-tuning posterior: al ser Apache 2.0 y usar pesos GGUF, se puede usar como base cuantizada para evaluacion o servir de punto de partida para destilacion, aunque el fine-tuning directo sobre GGUF no es el caso natural.

## Benchmarks y rendimiento

La model card informa de los siguientes datos de rendimiento (no se ofrecen valores tipo MMLU, HumanEval o GSM8K):

| Metric | Value |
|---|---|
| SQNR VTQ_T4 (gate/up) | 22,31 dB |
| SQNR VTQ_T5 (down) | 28,36 dB |
| Throughput reportado en 2x V100-SXM2-16GB, TP-2 + DFlash2-B16, VTQ-5.1bpw | hasta 663,5 tok/s sin perdida |
| Mejora frente a FITQ-5.1bpw | +10% a +31,7% |
| Ahorro energetico por tarjeta | 20-25 W |
| Reduccion de fuga de tokens extranjeros | 87,7x (1,9206% a 0,0219%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: la model card reporta 21,85 GB de "GPU core" en descarga (load) y 11,52 GB en un shard PLE IQ4_NL residente en RAM compartida. Con la cuantizacion VTQ, la mayor parte del modelo (alrededor de 22 GB) debe caber en VRAM o repartirse entre GPUs; el repo completo ocupa 33,4 GB en disco.
- GPU recomendadas: el target principal es NVIDIA Volta sm_70 (Tesla V100, Titan V); tambien Turing sm_75 (T4, RTX 2080 Ti, Quadro RTX), Ampere sm_80/86 (A100, RTX 30), Ada sm_89 (RTX 40, L40S) y Blackwell sm_100a/120a/121a (B200, RTX PRO 6000, RTX 50). En el ecosistema VoltaXceed, la configuracion de referencia son 2x Tesla V100-SXM2-16GB en TP-2.
- Consumer GPU: no es viable en una sola tarjeta consumer de 24 GB o menos en configuracion completa; el shard PLE de 11,52 GB ya consume buena parte del presupuesto. Se requiere una RTX 4090/5090 exige combinacion con RAM del host (offload) o reparto en varias GPUs.
- Opciones de despliegue: CUDAXceed (hub unificado), VoltaXceed (sm_70 nativo), TuringXceed, AmpereXceed, AdaXceed y BlackwellXceed; herramienta VTQ para cuantizacion; endpoints compatibles segun los tags del Hub.
- Latencia y throughput: referencia reportada de hasta 663,5 tok/s en 2x V100-SXM2-16GB con decodificacion especulativa (VTQ-5.1bpw); los valores concretos para esta build de 4,5 bpw no se detallan en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-VTQ-4.5bpw | 56,3B totales (A3B activos) | no disponible | Apache 2.0 | Quantizacion VTQ 4,5 bpw de Qwen4-35B-A3B con adaptacion KO | Hub de Hugging Face y ecosistema CUDAXceed |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales (MoE) | no disponible | Apache 2.0 | Modelo original | Hub de Hugging Face |
| karwin7664/Qwen4-35B-A3B-KO-DMTP-v3 | MoE equivalente | no disponible | no disponible | Borrador opcional para decodificacion especulativa | Hub de Hugging Face |
| FITQ-5.1bpw (formato alternativo) | MoE equivalente | no disponible | no disponible | Cuantizacion alternativa en 5,1 bpw | Referenciado en benchmarks de la model card |

La comparativa con otros modelos de la misma categoria (Llama/Qwen/Dolphin en cuantizacion GGUF) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: al ser una cuantizacion sin calibracion, la calidad final puede diferir del modelo base; la model card reporta SQNR de 22-28 dB, lo que sugiere una degradacion moderada pero no despreciable en rutas sensibles (matematicas, codigo).
- Idiomas: el modelo esta adaptado a coreano (KO-LoRA) y guardia de idioma en VoltaXceed; sin ese guardia o fuera del ecosistema Xceed, la fuga a otros idiomas CJK puede aumentar.
- Calidad de la cuantizacion: el esquema VTQ es especifico de este proyecto; el rendimiento reportado (663,5 tok/s, ahorros de 20-25 W) se refiere a la build VTQ-5.1bpw en 2x V100; no hay datos publicados para esta build de 4,5 bpw en configuraciones distintas.
- Dependencia del ecosistema: para aprovechar los Tensor Cores Volta y el guardia de idioma se requiere CUDAXceed/VoltaXceed; fuera de esos motores el rendimiento puede caer significativamente.
- Licencia Apache 2.0: permite uso comercial, pero el autor del modelo cuantizado no ofrece garantias de calidad ni de soporte; conviene verificar la licencia del modelo base (Qwen4-35B-A3B) por si existiese alguna restriccion adicional no reproducida en la model card.
- Repositorio con 0 likes y ~909 descargas: modelo reciente (creado el 13-12-2026), con validacion comunitaria escasa; no se han publicado evaluaciones independientes en la informacion disponible.
- Ediciones en la model card: la ficha contiene enlaces y avisos de patrocinio, asi como referencias a repositorios externos; no se debe asumir que el codigo externo se distribuye bajo la misma licencia.
- Capacidad de tool calling y uso como agente: no esta documentada explicitamente; conviene validar el comportamiento antes de usarlo en orquestaciones complejas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-4.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed (sm_70): https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta VTQ: https://github.com/wjsghk7664/VTQ
- Simulador y guia de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Borrador opcional DMTP-v3: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
