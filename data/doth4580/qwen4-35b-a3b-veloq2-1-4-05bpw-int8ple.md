# doth4580/Qwen4-35B-A3B-VeloQ2.1-4.05bpw-int8ple

## Resumen

Qwen4-35B-A3B-VeloQ2.1-4.05bpw-int8ple es un paquete de cuantización autocontenido publicado por el usuario doth4580 sobre el modelo multimodal Qwen/Qwen4-35B-A3B. El modelo base es un MoE híbrido de 56,82B parámetros totales con 34,9B en un backbone de 40 capas que combina Gated DeltaNet (GDN), QSA Sparse Attention, Hyper-Connections de 4 flujos y 256 expertos top-8 SwiGLU, más 20,5B parámetros de memoria N-gram Per-Layer Embedding (PLE) y un drafter especulativo MTP.0 incluido. Soporta contexto nativo de 256K y modalidad image-text-to-text.

La cuantización VeloQ2.1 reduce el peso en BF16 de 105,84 GiB (113,65 GB) a 41,66 GiB (44,73 GB) en disco, es decir, 2,54 veces menos, manteniendo el backbone no-MoE en BF16/FP32 sin cuantizar y aplicando Trellis Quantization TFP5 v5 al MoE enrutado a 4,0597 bits por peso. La tabla PLE se comprime a INT8 con escalas FP16 por grupos de 64 (132 bytes por fila) con un SNR global de 44,36 dB.

Su relevancia práctica es que el pack completo cabe en memoria en una única NVIDIA DGX Spark / GB10 de 128 GB (TP=1) con contexto de 256K y 32 carriles VMM concurrentes, ofreciendo entre 84 y 100 tok/s en decodificación por muestreo con MTP.0. El motor de inferencia es VeloEngine (velo_inference v0.9.3+), una librería custom, y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido: Gated DeltaNet (GDN) + QSA Sparse Attention + Hyper-Connections de 4 flujos + 256 expertos top-8 SwiGLU + PLE N-gram + MTP.0 |
| Parametros totales | 56,82B en el modelo base (34,9B backbone + 20,5B PLE); metadatos del Hub: 3.325.242.003 |
| Parametros activos | No disponible |
| Longitud de contexto | 256K (262.144 tokens) |
| Tipos de cuantizacion | VeloQ2.1-TFP5 v5 Trellis (4,0597 bpw efectivos en MoE: rx2=8 a 4,00 bpw y rx2=10 a 5,00 bpw); PLE en INT8 con escalas FP16 por grupo de 64; backbone no-MoE en BF16/FP32 con empaquetado bf12 sin pérdida |
| Idiomas soportados | en, zh, code |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (contenedores propietarios TFP5 .tffp5, tablas pw_v5_tables.bin, ple_ngram_int8.bin y shard_hashes.json) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE híbrido de 40 capas con dos mecanismos de atención complementarios: Gated DeltaNet (GDN) para proyecciones recurrentes y QSA Sparse Attention con indexador propio, conectados mediante Hyper-Connections de 4 flujos. El bloque MoE consta de 256 expertos con enrutamiento top-8 y activación SwiGLU, lo que da 768 matrices por capa (gate, up y down para cada experto). Se añade una memoria N-gram Per-Layer Embedding de 160.003.584 filas por 128 dimensiones (20,5B parámetros) y un drafter especulativo MTP.0 empaquetado para decodificación especulativa.

La cuantización VeloQ2.1 se calibró sobre un conjunto de calibración decontaminado denominado FragCal-DC (384 por 1024 tokens) con prosa multilingüe, código, matemáticas, trazas de razonamiento con etiquetas think y llamadas a herramientas. Se emplearon hessianos de entrada enrutados sin ponderar, CMPQ normalizado por traza con lambda=0.05, Viterbi de dos pasadas con L=16 para JointQ (99,50% de aceptación, 27,97 dB de H_SNR medio y 22,58 dB de W_SNR medio) y absorción de permutaciones de signo GHA sin coste en tiempo de ejecución. El 98,4% de las matrices enrutadas interiores usan rx2=8 (4,00 bpw) para mantener la ruta rápida de carga uint4 de 128 bits en SM12x, mientras que el 1,56% de expertos atípicos más sensibles se protegen a rx2=10 (5,00 bpw) y las capas de frontera y el drafter (L00, L01, L38, L39, MTP.0) se elevan a 4,3438 bpw.

## Capacidades

- Generación de texto multimodal image-text-to-text: el pipeline declarado es image-text-to-text.
- Razonamiento con modo de pensamiento: la calibración incluye trazas con etiquetas think.
- Generación de código: el dominio "code" figura entre los idiomas soportados.
- Llamadas a herramientas (tool calling): mencionado en la composición del conjunto de calibración.
- Decodificación especulativa mediante el drafter MTP.0 incluido, sin pérdida.
- Contexto largo de 256K tokens con 32 carriles VMM concurrentes.
- Multilingüe limitado a inglés y chino (más código).
- No se documentan capacidades explícitas de audio, visión detallada ni agentes multi-paso más allá de la etiqueta multimodal.

## Casos de uso

- Atención al cliente multilingüe en inglés y chino: con 256K tokens de contexto y 32 carriles concurrentes, un servidor VeloEngine en una DGX Spark puede mantener conversaciones multi-turno largas con historial extenso y 64K tokens de salida máxima configurados.
- Análisis de documentos e imágenes: al ser un modelo image-text-to-text, sirve para extraer información estructurada de capturas, diagramas o documentos escaneados acompañados de texto.
- Asistente de programación: el soporte de dominio code y de tool calling permite integrarlo en entornos de edición donde el modelo invoque APIs y genere parches.
- Evaluación de razonamiento matemático: las trazas con etiquetas think usadas en calibración indican que el modelo produce cadenas de razonamiento, útiles para problemas matemáticos y verificación paso a paso.
- Despliegue en borde o laboratorio con una sola GPU: al caber completo en una GB10 de 128 GB con TP=1, es adecuado para prototipos y demostraciones en un único nodo sin infraestructura de múltiples GPUs.
- Procesamiento por lotes con decodificación especulativa: MTP.0 incluido reduce la latencia por token en cargas de generación larga, útil en pipelines de resumen o generación de documentación.
- Escalado horizontal en clúster pequeño: las recetas TP=2, 3, 4, 6 y 8 con `shard_hashes.json` precomputado permiten arranque rápido sin rehashing en despliegues de varios nodos.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| H_SNR medio (Hessian-Weighted SNR) | 27,97 dB | Rango 26,66–32,28 dB en L00..L39 + MTP.0 |
| W_SNR medio (Weight SNR) | 22,58 dB | Rango 22,14–24,20 dB; mínimo global 17,44 dB |
| Tasa de aceptación JointQ | 99,50% | Viterbi dos pasadas L=16 + Stage-2 clamped-SwiGLU |
| Bitrate efectivo del MoE enrutado | 4,0597 bpw | rx2=8 base + rx2=10 de protección quirúrgica |
| SNR global de la tabla PLE INT8 G64 | 44,36 dB | +23,15 dB sobre NVFP4 y +12,58 dB sobre FP8 en PLE |
| Decodificación por muestreo en GB10 (TP=1) | ~84–100 tok/s | T=0,7, top_p=0,95, top_k=20, MTP.0 incluido |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible; las cifras anteriores son métricas de fidelidad de cuantización y rendimiento de inferencia.

## Requisitos de hardware

- VRAM estimada: el pack completo ocupa 41,66 GiB (44,73 GB) en disco y cabe en memoria en una GPU de 128 GB con PLE residente y 16 GB de pool KV lazy.
- GPU recomendadas: NVIDIA DGX Spark / GB10 de 128 GB en TP=1; escalado documentado a TP=2, 3, 4, 6 y 8 sobre nodos GB10. Las etiquetas mencionan Blackwell (SM12x) y RTX Blackwell.
- Cabe en GPU de consumo: no se documenta; el modelo en BF16 completo ocupa 105,84 GiB, por lo que no cabe en tarjetas consumer habituales, y el pack cuantizado de ~42 GiB teóricamente sí en una RTX 4090 de 24 GB no cabe.
- Opciones de despliegue: VeloEngine (velo_inference v0.9.3+), con servidor HTTP en el puerto 9000 y nodos de peer en 29500 para TP>1. No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~84–100 tok/s por flujo único en GB10 con decodificación por muestreo a T=0,7 y MTP.0 incluido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16 base) | 56,82B totales | 256K | Referencia de precisión completa | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-VeloQ2.1-4.05bpw-int8ple | 56,82B totales equivalentes | 256K | 27,97 dB H_SNR, 99,50% aceptación JointQ, ~84–100 tok/s en GB10 | Apache 2.0 | Hugging Face (este pack) |
| Alternativas de cuantización del mismo base (NVFP4, FP8) | 56,82B equivalentes | 256K | PLE NVFP4 y FP8 tienen 23,15 y 12,58 dB menos de SNR que este pack | Apache 2.0 | No disponible en detalle |

## Limitaciones y advertencias

- Modelo de 0 descargas y 0 likes en Hugging Face; sin validación de comunidad ni resultados de tareas publicados.
- Requiere VeloEngine (velo_inference v0.9.3+), una librería custom, y formatos propietarios (.tffp5, tablas pw_v5_tables.bin, ple_ngram_int8.bin); no es portable a vLLM, llama.cpp ni Transformers estándar.
- La etiqueta "pipeline: image-text-to-text" declara multimodalidad, pero no se detallan los requisitos de visión ni benchmarks de imagen.
- Idiomas limitados a inglés, chino y código; las métricas de calidad en otros idiomas, incluido español, no están documentadas y el riesgo de degradación es real.
- Todos los datos de fidelidad (SNR, aceptación Viterbi) son autoinformados por el autor de la conversión; no hay evaluación independiente.
- La cuantización a 4,0597 bpw en el MoE puede introducir degradación en tareas sensibles que no se manifiesten en SNR ponderado por Hessiano.
- Riesgo de alucinación inherente al modelo base; sin benchmarks de razonamiento o verdad factual verificados no es recomendable usarlo como fuente de verdad en producción.
- El drafter MTP.0 y la decodificación especulativa agregan complejidad operativa que puede afectar la reproducibilidad.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base Qwen/Qwen4-35B-A3B, que no se detallan en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doth4580/Qwen4-35B-A3B-VeloQ2.1-4.05bpw-int8ple
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper referenciado: https://arxiv.org/abs/2612.01389
- Paper referenciado (etiqueta): arxiv:2612.02036
- No se encontraron otros enlaces en la información disponible (repositorio de VeloEngine, demo ni blog).
