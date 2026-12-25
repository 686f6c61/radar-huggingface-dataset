# karwin7664/VX-Hy4.1-flash-VTQ-4.2bpw

## Resumen

VX-Hy4.1-flash-VTQ-4.2bpw es una conversión cuantizada en formato GGUF v3 mediante VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo tencent/Hy4.1-flash, publicada por el usuario karwin7664. El modelo base es un transformer MoE de 220,26B de parámetros totales (155,58B en el núcleo cuantizado) con 12B de parámetros activos, 42 capas (41 de ellas MoE con 512 expertos enrutados, 16 activos más 1 compartido), atención MLA, iHC y una ventana de contexto de 1M de tokens.

La conversión está específicamente optimizada para GPUs NVIDIA Volta (sm_70: Tesla V100 y Titan V) mediante el motor VoltaXceed y el códec VTQ 1.0. El resultado ocupa 79,13 GiB (84,97 GB) repartidos en 5 shards, con una tasa efectiva de 4,369 bits por peso sobre el núcleo, y requiere sidecars adicionales (Engram, visión y drafter DFly2.1) alojados en un repositorio compartido aparte.

Su relevancia radica en que permite ejecutar un modelo MoE multimodal de más de 200B parámetros en hardware Volta de segunda mano sin calibración, algo que las cuantizaciones estándar de llama.cpp no permiten decodificar (los tipos VTQ_T3..VTQ_T5 no son compatibles con el upstream).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA (Multi-head Latent Attention), iHC y Engram; arquitectura GGUF `hy_v4_flash` |
| Parametros totales | 220,26B en el modelo base; 155,58B en el núcleo cuantizado; 155.577.737.805 según metadatos del Hub |
| Parametros activos | 12B |
| Longitud de contexto | 1M de tokens |
| Tipos de cuantizacion | VTQ_T4 (GGML type 68, superbloques de 128 elementos) para MoE; Q8_0 para proyecciones densas y Engram; BF16 sin pérdida para embeddings y LM head; F32 sin pérdida para routers, normas e iHC |
| Idiomas soportados | Inglés (en), chino (zh), coreano (ko), japonés (ja) y multilingüe |
| Licencia | tencent-hy-license (Tencent Hy License, Version 1.0) |
| Formato de pesos | GGUF v3 (5 shards; 79,13 GiB / 84,97 GB; 4,369 bpw efectivos) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4.1-flash tiene 220,26B de parámetros totales con 12B activos. Su arquitectura combina 42 capas, de las cuales 41 son capas MoE con 512 expertos enrutados (16 activos y 1 compartido por token), atención MLA, iHC y un módulo Engram con tablas de búsqueda de 120.832 entradas y un gate doblado (`engram_gate`) junto con `engram_conv`. El motor VoltaXceed añade un drafter DFly2.1 para decodificación especulativa. La ventana de contexto declarada es de 1M de tokens.

Los datos de entrenamiento del modelo base no están disponibles en la información proporcionada: no se indican el volumen de tokens, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La cuantización VTQ 1.0 es «calibration-free» y utiliza superbloques canónicos de 128 elementos, con mediciones de SQNR frente al BF16 original de 22,312 dB en los tensores MoE (mínimo por capa de 22,311 dB), 45,30 dB de media en las proyecciones densas Q8_0 (mínimo 43,67 dB) y 0,0 de diferencia máxima en los tensores BF16/F32 sin pérdida. El núcleo tiene 1.379 tensores.

## Capacidades

- Generación de texto y razonamiento multi-turno con 1M de tokens de contexto.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`), con sidecar de visión BF16 sin pérdida de 0,97 GiB.
- Capacidad multilingüe en inglés, chino, coreano, japonés y otros idiomas.
- Decodificación especulativa mediante drafter DFly2.1 (Q8_0, 96 tensores).
- Memoria Engram externa de 63,361B de parámetros en Q8_0 (62,70 GiB), gestionada en RAM del host.
- No se documentan en la información disponible capacidades específicas de tool calling, function calling, agentes o modo de razonamiento con etiquetas think.

## Casos de uso

- Inferencia de un MoE de 220B en infraestructura Volta existente: el modelo está diseñado para ejecutarse completo en memoria de GPU usando 6× V100-16GB o 3× V100-32GB, aprovechando los Tensor Cores sm_70 mediante VTQ sin recalibración.
- Atención al cliente multilingüe: el contexto de 1M de tokens permite mantener conversaciones extensas con historial completo en inglés, chino, coreano y japonés sin truncar.
- Procesamiento de documentos largos con imágenes: el pipeline image-text-to-text junto con la ventana de 1M permite analizar informes, contratos o expedientes que combinan texto extenso y figuras.
- Generación de texto en producción con memoria externa: el módulo Engram, desacoplado en 64,52 GiB de sidecars, permite escalar el conocimiento de base sin duplicar pesos entre las distintas variantes (3,1 / 4,2 / 5,1 bpw).
- Servicio de chat con decodificación especulativa: el drafter DFly2.1 reduce la latencia en generación autoregresiva, útil en apis conversacionales donde el coste por token depende del throughput.
- Evaluación comparativa de cuantizaciones: las tres variantes publicadas (3,1 / 4,2 / 5,1 bpw) con SQNR medido permiten estudiar el compromiso fidelidad/hardware en modelos MoE de gran tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Únicamente constan métricas de fidelidad de cuantización:

| Metrica | Valor |
|---|---|
| SQNR MoE (VTQ_T4, modelo completo) | 22,312 dB (mínimo por capa 22,311 dB) |
| SQNR proyecciones densas Q8_0 | 45,30 dB de media (mínimo 43,67 dB) |
| SQNR Engram Q8_0 | 45,41 dB |
| SQNR drafter DFly2.1 Q8_0 | 45,34 dB |
| Verificación independiente VTQ (blk.1/21/41) | 22,28–22,35 dB |
| Tensores BF16/F32 sin pérdida | max_diff = 0,0 |

## Requisitos de hardware

- VRAM estimada: 96 GiB para el núcleo completo (6× V100-16GB o 3× V100-32GB), con aproximadamente 16,9 GiB de margen para KV.
- RAM del host: 64+ GiB, necesarios para el sidecar Engram (62,70 GiB).
- GPUs compatibles: Tesla V100 (16GB y 32GB), Titan V; arquitectura Volta sm_70, requisito de los tipos VTQ.
- No cabe en GPUs de consumo (RTX 4090, etc.): el núcleo solo ocupa 79,13 GiB y requiere sm_70.
- Despliegue: exclusivamente con el motor VoltaXceed (sm_70); llama.cpp upstream no decodifica los tipos VTQ_T3..VTQ_T5 (66, 68, 69). Ollama y vLLM no son compatibles según la información disponible.
- Latencia y throughput: no disponibles; existe un drafter DFly2.1 para decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| VX-Hy4.1-flash-VTQ-4.2bpw | 220,26B totales / 12B activos | 1M | GGUF v3 VTQ | tencent-hy-license | Volta sm_70, 96 GiB |
| VX-Hy4.1-flash-VTQ-3.1bpw | 220,26B / 12B activos | 1M | GGUF v3 VTQ | tencent-hy-license | Volta, 80 GiB+ (SQNR 16,172 dB) |
| VX-Hy4.1-flash-VTQ-5.1bpw | 220,26B / 12B activos | 1M | GGUF v3 VTQ | tencent-hy-license | Volta, 112–128 GiB (SQNR 28,367 dB) |
| tencent/Hy4.1-flash (base) | 220,26B / 12B activos | 1M | Pesos originales | tencent-hy-license | No disponible |

No hay en la información disponible comparativas con modelos de otras familias (Llama, Qwen, DeepSeek, etc.).

## Limitaciones y advertencias

- Compatibilidad restringida: los tipos GGUF VTQ (66, 68, 69) solo los decodifica VoltaXceed; llama.cpp estándar falla al cargarlos.
- Requisito estricto de GPU Volta: no funciona en Ampere, Ada, Hopper ni en CPU, según la documentación del repositorio.
- Dependencia de sidecars: sin los 64,52 GiB de VX-Hy4.1-flash-Shared (Engram, visión y drafter) el modelo no es funcional.
- Pérdida de fidelidad en MoE: la SQNR de 22,312 dB en los 148,579B de parámetros MoE es notablemente inferior a las proyecciones densas (45,30 dB), con riesgo de degradación en tareas sensibles a los expertos.
- Licencia Tencent Hy 1.0: existen condiciones específicas para uso comercial que deben revisarse en el archivo LICENSE antes de desplegar en producción.
- Sesgos: no se documentan en la información disponible; el modelo base puede heredar sesgos de sus datos de entrenamiento, no detallados.
- Riesgo de alucinación: no cuantificado; el contexto de 1M incrementa la exposición a errores en ventanas muy largas sin datos de evaluación publicados.
- Idiomas: la cobertura se limita a en, zh, ko, ja y multilingüe sin garantías ni evaluaciones por idioma.
- Versión temprana: el repositorio se creó el 24 de diciembre de 2026 y tenía 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Hy4.1-flash-VTQ-4.2bpw
- Sidecars compartidos: https://huggingface.co/karwin7664/VX-Hy4.1-flash-Shared
- Variante 3,1 bpw: https://huggingface.co/karwin7664/VX-Hy4.1-flash-VTQ-3.1bpw
- Variante 5,1 bpw: https://huggingface.co/karwin7664/VX-Hy4.1-flash-VTQ-5.1bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Códec VTQ: https://github.com/wjsghk7664/VTQ
