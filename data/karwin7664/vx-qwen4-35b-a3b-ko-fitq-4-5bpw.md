# karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw

## Resumen

VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw es una cuantizacion GGUF nativa en formato FITQ-128 (a 4,5 bits por peso) del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664. Se trata de un modelo de tipo Mixture-of-Experts de aproximadamente 56,38 mil millones de parametros totales (35B activos segun la nomenclatura del modelo base), orientado a la generacion de texto multilingue en coreano, ingles y chino.

El valor principal de esta publicacion reside en el ecosistema de inferencia VoltaXceed/CUDAXceed, una familia de motores CUDA optimizados para GPUs NVIDIA de multiples generaciones (Volta sm_70, Ampere sm_80/86, Ada sm_89, Hopper sm_90a, Blackwell sm_100a..sm_121a). La cuantizacion permite ejecutar el modelo en GPUs Volta como la V100, dentro del ambito de este proyecto.

La ficha incluye el drafter MTP oficial de la actualizacion del 7 de diciembre de 2026 y una adaptacion linguistica coreana mediante LoRA (KO-LoRA m=0.15) integrada en las proyecciones densas Q8_0. Con 2.558 descargas y licencia Apache 2.0, es relevante para desarrolladores que necesitan un modelo MoE de gran tamano cuantizado con soporte de decodificacion especulativa en hardware legacy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, nomenclatura qwen4exp (40 capas, H=2048) |
| Parametros totales | 56.376.690.560 (~56,38B, segun metadatos del Hub) |
| Parametros activos | Nomenclatura 35B-A3B; 256 expertos enrutados con 8 activos + 1 compartido; d.ff=512 |
| Longitud de contexto | No disponible especificamente en la informacion proporcionada |
| Tipos de cuantizacion | FITQ-128 (FITQ_T4 en gate/up, FITQ_T5 en down), Q8_0 en proyecciones densas, BF16 en routers, IQ4_NL en el shard PLE y en expertos del drafter MTP |
| Idiomas soportados | Coreano (ko), ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 33,4 GB; GPU core de 21,86 GB + 11,52 GB de shard PLE en RAM compartida) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen4-35B-A3B con arquitectura MoE de 40 capas, dimension oculta H=2048, 256 expertos enrutados por capa con 8 activos y 1 experto compartido, y dimension de feed-forward d.ff=512. No hay datos sobre el entrenamiento del modelo base en la informacion proporcionada (composicion de datos, numero de tokens, RLHF/DPO). La cuantizacion FITQ-128 se describe como calibration-free y zero-imatrix, con un esquema de receta FITQ_T4/FITQ_T5 y valores de SQNR declarados de 22,25 dB y 27,95 dB. Las proyecciones densas Q8_0 integran un KO-LoRA (m=0,15) orientado a reducir fugas de tokens extranjeros en generacion coreana; segun la model card, la probabilidad de fuga cae de 1,9206% a 0,0219% (factor 87,7x).

Incluye un drafter MTP oficial (blk.40) de la actualizacion del 7 de diciembre de 2026 de Qwen4-35B-A3B, con vocabulario de drafting de 64K que preserva caracteres Hangul (qwen4_ko_vocab64k_ids.txt) y sin GPUs adicionales. Existe tambien compatibilidad opcional con un drafter auxiliar externo (KO-DMTP-v3) con taps attn_mix en las capas L20/24/28/32/36. La decodificacion especulativa es una de las innovaciones clave para acelerar la inferencia.

## Capacidades

- Generacion de texto conversacional multilingue en coreano, ingles y chino.
- Razonamiento y generacion de codigo implicita en el modelo base Qwen4 (capacidades no detalladas en la informacion disponible).
- Decodificacion especulativa con drafter MTP oficial embebido (blk.40) y vocabulario de drafting de 64K.
- Compatibilidad con decodificacion especulativa auxiliar mediante un drafter externo opcional (KO-DMTP-v3).
- Soporte de solicitudes estructuradas mediante JSON/GBNF (segun la model card, el filtro --lang-guard auto deja pasar estas solicitudes sin alterarlas).
- Mecanismo de proteccion de idioma (--lang-guard auto) para reducir fugas de tokens CJK (0/15 en la prueba komix15 segun la model card).
- Ejecucion nativa en GPUs Volta, Ampere, Ada, Hopper y Blackwell a traves de motores CUDAXceed y forks de arquitectura.

## Casos de uso

- Ejecucion de un MoE de 35B en GPUs Volta (V100): el repo apunta explicitamente a VoltaXceed (sm_70), permitiendo ejecutar el modelo en hardware de generacion Volta que normalmente no soporta kernels MoE optimizados. Aprovecha el shard PLE IQ4_NL en RAM compartida para repartir consumo de VRAM.
- Generacion de texto coreano en produccion: la KO-LoRA integrada y --lang-guard auto reducen las fugas de tokens extranjeros, haciendolo adecuado para asistentes o chats en coreano con requisitos de pureza linguistica.
- Asistentes conversacionales multilingues: soporta ko/en/zh y se marca como endpoints_compatible, encajando en despliegues con API compatible con los endpoints de Hugging Face.
- Aceleracion de inferencia mediante decodificacion especulativa: el drafter MTP embebido permite acelerar la generacion sin GPUs adicionales, util en entornos de baja latencia.
- Investigacion en cuantizacion FITQ-128: util como caso de estudio de una receta de cuantizacion sin calibracion (zero-imatrix) en un modelo MoE de gran tamano.
- Inferencia con salida estructurada: JSON/GBNF funciona sin interferencia del filtro de idioma, adecuado para pipelines que requieren respuestas estructuradas.
- Servicio en GPUs de distintas generaciones mediante CUDAXceed: el modelo es compatible con forks para Ampere, Ada, Hopper, Turing y Blackwell, permitiendo un despliegue heterogeneo sobre un mismo formato GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta valores de SQNR de cuantizacion (22,25 dB y 27,95 dB) y la reduccion de fuga de tokens (1,9206% a 0,0219%), pero no resultados de evaluacion estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: GPU core de 21,86 GB mas un shard PLE IQ4_NL de 11,52 GB residente en RAM compartida (segun la model card). El repo GGUF completo ocupa 33,4 GB.
- GPUs recomendadas: V100/Titan V (Volta, sm_70) mediante VoltaXceed; A100/CMP 170HX/RTX 30 (Ampere, sm_80/86) mediante AmpereXceed; T4/Quadro RTX 6000/8000/2080 Ti (Turing, sm_75) mediante TuringXceed; H100/H200/GH200 (Hopper, sm_90a) mediante HopperXceed; RTX 40/L40S/RTX 6000 Ada (sm_89) mediante AdaXceed y B200/RTX 50/RTX PRO 6000 mediante BlackwellXceed.
- Cabe en GPU consumer (RTX 30/40/50) a traves de los forks correspondientes, dado el reparto de 21,86 GB en VRAM mas 11,52 GB en RAM compartida.
- Opciones de despliegue: motores CUDAXceed y forks (VoltaXceed, AmpereXceed, HopperXceed, AdaXceed, TuringXceed, BlackwellXceed), herramienta fitq-Volta y plantillas cloud 1-click en Vast.ai y RunPod.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw | ~56,38B totales (35B-A3B, MoE) | No disponible | SQNR 22,25/27,95 dB; sin benchmarks publicados | Apache 2.0 | GGUF en HF, motores CUDAXceed |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-KO-DMTP-v3 (drafter opcional) | ~770 MiB | No disponible | No disponible | No disponible | Hugging Face (mismo autor) |

No hay informacion de benchmarks ni de contexto para comparar de forma cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Riesgo de alucinacion del modelo base no evaluado en la informacion disponible.
- Longitud de contexto no especificada; puede limitar tareas de contexto largo.
- Solo se declaran capacidades linguisticas para ko, en y zh; otros idiomas no estan soportados explicitamente.
- La cuantizacion FITQ-128 es un formato especifico del proyecto que requiere los motores CUDAXceed y forks para aprovechar la decodificacion especulativa MTP; no se garantiza el rendimiento en llama.cpp u otros runtimes GGUF genericos.
- La KO-LoRA m=0,15 es una adaptacion linguistica hecha por terceros sobre el modelo base, no un componente oficial de Qwen; puede alterar comportamientos respecto del original.
- La licencia Apache 2.0 permite uso comercial, pero el uso de CUDAXceed y forks debe cumplir las condiciones de sus respectivos repositorios, no detalladas en la informacion proporcionada.
- Las capacidades de tool calling, agentes y razonamiento multi-paso no estan explicitadas en la informacion disponible; no se deben asumir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- Setup y simulador de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Twitter/X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantizacion fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Drafter auxiliar opcional: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Plantilla cloud 1-click Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-Qwen4-35B-A3B-KO-FITQ-4.5bpw
- Plantilla cloud RunPod: https://runpod.io?ref=f5b5tjov
- Repositorio de plantillas cloud: https://github.com/wjsghk7664/cudaxceed-cloud
