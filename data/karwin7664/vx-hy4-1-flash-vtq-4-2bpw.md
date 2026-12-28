# karwin7664/VX-Hy4.1-flash-VTQ-4.2bpw

## Resumen

VX-Hy4.1-flash-VTQ-4.2bpw es una conversión cuantizada en formato GGUF v3 del modelo tencent/Hy4.1-flash, publicada por el usuario karwin7664. La cuantización emplea VTQ 1.0 (Volta Tensor-Core Lattice Quantization), un esquema de cuantización vectorial sin calibración, con un tamaño efectivo de 4,369 bits por peso. El resultado ocupa 79,13 GiB (84,97 GB) repartidos en cinco shards y está diseñado específicamente para GPUs NVIDIA Volta (sm_70), como la Tesla V100 y la Titan V.

El modelo base tencent/Hy4.1-flash es un transformer MoE de 220,26B parámetros totales y 12B activos, con 42 capas (41 de ellas MoE con 512 expertos enrutados, 16 activos y 1 compartido), atención MLA, iHC y una ventana de contexto de 1 millón de tokens. Es un modelo multimodal image-text-to-text orientado a conversación y despliegue multilingüe (en, zh, ko, ja).

Su relevancia radica en que permite ejecutar un modelo MoE de esta escala en hardware Volta, con una reducción de peso de BF16 a ~4,4 bpw manteniendo SQNR medidos de 22,31 dB en los expertos enrutados y 45,30 dB en las proyecciones densas. Requiere los motores de inferencia propios del ecosistema Xceed (VoltaXceed), ya que llama.cpp upstream no decodifica los tipos de tensor VTQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA e iHC (campo general.architecture = hy_v4_flash) |
| Parametros totales | 155,58B en los pesos del repo (220,26B en el modelo base según la model card) |
| Parametros activos | 12B (modelo base) |
| Longitud de contexto | 1M tokens (modelo base) |
| Tipos de cuantizacion | VTQ_T4 para expertos MoE enrutados, Q8_0 para proyecciones densas, BF16 para embeddings y LM head, F32 para control, routing, indexado e iHC |
| Idiomas soportados | en, zh, ko, ja, multilingüe |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | GGUF v3; 1.379 tensores core en 5 shards; 85,0 GB de repo |

## Arquitectura y entrenamiento

El modelo base emplea un transformer MoE con 42 capas, de las cuales 41 son capas MoE con 512 expertos enrutados, 16 activos y 1 experto compartido por capa. Incorpora atención MLA (Multi-head Latent Attention), iHC y un mecanismo denominado Engram con tablas de búsqueda de 120.832 entradas. El modelo también incluye un indexador comprimido y soporte de decodificación especulativa (etiqueta dfly2.1).

La cuantización VTQ 1.0 aplica superbloques canónicos de 128 elementos (tipo GGML 68) a las matrices gate, up y down de los expertos enrutados (123 tensores, 148,579B parámetros), con SQNR medido de 22,312 dB en el modelo completo frente a la fuente BF16 y un mínimo por capa de 22,311 dB. Las proyecciones densas (530 tensores, 6,182B parámetros) se mantienen en Q8_0 con SQNR medio de 45,30 dB y mínimo de 43,67 dB, incluyendo las proyecciones MLA q/k/v/o, la FFN densa (blk.0), los expertos compartidos y los engranajes engram_kv. Los embeddings y el LM head (0,742B parámetros) permanecen en BF16 sin pérdida, y 724 tensores (0,075B parámetros) de control, routing e iHC se conservan en F32.

No se dispone de información detallada sobre el dataset de entrenamiento, el número de tokens procesados ni sobre técnicas de RLHF o DPO utilizadas en el modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text (pipeline del modelo base).
- Procesamiento de conversaciones multilingües en inglés, chino, coreano, japonés y otros idiomas.
- Ventana de contexto de 1M tokens para tareas de contexto largo.
- Decodificación especulativa soportada (etiqueta speculative-decoding y dfly2.1).
- Capacidad de ejecución en GPUs Volta mediante los kernels cuantizados VTQ 1.0.
- Soporte de routing MoE con 512 expertos (16 activos por token) para mejorar la eficiencia de inferencia.
- No consta explicitamente soporte de tool calling, function calling ni uso como agente en la información disponible.

## Casos de uso

- Análisis de documentos extensos: gracias a la ventana de 1M tokens, el modelo puede procesar libros, contratos o código fuente completos sin fragmentación previa, manteniendo coherencia sobre el documento entero.
- Atención al cliente multilingüe: el soporte nativo de en, zh, ko y ja permite atender usuarios internacionales en un único modelo MoE con 12B parámetros activos, reduciendo el coste por token frente a modelos densos de tamaño comparable.
- Investigación con restricciones de hardware Volta: investigadores que dispongan de V100-16GB (6 tarjetas) o V100-32GB (3 tarjetas) pueden ejecutar un modelo de 220B parámetros en local usando VoltaXceed, sin necesidad de GPUs de arquitectura superior.
- Experimentación con cuantización: el repositorio documenta SQNR por capa y tipo de tensor, lo que permite estudiar el impacto de VTQ 1.0 frente a cuantizaciones estándar como Q4_K_M o Q8_0 en modelos MoE.
- Prototipado de asistentes conversacionales de contexto largo: un pipeline de conversación que mantenga historiales de cientos de miles de tokens puede desplegarse con el sharding de 5 ficheros y los sidecars compartidos del ecosistema Xceed.
- Evaluación de decodificación especulativa: la integración con dfly2.1 y los motores CUDAXceed permite medir mejoras de throughput en inferencia MoE con draft models en GPUs sm_70.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos medidos que aparecen en la model card son las métricas de cuantización:

| Metrica | Valor |
|---|---|
| SQNR expertos MoE enrutados (VTQ_T4) | 22,312 dB (minimo 22,311 dB) |
| SQNR proyecciones densas (Q8_0) | 45,30 dB de media (minimo 43,67 dB) |
| BPW efectivos | 4,369 |
| Tamano total core | 79,13 GiB (84,97 GB) en 5 shards |

## Requisitos de hardware

- VRAM recomendada: 96 GiB para mantener el core completo en VRAM con ~16,9 GiB de margen para KV cache (equivalente a 6× V100-16GB o 3× V100-32GB).
- RAM del sistema: 64+ GiB para las tablas Engram.
- GPU objetivo principal: NVIDIA Volta (sm_70), es decir, Tesla V100 y Titan V. El ecosistema incluye forks compatibles para Turing (sm_75), Ampere (sm_80/86), Ada (sm_89) y Blackwell (sm_100a/120a/121a).
- No cabe en GPUs consumer convencionales de 24 GB; sería necesario el sharding entre múltiples tarjetas o el uso de offloading a RAM/host.
- Opciones de despliegue: motores del ecosistema Xceed (CUDAXceed como hub unificado y VoltaXceed para sm_70). llama.cpp upstream no soporta los tipos de tensor VTQ (66, 68, 69).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No hay datos suficientes en la información disponible para comparar rendimiento con alternativas de la misma categoría. A efectos de referencia estructural, el modelo base tencent/Hy4.1-flash declara 220,26B parámetros totales, 12B activos y 1M de contexto, mientras que esta versión cuantizada ocupa 85 GB en GGUF con 4,369 bpw efectivos. Cualquier comparación con otros MoE cuantizados (por ejemplo, versiones GGUF Q4_K_M o Q8_0 del modelo base) requeriría datos de calidad y velocidad no disponibles aquí.

## Limitaciones y advertencias

- La cuantización VTQ 1.0 requiere motores propios (VoltaXceed, CUDAXceed); llama.cpp estándar no decodifica los tipos de tensor 66, 68 y 69.
- Dependencia de sidecars externos alojados en karwin7664/VX-Hy4.1-flash-Shared (64,52 GiB), sin los cuales el modelo no puede ejecutarse.
- SQNR de 22,31 dB en los expertos enrutados implica pérdida de precisión apreciable en los pesos cuantizados, con posible impacto en tareas sensibles a precisión numérica.
- Licencia tencent-hy-license: se debe revisar su texto antes de cualquier uso comercial; la ficha no detalla las restricciones exactas.
- Riesgo de alucinación y sesgos: no hay evaluaciones de seguridad o sesgo publicadas en la información disponible.
- El repo tiene 0 likes y 506 descargas, lo que indica un uso limitado y poca validación comunitaria.
- El pipeline image-text-to-text sugiere capacidad multimodal, pero no se documentan en la model card detalles sobre el procesador de imagen ni sobre cómo afecta la cuantización a los tensores de visión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Hy4.1-flash-VTQ-4.2bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash (revisión 0db369642c550cab91645d0c4a6bc1739da2ac0c)
- Sidecars compartidos: https://huggingface.co/karwin7664/VX-Hy4.1-flash-Shared
- Repositorio CUDAXceed (hub): https://github.com/wjsghk7664/CUDAXceed
- Repositorio VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Repositorio TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Repositorio AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Repositorio AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Repositorio BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta VTQ: https://github.com/wjsghk7664/VTQ
- Simulador GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Sponsors: https://github.com/sponsors/wjsghk7664
