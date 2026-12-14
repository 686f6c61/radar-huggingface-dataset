# karwin7664/VX-P6-Uncensored-VTQ-2.2bpw

## Resumen

VX-P6-Uncensored-VTQ-2.2bpw es una cuantización GGUF v3 de tipo VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo orcarouter/Qwen3.8-Flash-Next-Uncensored, que a su vez deriva de Qwen/Qwen3.8-Flash-Next. Lo publica el usuario karwin7664 y está diseñado de forma específica para GPUs NVIDIA Volta (sm_70: Tesla V100 y Titan V) mediante el motor de inferencia VoltaXceed. La arquitectura subyacente es un transformer MoE de 48 capas con 176.943.899.520 parámetros totales según los metadatos del Hub.

El build ocupa 37,43 GB de shards de núcleo en GPU a 2,38 bpw, más 28,80 GB de PLE (embeddings posicionales) residentes en RAM en IQ4_NL, y un drafter universal mtp.vxd de 1,89 GB. La cuantización es "calibration-free" (sin imatrix), lo que elimina la necesidad de un dataset de calibración para generar los pesos. Incluye decodificación especulativa con soporte de MTP (multi-token prediction) y vocabulario de borrador de 64K.

Es relevante porque propone una vía de despliegue de un MoE de 176B en hardware Volta de segunda mano (3× V100-16GB o 2× V100-32GB, 48 GB en total) mediante un formato de bloques de 128 elementos que se reordena a supertiles mma.m8n8k4 en tiempo de carga, sin staging en memoria compartida. No obstante, el formato VTQ_T2..VTQ_T5 (tipos de tensor GGUF 64..69) solo lo decodifica VoltaXceed: llama.cpp estándar no lo soporta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4exp), 48 capas |
| Parámetros totales | 176.943.899.520 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la tier 3.4bpw menciona KV f16 de 128K; no se especifica para esta tier) |
| Tipos de cuantización | VTQ_T2 (gate/up), VTQ_T2 (down), Q8_0 sin pérdida en proyecciones densas, BF16 en router, IQ4_NL en PLE |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-license-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF v3 (shards 00001-of-00003), con tipos de tensor VTQ 64..69 |
| Bits por peso (núcleo) | 2,38 bpw (37,43 GB en GPU) |
| Tamaño del repo | 68,1 GB |
| Drafter incluido | mtp.vxd (1,89 GB) + vocabulario de borrador 64K |
| Hardware objetivo | 48 GB VRAM (3× V100-16GB o 2× V100-32GB) + 28,80 GB RAM |
| Motor compatible | VoltaXceed (llama.cpp estándar no soporta VTQ) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 48 capas (familia qwen4exp) con 176,9 mil millones de parámetros totales. Esta ficha no documenta el entrenamiento original de Qwen3.8-Flash-Next ni del refinamiento sin censura de orcarouter: no hay datos sobre número de tokens, composición del dataset ni uso de RLHF o DPO en la información disponible.

La innovación técnica está en la cuantización y el layout de memoria. VTQ 1.0 usa bloques GGUF de 128 elementos (Layer 1) que, al cargarse, se reordenan mediante memcpy O(1) a supertiles Quadpair [M=8 × K=128] para la instrucción Volta mma.sync.aligned.m8n8k4 (Layer 2). Esto elimina el staging en memoria compartida (0 B de SMEM), las barreras de warp, la multiplicación IMUL de 32 bits y los planos residuales xsum, con un residuo central exacto de 0.0f en 0x6000 Direct-HMMA. Los expertos MoE enrutados usan VTQ_T2 tanto en gate/up como en down, con SQNR medido de 10,22 dB y 10,21 dB respectivamente; las proyecciones densas se conservan en Q8_0 sin pérdida y el router en BF16. El proceso es calibration-free (zero-imatrix).

El paquete incluye decodificación especulativa con un drafter universal mtp.vxd y es compatible con drafters auxiliares 4+1 (karwin7664/vx-p6-ko-dmtp y karwin7664/vx-p6-ko-dflash2-gen3) a través de la ruta de embeddings/head Q8_0 de VoltaXceed.

## Capacidades

- Generación de texto conversacional en inglés, coreano y chino.
- Razonamiento multi-paso y modo agente, con decodificación especulativa MTP para reducir latencia.
- Tool calling / function calling: no documentado explícitamente en la model card; no disponible.
- Capacidades multimodales (visión, audio): no disponibles; el pipeline es text-generation.
- Variante "uncensored": el refinamiento de orcarouter elimina total o parcialmente las restricciones de contenido del modelo base; no se detalla el método.
- Servidor HTTP compatible con OpenAI y Ollama mediante `vx serve`.
- Modo de decodificación especulativa estricta sin relajación (`--no-relax`).

## Casos de uso

- Despliegue en clústeres Volta heredados: el modelo está diseñado para 3× V100-16GB o 2× V100-32GB (48 GB), lo que permite ejecutar un MoE de 176B en GPUs de segunda mano sin necesidad de Ampere o Hopper. El PLE de 28,80 GB se mantiene en RAM del host.
- Servidor de chat compatible con OpenAI: `vx serve` expone una API HTTP en localhost:8080 que puede integrarse en aplicaciones existentes que ya hablan el protocolo OpenAI, con decodificación especulativa para mejorar el throughput.
- Generación de texto multilingüe en inglés, coreano y chino: útil para productos con usuarios en esos tres mercados, aunque el soporte de otros idiomas no está garantizado.
- Investigación sobre cuantización de MoE sin calibración: el formato VTQ 1.0 con SQNR medido (10,22/10,21 dB en esta tier) sirve como referencia para estudiar el impacto de la cuantización lattice en expertos enrutados.
- Evaluación de decodificación especulativa con MTP: el drafter mtp.vxd incluido y los drafters auxiliares 4+1 permiten medir ganancias de throughput en hardware Volta con `--no-relax` para decodificación estricta.
- Pipelines de inferencia en entornos con restricciones de contenido relajadas: la variante uncensored puede usarse en investigación creativa o generación de datos sintéticos donde el modelo base rechazaría peticiones; requiere revisión legal y de política de contenido antes de producción.
- Comparación de tiers de cuantización: la escalera de 7 tiers (2,2 a 5,1 bpw) permite elegir el equilibrio entre VRAM y SQNR (de 10,22 dB a 28,37 dB) según el presupuesto de hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad de cuantización:

| Métrica | Valor |
|---|---|
| SQNR gate/up (VTQ_T2) | 10,22 dB |
| SQNR down (VTQ_T2) | 10,21 dB |
| Bits por peso (núcleo) | 2,38 bpw |
| Tamaño núcleo GPU | 37,43 GB |
| Tamaño PLE en RAM | 28,80 GB |
| Tamaño drafter mtp.vxd | 1,89 GB |

## Requisitos de hardware

- VRAM estimada: 48 GB para el núcleo GPU (37,43 GB de shards) más overhead; 28,80 GB adicionales de RAM del host para el PLE en IQ4_NL.
- GPU recomendadas: 3× Tesla V100-16GB o 2× Tesla V100-32GB (sm_70). También Titan V.
- GPU consumer: no cabe en GPUs consumer habituales (RTX 4090 tiene 24 GB); no está soportado en Ampere/Ada/Hopper porque el formato VTQ está optimizado para Volta sm_70.
- Opciones de despliegue: exclusivamente VoltaXceed (`./build-volta/vx chat` o `vx serve`). llama.cpp estándar no soporta los tipos de tensor VTQ 64..69; para una tier compatible con llama.cpp existe karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL.
- Latencia y throughput: no disponibles; la decodificación especulativa con mtp.vxd está pensada para reducir la latencia por token, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware |
|---|---|---|---|---|---|
| VX-P6-Uncensored-VTQ-2.2bpw (este) | 176,9B (MoE) | no disponible | VTQ_T2, 2,38 bpw | qwen-community-license-1.0 | 48 GB Volta + 28,8 GB RAM |
| VX-P6-Uncensored-VTQ-3.4bpw | 176,9B (MoE) | 128K (KV f16) | VTQ_T3/T3P5, 3,50 bpw | qwen-community-license-1.0 | 64 GB Volta |
| VX-P6-Uncensored-VTQ-5.1bpw | 176,9B (MoE) | no disponible | VTQ_T5, 5,26 bpw | qwen-community-license-1.0 | 96 GB Volta |
| VX-P6-Uncensored-Q8_0 | 176,9B (MoE) | no disponible | Q8_0, 8,50 bpw | qwen-community-license-1.0 | multi-nodo / offload a RAM |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | 176,9B (MoE) | no disponible | IQ4_XS/IQ4_NL | qwen-community-license-1.0 | compatible con llama.cpp |

La comparativa se limita a las tiers del mismo autor porque no hay datos de modelos externos equivalentes en la información disponible.

## Limitaciones y advertencias

- Compatibilidad de motor: solo VoltaXceed decodifica los tipos de tensor VTQ 64..69; no funciona en llama.cpp, vLLM, TGI ni Ollama estándar.
- Hardware restringido: requiere GPUs Volta sm_70 (V100/Titan V); no está optimizado ni soportado en Ampere, Ada u Hopper.
- SQNR bajo en esta tier: 10,22/10,21 dB en los expertos MoE implica una degradación de calidad notable frente a tiers superiores (28,37 dB en la tier 5,1bpw); adecuado solo cuando la VRAM es la restricción principal.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual para este build.
- Sesgos: no documentados; la variante uncensored puede producir contenido que el modelo base rechazaría, con implicaciones legales y de política de contenido.
- Idiomas limitados a inglés, coreano y chino; el rendimiento en castellano no está garantizado ni evaluado.
- Licencia: qwen-community-license-1.0 (etiquetada como "other"); es necesario revisar los términos del archivo LICENSE antes de uso comercial.
- Dependencia de RAM del host: el PLE de 28,80 GB debe residir en RAM, lo que exige un servidor con al menos 32 GB de memoria libre además de la VRAM.
- Contexto: no se especifica la longitud de contexto soportada para esta tier; la tier 3.4bpw menciona 128K con KV f16, pero no se extrapola a este build.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-2.2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Refinamiento uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF intermedio: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Tier compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Drafter auxiliar 1: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar 2: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Referencia Q8_0: https://huggingface.co/karwin7664/VX-P6-Uncensored-Q8_0
- Especificación VTQ: https://github.com/wjsghk7664/VTQ
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
