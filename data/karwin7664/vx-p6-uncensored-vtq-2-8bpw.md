# karwin7664/VX-P6-Uncensored-VTQ-2.8bpw

## Resumen

VX-P6-Uncensored-VTQ-2.8bpw es una cuantizacion GGUF v3 del modelo Qwen3.8-Flash-Next en su variante sin censura (orcarouter/Qwen3.8-Flash-Next-Uncensored), publicada por el usuario karwin7664. Utiliza el esquema propietario VTQ 1.0 (Volta Tensor-Core Lattice Quantization), un metodo de cuantizacion vectorial sin calibracion (zero-imatrix) disenado especificamente para GPUs NVIDIA Volta (sm_70: Tesla V100 y Titan V). El modelo base es una arquitectura MoE (Mixture of Experts) de 48 capas con 176.943.899.520 parametros totales de pesos segun los metadatos del Hub.

La relevancia de esta ficha radica en que propone un flujo alternativo de cuantizacion de precisión mixta (~3.02 bpw) orientado a hardware Volta, que no recibe soporte nativo de los kernels mas recientes de llama.cpp. El repositorio incluye shards de nucleo GPU de 47,49 GB, una parte PLE residente en RAM de 28,80 GB en IQ4_NL, y un drafter universal mtp.vxd de 1,89 GB para decodificacion especulativa. El modelo conserva el pipeline de text-generation y los idiomas originales (en, ko, zh).

La licencia es qwen-community-license-1.0, lo que condiciona el uso comercial. El modelo esta pensado para ejecutarse con el motor VoltaXceed o el hub unificado CUDAXceed, ambos del mismo autor, y no es compatible con llama.cpp estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), 48 capas, transformer; variante qwen4exp |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ 1.0 (VTQ_T2P5 para gate/up, VTQ_T3 para down, Q8_0 lossless en proyecciones densas, BF16 en router, IQ4_NL en PLE); tipos GGUF nativos 64..69 |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-license-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF v3 (con tipos VTQ propietarios) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE de 48 capas (variante qwen4exp) con 176.943.899.520 parametros totales. La cuantizacion aplicada por el autor usa VTQ 1.0, un esquema de cuantizacion por lattice/vectorial sin calibracion (zero-imatrix), con receta mixta: VTQ_T2P5 para las proyecciones gate/up de los expertos enrutados, VTQ_T3 para las proyecciones down, Q8_0 sin perdida para proyecciones densas y BF16 para el router. Los SQNR medidos por el autor son de 12,81 dB para gate/up y 16,17 dB para down. El PLE (probablemente "per-layer embeddings" o tabla equivalente) se mantiene en RAM en formato IQ4_NL y ocupa 28,80 GB.

La innovacion destacable es la organizacion de bloques de 128 elementos alineados para HMMA nativo en Volta: los bloques GGUF se reordenan en tiempo de carga mediante memcpy O(1) en super-tiles Volta mma.sync.aligned.m8n8k4 Quadpair, eliminando el staging en memoria compartida (0 B SMEM), las barreras de warp y las operaciones IMUL de 32 bits. El repo incluye ademas un drafter universal mtp.vxd (1,89 GB) con vocabulario de borrador de 64K para decodificacion especulativa, compatible con drafters auxiliares externos. No hay informacion disponible sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO en la model card proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles, coreano y chino.
- Razonamiento y generacion de codigo (heredados del modelo base Qwen3.8-Flash-Next, aunque no se detallan en la card).
- Variante "uncensored": el modelo base orcarouter/Qwen3.8-Flash-Next-Uncensored elimina o relaja las restricciones de contenido del modelo original.
- Decodificacion especulativa mediante drafter mtp.vxd y drafters auxiliares (vx-p6-ko-dmtp, vx-p6-ko-dflash2-gen3).
- Compatible con endpoints (tag "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia de un MoE de ~177B parametros en GPUs Volta de 16 o 32 GB: la cuantizacion a ~3.02 bpw (47,49 GB) mas la PLE en RAM (28,80 GB) permite servir el modelo en 4x V100-16GB o 2x V100-32GB, escenario inviable con pesos en BF16.
- Despliegue en infraestructura legacy de centros de investigacion con V100: VoltaXceed ofrece kernels HMMA nativos para sm_70, permitiendo aprovechar GPUs sin soporte de kernels mas recientes.
- Decodificacion especulativa de baja latencia: el drafter mtp.vxd con vocabulario 64K reduce el coste por token en entornos donde la generacion interactiva es critica.
- Generacion de texto en coreano e ingles: el modelo conserva los idiomas del base (en, ko, zh), adecuado para aplicaciones en esos mercados.
- Investigacion sobre cuantizacion sin calibracion: el esquema VTQ 1.0 sirve como referencia reproducible para estudiar tecnicas de lattice quantization con SQNR medido.
- Evaluacion comparativa de motores de inferencia: permite medir el rendimiento de VoltaXceed frente a otros backends en un modelo MoE grande.
- Generacion de contenido sin restricciones de filtrado: para casos donde se requiere el comportamiento "uncensored" del base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion (SQNR 12,81 dB gate/up y 16,17 dB down), no resultados de tareas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM: 47,49 GB para los shards de nucleo GPU (a ~3.02 bpw), mas 28,80 GB de RAM del host para la PLE en IQ4_NL.
- Configuracion objetivo declarada: 64 GB en GPU (4x V100-16GB o 2x V100-32GB).
- GPUs objetivo: hasta donde indica la card, orientado a Volta (V100, Titan V); forked builds compatibles para Turing (sm_75), Ampere (sm_80/86), Ada (sm_89) y Blackwell (sm_100a/120a/121a) via CUDAXceed.
- No cabe en GPUs consumer de 24 GB o inferiores (RTX 4090, 3090) salvo con esquemas de offload no descritos.
- Motores de despliegue: VoltaXceed (primario), CUDAXceed, forked builds (Turing/Ampere/Ada/Blackwell). No compatible con llama.cpp estandar (los tipos VTQ 64..69 no estan soportados upstream).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| VX-P6-Uncensored-VTQ-2.8bpw | 176.943.899.520 (MoE) | no disponible | qwen-community-license-1.0 | Cuantizacion VTQ 1.0 para Volta, requiere VoltaXceed/CUDAXceed |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL (karwin7664) | heredado de Qwen3.8-Flash-Next | no disponible | qwen-community-license-1.0 | Tier compatible con llama.cpp (IQ4_XS/IQ4_NL) |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | heredado | no disponible | no disponible en la informacion | Base sin censura sin cuantizar |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | heredado | no disponible | no disponible en la informacion | GGUF estandar cuantizado |
| Qwen/Qwen3.8-Flash-Next | heredado | no disponible | qwen-community-license-1.0 | Modelo original |

## Limitaciones y advertencias

- Licencia: qwen-community-license-1.0 con restricciones de uso comercial que deben revisarse antes de desplegar.
- Compatibilidad: los tipos VTQ (64..69) no estan soportados por llama.cpp upstream; solo funcionan en VoltaXceed o forks compatibles de CUDAXceed.
- La PLE de 28,80 GB reside en RAM del host, por lo que el rendimiento depende del ancho de banda de PCIe/CPU; puede ser un cuello de botella.
- Variante "uncensored": puede generar contenido sensible o no apto para todos los publicos; no se han documentado evaluaciones de seguridad.
- No hay benchmarks publicados para validar la calidad frente al modelo base o alternativas.
- El numero de parametros activos y la longitud de contexto no se han publicado.
- La cuantizacion a ~3.02 bpw con SQNR de 12,81/16,17 dB puede implicar perdida de calidad apreciable frente a pesos completos, aunque no se ha cuantificado en tareas.
- El modelo solo cubre ingles, coreano y chino; no hay soporte declarado para castellano.
- El PLE en IQ4_NL es una cuantizacion de 4 bits no descrita en detalle; puede ser sensible a dominios fuera del dataset de calibracion del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-2.8bpw
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks (CUDAXceed): https://github.com/wjsghk7664/CUDAXceed/discussions
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta VTQ: https://github.com/wjsghk7664/VTQ
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Base sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF base: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Tier compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Drafters auxiliares: https://huggingface.co/karwin7664/vx-p6-ko-dmtp , https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- X (@CudaXceed): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
