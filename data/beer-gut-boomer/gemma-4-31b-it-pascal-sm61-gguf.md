# Beer-Gut-Boomer/Gemma-4-31B-it-Pascal-sm61-GGUF

## Resumen
Gemma-4-31B-it-Pascal-sm61-GGUF es una conversión a GGUF del modelo google/gemma-4-31B-it, realizada por Beer-Gut-Boomer (Pascal Factory) para ejecutarse en GPU NVIDIA de arquitectura Pascal (sm_61), desde GP108 hasta GP102. El modelo original es un transformer de 30.697.345.596 parámetros con modo de razonamiento configurable y una ventana de contexto de 8.192 a 12.288 tokens según la configuración documentada por el autor de la cuantización. Resuelve el problema de ejecutar un modelo de 31B en hardware sin Tensor Cores ni soporte nativo de BF16/F16, mediante cuantizaciones de ancho par (Q4_K, Q6_K, Q8_0) y normas/routers en F32.

El repositorio publicado ocupa 127,2 GB y contiene cinco archivos GGUF con distintos niveles de optimización: desde requantización directa a formatos lineales Pascal (Tier-1) hasta cuantizaciones con calibración imatrix/lm y adaptadores QDoRA (Tier-3). No se ha aplicado entrenamiento por gradiente sobre los pesos base. La licencia declarada es Apache 2.0.

Su relevancia actual radica en que demuestra un flujo reproducible de cuantización auditada (verificación de cero tensores BF16/F16/IQ*/Q3_K/Q5_K/MXFP4) para flotas legacy de GPU Pascal, que siguen siendo habituales en laboratorios y estaciones de trabajo con presupuesto limitado. Sin embargo, el propio autor advierte que el contenido completo de la model card está truncado en la información disponible, por lo que faltan datos sobre el pipeline y sobre posibles restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle de atencion y capas no disponible) |
| Parametros totales | 30.697.345.596 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192–12.288 tokens (presupuesto de razonamiento configurable segun el autor) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (sin BF16, F16, IQ*, Q3_K, Q5_K ni MXFP4) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (v3), con normas y routers en F32 |

## Arquitectura y entrenamiento
El modelo base es google/gemma-4-31B-it, del que esta publicación es exclusivamente una cuantización. No se dispone en la información proporcionada de detalles sobre el número de capas, cabezas de atención, tipo de atención (global, local o híbrida), composición del dataset de preentrenamiento, número de tokens vistos ni si hubo fases de RLHF, DPO o instruction tuning más allá del sufijo "-it" del modelo base. Tampoco se detalla si Gemma 4 emplea innovaciones como atención lineal o decodificación especulativa.

Lo que sí documenta el autor es el proceso de cuantización en tres niveles. El Tier-1 aplica requantización directa a formatos lineales de ancho par para sm_61. El Tier-2 añade calibración imatrix en FP64 sobre pesos de alta precisión antes de la requantización. El Tier-3 combina imatrix en FP64 con ajuste de adaptadores (DoRA, QDoRA, LoRA o QLoRA), fusión exacta en FP64 y requantización final en una sola pasada. El corpus de calibración es un texto de aproximadamente 630.000 tokens (imatrix_pascal_coding.txt) compuesto por un 40 % de Python/C++17/CUDA sm_61, un 25 % de tool calls y JSON, un 20 % de matemáticas y razonamiento y un 15 % de prosa. Se declara "zero gradient training" sobre los pesos originales (do_lora = False en el Tier-1), con el objetivo explícito de evitar olvido catastrófico y deriva de comportamiento. La auditoría pascal_gguf_audit.py verifica que no haya tensores BF16, F16, IQ*, Q3_K, Q5_K ni MXFP4 y publica SHA256SUMS.

## Capacidades
- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Modo de razonamiento configurable, descrito por el autor como "think" con etiquetas de razonamiento propias del modelo base (el autor usa la expresión "etiquetas think" y cita etiquetas alternativas propias del formato original).
- Soporte de tool calling y function calling: el corpus de calibración dedica un 25 % a tool calls y JSON, lo que sugiere que el modelo base lo soporta.
- Razonamiento matemático y de múltiples pasos, cubierto por el 20 % del corpus de calibración.
- Capacidades de programación en Python, C++17 y CUDA.
- Multilingüismo: no disponible; no se publican idiomas soportados.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso
- Asistencia a desarrolladores en GPU Pascal existentes: el modelo puede ejecutarse en una única GTX 1080 Ti o Tesla P40 con la variante Q4_K_M (17,72 GiB) y ofrecer generación de código y explicaciones sin necesidad de adquirir hardware Ampere u Hopper.
- Automatización de tool calling en pipelines internos: la cuantización Tier-3 fue calibrada específicamente con un 25 % de datos de tool calls y JSON, lo que reduce la degradación de la precisión en decisiones de invocación de herramientas respecto a una cuantización genérica.
- Generación de código C++/CUDA para kernels: el 40 % del corpus imatrix corresponde a código de bajo nivel y CUDA sm_61, por lo que la cuantización preserva mejor los pesos asociados a ese dominio; útil para asistentes de código en proyectos de sistemas.
- Razonamiento matemático en entornos de laboratorio: el modo de razonamiento configurable (presupuesto de 8.192–12.288 tokens) permite resolver problemas multi-paso sin salir de la ventana de contexto.
- Migración de flotas de inferencia legacy: equipos que ya tienen estaciones con Quadro P6000 o Tesla P40 pueden incorporar un modelo de 31B sin reemplazar hardware, usando los GGUF auditados con SHA256SUMS como artefacto reproducible.
- Reproducibilidad académica: el pipeline (imatrix en FP64, fusión QDoRA, auditoría de tensores y sumas de verificación) sirve como referencia metodológica para cuantizar modelos en arquitecturas que carecen de soporte moderno.
- Chat conversacional de baja concurrencia: la variante Q4_K_M de 17,72 GiB cabe en 24 GB de VRAM y permite servir conversaciones multi-turno con contexto de hasta 12.288 tokens.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor no incluye tablas de MMLU, HumanEval, GSM8K ni comparaciones numéricas de precisión entre niveles de cuantización.

## Requisitos de hardware
- VRAM estimada: Q4_K_M de 16,44 GiB (Tier-1) a 17,72 GiB (Tier-3); Q6_K de 23,47 GiB; Q8_0 de 30,39 GiB. Debe añadirse el overhead del contexto (KV cache) para 8.192–12.288 tokens.
- GPU recomendadas por el autor: GP102 de 24–48 GB (Quadro P6000 simple o dual, Tesla P40), GTX 1080 Ti, GTX 1070/1080, Quadro P5000, Quadro P2000/P2200, GTX 1050 Ti, GT 1030 (estas últimas solo para cuantizaciones pequeñas y contexto reducido).
- Compatibilidad con GPU consumer: sí, en GTX 1080 Ti (11 GB) para Q4_K_M con contexto limitado; en GTX 1050 Ti (4 GB) no cabe ninguna variante de este tamaño.
- Opciones de despliegue: llama.cpp (llama-cpp, tag explícito), endpoints Hugging Face (tag endpoints_compatible). No se mencionan vLLM, TGI, Ollama ni SGLang en la información proporcionada.
- Requisitos de stack: driver 580 LTS (o nvdriver P2P), CUDA 12.6–12.9 (inferior a 13.0), GGUF v3 estándar; el autor menciona también hosts AVX1+F16C sin AVX2/FMA/BMI2 (Ivy Bridge).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Comentario |
|---|---|---|---|---|---|
| Gemma-4-31B-it-Pascal-sm61-GGUF (esta publicacion) | 30.697.345.596 | 8.192–12.288 | apache-2.0 | GGUF (Q4_K_M/Q6_K/Q8_0) | Cuantizacion auditada para sm_61 |
| google/gemma-4-31B-it | no disponible | no disponible | no disponible | safetensors | Modelo base sin cuantizar; requiere BF16/F16 |
| Cuantizaciones GGUF comunitarias estandar de Gemma 4 31B | ~30,7B | no disponible | segun el autor | GGUF (incluye IQ*, Q3_K, Q5_K) | El autor indica que estan orientadas a Ampere/Hopper y no auditan la ausencia de tensores prohibidos para Pascal |

Los datos de contexto, licencia y rendimiento del modelo base y de cuantizaciones comunitarias no están disponibles en la información proporcionada. No se han incluido cifras de benchmarks comparativos porque no se publicaron.

## Limitaciones y advertencias
- La model card disponible está truncada: la sección "Why This Pipeline Exists" y el resto del documento no se incluyen en la información proporcionada, por lo que puede haber requisitos, limitaciones o avisos adicionales del autor no recogidos aquí.
- Idiomas soportados: no disponibles. No se puede garantizar el comportamiento multilingüe del modelo base.
- Riesgo de alucinación: no cuantificado; no hay benchmarks ni evaluaciones de fidelidad publicadas.
- Riesgo de deriva por cuantización: aunque el Tier-3 incluye calibración imatrix y QDoRA, no se publican métricas de degradación respecto al modelo base.
- Restricciones de licencia: la ficha declara apache-2.0, pero no se detallan términos adicionales sobre uso comercial ni sobre redistribución de derivados; deberá verificarse en la licencia del modelo base google/gemma-4-31B-it, cuyos términos no se incluyen aquí.
- Dependencia fuerte del hardware: la cuantización está pensada para sm_61; no se documenta el rendimiento en arquitecturas más modernas (Ampere, Hopper, Ada) ni en CPU pura.
- El repo incluye imágenes, enlaces de patrocinio y una guía de arquitectura externa; debe revisarse su contenido antes de ejecutar cualquier script de auditoría en producción.
- Los archivos GGUF se distribuyen sin cuantización de tipo Mixture-of-Experts activa; no se indica que el modelo sea MoE, por lo que el consumo de memoria corresponde a los 30,7B completos en cada paso.

## Enlaces
- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Gemma-4-31B-it-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Guía de arquitectura y auditoría (Pascal sm_61): https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Buscador visual de GPU sm_61: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Pipeline FP64: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/training.html
- Colección GP102 Flagship Tier (11–48 GB): https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-gp102-flagship-tier-1148-gb-6b28a1b89c724b64abd44f31
- Suite completa sm_61: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
