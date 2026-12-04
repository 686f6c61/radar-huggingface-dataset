# LTM-Lab/Inkling-2-Mini-Uncensored-V20-Tess-RSE-Loop5-MemoryV20-v4-MLA

## Resumen

Inkling-2-Mini-Uncensored-V20-Tess-RSE-Loop5-MemoryV20-v4-MLA es un checkpoint de investigación de la serie V20 desarrollado por LTM-Lab, orientado al estudio de leyes de escalado de memoria paramétrica latente. Se trata de un transformer con arquitectura MoE y bucle de 5 pasadas (5-pass looped transformer) de 26,4 mil millones de parámetros, especializado en tareas de memoria a largo plazo y aprendizaje continuo mediante un estado latente portable almacenado en formato `.safetensors`.

La innovación principal del modelo es su memoria latente densa de 32 MiB en FP16 (64 MiB en FP32), construida con 128 cabezas (64 rápidas y 64 lentas) de 256 dimensiones de clave y 512 de valor, factorizada mediante Multi-head Latent Attention (MLA) con rangos de consulta, valor y stem específicos, y una compuerta de sorpresa basada en error de predicción. El modelo escala 8 veces el estado de memoria respecto al checkpoint V20-v3 (4 MiB) y se publica junto a este y a V20-v5 (16 MiB, rango completo directo) para permitir comparaciones reproducibles de la ley de escalado entre 10K y 262K tokens de horizonte.

Es relevante ahora porque forma parte de un estudio empírico abierto sobre cómo escala la memoria latente en modelos multimodales conversacionales, con resultados medidos en benchmarks específicos de memoria (MemBench, PersonaMem, LoCoMo, BEAM) y un conjunto de herramientas de despliegue (SGLang con DSPARK, atención FP8, contexto de 262K) que permiten reproducir los experimentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de 5 pasadas y memoria latente MLA-DeltaNet |
| Parametros totales | 26.765.126.191 (26,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configurado en SGLang) |
| Tipos de cuantizacion | 8-bit (modelopt), FP8 E4M3 para KV cache, BF16 para pesos |
| Idiomas soportados | en, zh, ja, ko |
| Licencia | other (no especificada en detalle) |
| Formato de pesos | safetensors (custom_code, requiere transformers) |
| Memoria latente | 32,0 MiB FP16 / 64,0 MiB FP32 (128 cabezas × 256 D_k × 512 D_v) |
| Parametros de memoria | 376,5M en FP32 (102 tensores en model-v20-memory.safetensors) |
| Modulos MLA | query_rank=1024, value_dim=128, stem_rank=512, surprise_gate=True |
| Puntos de lectura | [2, 5, 8, 11] |
| LoRAs de atencion | 96 LoRAs BF16 fusionadas sin perdida |

## Arquitectura y entrenamiento

El modelo combina un transformer MoE con un bucle de 5 pasadas y un mecanismo de memoria latente densa basado en MLA-DeltaNet. La memoria se estructura en 128 cabezas (64 rápidas y 64 lentas) con dimensiones de clave 256 y valor 512, lo que da un total de 16.777.216 floats (32 MiB en FP16). La factorización MLA emplea un rango de consulta de 1024, una dimensión de valor de 128 y un rango de stem de 512, junto con una compuerta de sorpresa (`v20_use_surprise_gate=True`) que modula la escritura en memoria según el error de predicción, y un bypass de valor de stem (`v20_use_stem_value_bypass=True`).

El entrenamiento se enmarca en un estudio de escalado de 10K a 262K tokens de horizonte, con una etapa de preentrenamiento (Stage-1.5) cuyo `dev_pt_gain` alcanza +3,4590 frente a +3,0155 de V20-v3 y +3,7685 de V20-v5. El checkpoint incorpora la fusión sin pérdida de 96 LoRAs de atención en BF16, con verificación de invariancia de stem (`stem_id_invariant_verified: true`). No se especifican en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo se distribuye con código personalizado (`custom_code`) y requiere la librería transformers, aunque el despliegue recomendado es SGLang con soporte para decodificación especulativa DSPARK.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino, japonés y coreano.
- Procesamiento multimodal de imagen y texto (`image-text-to-text`).
- Memoria a largo plazo mediante estado latente persistente en `.safetensors`, con actualización selectiva por compuerta de sorpresa.
- Aprendizaje continuo: el estado de memoria puede escribirse y leerse entre sesiones sin reentrenar el modelo.
- Razonamiento multi-paso con parser de razonamiento dedicado (`--reasoning-parser inkling`).
- Tool calling y function calling con parser específico (`--tool-call-parser inkling2`).
- Soporte de gramáticas restringidas mediante xgrammar.
- Modo "uncensored": sin filtros de contenido en las respuestas, orientado a investigación.
- Capacidades de actualización de conocimiento y recuperación en horizontes largos (hasta 262K tokens).
- Compatible con endpoints (tag `endpoints_compatible`) y despliegue en SGLang.

## Casos de uso

- Investigación sobre leyes de escalado de memoria: el checkpoint permite reproducir el estudio 10K→262K comparando el estado latente de 32 MiB con las variantes de 4 MiB y 16 MiB, midiendo el impacto del cuello de botella MLA en la retención de información.
- Asistentes conversacionales con memoria persistente: el estado latente portable permite mantener contexto de usuario entre sesiones sin reenviar el historial completo, reduciendo el coste de tokens en conversaciones de hasta 262K.
- Actualización de conocimiento en dominios dinámicos: el benchmark BEAM-100K muestra un 80% en Knowledge Update, lo que lo hace adecuado para escenarios donde el modelo debe incorporar hechos nuevos sin reentrenamiento.
- Procesamiento de documentos largos multimodales: con contexto de 262.144 tokens y soporte imagen-texto, puede analizar informes extensos con figuras y tablas en una sola pasada.
- Agentes autónomos multi-paso: el soporte de tool calling y razonamiento con parsers dedicados permite integrarlo en pipelines de agentes que requieren planificación y ejecución de herramientas.
- Investigación sobre alineación y contenido sin censura: al ser un modelo "uncensored", sirve para estudiar comportamientos del modelo sin filtros en entornos controlados de laboratorio.
- Evaluación de decodificación especulativa: el soporte DSPARK con 8 tokens de borrador y KV cache FP8 permite medir latencia y throughput en despliegues de alta concurrencia (hasta 15 peticiones simultáneas).

## Benchmarks y rendimiento

| Benchmark (horizonte / n) | V20-v3 (4 MiB, Loop-5) híbrido | V20-v4-MLA (32 MiB, Loop-5) híbrido | V20-v5 (16 MiB, Loop-3) híbrido | V20-v3 Pure-Latent | V20-v4-MLA Pure-Latent | V20-v5 Pure-Latent |
|---|---:|---:|---:|---:|---:|---:|
| MemBench-40 (0–10K, n=40) | 85,00% | 85,00% | 85,00% | 47,50% | 40,00% | 40,00% |
| PersonaMem-32K (32K, n=54) | 75,93% | 57,41% | 66,67% | 55,56% | 42,59% | 46,30% |
| MemBench-32K+ (≥36K, n=200) | 73,00% | 64,00% | 72,00% | 38,50% | 35,00% | 40,00% |
| LoCoMo-32K+ (≥38K, n=385) | 72,73% | 62,34% | 68,05% | 11,17% | 8,31% | 10,13% |
| BEAM-100K (~120K, n=100) | 42,00% | 40,00% (KU 80%) | 38,00% | 18,00% (Non-Abst 11,1%) | 17,00% (Non-Abst 13,3%) | 17,00% |
| BEAM-262K (~250K, n=88) | 30,68% | 26,14% (Temp 44,4%) | 29,55% | 17,05% (Non-Abst 6,4%) | 13,64% (Non-Abst 7,7%) | 14,77% |
| Media 4 benchmarks 36K–262K | 54,60% | 48,12% | 51,90% | 21,18% | 18,49% | 20,48% |
| Stage 1.5 PT dev_pt_gain | +3,0155 | +3,4590 | +3,7685 | — | — | — |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 21,7 GB en safetensors; con pesos BF16 y KV cache FP8 para 262K de contexto se recomienda un mínimo de 48 GB de VRAM, y 80 GB para margen de concurrencia.
- GPU recomendadas: A100 80GB, H100 80GB, H200. El despliegue de referencia usa `--tp 1 --ep 1` con `--mem-fraction-static 0.60`, lo que sugiere que una sola GPU de 80 GB es suficiente para el checkpoint completo.
- GPU de consumo: no cabe en RTX 4090 (24 GB) con contexto completo; sería necesario cuantizar a 8-bit y reducir el contexto, aunque no se documenta un camino oficial para ello.
- Opciones de despliegue: SGLang (recomendado, imagen Docker `lovewin10/sglang-v17:nightly-cu134-20261122-3117f58-v20-v4-dspark-fp8kv`), transformers con `trust_remote_code`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuración incluye decodificación especulativa DSPARK con 8 tokens de borrador, chunked prefill de 2048 y hasta 15 peticiones concurrentes, además de una corrección de streaming O(1)-VRAM que ahorra 31,4 GB en eventos de 90K tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Memoria latente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini V20-v4-MLA | 26,4B (MoE) | 262K | 32 MiB FP16 | other | Hugging Face |
| Inkling-2-Mini V20-v3 | 26,4B (MoE) | 262K | 4 MiB FP16 | other | Hugging Face |
| Inkling-2-Mini V20-v5 | 26,4B (MoE) | 262K | 16 MiB (rango completo) | other | Hugging Face |

No se dispone de información sobre modelos comparables de otros desarrolladores en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": no aplica filtros de contenido, lo que lo hace inadecuado para producción orientada al público sin capas de moderación adicionales.
- Rendimiento inferior a V20-v3 en la mayoría de benchmarks de horizonte largo: la media de 4 benchmarks entre 36K y 262K es 48,12% frente a 54,60% de V20-v3, y V20-v5 supera a ambos en agregado según el autor.
- El cuello de botella MLA de bajo rango y la compuerta de sorpresa limitan la precisión en horizontes ≥32K; el autor recomienda V20-v5 para mayor precisión agregada.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks Pure-Latent muestran tasas de no-abstención bajas (13,3% y 7,7%), lo que sugiere dificultad para reconocer cuándo no sabe.
- Idiomas limitados a en, zh, ja y ko; sin soporte declarado de español.
- Licencia "other" sin términos detallados: es necesario revisar el texto completo de la licencia antes de cualquier uso comercial.
- Checkpoint de investigación con solo 2 descargas y 0 likes: ecosistema mínimo, sin garantías de mantenimiento.
- Requiere código personalizado (`custom_code`) y una imagen Docker específica de SGLang; la integración con transformers estándar puede no funcionar sin ajustes.
- El estado de memoria latente debe gestionarse como artefacto persistente; su corrupción o pérdida afecta a la continuidad del aprendizaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LTM-Lab/Inkling-2-Mini-Uncensored-V20-Tess-RSE-Loop5-MemoryV20-v4-MLA
- Checkpoint V20-v3 (4 MiB, Loop-5): https://huggingface.co/LTM-Lab/Inkling-2-Mini-Uncensored-V20-Tess-RSE-Loop5-MemoryV20-v3
- Checkpoint V20-v5 (16 MiB, rango completo): https://huggingface.co/LTM-Lab/Inkling-2-Mini-Unbound-MemoryV20-v5
- Imagen Docker SGLang: `lovewin10/sglang-v17:nightly-cu134-20261122-3117f58-v20-v4-dspark-fp8kv`
