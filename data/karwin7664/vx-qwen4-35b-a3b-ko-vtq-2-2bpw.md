# karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-2.2bpw

## Resumen

VX-Qwen4-35B-A3B-KO-VTQ-2.2bpw es una cuantizacion GGUF v3 de Qwen/Qwen4-35B-A3B realizada con VTQ 1.0 (Volta Tensor-Core Lattice Quantization), un esquema de cuantizacion vectorial y de retícula sin calibracion (sin imatrix) desarrollado por el autor del repositorio, karwin7664. El modelo base es un transformer MoE de tipo qwen4exp con 40 capas de tronco, dimension oculta H = 2048, 256 expertos enrutados con 8 activos mas 1 experto compartido y d_ff = 512. La cuantizacion reduce el peso a 2,2 bits por peso (bpw) para que pueda ejecutarse en GPU NVIDIA Volta (sm_70, V100 y Titan V) mediante los motores VoltaXceed/CUDAXceed.

El peso total en disco es de 24,0 GB, con un nucleo GPU de 12,45 GB y un fragmento PLE en IQ4_NL de 11,52 GB que reside en RAM compartida, segun la model card. Incluye el drafter MTP oficial del 7 de diciembre para decodificacion especulativa. El modelo esta orientado a texto en coreano, ingles y chino, y su relevancia actual radica en que permite ejecutar un MoE de 56 mil millones de parametros totales en hardware Volta sin Tensor Cores de punto flotante de 8 bits, algo que normalmente queda fuera del alcance de las herramientas de cuantizacion estandar.

La licencia es Apache 2.0, heredada del modelo base, lo que facilita el uso comercial y la redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4exp), 40 capas de tronco, 256 expertos enrutados, 8 activos + 1 compartido, d_ff = 512, H = 2048 |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | Aproximadamente 3B (indicado en el nombre A3B); no se detalla cifra exacta en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ 1.0 (VTQ_T2 en gate/up y down de expertos enrutados, SQNR 10,21 dB); proyecciones densas en Q8_0; routers en BF16; fragmento PLE en IQ4_NL; 2,2 bpw efectivos |
| Idiomas soportados | Coreano (ko), ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (layout de dos capas: bloques de disco de 128 elementos y super-tiles [M=8 x K=128] para mma.sync.aligned.m8n8k4) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 40 capas de tronco, 256 expertos enrutados de los que se activan 8 por token mas un experto compartido, y dimension de alimentacion d_ff = 512 con H = 2048. La cuantizacion VTQ 1.0 se aplica sin calibracion (zero-imatrix): los expertos enrutados usan la receta VTQ_T2 con SQNR de 10,21 dB, las proyecciones densas se mantienen en Q8_0 con una correccion "KO-LoRA m=0.15" y los routers en BF16. El layout de dos capas divide los pesos en bloques de disco independientes de fila de 128 elementos (totalmente particionables para offload en 1 GPU, PP, TP+EP y VRAM asimetrica) que se reordenan en tiempo de carga mediante memcpy O(1) a super-tiles compatibles con las instrucciones mma.sync.aligned.m8n8k4 de Volta, sin staging en SMEM, sin __syncwarp y sin multiplicaciones enteras.

No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si el modelo base utilizo RLHF o DPO. La innovacion tecnica destacable es el esquema de cuantizacion de reticula orientado a los Tensor Cores de Volta, junto con la inclusión del drafter MTP oficial del 7 de diciembre para decodificacion especulativa (DFlash2-B16), que segun la model card alcanza hasta 663,5 tok/s en modo lossless sobre 2x Tesla V100-SXM2-16GB con la receta VTQ-5.1bpw.

## Capacidades

- Generacion de texto conversacional en coreano, ingles y chino.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base Qwen4-35B-A3B; no se detallan evaluaciones especificas).
- Decodificacion especulativa mediante el drafter MTP incluido, con etiquetas think del modelo base si las emplea.
- Ejecucion en GPU NVIDIA Volta (sm_70) y en arquitecturas compatibles Turing, Ampere, Ada, Hopper y Blackwell mediante los forks de CUDAXceed.
- Soporte de particionado TP/EP, pipeline parallelism y offload asimetrico de VRAM.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Inferencia en servidores V100 heredados: el modelo permite desplegar un MoE de 56B totales en Tesla V100-SXM2-16GB mediante VoltaXceed, aprovechando los Tensor Cores de la generacion Volta con el layout de super-tiles VTQ y el offload del fragmento PLE a RAM.
- Asistentes conversacionales en coreano: el modelo esta optimizado para el idioma coreano (tag korean) y puede gestionar dialogos multi-turno con la ventana de contexto del modelo base (no disponible en la informacion).
- Despliegue con decodificacion especulativa en produccion: el drafter MTP integrado permite servir generaciones a mayor throughput en cargas interactivas, aunque las cifras publicadas corresponden a la receta VTQ-5.1bpw y no a la version 2.2bpw.
- Integracion en pipelines con multiples GPUs: el particionado TP+EP y PP del layout de disco de 128 elementos facilita escalar en configuraciones de 2 o mas V100 o en GPUs Ampere/Hopper mediante los forks AmpereXceed y HopperXceed.
- Investigacion sobre cuantizacion de reticula: el repositorio VTQ y el modelo sirven como referencia practica para estudiar cuantizacion sin calibracion a 2,2 bpw en arquitecturas MoE.
- Despliegue en entornos con VRAM asimetrica: la separacion entre nucleo GPU de 12,45 GB y fragmento PLE de 11,52 GB en RAM compartida permite ejecutar el modelo en tarjetas de 16 GB con memoria del sistema como apoyo.
- Evaluacion bilingue ingles-chino en flujos internos: los tres idiomas declarados (ko, en, zh) cubren tareas de traduccion y generacion en esos mercados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona un dato de rendimiento: hasta 663,5 tok/s exact lossless (+10% a +31,7% respecto a FITQ-5.1bpw) en 2x Tesla V100-SXM2-16GB con TP-2 y DFlash2-B16, pero para la receta VTQ-5.1bpw, no para la 2.2bpw.

## Requisitos de hardware

- VRAM estimada para inferencia: nucleo GPU de 12,45 GB segun la model card; el fragmento PLE IQ4_NL de 11,52 GB reside en RAM compartida. Repo completo de 24,0 GB en disco.
- GPU objetivo principal: NVIDIA Volta (Tesla V100, Titan V, sm_70) con VoltaXceed.
- GPUs compatibles: Turing (T4, 2080 Ti, Quadro RTX 6000/8000), Ampere (A100, RTX 30), Ada (RTX 40, L40S), Hopper (H100, H200, GH200) y Blackwell (B200, RTX 50) mediante los forks correspondientes de CUDAXceed.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o superiores (por ejemplo RTX 2080 Ti o RTX 4060 Ti 16GB) siempre que se disponga del fragmento PLE en RAM del sistema; no se especifican requisitos minimos de RAM.
- Opciones de despliegue: CUDAXceed (hub unificado, sm_61 a sm_121a), VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed; plantillas de despliegue en Vast.ai y RunPod. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible para la version 2.2bpw; la cifra de 663,5 tok/s corresponde a VTQ-5.1bpw en 2x V100-SXM2-16GB con TP-2 y decodificacion especulativa DFlash2-B16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-VTQ-2.2bpw | 56,4B totales (A3B activos) | no disponible | VTQ 1.0, 2,2 bpw | Apache 2.0 | NVIDIA Volta sm_70 y posteriores |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales (A3B activos) | no disponible | pesos completos | Apache 2.0 | GPU de datacenter modernas |
| VX-Qwen4-35B-A3B KO VTQ-5.1bpw | 56,4B totales (A3B activos) | no disponible | VTQ 1.0, 5,1 bpw | Apache 2.0 | NVIDIA Volta sm_70 |

No se dispone de datos de rendimiento comparado con otras cuantizaciones del modelo base (Q2_K, IQ4_NL, FITQ) mas alla de la referencia de que el footprint MoE es un 19,0% menor que Q2_K y que FITQ-5.1bpw es entre un 10% y un 31,7% mas lento que VTQ-5.1bpw en 2x V100.

## Limitaciones y advertencias

- La cuantizacion a 2,2 bpw implica una perdida de calidad frente a los pesos completos; aunque la model card reporta SQNR de 10,21 dB en expertos enrutados, no hay evaluaciones de calidad (perplejidad, benchmarks de tareas) para verificar el impacto real.
- El modelo esta disenado especificamente para Volta (sm_70) con VoltaXceed; en otras arquitecturas requiere los forks compatibles de CUDAXceed, por lo que no funciona con runtimes estandar como llama.cpp, vLLM o Ollama segun la informacion disponible.
- El fragmento PLE de 11,52 GB debe residir en RAM compartida; no se especifican requisitos minimos de memoria del sistema, lo que es un caveat para planificar el despliegue.
- Herramientas, agentes y function calling no estan documentados; no asumir su soporte.
- Idiomas soportados limitados a coreano, ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; se hereda el comportamiento del modelo base, sin documentacion especifica.
- La cuantizacion es sin calibracion (zero-imatrix), lo que puede degradar capas sensibles de forma no caracterizada.
- Licencia Apache 2.0 permite uso comercial; revisar las condiciones del modelo base Qwen4-35B-A3B y de los repositorios de CUDAXceed y VTQ por si existieran restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-2.2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed (sm_70): https://github.com/wjsghk7664/VoltaXceed
- TuringXceed (sm_75): https://github.com/wjsghk7664/TuringXceed
- AmpereXceed (sm_80/86): https://github.com/wjsghk7664/AmpereXceed
- AdaXceed (sm_89): https://github.com/wjsghk7664/AdaXceed
- HopperXceed (sm_90a): https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed (sm_100a/103a/120a/121a): https://github.com/wjsghk7664/BlackwellXceed
- Herramienta VTQ (cuantizador): https://github.com/wjsghk7664/VTQ
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla de nube y gate de hardware: https://github.com/wjsghk7664/cudaxceed-cloud
- X (Twitter): https://x.com/CudaXceed
- Sponsorship: https://github.com/sponsors/wjsghk7664
