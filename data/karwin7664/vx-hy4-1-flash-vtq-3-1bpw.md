# karwin7664/VX-Hy4.1-flash-VTQ-3.1bpw

## Resumen

VX-Hy4.1-flash-VTQ-3.1bpw es una cuantización GGUF v3 de tipo VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo tencent/Hy4.1-flash, desarrollada por el usuario karwin7664. El modelo base es un transformer MoE de 220,26 mil millones de parámetros totales con 12 mil millones activos, 42 capas (41 de ellas MoE con 512 expertos enrutados, 16 activos y 1 compartido), atención MLA, iHC y una ventana de contexto de 1M de tokens. La cuantización reduce el núcleo a 61,84 GiB (66,40 GB) repartidos en 4 shards, con una media efectiva de 3,414 bits por peso sobre los 155,58B de parámetros del núcleo.

Su relevancia radica en que está diseñada específicamente para GPUs NVIDIA Volta (sm_70: Tesla V100 y Titan V), hardware que queda fuera del soporte estándar de muchas herramientas de inferencia modernas. Emplea tipos de tensor GGUF nativos VTQ_T3 (tipo 66) que requieren el motor VoltaXceed, no siendo compatibles con llama.cpp estándar. Además, utiliza decodificación especulativa mediante el drafter DFly2.1 y un módulo Engram para memoria extendida.

La cuantización es calibración libre (calibration-free) y mantiene pérdidas medibles: SQNR de 16,172 dB en los expertos MoE enrutados (VTQ_T3) y 45,30 dB de media en proyecciones densas Q8_0, con embeddings y head en BF16 sin pérdida y 724 tensores de control en F32 sin pérdida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA, iHC y Engram (general.architecture = hy_v4_flash) |
| Parámetros totales | 220,26B (modelo base); 155,58B en el núcleo cuantizado |
| Parámetros activos | 12B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | VTQ_T3 (tipo GGUF 66) para expertos MoE; Q8_0 para proyecciones densas; BF16 para embeddings y LM head; F32 para control, routers, indexers e iHC |
| Idiomas soportados | en, zh, ko, ja, multilingüe |
| Licencia | Tencent Hy License, Version 1.0 (tencent-hy-license) |
| Formato de pesos | GGUF v3 (4 shards, 61,84 GiB / 66,40 GB) |
| Bits por peso efectivos | 3,414 bpw sobre el núcleo de 155,58B |
| Capas | 42 (41 capas MoE con 512 expertos enrutados, 16 activos + 1 compartido) |
| Tensores del núcleo | 1.379 |
| Decodificación especulativa | Sí, mediante drafter DFly2.1 (Q8_0, 0,85 GiB) |
| Hardware objetivo | NVIDIA Volta sm_70 (Tesla V100, Titan V) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4.1-flash es un transformer de mezcla de expertos (MoE) con 220,26B de parámetros totales y 12B activos. Consta de 42 capas, de las cuales 41 son capas MoE con 512 expertos enrutados, 16 activos por token y 1 experto compartido. Incorpora atención MLA (Multi-head Latent Attention), iHC (arquitectura de hiperconexiones) y un módulo Engram con tablas de búsqueda de 120.832 entradas destinado a memoria extendida fuera del núcleo principal. La ventana de contexto alcanza 1M de tokens.

La cuantización VTQ 1.0 (Volta Tensor-Core Lattice Quantization) es calibración libre y usa superbloques canónicos de 128 elementos. Los tensores se dividen en cuatro grupos de precisión: los expertos MoE enrutados (41 capas × 512 expertos, 148,579B de parámetros) se cuantizan a VTQ_T3 con SQNR medido de 16,172 dB frente al BF16 original; las proyecciones densas (530 tensores, 6,182B de parámetros, incluyendo q/k/v/o de MLA con kv_b_proj dividido en attn_k_b transpuesto y attn_v_b, FFN densa de blk.0, expertos compartidos y engram_kv fusionado) usan Q8_0 con SQNR medio de 45,30 dB; los embeddings y la LM head (0,742B) se mantienen en BF16 sin pérdida; y los 724 tensores de control (normas, routers, sesgos de expertos, pesos iHC, indexer comprimido, engram_gate, engram_conv y tablas Engram) se almacenan en F32 sin pérdida. No se documentan detalles sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto y conversación multiturno con contexto de hasta 1M de tokens.
- Razonamiento multilingüe en inglés, chino, coreano, japonés y otros idiomas.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con el sidecar de visión BF16 (0,97 GiB, 441 tensores).
- Decodificación especulativa mediante el drafter DFly2.1 (esquema versión 2) para acelerar la generación.
- Memoria extendida mediante el módulo Engram con tablas de búsqueda de 120.832 entradas (sidecar Q8_0 de 62,70 GiB con 63,361B de parámetros).
- Capacidad MoE con enrutamiento por token a 16 de 512 expertos, lo que reduce el coste computacional por token a 12B parámetros activos.

## Casos de uso

- Inferencia en hardware Volta heredado: el modelo está optimizado para GPUs Tesla V100 y Titan V (sm_70) mediante el motor VoltaXceed, permitiendo aprovechar clústeres de V100 existentes sin necesidad de migrar a GPU más recientes.
- Procesamiento de documentos extensos: la ventana de 1M de tokens permite analizar manuales técnicos, expedientes jurídicos o bases de código completas en una sola pasada sin troceado agresivo.
- Atención al cliente multilingüe: soporta inglés, chino, coreano y japonés, adecuado para servicio de soporte en mercados asiáticos y angloparlantes con conversaciones multiturno largas.
- Análisis de imágenes con texto: el pipeline image-text-to-text permite describir, clasificar o extraer información de imágenes en aplicaciones de accesibilidad o moderación de contenido.
- Generación asistida con decodificación especulativa: en entornos con latencia estricta, el drafter DFly2.1 acelera la generación manteniendo el modelo principal a 3,414 bpw.
- Investigación sobre cuantización de MoE: el modelo sirve como referencia reproducible para estudiar el impacto de VTQ_T3 frente a VTQ_T4 (22,312 dB) y VTQ_T5 (28,367 dB) en el mismo modelo base, con hashes SHA-256 publicados para verificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de calidad medidos son los ratios SQNR de la cuantización frente al BF16 original: expertos MoE VTQ_T3 a 16,172 dB (mínimo por capa 16,171 dB), proyecciones densas Q8_0 a 45,30 dB de media (mínimo 43,67 dB), y verificación independiente limpia en blk.1/blk.21/blk.41 de 16,12–16,23 dB. Los tensores BF16 y F32 verificados (output.weight, output_hc_fn, blk.0.hc_attn_fn, blk.41.hc_ffn_base) muestran max_diff = 0,0.

## Requisitos de hardware

- VRAM estimada para el núcleo: 61,84 GiB (66,40 GB) en 4 shards; se recomienda disponer de 80 GiB o más.
- Configuraciones de GPU objetivo: 5× V100-16GB o 3× V100-32GB para holgura; 4× V100-16GB en configuración ajustada.
- RAM de host: 64 GiB o más para el módulo Engram (sidecar de 62,70 GiB).
- Sidecars obligatorios adicionales: Vision BF16 (0,97 GiB) y DFly2.1 Q8_0 (0,85 GiB).
- No cabe en GPU de consumo: las GPUs consumer (RTX 4090 de 24 GB, etc.) no disponen de suficiente VRAM ni del soporte sm_70 requerido por los tipos de tensor VTQ.
- Motor de despliegue: exclusivamente VoltaXceed (sm_70). llama.cpp estándar no decodifica los tipos VTQ_T3..VTQ_T5 (66, 68, 69).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros (total/activo) | Contexto | Tamaño cuantizado | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| VX-Hy4.1-flash-VTQ-3.1bpw | 220,26B / 12B | 1M | 61,84 GiB (3,414 eff bpw) | Tencent Hy License 1.0 | Volta sm_70 (V100) |
| VX-Hy4.1-flash-VTQ-4.2bpw | 220,26B / 12B | 1M | 79,13 GiB (4,369 eff bpw) | Tencent Hy License 1.0 | Volta sm_70 (V100) |
| VX-Hy4.1-flash-VTQ-5.1bpw | 220,26B / 12B | 1M | 96,43 GiB (5,324 eff bpw) | Tencent Hy License 1.0 | Volta sm_70 (V100) |
| tencent/Hy4.1-flash (base) | 220,26B / 12B | 1M | BF16 original | Tencent Hy License 1.0 | GPU de datacenter |

Las tres variantes VTQ comparten el mismo modelo base y difieren únicamente en el nivel de cuantización de los expertos MoE: VTQ_T3 (SQNR 16,172 dB, 3,414 bpw), VTQ_T4 (SQNR 22,312 dB, 4,369 bpw) y VTQ_T5 (SQNR 28,367 dB, 5,324 bpw). No se han comparado en benchmarks de tareas estándar en la información disponible.

## Limitaciones y advertencias

- Compatibilidad restringida: los tipos de tensor VTQ_T3..VTQ_T5 (66, 68, 69) solo los decodifica VoltaXceed; llama.cpp estándar no es compatible, lo que limita la portabilidad.
- Dependencia de sidecars externos: se requieren tres archivos adicionales del repositorio VX-Hy4.1-flash-Shared (Engram Q8_0 de 62,70 GiB, Vision BF16 de 0,97 GiB y DFly2.1 Q8_0 de 0,85 GiB) además de los 4 shards del repositorio.
- Calidad de la cuantización: los expertos MoE en VTQ_T3 presentan un SQNR de 16,172 dB, notablemente inferior a las variantes VTQ_T4 (22,312 dB) y VTQ_T5 (28,367 dB); pueden producirse degradaciones en tareas sensibles a la precisión del enrutamiento.
- Licencia: Tencent Hy License 1.0 con restricciones de uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en producción.
- Idiomas: la documentación lista en, zh, ko, ja y «multilingüe» sin garantía de rendimiento en castellano; el soporte de idiomas no listados no está verificado.
- Riesgo de alucinación: no se dispone de evaluaciones de tasa de alucinación en la información disponible.
- Hardware: diseñado para Volta (sm_70); no se garantiza funcionamiento en arquitecturas Ampere, Hopper ni Blackwell con este motor.
- Repositorio con 0 descargas y 0 likes en el momento de la extracción de datos; la versión y el mantenimiento a largo plazo no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Hy4.1-flash-VTQ-3.1bpw
- Sidecars compartidos: https://huggingface.co/karwin7664/VX-Hy4.1-flash-Shared
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Variante 4,2 bpw: https://huggingface.co/karwin7664/VX-Hy4.1-flash-VTQ-4.2bpw
- Variante 5,1 bpw: https://huggingface.co/karwin7664/VX-Hy4.1-flash-VTQ-5.1bpw
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- VTQ 1.0: https://github.com/wjsghk7664/VTQ
