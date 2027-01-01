# karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-4.2bpw

## Resumen

VX-Qwen4-35B-A3B-KO-VTQ-4.2bpw es una cuantización GGUF v3 del modelo Qwen/Qwen4-35B-A3B realizada con la tecnica VTQ 1.0 (Volta Tensor-Core Lattice Quantization) por el autor karwin7664. Se trata de un modelo de arquitectura MoE (mixture of experts) con 40 capas de tronco, dimension oculta H=2048, 256 expertos enrutados de los cuales 8 estan activos mas 1 experto compartido, y dimension de alimentacion directa d_ff=512. El repo ocupa 32.0 GB y los metadatos del Hub indican 56.376.690.560 parametros totales en los pesos.

El modelo esta optimizado especificamente para GPU NVIDIA Volta (sm_70: Tesla V100 y Titan V) mediante el runtime VoltaXceed, con un nucleo GPU de 20,50 GB mas un fragmento PLE IQ4_NL de 11,52 GB residente en RAM compartida y un borrador MTP oficial embebido (Dec 7) para decodificacion especulativa. La cuantizacion es calibration-free (sin imatrix) y usa la receta VTQ_T4 para expertos MoE enrutados (gate/up y down), proyecciones densas en Q8_0 sin perdida y routers en BF16.

Es relevante porque permite ejecutar un modelo MoE de gran tamano en hardware Volta de 16 GB con decodificacion especulativa nativa, algo poco habitual dado que la mayoria de runtimes modernos (vLLM, llama.cpp estandar) no aprovechan los Tensor Cores de Volta para cuantizaciones de tipo lattice. Los idiomas declarados son coreano, ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer con 40 capas de tronco, 256 expertos enrutados (8 activos + 1 compartido), H=2048, d_ff=512 |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | 8 expertos enrutados + 1 compartido por token (numero exacto de parametros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ 1.0 (VTQ_T4 para expertos MoE, Q8_0 sin perdida para proyecciones densas, BF16 para routers); 4.2 bits por peso (bpw); PLE en IQ4_NL |
| Idiomas soportados | coreano (ko), ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (disposicion de bloques de 128 elementos en disco, swizzle a super-tiles [M=8 x K=128] en carga) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, una arquitectura MoE con 40 capas de tronco, dimension oculta de 2048, 256 expertos enrutados de los que 8 se activan por token mas 1 experto compartido, y d_ff=512. La cuantizacion VTQ 1.0 emplea una disposicion en dos capas: la capa 1 son bloques GGUF de 128 elementos independientes por fila, 100% sliceables entre offload a GPU, pipeline parallelism, tensor parallelism + expert parallelism y configuraciones de VRAM asimetrica; la capa 2 hace swizzle en tiempo de carga mediante memcpy O(1) a super-tiles Quadpair de 8x128 para la instruccion mma.sync.aligned.m8n8k4 de Volta, con 0 B de staging en SMEM, sin __syncwarp, sin multiplicaciones enteras y con residual central exacto 0.0f mediante Direct-HMMA 0x6000.

La receta de cuantizacion es VTQ_T4 (gate/up) mas VTQ_T4 (down) para los expertos MoE enrutados, con SQNR de 21,83 / 21,83 dB, grado Q5_0+ (bloques MoE un 8,3% mas pequenos que Q4_K_M), proyecciones densas en Q8_0 sin perdida (KO-LoRA m=0.15) y routers en BF16. La cuantizacion es calibration-free (zero-imatrix). Incluye un borrador MTP (multi-token prediction) oficial del 7 de diciembre embebido para decodificacion especulativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en la documentacion proporcionada.

## Capacidades

- Generacion de texto conversacional en coreano, ingles y chino.
- Razonamiento y generacion de codigo (heredadas del modelo base Qwen4-35B-A3B; sin datos especificos en la ficha).
- Decodificacion especulativa nativa mediante el borrador MTP oficial embebido (Dec 7).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en Tesla V100 de 16 GB: el modelo esta disenado para ejecutarse en 1x V100-SXM2-16GB con 20,50 GB de nucleo GPU mas 11,52 GB de fragmento PLE en RAM compartida, permitiendo servir un MoE de 35B en hardware Volta de segunda mano.
- Inferencia de baja latencia con decodificacion especulativa: en 2x Tesla V100-SXM2-16GB con TP-2 y DFlash2-B16, la variante VTQ-5.1bpw alcanza hasta 663,5 tok/s sin perdida (entre un 10% y un 31,7% mas rapida que FITQ-5.1bpw), por lo que es adecuada para entornos donde el throughput en V100 es critico.
- Servicio multilingue coreano-ingles-chino: atiende conversaciones en los tres idiomas declarados, util para productos con usuarios en Corea del Sur y China.
- Investigacion sobre cuantizacion lattice y Tensor Cores Volta: sirve como referencia reproducible para evaluar VTQ 1.0 frente a Q4_K_M y FITQ en tareas MoE.
- Integracion en pipelines de inferencia con CUDAXceed / VoltaXceed: el modelo es compatible con el hub unificado y los forks por arquitectura (TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed) mediante ejecucion CUDA nativa o portable.
- Evaluacion de modelos MoE con expertos enrutados en entornos con VRAM asimetrica: la disposicion de bloques de 128 elementos permite offload parcial y pipeline parallelism entre GPUs de distinta capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento proporcionada es la velocidad de decodificacion especulativa en 2x Tesla V100-SXM2-16GB: VTQ-5.1bpw alcanza hasta 663,5 tok/s sin perdida, con mejora del +10% al +31,7% frente a FITQ-5.1bpw. Los SQNR de cuantizacion reportados son 21,83 dB (gate/up) y 21,83 dB (down).

## Requisitos de hardware

- VRAM estimada: 20,50 GB de nucleo GPU para el build VTQ 4.2bpw en Volta, mas 11,52 GB de fragmento PLE IQ4_NL residente en RAM compartida.
- GPU objetivo principal: NVIDIA Volta sm_70 (Tesla V100 y Titan V), con soporte nativo de mma.sync.aligned.m8n8k4.
- GPUs compatibles via forks: Turing (Quadro RTX 6000/8000, 2080 Ti, T4, sm_75), Ampere (A100, CMP 170HX, RTX 30, sm_80/86), Ada Lovelace (RTX 40, L40S, RTX 6000 Ada, sm_89), Hopper (H100 SXM5/PCIe/NVL, H200, GH200, sm_90a), Blackwell (B200, B300 Ultra, RTX PRO 6000, RTX 50, DGX Spark, sm_100a/103a/120a/121a).
- Configuracion empirica reportada: 2x Tesla V100-SXM2-16GB con TP-2 y DFlash2-B16 para la variante VTQ-5.1bpw.
- Opciones de despliegue: CUDAXceed (hub unificado), VoltaXceed (nativo para sm_70), TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed; herramienta de cuantizacion VTQ. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: hasta 663,5 tok/s en 2x V100-SXM2-16GB con decodificacion especulativa (variante VTQ-5.1bpw).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-VTQ-4.2bpw | 56,376,690,560 totales (MoE, 8+1 activos) | no disponible | 663,5 tok/s en 2x V100 (VTQ-5.1bpw, +10% a +31,7% vs FITQ-5.1bpw) | Apache 2.0 | Hugging Face, GGUF v3 |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales (MoE) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| FITQ-5.1bpw (referencia citada) | no disponible | no disponible | hasta un 10-31,7% mas lento que VTQ-5.1bpw en 2x V100 | no disponible | no disponible |
| Q4_K_M (referencia de cuantizacion) | no disponible | no disponible | bloques MoE un 8,3% mas grandes que VTQ_T4 | no disponible | llama.cpp |

## Limitaciones y advertencias

- El modelo esta optimizado para NVIDIA Volta (sm_70); en otras arquitecturas requiere los forks correspondientes (TuringXceed, AmpereXceed, etc.) y el rendimiento puede variar.
- Requiere el ecosistema CUDAXceed/VoltaXceed para aprovechar la disposicion VTQ; no se documenta compatibilidad con vLLM, llama.cpp estandar, Ollama o TGI.
- El fragmento PLE IQ4_NL (11,52 GB) reside en RAM compartida, por lo que el rendimiento depende del ancho de banda entre CPU y GPU.
- La longitud de contexto no esta especificada en la documentacion; no se puede asumir soporte de ventanas largas sin verificar el modelo base.
- Riesgo de alucinacion inherente a modelos generativos de texto; no se documentan tasas de alucinacion.
- Sesgos conocidos: no documentados en la ficha.
- Idiomas soportados limitados a coreano, ingles y chino; el rendimiento en castellano no esta garantizado.
- Licencia Apache 2.0 heredada del modelo base; el uso comercial esta permitido segun la licencia, pero el autor no ofrece garantias adicionales.
- La model card incluye enlaces de afiliado (Vast.ai, RunPod) y material promocional del runtime CUDAXceed; estos enlaces no constituyen una evaluacion independiente.
- No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) publicados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-4.2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed (fork sm_70): https://github.com/wjsghk7664/VoltaXceed
- TuringXceed (fork sm_75): https://github.com/wjsghk7664/TuringXceed
- AmpereXceed (fork sm_80/86): https://github.com/wjsghk7664/AmpereXceed
- AdaXceed (fork sm_89): https://github.com/wjsghk7664/AdaXceed
- HopperXceed (fork sm_90a): https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed (fork sm_100a/103a/120a/121a): https://github.com/wjsghk7664/BlackwellXceed
- VTQ (herramienta de cuantizacion): https://github.com/wjsghk7664/VTQ
- Simulador y configuracion GPU de CUDAXceed: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plataforma de plantillas cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
