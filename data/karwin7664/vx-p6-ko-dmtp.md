# karwin7664/vx-p6-ko-dmtp

## Resumen

vx-p6-ko-dmtp es un modelo borrador (drafter) de decodificacion especulativa desarrollado por karwin7664 dentro del ecosistema CUDAXceed/VoltaXceed. Su funcion no es generar texto final, sino predecir en paralelo los tokens T2..T7 de una secuencia para que un modelo objetivo grande los verifique, acelerando la inferencia. Esta disenado especificamente para el modelo objetivo Qwen3.8-Flash-Next (etiquetado qwen4exp) y para ejecutarse en GPUs Volta, en particular la Tesla V100.

El modelo implementa el metodo DMTP (Diffusion-MTP, del proyecto DFlash2): en vez de redactar a ciegas desde un ancla, VoltaXceed ejecuta primero la cabeza MTP nativa de una capa (mtp.vxd) para predecir T1 y transmite su estado oculto post-norm (h_MTP) de forma asincrona a la GPU auxiliar. El drafter fusiona T1 y h_MTP en un prefijo condicionado y predice T2..T7 simultaneamente en una unica pasada bidireccional de 5 capas.

Con 616.177.920 parametros de pesos completos y 1,2 GB de repositorio, esta especializado en coreano, ingles, codigo y salidas estructuradas. Su relevancia actual radica en que habilita aceleraciones de 3,05x sobre inferencia sin MTP en configuraciones multi-V100 (6x Tesla V100-SXM2-16GB con NVLink) y una mejora de 4,46x en TTFT de 12K por el prefill S4 con captura de taps.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DMTP (Diffusion-MTP), drafter de 5 capas bidireccionales con conditioned prefix; usa taps de las capas 5, 15, 25, 35 y 45 del modelo objetivo |
| Parametros totales | 616.177.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo objetivo Qwen3.8-Flash-Next; benchmarks hasta 12K tomados del contexto del objetivo) |
| Tipos de cuantizacion | no disponible (pesos en BF16); el autor menciona ejecucion con Q8 GEMV fusionado en Volta |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | qwen-community-1.0 (campo license: other) |
| Formato de pesos | safetensors (84 tensores BF16, 1,20 GB) |

Otros parametros relevantes: block_size = 8; target_layer_ids = [5, 15, 25, 35, 45]; selector de candidatos en 2 etapas 248K-to-top-16.

## Arquitectura y entrenamiento

El modelo es un drafter especializado condicionado por la prediccion inicial T1 del modelo objetivo. En VoltaXceed se ejecuta la cabeza MTP nativa de 1 capa (mtp.vxd), que produce T1 y transmite h_MTP a la GPU auxiliar mediante VX_DMTP_P2P. El drafter aplica mtp_prefix_conditioner (norm1, norm2 y linear_fc con GEMV Q8 fusionado con residuo, M=1 en Volta) a [T1_embedding, h_MTP] y, con una pasada bidireccional de 5 capas que consume los taps de las capas 5/15/25/35/45 del objetivo, predice T2..T7 de una vez. Un CandidateSelector de dos etapas (248K candidatos a top-16) elige la continuacion.

La integracion con prefill usa VX_DFLASH2_S4_PREFILL=1 para capturar los taps durante el prefill troceado S4, lo que reduce el TTFT de 12K de 26,25 s a 5,89 s (4,46x). El sistema admite concurrencia con lotes GPU multi-slot (N = 1..8) y hace fallback sin coste a MTP nativo cuando N >= 4 (VX_DMTP_BATCH_MIN_CAP=4), manteniendo 0 discrepancias gracias a verificacion exacta contra el modelo objetivo. La model card describe el modelo como "custom-distilled"; no se detallan el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO.

## Capacidades

- Borrador especulativo paralelo T2..T7 condicionado por T1 y h_MTP para acelerar la decodificacion del modelo objetivo Qwen3.8-Flash-Next.
- Especializacion en coreano, ingles, codigo y salidas estructuradas.
- Integracion con prefill S4 con captura de taps (L5/15/25/35/45) para reducir TTFT en contextos largos.
- Concurrencia multi-slot (N = 1..8) y fallback automatico a MTP nativo en alta concurrencia sin penalizacion.
- Verificacion exacta de candidatos contra el objetivo (0 discrepancias reportadas entre configuraciones).
- No es un modelo generativo autonomo: no dispone de tool calling, agentes ni capacidades multimodales propias; su salida solo es valida verificada por el modelo objetivo.

## Casos de uso

- Aceleracion de servidores de inferencia sobre V100: desplegar vx-p6-ko-dmtp junto a Qwen3.8-Flash-Next en granjas de Tesla V100-SXM2-16GB para obtener ~299 tok/s por peticion frente a 98 tok/s sin MTP en el benchmark del autor.
- Atencion al cliente en coreano e ingles: el drafter preserva el rendimiento en coreano (268,62 tok/s en KO) y en ingles (343,56 tok/s), util en chatbots multi-turno servidos desde hardware Volta existente.
- Generacion de codigo y salidas estructuradas: al estar entrenado para codigo y structured output, acelera pipelines que generan JSON o codigo donde la aceptacion de borradores suele ser alta.
- Reduccion de TTFT en prompts largos: con VX_DFLASH2_S4_PREFILL, contextos de hasta 12K ven el TTFT reducirse de 26,25 s a 5,89 s, adecuado para resumen y QA sobre documentos.
- Servicio multi-usuario por lotes: con N=2 mejora un 7,2% sobre MTP nativo (398,57 tok/s en modo Strict) y con N>=4 conmuta sin coste a MTP nativo, adecuado para colas de peticiones mixtas.
- Inferencia de bajo presupuesto en arquitecturas antiguas: al soportar sm_70 (V100/Titan V) mediante VoltaXceed, permite aprovechar GPUs de segunda mano en entornos de investigacion.

## Benchmarks y rendimiento

Resultados verificados por el autor en 6x Tesla V100-SXM2-16GB (4x NVLink 2.0 TP+EP + 1x PIX auxiliar, HBM a 1.053 MHz, NL3-CNY256), peticion unica #120, 12 prompts con EOS natural, Relax 0,30, chain7c0.5, S1 sin MTP = 98,03 tok/s:

| Configuracion | Global (tok/s) | vs No-MTP | Tau media (tok/win) | Media EN | Media KO |
|---|---:|---:|---:|---:|---:|
| MTP nativo solo (4x NV2) | 285,56 | 2,91x | 3,832 | 311,27 | 268,07 |
| 4+1 DFlash2 Gen3 (B=16) | 301,09 | 3,07x | 4,116 | 334,17 | 276,65 |
| 4+1 vx-p6-ko-dmtp (B=8) | 299,32 | 3,05x | 4,294 | 343,56 | 268,62 |

Prefill S4 en contexto largo (512..12K): media Relax de 222,07 tok/s; 512 a 339,2 tok/s; 12K con TTFT de 5,89 s y decodificacion de 226,0 tok/s; S1 == S2 con 0 discrepancias.

Concurrencia (Relax 0,30 / Strict): N=1 299,32 / 268,95 tok/s; N=2 410,88 / 398,57 tok/s (+7,2% frente a MTP nativo 377,52). No se publican resultados de MMLU, HumanEval, GSM8K u otros benchmarks academicos; no aplican a un drafter.

## Requisitos de hardware

- VRAM: el drafter ocupa 1,20 GB en BF16 (84 tensores). En la configuracion del autor se ejecuta en una GPU auxiliar PIX dedicada junto a 4 GPUs V100 en TP+EP para el objetivo, por lo que la VRAM total depende del modelo objetivo Qwen3.8-Flash-Next.
- GPUs recomendadas: familia Volta es el objetivo principal (Tesla V100-SXM2-16GB, V100, Titan V, sm_70) con VoltaXceed v0.1.7+. El ecosistema CUDAXceed cubre sm_61..sm_121a con forks para Turing (T4, 2080 Ti), Ampere (A100, RTX 30), Ada (RTX 40, L40S, RTX 6000 Ada) y Blackwell (B200, RTX 50, DGX Spark), aunque el modelo esta calibrado para Volta.
- Consumer GPU: una V100 de 16 GB es el caso de referencia; el drafter en si cabe en cualquier GPU con >1,2 GB libres, pero el limite practico lo pone el modelo objetivo.
- Despliegue: requiere VoltaXceed (fork de vLLM) o CUDAXceed; no se indica soporte para llama.cpp, Ollama o TGI.
- Rendimiento: hasta 299,32 tok/s (N=1) y 410,88 tok/s (N=2) en la configuracion multi-V100 descrita.

## Comparativa con modelos similares

| Criterio | vx-p6-ko-dmtp | DFlash2 Gen3 | MTP nativo (Qwen3.8-Flash-Next) |
|---|---|---|---|
| Tipo | Drafter DMTP 5 capas | Drafter Gen3 (B=16) | Cabeza MTP de 1 capa |
| Parametros | 616.177.920 | no disponible | no disponible |
| Contexto | segun objetivo (benchmarks 12K) | segun objetivo | segun objetivo |
| Tok/s N=1 (Relax) | 299,32 (3,05x) | 301,09 (3,07x) | 285,56 (2,91x) |
| Tau media | 4,294 | 4,116 | 3,832 |
| EN / KO (tok/s) | 343,56 / 268,62 | 334,17 / 276,65 | 311,27 / 268,07 |
| N=2 | 410,88 | no disponible | 377,52 |
| Licencia | qwen-community-1.0 | no disponible | la del modelo base |
| Disponibilidad | Hugging Face | no disponible | integrada en VoltaXceed |

No se dispone de datos de otros drafters alternativos (Medusa, EAGLE) para esta comparativa.

## Limitaciones y advertencias

- No es un modelo autonomo: solo produce borradores T2..T7 que deben verificarse contra Qwen3.8-Flash-Next; fuera de ese objetivo o del stack CUDAXceed/VoltaXceed no es utilizable.
- Repositorio con autor poco conocido, 0 likes y solo 492 descargas; los benchmarks los publica el propio autor y no estan replicados de forma independiente.
- Entrenamiento "custom-distilled" sin documentar datos ni proceso; riesgos de sobrerrepresentacion de dominios concretos no controlables.
- Cubre solo coreano e ingles; no hay informacion sobre otros idiomas.
- Licencia qwen-community-1.0 con campo license: other: es necesario revisar el fichero LICENSE antes de uso comercial, y heredar los terminos del modelo base Qwen3.8-Flash-Next (incluido el derivado de orcarouter/Qwen3.8-Flash-Next-Uncensored).
- El fallback a MTP nativo (N>=4) implica que las ganancias del drafter se pierden en alta concurrencia.
- Los numeros de rendimiento dependen de una configuracion muy especifica (4+1 V100, NVLink 2.0, HBM a 1.053 MHz, NL3-CNY256) y no son extrapolables sin ajustar parametros.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- CUDAXceed (hub principal): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed (fork Volta, requisito recomendado): https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Simulador y configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (@CudaXceed): https://x.com/CudaXceed
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura del base: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
