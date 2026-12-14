# ghitatruongle/GHM_V1_Preview-GGUF

## Resumen

GHM V1 Preview GGUF es la distribucion cuantizada en formato GGUF de un modelo de generacion de musica texto-a-audio orientado a musica patrimonial vietnamita, en concreto al genero Ca Hue de la ciudad de Hue. El autor, ghitatruongle, ha fusionado un adaptador LyCORIS LoKr con DoRA en los pesos del modelo base ACE-Step/acestep-v15-base en FP32, aplicando despues cuantizacion GGUF para su ejecucion en dispositivos de gama baja. El modelo emplea un text encoder Qwen3-Embedding-0.6B para la codificacion de las descripciones textuales y un VAE BF16 compartido entre encoder y decoder.

El modelo resuelve el problema de generar audio musical a partir de descripciones en vietnamita en entornos con recursos limitados, incluyendo moviles iOS y Android con 4 GB de RAM, mediante streaming de capas del DiT (DIT_STREAM_LAYERS=1). Los pesos completos declarados en el Hub suman 2.394.832.518 parametros, y el repositorio ocupa 8,2 GB, con bundles recomendados que van desde 1.735 GiB hasta 3.102 GiB.

Es relevante ahora porque demuestra que es viable ejecutar generacion musical de calidad con cuantizaciones agresivas (Q3_K_M a Q8_0) manteniendo metricas acusticas proximas a la referencia BF16, lo que abre el despliegue en dispositivos consumer y moviles sin depender de GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) sobre ACE-Step v1.5 base, con text encoder Qwen3-Embedding-0.6B y VAE Oobleck BF16 |
| Parametros totales | 2.394.832.518 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | DiT: Q8_0, Q5_K_M, Q4_K_M, Q3_K_M (Q2_K excluida por fallo de evaluacion vocal); TextEnc: Q5_K_M-embQ6, Q4_K_M-embQ6; VAE: BF16 |
| Idiomas soportados | vietnamita (vi) |
| Licencia | other |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se construye sobre ACE-Step/acestep-v15-base, un modelo de generacion musical texto-a-audio con arquitectura de Diffusion Transformer (DiT) de 24 capas, complementado por un text encoder Qwen3-Embedding-0.6B y un VAE Oobleck en BF16 que comparte encoder y decoder (vae_chunk=256). Sobre esta base se ha fusionado un adaptador LyCORIS LoKr con DoRA en FP32, afectando a 192 tensores del decoder, con una diferencia absoluta maxima de pesos de 0.0 respecto a la referencia, lo que indica una fusion exacta sin perdida numerica.

El proceso de cuantizacion se aplica exclusivamente al DiT y al text encoder, manteniendo el VAE en BF16. Las variantes -embQ6 del text encoder cuantizan las embeddings del vocabulario en Q6_K, lo que reduce entre 174,7 y 370,3 MiB de almacenamiento y entre 176 y 335 MB de RAM pico sin degradar las metricas vocales. La cuantizacion Q2_K fue descartada tras fallar la evaluacion Text2Music vocal (HNR colapsa a 1,145-1,600 dB, Jitter superior al 5%, Shimmer superior al 21%). No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset utilizado para el adaptador.

## Capacidades

- Generacion de audio musical texto-a-audio (Text2Music) a partir de descripciones en vietnamita.
- Generacion de portadas musicales (Cover) a partir de audio de referencia, con preservacion de estructura vocal.
- Sintesis vocal en vietnamita con metricas acusticas controladas (HNR, Jitter, Shimmer).
- Reproduccion de caracteristicas estilisticas del genero Ca Hue y musica patrimonial de Hue.
- Streaming de capas del DiT (DIT_STREAM_LAYERS=1) para ejecucion en dispositivos con RAM limitada.
- Ejecucion en Apple Silicon (Metal), escritorio y moviles iOS/Android con 4 GB de RAM.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta soporte multilingue mas alla del vietnamita.

## Casos de uso

- Produccion de musica patrimonial vietnamita: el modelo genera piezas de estilo Ca Hue a partir de descripciones textuales en vietnamita, adecuado para archivos culturales y proyectos de preservacion del patrimonio musical de Hue.
- Generacion de portadas musicales en movil: con el bundle Candidate #1 (2,311 GiB) o Candidate #2 (2,029 GiB) el modelo produce covers de 30 segundos en aproximadamente 21 segundos en un Mac M4 con Metal, lo que permite editar referencias musicales directamente en un iPhone o iPad.
- Aplicaciones educativas de musica tradicional: investigadores y estudiantes pueden generar variaciones de piezas de Ca Hue para analisis comparativo, con la variante Q8_0 como referencia casi sin perdida (99,817% de similitud de chroma frente a la referencia BF16).
- Prototipado rapido en escritorio: la variante Q4_K_M reduce el tamano en 242,6 MiB y acelera el DiT en CPU entre un 21% y un 23% respecto a Q5_K_M, util para iterar sobre descripciones textuales antes de generar la version final en Q8_0.
- Despliegue en dispositivos Android de gama media: el bundle Ultra-Compact (1,735 GiB) con DiT Q3_K_M preserva la estructura vocal (HNR 14,19 dB) y cabe en dispositivos con 4 GB de RAM usando streaming por capas.
- Generacion de bandas sonoras para contenido cultural: el modelo produce audio de 30 segundos en 40-46 segundos en Mac M4, suficiente para generar pistas de fondo en producciones audiovisuales sobre patrimonio vietnamita.
- Investigacion en cuantizacion de modelos de audio: el repositorio incluye benchmark_summary.json y model_info.json con metricas reproducibles (HNR, Jitter, Shimmer, chroma) que permiten evaluar el impacto de cada nivel de cuantizacion en la calidad vocal.

## Benchmarks y rendimiento

Evaluacion vocal Ca Hue (suite de 4 pistas, Praat/Demucs, Mac M4 Metal):

| Configuracion | Bundle | HNR medio (dB) | Jitter (%) | Shimmer (%) | Chroma Cover vs Ref (%) | T2M / Cover 30s (M4 Metal) | Peak RAM T2M / Cover (MB) |
|---|---|---:|---|---:|---:|---|---:|
| baseline_bf16 (PyTorch MPS) | ~4,5 GiB | 13,796 | 1,089 | 8,743 | 99,862 | 111,98s / 50,06s | no disponible |
| Q8 + Q5-embQ6 | 3,102 GiB | 14,720 | 1,441 | 9,611 | 99,817 | 45,81s / 22,28s | 749,61 / 1.079,20 |
| Q5 + Q8 (ref etapa 1) | 2,628 GiB | 14,907 | 1,469 | 9,612 | 99,817 | 39,60s / 21,58s | no disponible / 1.221,69 |
| Candidate #1 (Q5 + Q5-embQ6) | 2,311 GiB | 14,825 | 1,399 | 9,609 | 99,828 | 42,24s / 21,65s | 603,55 / 877,31 |
| Candidate #2 (Q4 + Q4-embQ6) | 2,029 GiB | 14,376 | 1,185 | 9,616 | 99,295 | 39,98s / 21,17s | 630,92 / 831,55 |
| Ultra-Compact (Q3 + Q4-embQ6) | 1,735 GiB | 14,190 | 1,242 | 9,720 | 99,865 | 40,96s / 21,43s | 628,72 / 831,58 |

El streaming de capas del DiT (DIT_STREAM_LAYERS=1, 24 capas) logra una diferencia de onda maxima absoluta de 0.0 respecto a la ejecucion sin streaming, lo que confirma que el streaming no altera la salida. La configuracion Q2_K fue descartada por fallo duro en la evaluacion vocal.

## Requisitos de hardware

- VRAM/RAM estimada: desde 1.735 GiB (Ultra-Compact) hasta 3,102 GiB (High-Precision) para el bundle completo DiT + TextEnc + VAE.
- Dispositivos moviles: funciona en iOS/Android con 4 GB de RAM mediante streaming de capas (DIT_STREAM_LAYERS=1).
- Apple Silicon: verificado en Mac M4 con backend Metal; el streaming por capas mantiene un phys_footprint de 841-1.235 MB en las configuraciones probadas.
- GPU de escritorio: no se documentan pruebas en A100, H100 ni RTX 4090; el modelo esta optimizado para CPU y Metal.
- Cabe en GPU consumer: si, dado el tamano reducido de los bundles (2-3 GiB), aunque no hay benchmarks publicados en GPUs consumer.
- Opciones de despliegue: acestep.cpp (runtime principal documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 39,60-45,81 segundos para Text2Music de 30 segundos y 21,17-22,28 segundos para Cover de 30 segundos en Mac M4 Metal; en CPU la variante Q4_K_M es un 21-23% mas rapida que Q5_K_M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GHM V1 Preview GGUF | 2.394.832.518 | no disponible | other | Hugging Face (GGUF) | Especializado en Ca Hue vietnamita, optimizado para movil |
| ACE-Step/acestep-v15-base | no disponible | no disponible | no disponible | Hugging Face | Modelo base generico de generacion musical texto-a-audio |
| Qwen3-Embedding-0.6B | 0,6B | no disponible | no disponible | Hugging Face | Solo text encoder, no genera audio |

No se dispone de datos de benchmarks comparativos con otros modelos de generacion musical en la informacion proporcionada. La comparativa se limita a los componentes del propio pipeline.

## Limitaciones y advertencias

- El modelo esta especializado en vietnamita y en el genero Ca Hue; no se documenta soporte para otros idiomas ni generos musicales.
- La cuantizacion Q2_K produce fallos duros en la evaluacion vocal (HNR 1,145-1,600 dB, Jitter > 5%, Shimmer > 21%) y no debe usarse para produccion.
- La variante Q3_K_M presenta deriva leve de prosodia en Text2Music (97,99% de chroma frente a Q5+Q8, 94,70% en la comparacion directa).
- La licencia es "other" y no se detallan los terminos de uso comercial; es necesario consultar la licencia del modelo base ACE-Step y del adaptador antes de un despliegue comercial.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un modelo de audio, el riesgo principal es la generacion de prosodia o estructura vocal inconsistente en cuantizaciones bajas.
- El rendimiento esta verificado en Mac M4 Metal; no hay datos publicados para GPUs NVIDIA, A100, H100 ni RTX 4090.
- El modelo depende del runtime acestep.cpp; no se documenta compatibilidad con otros motores de inferencia.
- La fecha de creacion del repositorio (2026-12-11) es posterior a la fecha actual, lo que puede indicar un error en los metadatos del Hub.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ghitatruongle/GHM_V1_Preview-GGUF
- Modelo original sin cuantizar: https://huggingface.co/ghitatruongle/GHM_V1_Preview
- Modelo base ACE-Step: https://huggingface.co/ACE-Step/acestep-v15-base
- Text encoder Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Benchmarks machine-readable: benchmark_summary.json y model_info.json (incluidos en el repositorio)
