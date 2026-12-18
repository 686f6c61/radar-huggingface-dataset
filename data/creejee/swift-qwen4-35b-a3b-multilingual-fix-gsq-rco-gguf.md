# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF es una recopilación de cuantizaciones GGUF (formato para llama.cpp y derivados) de un modelo Qwen4 de arquitectura MoE con 35B de parámetros totales y 3B activos, fusionado a partir de ukisai/Swift-Qwen4-35B-A3B con dos LoRA correctivos: Baguvics langleak-fix (scale 1.0, 190 módulos del tronco) y LPFchan Multilingual-Fix v3.2 (rank 37, scale 0.80, aplicado sobre lm_head). La fusión se realiza en una sola pasada FP32 desde BF16 puro y se almacena uniformemente en Q8_0, evitando la doble cuantización en las capas modificadas. El resultado se presenta en cuatro niveles de cuantización GSQ-RCO (IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S) más un shard opcional Q8_0 para la capa PLE.

El paquete está orientado a despliegue local en equipos con 8-24 GB de VRAM y 32-64 GB de RAM, manteniendo el bloque MTP de borrador (blk.40) para decodificación especulativa y el proyector multimodal BF16 (mmproj) para tareas image-text-to-text. Su relevancia radica en ofrecer una alternativa lista para llama.cpp, LM Studio, Ollama, Unsloth y Strata sin necesidad de re-fusionar LoRA ni de re-cuantizar capas críticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas GDN/atención (formato qwen4exp) y bloque MTP |
| Parametros totales | 56.376.690.560 (metadatos Hub); etiqueta del modelo: 35B-A3B |
| Parametros activos | 3B (según etiqueta A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S (tronco); IQ4_NL y Q8_0 (PLE); Q8_0 (tensores modificados); BF16 (mmproj) |
| Idiomas soportados | no disponible (etiqueta korean y multilingual-fix) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (multishard + mmproj) |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo Qwen4 con 35B de parámetros totales y 3B activos, con bloques GDN/atención mapeados al formato `qwen4exp` de GGUF. Sobre esta base se aplican dos LoRA: Baguvics langleak-fix (190 módulos del tronco, scale 1.0) y LPFchan Multilingual-Fix v3.2 (rank 37, scale 0.80, sobre lm_head). La fusión se hace en FP32 a partir de tensores BF16 puros y se cuantiza una sola vez a Q8_0, cubriendo los 130 tensores del tronco más `output.weight` (131 tensores Q8_0). También se actualizan a Q8_0 los tensores BF16 de `attn_k.weight`, `attn_v.weight` y `ssm_beta_alpha.weight`, eliminando tensores flotantes residuales en tronco y cabeza.

La cuantización de expertos sigue el método GSQ-RCO de ISTA-DASLab (asignación por niveles de precisión a expertos), con 2.75 bpw (IQ2_S), 3.00 bpw (Q2_K_XL), 3.25 bpw (IQ3_XXS) y 3.50 bpw (IQ3_S). Se conserva el bloque MTP de borrador (`blk.40`) del 7 de diciembre y se separa la capa PLE (Per-Layer Embedding) en un segundo shard IQ4_NL de 10.73 GiB, con opción de sustituirlo por un shard Q8_0 de 20.27 GiB en hosts con 64 GB+ de RAM. Los datos de entrenamiento originales (tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso.
- Capacidad multimodal image-text-to-text mediante el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf`.
- Decodificación especulativa mediante el bloque MTP (`blk.40`) preservado en el shard 1.
- Correcciones específicas de multilingüismo (LoRA Multilingual-Fix v3.2) y de fuga de idioma (langleak-fix).
- Soporte de tool calling y function calling: no disponible explícitamente en la información.
- Soporte de agentes: no disponible explícitamente en la información.
- Capacidades de visión: sí, por el pipeline image-text-to-text y el shard mmproj.
- Idiomas: no disponible (etiquetas korean y multilingual-fix sugieren cobertura multilingüe con foco en coreano).

## Casos de uso

- Asistente multimodal local en estación de trabajo: con 16-24 GB de VRAM se puede cargar IQ3_XXS o IQ3_S junto con el mmproj BF16 para consultas sobre imágenes y texto en un único proceso llama.cpp.
- Atención al cliente multilingüe en servidor con 64 GB de RAM: usando el shard PLE Q8_0 y la corrección Multilingual-Fix se reduce la fuga de idioma en conversaciones multi-turno.
- Generación de código en pipelines locales: IQ3_S maximiza la precisión en código y razonamiento bajo 16 GB de VRAM, integrándose con llama.cpp o Ollama en flujos de desarrollo.
- Prototipado de agentes con decodificación especulativa: al conservar `blk.40` MTP, se puede activar speculative decoding en llama.cpp para reducir latencia en tareas de razonamiento largo.
- Despliegue en portátiles con 8-12 GB de VRAM y 32 GB de RAM: IQ2_S o Q2_K_XL con PLE en RAM del host permiten ejecutar el MoE activando solo 3B por token.
- Evaluación de cuantizaciones GSQ-RCO: el paquete permite comparar IQ2_S, Q2_K_XL, IQ3_XXS e IQ3_S con la misma fusión base para medir impacto de bpw en calidad.
- Integración en LM Studio u Ollama para uso de escritorio con visión: el shard mmproj y los GGUF son directamente consumibles por estas herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card referencia gráficas upstream de ISTA-DASLab (assets/plots/Qwen4-35B-A3B-benchmarks_bars.png) pero no incluye cifras numéricas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada (shard 1 + PLE IQ4_NL): 23.91 GiB (IQ2_S), 24.85 GiB (Q2_K_XL), 25.81 GiB (IQ3_XXS), 26.75 GiB (IQ3_S) en total; el shard 1 solo ocupa 13.19-16.02 GiB y el PLE puede residir en RAM del host.
- GPU recomendadas: RTX 4060 Ti / 4080 / 5070 Ti (16 GB) para IQ3_XXS o IQ3_S; RTX 3090 / 4090 / 5090 laptop (20-24 GB) para IQ3_S con PLE parcialmente en VRAM.
- Consumer GPU: sí, desde 8-12 GB de VRAM con IQ2_S/Q2_K_XL manteniendo PLE en RAM; 16 GB es el punto óptimo según el autor.
- Opciones de despliegue: llama.cpp, Unsloth, LM Studio, Ollama, Strata (v0.2.29+) y Basalt.
- Latencia y throughput: no disponible; el bloque MTP (`blk.40`) permite decodificación especulativa para reducir latencia.
- Requisito de RAM: 32 GB para configuraciones compactas; 64 GB+ para el shard PLE Q8_0 (20.27 GiB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF | 35B totales / 3B activos (56.376.690.560 pesos en Hub) | no disponible | apache-2.0 | GGUF multishard + mmproj | Fusión de dos LoRA, Q8_0 uniforme en capas modificadas, MTP preservado |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B | no disponible | no disponible | BF16 (base) | Modelo base sin las LoRA correctivas |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / 3B | no disponible | no disponible | GGUF GSQ-RCO | Cuantizaciones GSQ-RCO sin las LoRA de langleak y multilingüe |
| Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA | LoRA | no disponible | no disponible | LoRA | Corrección de fuga de idioma |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA (rank 37) | no disponible | no disponible | LoRA | Corrección multilingüe v3.2 sobre lm_head |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información; las cuantizaciones de 2-3 bits (IQ2_S, Q2_K_XL) pueden degradar la fidelidad respecto al BF16 original pese a la fusión Q8_0 de las capas modificadas.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; la cobertura de idiomas no está listada, aunque las etiquetas sugieren foco en coreano y multilingüismo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las licencias de los modelos base y LoRA upstream (ukisai, ISTA-DASLab, Baguvics, LPFchan) no están confirmadas en la información proporcionada.
- Caveat de producción: el shard PLE debe emparejarse correctamente (IQ4_NL por defecto o Q8_0 renombrado); un emparejamiento incorrecto impide la carga. El bloque MTP `blk.40` está preservado y debe respetarse si se usa decodificación especulativa. La fusión se realizó en FP32 desde BF16 puro; la fidelidad medida reporta coseno medio 0.999977 en 130 tensores del tronco, pero el impacto en benchmarks finales no está publicado.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- GSQ-RCO upstream: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Informe de fidelidad: verification/fidelity_report.json (incluido en el repositorio)
- Asignación de expertos RCO: tensor-allocation/ (incluido en el repositorio)
