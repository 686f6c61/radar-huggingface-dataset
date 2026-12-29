# karwin7664/VX-P6-Uncensored-VTQ-3.7bpw

## Resumen

VX-P6-Uncensored-VTQ-3.7bpw es una build cuantizada en formato GGUF v3 del modelo orcarouter/Qwen3.8-Flash-Next-Uncensored, una variante sin censura del modelo Qwen/Qwen3.8-Flash-Next (arquitectura qwen4exp, 48 capas, 176.943.899.520 parámetros). La cuantización emplea VTQ 1.0 (Volta Tensor-Core Lattice Quantization) sin calibración (zero-imatrix) a 3,82 bits por peso (bpw), ocupando 60,08 GB en shards GPU más 28,80 GB de PLE (embeddings posicionales) residentes en RAM con formato IQ4_NL.

El modelo está desarrollado por karwin7664 y está optimizado específicamente para GPU NVIDIA Volta (sm_70: Tesla V100 y Titan V) mediante el motor de inferencia VoltaXceed, con decodificación especulativa mediante un drafter universal `mtp.vxd` de 1,89 GB y un vocabulario de 64K tokens. Su relevancia radica en ser una de las pocas builds que permiten ejecutar un MoE de ~177B parámetros en hardware Volta de segunda mano con Tensor Cores (V100), un perfil de hardware accesible frente a las alternativas Hopper/Blackwell.

Incluye además compatibilidad con otros motores del ecosistema Xceed (CUDAXceed como hub principal y forks para Turing, Ampere, Ada, Hopper y Blackwell), cubriendo toda la gama de GPU NVIDIA desde sm_61 hasta sm_121a.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4exp, 48 capas) |
| Parametros totales | 176.943.899.520 (~177B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ_T3P5 (3,82 bpw) en pesos MoE; Q8_0 en proyecciones densas; BF16 en router; IQ4_NL en PLE |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-license-1.0 (licencia "other" en el Hub) |
| Formato de pesos | GGUF v3 (tipos nativos VTQ_T2..VTQ_T5, IDs 64..69) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura Mixture-of-Experts (MoE) denominada qwen4exp con 48 capas y aproximadamente 177B parámetros totales. La build VX-P6 aplica una receta de cuantización concreta: los expertos MoE enrutados (gate, up y down) usan VTQ_T3P5 con SQNR medido de 18,93 dB (gate/up) y 18,93 dB (down), las proyecciones densas se mantienen en Q8_0 sin pérdida, y el router permanece en BF16. La capa PLE (embeddings) se almacena en RAM con IQ4_NL en 28,80 GB.

La innovación técnica principal es la arquitectura Direct-HMMA para Volta sm_70: los bloques GGUF de 128 elementos (layer 1) se reorganizan en tiempo de carga mediante memcpy O(1) en super-tiles `mma.sync.aligned.m8n8k4` de dimensión [M=8 × K=128]. Esto elimina el staging en memoria compartida (0 B de SMEM), las barreras de warp, la multiplicación 32-bit IMUL y los planos residuales xsum, con un plano residual central exacto de 0,0f. La cuantización es sin calibración (zero-imatrix). No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

Incluye un drafter especulativo universal `mtp.vxd` de 1,89 GB con vocabulario de 64K tokens y es compatible con drafters auxiliares 4+1 (vx-p6-ko-dmtp y vx-p6-ko-dflash2-gen3).

## Capacidades

- Generación de texto conversacional (pipeline_tag: text-generation, tag conversational).
- Razonamiento y generación de código con modelo base Qwen3.8-Flash-Next (heredadas del modelo base; no se detallan en la model card).
- Decodificación especulativa mediante Multi-Token Prediction (MTP) con drafter `mtp.vxd`.
- Ejecución nativa en Tensor Cores Volta sm_70 vía instrucciones HMMA (`mma.sync.aligned.m8n8k4`).
- Multilingüe en inglés, coreano y chino.
- Variante "uncensored" (sin las restricciones de alineamiento del modelo base original).
- Compatibilidad con endpoints y ecosistema de motores Xceed (CUDAXceed, VoltaXceed y forks Turing/Ampere/Ada/Hopper/Blackwell).

## Casos de uso

- Inferencia en hardware Volta de segunda mano: desplegar un MoE de 177B en 4-5× Tesla V100-16GB o 3× V100-32GB, aprovechando Tensor Cores nativos sm_70 con el motor VoltaXceed.
- Generación de texto sin filtros de censura: aplicaciones legales, creativas o de investigación donde se requiera un modelo sin las restricciones del alineamiento estándar.
- Experimentación con decodificación especulativa: validar y comparar el drafter universal `mtp.vxd` o drafters auxiliares 4+1 en flujos de generación de bajo coste.
- Investigación sobre cuantización de MoE: estudiar implicaciones de VTQ 1.0 sin calibración, Q8_0 denso y PLE IQ4_NL en RAM sobre calidad de salida.
- Servicios multilingües en inglés, coreano y chino: atención y generación de contenido para esos tres idiomas.
- Benchmarks de motores portables CUDA: validar la ejecución portable en sm_100a/103a (Blackwell) mediante el tier de ejecución portable de CUDAXceed.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de calidad de cuantización (SQNR de 18,93 dB en gate/up y down de los expertos MoE), no resultados de tareas estándar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada: 60,08 GB de core GPU shards a 3,82 bpw más 28,80 GB de PLE en RAM del host.
- Hardware objetivo: 64-80 GB totales; 4-5× V100-16GB o 3× V100-32GB.
- GPU recomendadas (nativo): Tesla V100 y Titan V (sm_70) mediante VoltaXceed.
- GPU compatibles: Turing (Quadro RTX 6000/8000, 2080 Ti, T4) con TuringXceed; Ampere (A100, CMP 170HX, RTX 30) con AmpereXceed; Ada (RTX 40, L40S, RTX 6000 Ada) con AdaXceed; Hopper (H100 SXM5/PCIe/NVL, H200, GH200) con HopperXceed; Blackwell (B200, B300 Ultra, RTX PRO 6000, RTX 50, DGX Spark) con BlackwellXceed (sm_120a/121a nativo; sm_100a/103a portable).
- No cabe en una GPU de consumo individual (requiere 60+ GB en GPU más 28,8 GB de RAM host); en consumer solo es viable si se reparte entre varias GPU o se añade memoria compartida.
- Opciones de despliegue: VoltaXceed (nativo), CUDAXceed (hub unificado); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, y los tipos de tensor VTQ_T2..VTQ_T5 (IDs 64..69) son decodificados de forma nativa solo por VoltaXceed.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| VX-P6-Uncensored-VTQ-3.7bpw | ~177B | no disponible | VTQ 1.0 3,82 bpw + Q8_0 + IQ4_NL PLE | qwen-community-license-1.0 | Volta sm_70 (V100/Titan V) |
| Qwen/Qwen3.8-Flash-Next (base) | ~177B | no disponible | pesos completos (no cuantizados) | qwen-community-license-1.0 | GPU Hopper/Blackwell o multi-GPU de mayor VRAM |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | ~177B | no disponible | no disponible | no disponible | no disponible |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | ~177B | no disponible | GGUF estándar | no disponible | GPU/dGPU variada según cuantización |

## Limitaciones y advertencias

- Sesgos y alucinaciones: la variante "uncensored" elimina restricciones de alineamiento, lo que incrementa el riesgo de contenido inapropiado y de alucinación sin filtros; no se han publicado evaluaciones de sesgo.
- Riesgo de alucinación propio de MoE cuantizado a 3,82 bpw en expertos y PLE a IQ4_NL en RAM; la calidad de las salidas puede estar afectada frente a pesos completos.
- Idiomas limitados a inglés, coreano y chino; no se incluye español en los idiomas soportados oficialmente.
- Licencia qwen-community-license-1.0 ("other" en el Hub): conviene revisar los términos antes de cualquier uso comercial, dado que es una licencia comunitaria con condiciones.
- Restricción de motor: requiere VoltaXceed/CUDAXceed y tipos de tensor GGUF nativos VTQ (IDs 64..69), no estándar; no se declara compatibilidad con llama.cpp, Ollama, vLLM o TGI, lo que limita la portabilidad a otros runtimes.
- Requiere memoria host adicional (28,80 GB de PLE en RAM) además de los 60,08 GB en GPU.
- Repositorio de 90,8 GB: el almacenamiento local y el ancho de banda de descarga son requisitos de infraestructura.
- Longitud de contexto no publicada: no se puede asumir soporte de ventanas largas sin verificación.
- La cuantización es zero-imatrix (sin calibración); no se proporcionan análisis de degradación por tarea.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-3.7bpw
- Modelo base Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante uncensored de orcarouter: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Cuantización GGUF de mradermacher: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Drafter auxiliar vx-p6-ko-dmtp: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar vx-p6-ko-dflash2-gen3: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Forks por arquitectura: https://github.com/wjsghk7664/VoltaXceed, https://github.com/wjsghk7664/TuringXceed, https://github.com/wjsghk7664/AmpereXceed, https://github.com/wjsghk7664/AdaXceed, https://github.com/wjsghk7664/HopperXceed, https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantización VTQ: https://github.com/wjsghk7664/VTQ
- Simulador GPU interactivo: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Licencia Qwen Community: archivo LICENSE incluido en el repositorio del modelo
