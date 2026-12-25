# karwin7664/VX-Hy4.1-flash-VTQ-5.1bpw

## Resumen

VX-Hy4.1-flash-VTQ-5.1bpw es una conversión cuantizada en formato GGUF v3 del modelo tencent/Hy4.1-flash, publicada por el usuario karwin7664. Se trata de una cuantización "calibration-free" mediante VTQ 1.0 (Volta Tensor-Core Lattice Quantization), una técnica diseñada específicamente para GPUs NVIDIA Volta (sm_70, como la Tesla V100 y la Titan V), que en principio no soportan los formatos de cuantización modernos optimizados para Ampere y posteriores. El resultado ocupa 96,43 GiB (103,54 GB) repartidos en 6 shards, con una tasa efectiva de 5,324 bits por peso sobre el núcleo de 155,58B parámetros.

El modelo base, tencent/Hy4.1-flash, es un transformer MoE de 220,26B parámetros totales con 12B activos, 42 capas (41 de ellas MoE con 512 expertos enrutados, 16 activos más 1 experto compartido), atención MLA, iHC y una ventana de contexto de 1M tokens. Es multimodal (pipeline image-text-to-text) y multilingüe (inglés, chino, coreano, japonés). La relevancia de esta ficha radica en que permite ejecutar un modelo de escala fronteriza en hardware Volta de segunda mano, algo que los formatos GGUF estándar de llama.cpp no permiten porque no decodifican los tipos de tensor VTQ.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA (Multi-head Latent Attention), iHC y Engram; arquitectura GGUF `hy_v4_flash` |
| Parámetros totales | 220,26B (modelo base); 155,58B en el núcleo cuantizado |
| Parámetros activos | 12B |
| Longitud de contexto | 1M tokens (según model card del modelo base) |
| Tipos de cuantización | VTQ_T5 (tipo GGML 69) para MoE enrutado; Q8_0 para proyecciones densas; BF16 sin pérdida para embeddings y LM head; F32 sin pérdida para control, routing, indexado e iHC |
| Idiomas soportados | Inglés, chino, coreano, japonés, multilingüe |
| Licencia | Tencent Hy License, Version 1.0 |
| Formato de pesos | GGUF v3 (6 shards, 96,43 GiB / 103,54 GB) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4.1-flash emplea una arquitectura transformer de tipo Mixture-of-Experts con 42 capas, de las cuales 41 son capas MoE con 512 expertos enrutados, 16 activos por token y 1 experto compartido. Incorpora Multi-head Latent Attention (MLA), que comprime las claves y valores en un espacio latente de menor dimensión, y mecanismos denominados iHC y Engram. El modelo es multimodal (image-text-to-text) y soporta un contexto de 1M tokens. Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La cuantización VTQ 1.0 es una técnica de cuantización en retícula (lattice quantization) orientada a los Tensor Cores de Volta, que carecen de soporte nativo para los formatos de cuantización de Ampere en adelante. Los tensores MoE enrutados usan superbloques canónicos VTQ de 128 elementos con tipo GGML 69 (VTQ_T5), con un SQNR medido frente al BF16 original de 28,367 dB en gate, up y down (mínimo por capa de 28,366 dB). Las proyecciones densas (MLA q/k/v/o, FFN denso de blk.0, expertos compartidos y Engram fusionado) usan Q8_0 con SQNR medio de 45,30 dB (mínimo 43,67 dB). Embeddings y LM head se mantienen en BF16 sin pérdida, y los tensores de control, routing, indexado e iHC en F32 sin pérdida. El modelo requiere sidecars compartidos alojados en karwin7664/VX-Hy4.1-flash-Shared: Engram Q8_0 (62,70 GiB, 63,361B parámetros), Vision BF16 (0,97 GiB) y un drafter DFly2.1 Q8_0 (0,85 GiB) para decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text).
- Razonamiento matemático y generación de código (capacidades heredadas del modelo base; sin benchmarks publicados en esta ficha).
- Soporte multilingüe en inglés, chino, coreano y japonés.
- Decodificación especulativa mediante el drafter DFly2.1 incluido en los sidecars compartidos.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Inferencia de modelos fronterizos en clústeres Volta heredados: permite ejecutar un MoE de 220B parámetros totales en 7-8× V100-16GB o 4× V100-32GB, aprovechando hardware que de otro modo quedaría fuera del mercado de LLM modernos.
- Atención al cliente multilingüe: el modelo cubre inglés, chino, coreano y japonés con un contexto de 1M tokens, lo que permite mantener conversaciones multi-turno con historial extenso y documentación de referencia sin truncar.
- Procesamiento de documentos largos con componente visual: al ser image-text-to-text, puede extraer información de capturas, escaneos o diagramas y responder preguntas sobre ellos dentro de un mismo contexto de gran longitud.
- Generación de código asistida en entornos con GPU Volta: integrable en pipelines de desarrollo donde el hardware disponible sea V100, con decodificación especulativa para reducir latencia.
- Investigación sobre cuantización en retícula: el modelo sirve como caso de estudio reproducible de VTQ 1.0 con SQNR medido por capa y verificación independiente incluida en la model card.
- Despliegue de bajo coste con cuantización agresiva: la familia ofrece tiers de 3,1 bpw (61,84 GiB) y 4,2 bpw (79,13 GiB) para entornos con menos VRAM, manteniendo el mismo modelo base.
- Traducción y resumen multilingüe de documentación técnica: con contexto de 1M tokens y soporte de cuatro idiomas principales, es adecuado para resumir corpus extensos entre inglés, chino, coreano y japonés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay datos de MMLU, HumanEval, GSM8K ni similares en la model card). Los únicos datos de rendimiento proporcionados son métricas de fidelidad de la cuantización:

| Métrica | Valor |
|---|---|
| SQNR MoE enrutado (gate / up / down) vs BF16 | 28,367 / 28,367 / 28,367 dB (mínimo por capa 28,366 dB) |
| SQNR proyecciones densas Q8_0 | Media 45,30 dB (mínimo 43,67 dB) |
| SQNR Engram Q8_0 (sidecar) | 45,41 dB global |
| SQNR drafter DFly2.1 Q8_0 (sidecar) | 45,34 dB medio |
| Verificación clean-room VTQ (blk.1 / blk.21 / blk.41) | 28,30–28,41 dB |
| Verificación MLA Q8_0 (blk.0, H=32) | k_b 45,42 dB / v_b 45,28 dB |
| Verificación MLA Q8_0 (blk.2, H=64) | k_b 45,44 dB / v_b 45,43 dB |
| Tensores sin pérdida (BF16/F32) | max_diff = 0,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: 112–128 GiB para el núcleo completo en VRAM con la máxima fidelidad (7–8× V100-16GB o 4× V100-32GB), más 64+ GiB de RAM de host para el sidecar Engram.
- GPU recomendadas: NVIDIA Tesla V100 (16GB o 32GB) y Titan V, es decir, arquitectura Volta sm_70. El formato VTQ está diseñado específicamente para los Tensor Cores de Volta.
- Compatibilidad con GPU consumer: no cabe en GPUs consumer actuales (RTX 4090 tiene 24GB); el tier de 3,1 bpw requiere 80 GiB+ y el de 4,2 bpw requiere 96 GiB, por lo que en todos los casos se necesita un clúster multi-GPU.
- Opciones de despliegue: VoltaXceed (motor específico para sm_70 con soporte de tipos VTQ). llama.cpp estándar no decodifica los tipos de tensor VTQ (66, 68, 69), por lo que no es una opción válida. No se mencionan vLLM, Ollama ni TGI como compatibles.
- Latencia y throughput estimados: no disponible en la información proporcionada. Se incluye un drafter DFly2.1 para decodificación especulativa, pero sin cifras de aceleración publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Hy4.1-flash-VTQ-5.1bpw | 220,26B totales / 12B activos | 1M | GGUF v3 VTQ (5,324 bpw efectivos) | Tencent Hy License 1.0 | Hugging Face (karwin7664) |
| VX-Hy4.1-flash-VTQ-4.2bpw | 220,26B totales / 12B activos | 1M | GGUF v3 VTQ (4,369 bpw efectivos) | Tencent Hy License 1.0 | Hugging Face (karwin7664) |
| VX-Hy4.1-flash-VTQ-3.1bpw | 220,26B totales / 12B activos | 1M | GGUF v3 VTQ (3,414 bpw efectivos) | Tencent Hy License 1.0 | Hugging Face (karwin7664) |
| tencent/Hy4.1-flash (original) | 220,26B totales / 12B activos | 1M | Pesos originales (revisión 0db3696...) | Tencent Hy License 1.0 | Hugging Face (tencent) |

La comparativa relevante es dentro de la propia familia de tiers VTQ: el tier 5.1bpw ofrece el mayor SQNR (28,367 dB frente a 22,312 dB del 4.2bpw y 16,172 dB del 3.1bpw) a cambio de mayor VRAM (112–128 GiB frente a 96 GiB y 80 GiB+ respectivamente). No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La licencia Tencent Hy License, Version 1.0 puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en producción.
- Incompatibilidad con llama.cpp estándar: los tipos de tensor VTQ (66, 68, 69) solo los decodifica VoltaXceed, lo que limita el ecosistema de herramientas disponibles.
- Requiere hardware Volta específicamente (sm_70); no está optimizado para Ampere, Ada ni Hopper.
- Dependencia de sidecars compartidos: sin descargar karwin7664/VX-Hy4.1-flash-Shared (Engram, Vision y drafter DFly2.1) el modelo no es funcional.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo LLM, es un riesgo presente en producción.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas: aunque la model card declara multilingüe, los idiomas listados explícitamente son inglés, chino, coreano y japonés; el rendimiento en castellano no está documentado.
- La cuantización de 5,324 bpw introduce pérdida medible en las capas MoE (28,367 dB de SQNR), inferior a la de las proyecciones densas (45,30 dB); en tareas sensibles a precisión numérica conviene validar el impacto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación en producción.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/karwin7664/VX-Hy4.1-flash-VTQ-5.1bpw
- Hugging Face (sidecars compartidos): https://huggingface.co/karwin7664/VX-Hy4.1-flash-Shared
- Hugging Face (modelo base): https://huggingface.co/tencent/Hy4.1-flash
- Tier 3.1bpw: https://huggingface.co/karwin7664/VX-Hy4.1-flash-VTQ-3.1bpw
- Tier 4.2bpw: https://huggingface.co/karwin7664/VX-Hy4.1-flash-VTQ-4.2bpw
- Repositorio VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Repositorio VTQ: https://github.com/wjsghk7664/VTQ
