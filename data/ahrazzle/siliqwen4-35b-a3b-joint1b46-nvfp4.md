# ahrazzle/SiliQwen4-35B-A3B-Joint1b46-NVFP4

## Resumen
SiliQwen4-35B-A3B-Joint1b46-NVFP4 es una cuantizacion bit-exact de Qwen/Qwen4-35B-A3B (un modelo MoE de 35.000 millones de parametros totales y 3.000 millones activos) publicada por el usuario ahrazzle. El checkpoint empaqueta las 10.240 proyecciones de expertos enrutados del MoE (32.212.254.720 parametros repartidos en 40 capas x 256 expertos) en formato NVFP4 con un esquema que el autor denomina Joint1b x 4/6, con 5,5625 bits por peso y micro-bloques de 16 pesos. El resto de la columna vertebral (routers, expertos compartidos, proyecciones de atencion Gated DeltaNet y QSA, encoder de vision, normas, embeddings y cabeza LM) permanece en BF16 bit-identico.

El modelo base es multimodal (pipeline image-text-to-text) y de arquitectura MoE con atencion hibrida, orientado a generacion de texto, razonamiento, codigo y matematicas. La relevancia de esta release es que reduce la huella GPU de 66,094 GiB (BF16) a 26,954 GiB (2,45x) manteniendo routers y tabla PLE intactos, y anade TubeGuard, un monitor de margen top-2 de logits que permite detectar generaciones poco fiables en tiempo de inferencia. La licencia es Apache 2.0 y solo declara ingles como idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion hibrida (Gated DeltaNet + QSA), encoder de vision y tabla PLE de n-gramas hasheados |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B); 32.212.254.720 en expertos MoE enrutados |
| Parametros activos | 3B (segun nombre A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 Joint1b x 4/6 (5,5625 bpw, micro-bloque b=16, nibbles E2M1, escalas E4M3FN, FP16 mu, FP32 escalas globales por experto); resto en BF16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (17 shards, max 4,497 GB; 69,903 GB totales) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un Mixture-of-Experts con 40 capas y 256 expertos enrutados por capa, mas bloques de expertos compartidos. Combina atencion lineal de tipo Gated DeltaNet con QSA y dispone de un encoder de vision, lo que justifica el pipeline image-text-to-text. Incluye una tabla PLE (Positional Language Embedding) de n-gramas hasheados de 160M x 128 que en BF16 ocupa 40,960 GB y se mantiene en CPU sin comprimir.

Esta release no reentrena el modelo: aplica una cuantizacion post-entrenamiento especifica. Cada micro-bloque de 16 pesos resuelve una comparacion exacta tasa-distorsion entre una rama NVFP4 Adaptive 4/6 sin transformar y una rama MC-FWHT-16 (transformada FWHT ortonormal centrada en media) 4/6, almacenando el ganador en un bit de mascara empaquetado. Segun la model card, el 42,09% de los bloques usa la rama 4/6 directa y el 39,42% mantiene 4 escalas activas sobre 2.013.265.920 bloques. Los routers MoE (40 x mlp.gate.weight, 41,943 MB) se conservan bit-identicos en BF16 y verificados por SHA-256. La release anade TubeGuard, un monitor de margen top-2 de logits con calibracion tau_cal = 0,50, orientado a telemetria de inferencia.

## Capacidades
- Generacion de texto y razonamiento multi-paso en ingles.
- Resolucion de problemas matematicos y de codigo (la model card reporta pruebas con GSM8K y MBPP).
- Comprension de imagen y texto (pipeline image-text-to-text).
- Capacidad multimodal gracias al encoder de vision heredado del modelo base.
- Modo de generacion con cache (use_cache=True) verificado en 16 prompts.
- Telemetria TubeGuard: margen top-2 de logits por paso para detectar generaciones de baja confianza.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso
- Despliegue en GPU de consumo con 27 GiB de VRAM: la huella GPU-resident de 26,954 GiB permite cargar la columna vertebral en una GPU de 32 GB (por ejemplo RTX 5090) o en dos GPU de 24 GB, manteniendo la tabla PLE en CPU.
- Servicio de razonamiento matematico en produccion: el modelo se ha validado con prompts GSM8K y mantiene coherencia 16/16 en generacion codiciosa, adecuado para tutoring o resolucion de ejercicios en ingles.
- Generacion de codigo asistida: la validacion con MBPP y la preservacion bit-exacta de routers y atencion sugieren calidad cercana al modelo base; puede integrarse en pipelines de autocompletado.
- Monitorizacion de fiabilidad en produccion: TubeGuard expone el margen top-2 de logits (AUROC 0,9423 reportado) para marcar respuestas de baja confianza y derivar a revision humana.
- Analisis de imagenes con texto: al conservar el encoder de vision en BF16, puede usarse para tareas de image-text-to-text como descripcion o VQA en ingles.
- Investigacion en cuantizacion: el esquema Joint1b x 4/6 con mascaras por bloque y escalas por experto sirve como referencia reproducible para estudiar cuantizacion NVFP4 en MoE.
- Evaluacion de perplexidad y benchmarking: el checkpoint incluye gates de WikiText-2 (PPL 9,3132) que permiten reproducir comparativas frente a otras releases del autor.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia |
|---|---|---|
| WikiText-2 test PPL (32.768 tokens) | 9,3132 | 9,3132 ± 0,01 (|Δ| = 0,000047) |
| SQNR | 22,2630 dB | no disponible |
| Router flip rate | 47,50% en 39/39 capas | estrictamente menor que releases previas |
| TubeGuard AUROC | 0,9423 | +34,22 pp matched / +40,47 pp OOS 64-tok survival |
| Generacion codiciosa 16 prompts (GSM8K, ARC-Challenge, MBPP) | 16/16 coherentes, 0 NaN/Inf | 16/16 requerido |
| Carga en frio | 23,07 s, 26,954 GiB VRAM | 40 capas empaquetadas, 10 shards PLE en CPU |
| Telemetria TubeGuard (1.024 pasos) | margen medio 4,688, mediana 3,875, p10 0,375, esc 133/1024 (12,99%) | tau_cal = 0,50 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K accuracy) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: 26,954 GiB en GPU (columna vertebral empaquetada) mas 38,148 GiB de tabla PLE en CPU.
- GPU recomendadas: NVIDIA H200 (usada en la verificacion), A100 80 GB, H100 80 GB.
- GPU de consumo: cabe en RTX 5090 (32 GB) o en configuraciones multi-GPU de 24 GB; no cabe en una RTX 4090 de 24 GB en solitario.
- Almacenamiento: 69,903 GB en disco en 17 shards safetensors (max 4,497 GB).
- Opciones de despliegue: transformers con custom_code (unica libreria declarada); vLLM, llama.cpp, Ollama y TGI no disponibles en la informacion proporcionada.
- Latencia y throughput: carga en frio 23,07 s; generacion de 64 pasos por prompt en 174,2 s para 16 prompts (bs=1), equivalente a unos 10,9 s por prompt de 64 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Huella GPU | Licencia |
|---|---|---|---|---|---|
| SiliQwen4-35B-A3B-Joint1b46-NVFP4 (esta release) | 35B (3B activos) | no disponible | Joint1b x 4/6 NVFP4 + BF16 | 26,954 GiB | Apache 2.0 |
| SiliQwen-4-35B-A3B-v3-OnlineFWHT-4bit | 35B (3B activos) | no disponible | Online FWHT + 4-bit PC-WSC+DRQ + 4 capas INT8 | 23,532 GiB | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (BF16) | 35B (3B activos) | no disponible | BF16 | 66,094 GiB | Apache 2.0 |
| SiliQwen-4-35B-A3B-8GB-B2-Pro | 35B (3B activos) | no disponible | .slqw v4 | 8 GiB (objetivo) | Apache 2.0 |

Frente a la v3, esta release usa mas VRAM (26,954 frente a 23,532 GiB) pero mejora la perplexidad (9,3132 frente a 9,7502) y reduce la tasa de flip de routers en 39/39 capas. Frente al modelo base BF16 comprime 2,45x la columna vertebral GPU.

## Limitaciones y advertencias
- Solo soporta ingles; no se declaran otros idiomas.
- La tabla PLE de 40,960 GB permanece en CPU, por lo que el despliegue requiere RAM del sistema y gestion de pinning.
- La cuantizacion NVFP4 introduce perdida de precision frente a BF16 (PPL 9,3132 frente a referencia no publicada del modelo base).
- Riesgo de alucinacion no cuantificado en la informacion disponible; TubeGuard ayuda a detectarlo pero no lo elimina.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia enlazada que debe verificarse.
- Requiere custom_code en transformers; no hay soporte declarado para vLLM, llama.cpp ni Ollama.
- Los datos de parametros del repo no estan verificados por el recuento automatico de Hugging Face.
- El checkpoint se publico el 14 de diciembre de 2026 y tiene 0 descargas y 0 likes, sin validacion comunitaria independiente.
- No se han publicado benchmarks estandar (MMLU, HumanEval) que permitan comparar rendimiento downstream.

## Enlaces
- Hugging Face: https://huggingface.co/ahrazzle/SiliQwen4-35B-A3B-Joint1b46-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Paper referenciado: arxiv:2512.02010
- Release v1: https://huggingface.co/ahrazzle/SiliQwen-4-35B-A3B-8GB-B2-Pro
- Release v2: https://huggingface.co/ahrazzle/siliqwen4-v2-b2pro
- Release v3: https://huggingface.co/ahrazzle/SiliQwen-4-35B-A3B-v3-OnlineFWHT-4bit
