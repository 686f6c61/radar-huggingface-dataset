# karwin7664/VX-P6-Uncensored-VTQ-2.2bpw

## Resumen
VX-P6-Uncensored-VTQ-2.2bpw es una cuantización GGUF v3 de tipo VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo Qwen3.8-Flash-Next, distribuida por el usuario karwin7664 y derivada de la versión sin censura de orcarouter. La variante base tiene 176.943.899.520 parámetros de pesos completos en 48 capas y arquitectura MoE (qwen4exp), orientada a generación de texto conversacional en inglés, coreano y chino.

La pieza diferencial es su receta de cuantización calibración-libre (sin imatrix): los expertos MoE enrutados usan VTQ_T2 en las proyecciones gate/up y down (SQNR medido de 10,22/10,21 dB), las proyecciones densas se mantienen en Q8_0 y el router en BF16. El resultado son shards de núcleo GPU de 37,43 GB a una tasa de 2,38 bpw más 28,80 GB de PLE IQ4_NL residente en RAM, con un borrador especulativo universal mtp.vxd de 1,89 GB.

Su relevancia inmediata reside en el soporte nativo para NVIDIA Volta (sm_70, Tesla V100 y Titan V) mediante bloques de 128 elementos que se reorganizan en memoria con memcpy O(1) hacia supertiles `mma.sync.aligned.m8n8k4`, sin staging en shared memory ni barreras de warp. Requiere un runtime específico (VoltaXceed o el hub CUDAXceed): llama.cpp estándar no decodifica los tipos tensoriales VTQ 64-69.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4exp`, 48 capas; basada en Qwen/Qwen3.8-Flash-Next) |
| Parametros totales | 176.943.899.520 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ 1.0 sin calibración: VTQ_T2 en expertos MoE enrutados (gate/up y down); Q8_0 en proyecciones densas; BF16 en router; IQ4_NL en PLE (28,80 GB); tasa global 2,38 bpw (\(tipos tensoriales GGUF 64..69\)) |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-license-1.0 (`other`, con LICENSE adjunta) |
| Formato de pesos | GGUF v3 (nativo de VTQ/VoltaXceed; no compatible con llama.cpp estándar) |

## Arquitectura y entrenamiento
El modelo subyacente es Qwen/Qwen3.8-Flash-Next en su variante sin censura (orcarouter/Qwen3.8-Flash-Next-Uncensored), con arquitectura MoE de 48 capas identificada con el tag `qwen4exp` y 176.943.899.520 parámetros totales. Incluye un módulo PLE (probabilistic/parameter lookup embedding) empaquetado aparte en IQ4_NL y residente en RAM, y un borrador especulativo universal `mtp.vxd` de 1,89 GB con vocabulario de borrador de 64K (`qwen38fn_vocab64k_ids.txt`, `qwen38fn_popularity.txt`), compatible también con borradores auxiliares `4+1` (`karwin7664/vx-p6-ko-dmtp`, `karwin7664/vx-p6-ko-dflash2-gen3`).

La innovación técnica de esta ficha es la cuantización VTQ 1.0 (herramienta wjsghk7664/VTQ), un cuantizador vectorial/reticular GGUF v3 sin imatrix: bloques de 128 elementos delegables por fila que, al cargar, se swizzlean con memcpy O(1) a supertiles Volta de 8×128 y se ejecutan con `mma.sync.aligned.m8n8k4` de cuatro pares. Se elimina shared memory (0 B SMEM), barreras de warp, multiplicaciones IMUL de 32 bits y planos residuales xsum (residuo central exacto 0.0f en Direct-HMMA). No se dispone de datos sobre corpus de entrenamiento, número de tokens ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades
- Generación de texto conversacional (pipeline_tag: text-generation; tag `conversational`).
- Razonamiento multilingüe en inglés, coreano y chino.
- Soporte de decodificación especulativa mediante el borrador incluido mtp.vxd y vocabulario de borrador de 64K.
- Compatibilidad con borradores auxiliares `4+1` (dmtp, dflash2-gen3) a través del camino Q8_0 de embeddings/head de VoltaXceed.
- Ejecución en GPUs NVIDIA Volta (sm_70) con kernels Direct-HMMA nativos; forks compatibles para sm_75, sm_80/86, sm_89 y sm_100a/120a/121a.
- Tag `endpoints_compatible` del Hub.
- Tool calling, function calling, modo agente, visión o audio: no disponible en la documentación del repositorio.

## Casos de uso
- Inferencia de modelos MoE grandes en infraestructura V100: es la única vía práctica documentada para ejecutar un MoE de 176 G de parámetros en 3× V100-16GB o 2× V100-32GB con 2,38 bpw y PLE en RAM, aprovechando los Tensor Cores Volta nativos.
- Despliegue de chat conversacional sin restricciones de alineación en coreano e inglés: el linaje "Uncensored" evita el filtrado por defecto en usos creativos o de investigación, con tres idiomas soportados.
- Servicio de decodificación especulativa con borrador MTP: el mtp.vxd de 1,89 GB y el vocabulario de borrador de 64K permiten aceptación acelerada de tokens sin reentrenar.
- Aplicaciones con embeddings PLE fuera de la VRAM: al mantener los 28,80 GB de IQ4_NL en RAM, se libera VRAM para KV cache y arquitectura, útil en servidores con host memory abundante.
- Benchmarking y experimentación con cuantización reticular: la ladder de 7 tiers sirve para comparar SQNR delgateos/up/down frente a tasa bpw en hardware Volta.
- Migración de despliegues existentes: la ficha enlaza el tier alternativo compatible con llama.cpp (VX-P6-Uncensored-T4-IQ4XS-IQ4NL) para usuarios que no puedan adoptar VoltaXceed.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de calidad es el SQNR de los expertos MoE enrutados: 10,22 dB (gate/up) y 10,21 dB (down).

## Requisitos de hardware
- VRAM objetivo: 48 GB, ejemplificado en 3× V100-16GB o 2× V100-32GB, con 28,80 GB adicionales de RAM host para el PLE IQ4_NL.
- Shards de núcleo GPU: 37,43 GB a 2,38 bpw; borrador mtp.vxd adicional de 1,89 GB; tamaño total del repositorio 68,1 GB.
- GPU recomendadas: Tesla V100 y Titan V (sm_70, target primario con VoltaXceed); forks compatibles para Turing (2080 Ti, T4, Quadro RTX 6000/8000), Ampere (A100, RTX 30, CMP 170HX), Ada (RTX 40, L40S, RTX 6000 Ada) y Blackwell (B200, RTX PRO 6000, RTX 50, DGX Spark).
- GPUs de consumo: no cabe en una única RTX 4090 ni en consumer de una sola pieza; la combinación documentada es de 48 GB en Volta.
- Opciones de despliegue: VoltaXceed (target primario) o CUDAXceed (hub unificado); no soportado en llama.cpp estándar por los tipos VTQ 64-69.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-VTQ-2.2bpw | 176,94 G (MoE) | no disponible | VTQ 1.0 + Q8_0 + IQ4_NL + BF16 (2,38 bpw) | qwen-community-license-1.0 | VoltaXceed/CUDAXceed (tipos VTQ) |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | 176,94 G (MoE) | no disponible | IQ4_XS / IQ4_NL | qwen-community-license-1.0 | llama.cpp estándar |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | 176,94 G (MoE) | no disponible | pesos originales | no disponible | ecosistema estándar |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | 176,94 G (MoE) | no disponible | GGUF (recetas de mradermacher) | no disponible | llama.cpp |

Los tiers alternativos de la ladder de karwin7664 (VTQ_T3..VTQ_T5) y sus recurrentes tasas bpw/SQNR no se detallan en el extracto disponible.

## Limitaciones y advertencias
- Compatibilidad restringida: llama.cpp upstream no decodifica los tipos tensoriales VTQ 64-69; requiere VoltaXceed o CUDAXceed.
- Variante "Uncensored": ausencia deliberada de salvaguardas de alineación, lo que incrementa el riesgo de contenido dañino en producción sin filtros propios.
- Riesgo de alucinación estándar en modelos de 176 G: no se han publicado evaluaciones de exactitud (MMLU, HumanEval, GSM8K) en esta ficha.
- Huella de memoria elevada: pese a comprimir a 2,38 bpw, el modelo sigue requiriendo 48 GB de VRAM más 28,80 GB de RAM host, fuera del alcance de una única GPU de consumo.
- Idiomas limitados a inglés, coreano y chino; el comportamiento en castellano no está documentado.
- La licencia qwen-community-license-1.0 impone condiciones propias de la comunidad Qwen que deben revisarse antes de uso comercial; no es una licencia permisiva tipo Apache/MIT.
- Autor de terceros (karwin7664): no hay validación independiente de la receta sin calibración; el SQNR de ~10 dB en expertos indica pérdida apreciable de precisión frente al modelo base.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en ventanas largas de manera directa.
- Los borradores auxiliares tienen nombre coreano (`ko`) y no está confirmado su rendimiento fuera de esos idiomas.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-2.2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de referencia: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Tier compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Borrador auxiliar dmtp: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Borrador auxiliar dflash2: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta VTQ: https://github.com/wjsghk7664/VTQ
- Simulador y guía GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
