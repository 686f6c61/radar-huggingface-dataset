# karwin7664/VX-P6-Uncensored-VTQ-3.7bpw

## Resumen

VX-P6-Uncensored-VTQ-3.7bpw es una cuantizacion GGUF v3 de tipo VTQ 1.0 (Volta Tensor-Core Lattice Quantization) sin calibracion (zero-imatrix) del modelo Qwen3.8-Flash-Next-Uncensored, una variante sin censura de Qwen/Qwen3.8-Flash-Next. La publica el usuario karwin7664 (ecosistema Xceed/CUDAXceed) y esta disenada especificamente para GPU NVIDIA Volta (sm_70: Tesla V100 y Titan V), con un motor de inferencia propio (VoltaXceed/CUDAXceed).

El modelo base es de arquitectura MoE (etiqueta moe, qwen4exp, 48 capas) con 176.943.899.520 parametros totales segun los metadatos del Hub, y se distribuye en un repositorio de 90,8 GB: 60,08 GB de shards de nucleo en GPU a 3,82 bpw y 28,80 GB de PLE (embeddings de palabras) residente en RAM en IQ4_NL. Incluye ademas un drafter universal mtp.vxd de 1,89 GB para decodificacion especulativa.

Es relevante para desarrolladores que quieran ejecutar un MoE grande de la familia Qwen en hardware Volta de segunda mano (V100), donde las cuantizaciones estandar no aprovechan los Tensor Cores, y para quienes necesiten una variante sin censura con soporte multilingue en ingles, coreano y chino bajo licencia comunitaria de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4exp), 48 capas, transformer con decodificacion especulativa (MTP) |
| Parametros totales | 176.943.899.520 (metadatos Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ 1.0 (VTQ_T3P5 en expertos MoE enrutados gate/up/down), Q8_0 en proyecciones densas, BF16 en router, IQ4_NL en PLE |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-license-1.0 (campo license: other) |
| Formato de pesos | GGUF v3 (shards de GPU + PLE en RAM + mtp.vxd) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un MoE de 48 capas. Esta build concreta sustituye las proyecciones de los expertos enrutados por cuantizacion de retícula VTQ 1.0 sin calibracion (zero-imatrix): receta VTQ_T3P5 tanto en gate/up como en down, con SQNR reportado de 18,93/18,93 dB. Las proyecciones densas se mantienen en Q8_0 sin perdida y el router en BF16. El PLE (embeddings) se separa en 28,80 GB en IQ4_NL residentes en RAM anfitriona.

La innovacion tecnica principal es el diseno Direct-HMMA para Volta sm_70: los bloques GGUF de 128 elementos (Layer 1) se reordenan en tiempo de carga mediante memcpy O(1) a super-tiles Quadpair [M=8 x K=128] que alimentan mma.sync.aligned.m8n8k4 (Layer 2), eliminando staging en memoria compartida (0 B SMEM), barreras de warp, IMUL de 32 bits y planos residuales xsum (residuo central exacto 0.0f en 0x6000). Incluye un drafter universal mtp.vxd (1,89 GB) con vocabulario de borrador de 64K para decodificacion especulativa. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en el proceso de la variante sin censura.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.8-Flash-Next (capacidades concretas no detalladas en la informacion disponible).
- Decodificacion especulativa mediante MTP y drafter mtp.vxd con vocabulario de 64K.
- Capacidades multilingues en ingles, coreano y chino.
- Variante "uncensored": el ajuste orcarouter elimina parcialmente las restricciones de rechazo del modelo base.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling, agentes o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en GPU Volta de segunda mano: la cuantizacion VTQ 1.0 y el kernel Direct-HMMA estan optimizados para sm_70 (V100/Titan V), permitiendo ejecutar un MoE de 176.900 millones de parametros en 4-5 V100 de 16 GB o 3 V100 de 32 GB, hardware que las stacks habituales dejan sin aprovechar.
- Investigacion sobre cuantizacion sin calibracion: el enfoque zero-imatrix y VTQ 1.0 permite reproducir el pipeline de cuantizacion sin necesidad de dataset de calibracion, util para estudiar el impacto de SQNR en modelos MoE.
- Pruebas de decodificacion especulativa: el drafter mtp.vxd y el vocabulario de borrador de 64K permiten evaluar tecnicas de spec decoding sobre un MoE grande.
- Asistentes multilingues en/ko/zh: el modelo cubre los tres idiomas declarados, adecuado para aplicaciones de atencion al cliente o redaccion en mercados coreano y chino.
- Generacion de contenido sin filtros: la variante uncensored es aplicable a investigacion sobre seguridad, red teaming y evaluacion de sesgos, donde se necesita un modelo que no rechace sistematicamente.
- Despliegue en entornos con RAM anfitriona abundante: al separar el PLE (28,80 GB) en RAM, se libera VRAM para los shards de GPU, util en nodos con >64 GB de RAM y 4-5 GPUs V100.
- Integracion con CUDAXceed: los tags endpoints_compatible y la documentacion de la model card apuntan a despliegues con el hub CUDAXceed y plantillas de Vast.ai/RunPod.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 64-80 GB para los shards de GPU (60,08 GB a 3,82 bpw) mas margen de contexto; el PLE (28,80 GB) se carga en RAM anfitriona.
- GPU objetivo: 4-5 x Tesla V100 16 GB o 3 x Tesla V100 32 GB; Titan V. Arquitecturas compatibles via forks: Turing (T4, 2080 Ti, Quadro RTX 6000/8000), Ampere (A100, RTX 30), Ada (RTX 40, L40S), Hopper (H100/H200/GH200) y Blackwell (B200, RTX 50, RTX PRO 6000), aunque la build esta optimizada para sm_70.
- Cabe en consumer GPU: solo combinando varias V100; no en una unica RTX 4090 (24 GB) ni 3090 (24 GB) con esta cuantizacion completa.
- Despliegue: CUDAXceed (hub unificado) o VoltaXceed/AmpereXceed/AdaXceed/HopperXceed/BlackwellXceed; no se menciona compatibilidad con llama.cpp, vLLM, Ollama ni TGI, y el formato VTQ 1.0 no es estandar en ellos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-VTQ-3.7bpw | 176.900 M (MoE) | no disponible | no disponible | qwen-community-license-1.0 | GGUF VTQ, 1298 descargas |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | no disponible | qwen-community-license-1.0 | pesos sin cuantizar (modelo base) |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | no disponible | no disponible | no disponible | qwen-community-license-1.0 | GGUF estandar |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | qwen-community-license-1.0 | modelo oficial de referencia |

## Limitaciones y advertencias

- Modelo sin censura: puede generar contenido sensible, dañino o no filtrado; requiere evaluacion de riesgos antes de produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Idiomas limitados a en, ko, zh; no se declara soporte de castellano.
- Licencia comunitaria Qwen (qwen-community-license-1.0): revisar restricciones de uso comercial y de redistribucion antes de desplegar.
- Cuantizacion agresiva a 3,82 bpw en expertos MoE (SQNR 18,93 dB): puede degradar la precision frente al modelo base; no hay benchmarks publicados.
- Requiere hardware y software especificos (Volta sm_70 + CUDAXceed/VoltaXceed); el PLE de 28,80 GB exige RAM anfitriona suficiente.
- Repositorio de 90,8 GB; descarga y almacenamiento considerables.
- Modelo de terceros derivado con reempaquetado propio; no es una publicacion oficial de Qwen, y la documentacion de la model card corresponde al ecosistema Xceed.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-3.7bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de referencia: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- CUDAXceed (hub): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- VTQ (herramienta de cuantizacion): https://github.com/wjsghk7664/VTQ
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- Simulador de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Vast.ai 1-click: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-P6-Uncensored-VTQ-3.7bpw
- RunPod: https://runpod.io?ref=f5b5tjov
- X (Twitter): https://x.com/CudaXceed
