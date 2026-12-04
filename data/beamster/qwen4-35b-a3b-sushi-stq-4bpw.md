# beamster/Qwen4-35B-A3B-Sushi-STQ-4bpw

## Resumen

Qwen4-35B-A3B-Sushi-STQ-4bpw es una cuantización del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. Esta versión concreta la publica el usuario beamster bajo el framework Sushi, un runtime de inferencia optimizado para Apple Silicon. El objetivo es claro: hacer viable un MoE de aproximadamente 31.000 millones de parámetros reales en memoria unificada de equipos Mac, reduciendo el peso residente en GPU a 18,41 GiB mediante cuantización trellis de 4,0 y 6,0 bits por peso.

La relevancia de esta ficha radica en que el modelo base Qwen4-35B-A3B incorpora innovaciones arquitectónicas notables (expertos enrutados en 40 capas con 256 expertos cada una, capas MTP de borrador especulativo, torre de visión y una tabla n-gram PLE de 38,15 GiB que se mantiene en SSD). El trabajo de beamster combina cuantización selectiva por componente con decodificación especulativa MTP y cuantización de KV cache, logrando tasas de decodificación de 204,7 tok/s en un M4 Max de 128 GB con contexto de 4k.

No obstante, conviene ser prudente: el repositorio tiene 0 descargas y 0 likes, fue creado en diciembre de 2026 y no incluye pipeline declarado ni idiomas soportados. La model card proporciona métricas internas de calidad (KLD) y throughput, pero no benchmarks estándar como MMLU o HumanEval. Es, por tanto, una ficha basada en la información declarada por el autor, no verificada de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con 40 capas y 256 expertos enrutados por capa; incluye capa MTP de borrador especulativo (QSA+MoE), torre de visión y tabla n-gram PLE |
| Parametros totales | 30.937.951.635 (dato real de safetensors) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | 1.048.576 tokens (1M), segun la model card |
| Tipos de cuantizacion | STQ PAIR1 K4.0 (expertos enrutados, 4,0 bpw trellis), STQ SPEC1 K6.0 (tronco denso + lm_head, 6,0 bpw trellis), 8-bit affine (embed_tokens, HC, puertas GDN, proyecciones PLE, MTP denso), BF16/F32 (torre de vision, routers y norms), BF16 (tabla n-gram PLE) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx); repo de 64,4 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas, cada una con 256 expertos enrutados, lo que da lugar a un total de 30.937.951.635 parámetros reales. La arquitectura incorpora varios componentes poco habituales: una capa MTP (multi-token prediction) de tipo QSA+MoE que actúa como borrador especulativo; una torre de visión que se conserva sin cuantizar en BF16/F32; puertas GDN (probablemente gated delta networks o similar) y proyecciones PLE; y una tabla n-gram PLE de 128 shards en BF16 que ocupa 38,15 GiB y reside exclusivamente en SSD mediante mmap y pread fragmentado.

El proceso de cuantización es el núcleo del trabajo de beamster. Los expertos enrutados se cuantizan a 4,0 bits por peso con trellis y alineación KL de extremo a extremo (formato PAIR1), mientras que el tronco denso y el lm_head se llevan a 6,0 bpw (formato SPEC1). Los embeddings, puertas y proyecciones se mantienen en 8 bits affine con group_size 64/128. Los routers y norms permanecen en BF16/F32 para preservar la precisión del enrutamiento. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base, más allá de lo que declare la model card de Qwen.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de hasta 1.048.576 tokens, según la model card.
- Capacidad de visión: la torre de visión se preserva sin cuantizar, por lo que el modelo mantiene entrada multimodal de imágenes.
- Decodificación especulativa mediante capa MTP, que acelera la generación (hasta 211,6 tok/s en 8k en M4 Max 128 GB).
- Cuantización de KV cache a 8 bits, lo que permite sostener el contexto de 1M dentro de 38,23 GiB de presupuesto GPU.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- Modo thinking o etiquetas think: no disponible.
- Optimizado para Apple Silicon mediante el runtime Sushi (mlx).

## Casos de uso

- Asistente de código en local sobre Mac: con 18,41 GiB de pesos residentes y decodificación de ~200 tok/s en M4 Max, permite autocompletado y generación de funciones en un portátil de gama alta sin depender de la nube.
- Análisis de documentos largos: la ventana de 1M tokens permite procesar libros completos, expedientes o bases de código extensas en una sola pasada, con KV cache cuantizada a 8 bits para no desbordar la memoria unificada.
- Procesamiento multimodal de capturas y diagramas: la torre de visión sin cuantizar permite describir imágenes, extraer texto de capturas y razonar sobre diagramas técnicos en flujos de documentación.
- Prototipado de agentes con razonamiento multi-paso: la capa MTP acelera la generación de cadenas de pensamiento y llamadas a herramientas en entornos de desarrollo sobre Apple Silicon.
- Investigación en cuantización: el modelo sirve como banco de pruebas para estudiar el impacto de STQ 4,0/6,0 bpw con alineación KL, comparando KLD y acuerdo top-1 frente a la referencia BF16.
- Despliegue en estaciones de trabajo Mac para equipos pequeños: al no requerir GPU dedicada, permite servir un MoE de ~31B en un estudio o laboratorio con M4 Max o M3 Ultra de 128 GB o más.
- Generación de documentación técnica y resúmenes de repositorios: el contexto largo y el rendimiento de prefill (4.677 tok/s en 4k) facilitan ingerir grandes volúmenes de texto y producir resúmenes estructurados.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K). Sí reporta métricas internas de calidad y throughput:

| Metrica | Valor |
|---|---|
| KLD media vs BF16 (fixture 8cat, 16x512) | 0,049943 |
| Acuerdo top-1 vs BF16 (8cat) | 93,68% |
| KLD media vs BF16 (code8-prose8, 16x512) | 0,035642 (0,036890 completo) |
| Acuerdo top-1 vs BF16 (code8-prose8) | 94,34% |
| Prefill 4k (M4 Max 128 GB) | 4.677 tok/s |
| TTFT 4k | 0,91 s |
| Decode 4k (MTP) | 204,7 tok/s |
| Prefill 8k | 4.386 tok/s |
| TTFT 8k | 1,01 s |
| Decode 8k (MTP) | 211,6 tok/s |
| Prefill 16k | 3.958 tok/s |
| TTFT 16k | 2,14 s |
| Decode 16k (MTP) | 177,6 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Pesos residentes en GPU: 18,41 GiB (15,15 GiB expertos enrutados + 2,27 GiB tronco/lm_head/embed_tokens + 442,4 MiB MTP + 576,1 MiB visión).
- Presupuesto total del modelo con arenas y márgenes: 21,30 GiB.
- Contexto completo de 1M tokens con kv-quant=8, mtp=on y vision=on: 38,23 GiB de GPU.
- Tamaño en disco: 56,82 GiB (18,67 GiB de pesos + 38,15 GiB de shards n-gram PLE en BF16, solo SSD).
- Hardware recomendado: Apple Silicon con memoria unificada de al menos 64 GB para contexto corto y de 128 GB para contexto de 1M. El benchmark se ejecutó en M4 Max de 128 GB.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el runtime Sushi y la librería mlx están orientados a Apple Silicon, por lo que no se documenta soporte CUDA.
- Cabe en GPU de consumo: no aplica en el sentido tradicional; requiere memoria unificada de Mac, no VRAM de tarjeta gráfica.
- Opciones de despliegue: runtime Sushi (comandos sushi memory-bill, sushi kld compare, sushi bench) sobre mlx; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: TTFT de 0,91 s a 4k y 2,14 s a 16k; decodificación entre 177,6 y 211,6 tok/s con MTP en M4 Max 128 GB.

## Comparativa con modelos similares

No se dispone de datos verificables de modelos comparables en la información proporcionada. Como referencia cualitativa, se puede contrastar con el modelo base sin cuantizar y con otras cuantizaciones del mismo:

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 30.937.951.635 | 1M (segun version cuantizada) | apache-2.0 | safetensors BF16 | Hugging Face (Qwen) |
| Qwen4-35B-A3B-Sushi-STQ-4bpw | 30.937.951.635 | 1M | apache-2.0 | safetensors MLX/STQ | Hugging Face (beamster), 0 descargas |
| Otras cuantizaciones de Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen alternativas de la misma categoría (MoE ~31B con visión y contexto 1M para Apple Silicon) con datos públicos en la información disponible.

## Limitaciones y advertencias

- Repositorio sin tracción: 0 descargas y 0 likes; no hay validación comunitaria ni reportes independientes de calidad.
- Métricas de calidad internas: la KLD y el acuerdo top-1 se midieron con configuraciones concretas (kv-quant off, qwen-gdn 32, sin MTP, ctx 8192); el comportamiento en otras configuraciones puede diferir.
- Dependencia del runtime Sushi y de mlx: no hay soporte documentado para CUDA, vLLM, llama.cpp, Ollama o TGI, lo que limita el despliegue a Apple Silicon.
- Requisito de almacenamiento elevado: 56,82 GiB en disco, de los cuales 38,15 GiB son shards n-gram PLE que deben residir en SSD y no caben en memoria.
- Idiomas no declarados: se desconoce el soporte multilingüe real y la calidad por idioma.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan evaluaciones de fidelidad factual.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los componentes derivados.
- Contexto de 1M: aunque se declara soporte, la calidad en la parte alta de la ventana no está evaluada en la model card.
- Parámetros activos no confirmados: el sufijo A3B sugiere ~3B activos, pero no se aporta el dato exacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beamster/Qwen4-35B-A3B-Sushi-STQ-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Sushi: https://github.com/beamivalice/sushi
