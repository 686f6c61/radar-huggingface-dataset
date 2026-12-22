# BobClawblaw/NemoChonk-Flash-422B-A24B-EXL3-4bpw-Pruned

## Resumen

NemoChonk-Flash-422B-A24B-EXL3-4bpw-Pruned es una cuantización EXL3 de 4,0 bits por peso (codebook `mcg`) con poda de neuronas muertas del modelo `mistralai/NemoChonk-Flash-422B-A24B-Preview`, publicada por el usuario BobClawblaw. Se trata de un modelo Mixture-of-Experts (MoE) de 422B parámetros totales y 24B activos, con contexto nativo de 1.048.576 tokens, torre de visión Pixtral de 30 capas y decodificación especulativa MTP (multi-token prediction). El autor elimina 22.140.113 neuronas enrutadas idénticamente muertas (16,76 % del total, 68,01B parámetros enrutados) repartidas entre los 512 expertos enrutados, reduciendo el checkpoint de unos 241 GiB (MXFP4 upstream) a 180,51 GiB en disco.

La relevancia de esta ficha radica en que el autor proporciona recetas y mediciones verificadas de despliegue en dos plataformas de memoria unificada: una Apple M5 Ultra de 512 GB (Metal 4 NAX) y un par de nodos NVIDIA DGX Spark (GB10, 2×128 GB) conectados por RoCE RDMA a 200 GbE. Las cifras de rendimiento (hasta 52,5 tok/s en decodificación especulativa, 1.394 tok/s de prefill frío y 98,0 % en GSM8K-50) están publicadas en dossiers enlazados por el autor, no en una evaluación independiente.

Al ser una cuantización derivada, su uso está sujeto a la licencia `mistral-5-ecosystem-open-weight-license` del modelo base, cuyos términos completos no se detallan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con torre de visión Pixtral de 30 capas y MTP para decodificación especulativa |
| Parametros totales | 422B (antes de poda); 68,01B enrutados eliminados por poda |
| Parametros activos | 24B |
| Longitud de contexto | 1.048.576 tokens (1M nativo) |
| Tipos de cuantizacion | EXL3 4,0 bpw con codebook `mcg`; poda de neuronas muertas; KV cache MXFP8 en el despliegue medido; pesos en BF16/F32 para ViT, indexador DSA, router, proyecciones down/up, embeddings y LM head |
| Idiomas soportados | No disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como `other`) |
| Formato de pesos | Safetensors (133 shards + índice, `params.json` y `tekken.json`); 180,51 GiB en disco |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 422B parámetros totales con 24B activos por token, organizado en 512 expertos enrutados. Esta versión aplica una poda determinista de neuronas muertas: se eliminan 22.140.113 neuronas enrutadas que el autor identifica como idénticamente muertas en todos los tokens de calibración, lo que supone un 16,76 % de los parámetros enrutados (68,01B). Sobre el modelo podado se aplica cuantización EXL3 de 4,0 bpw con codebook `mcg`. Las componentes sensibles a la precisión (torre ViT Pixtral de 30 capas, indexador DSA, router, proyecciones down y up, embeddings y LM head) se conservan en BF16/F32 verbatim.

El autor destaca soporte nativo para contexto de 1M tokens, decodificación especulativa MTP con paridad greedy bit-exacta, salida estructurada mediante xgrammar y prompt caching de 32 GiB en el despliegue medido. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en modo thinking y no-thinking (el autor usa `--no-thinking` por defecto en las mediciones).
- Procesamiento de imagen y texto (`image-text-to-text`) mediante torre de visión Pixtral de 30 capas, con soporte de URLs HTTPS (HTTP y loopback bloqueados con error 400).
- Contexto nativo de 1M tokens con recuperación verbatim verificada a 991.712 tokens (3/3 en prueba needle).
- Decodificación especulativa MTP con paridad exacta frente a decodificación plana (4/4 en modo greedy).
- Salida estructurada con xgrammar (18/18 en las pruebas del autor) y rechazo de regex inválidas.
- Tool calling y flujos agénticos multi-turno (prueba `agentic-hermes` con 6 respuestas y 4/4 módulos leídos).
- Prompt caching (86,0 % de acierto en caché caliente en el test agéntico).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el contexto nativo de 1M tokens permite mantener conversaciones multi-turno con historial extenso y documentos adjuntos sin truncar; el prompt caching reduce el coste de turnos sucesivos sobre el mismo contexto.
- Análisis de documentos largos con imágenes: la combinación de torre Pixtral y contexto de 1M tokens permite procesar informes, contratos o expedientes con figuras y tablas en una sola pasada, con recuperación verbatim verificada a ~992K tokens.
- Generación de código en pipelines de CI/CD: el soporte de tool calling, salida estructurada xgrammar y decodificación especulativa (hasta 52,5 tok/s en el perfil `code`) lo hace adecuado para agentes que editan repositorios y ejecutan herramientas.
- Agentes multi-paso con memoria de trabajo: el test `agentic-hermes` demuestra lectura de módulos, ausencia de lecturas repetidas y tiempos medios de TTFT de 3,46 s con caché caliente al 86 %.
- Razonamiento matemático y de lógica: GSM8K-50 al 98,0 % y logic gate 10/10 con thinking activado lo sitúan como opción para tareas de razonamiento verificable en entornos con memoria unificada grande.
- Despliegue en estaciones de trabajo Apple Silicon: la receta para M5 Ultra de 512 GB permite ejecutar el modelo completo con contexto de 1M en un único equipo, útil para prototipado e investigación sin clúster.
- Despliegue en clúster pequeño DGX Spark: la receta de dos nodos GB10 con RoCE RDMA ofrece una alternativa CUDA con 103,37 GiB de huella agregada, adecuada para equipos que ya dispongan de ese hardware.

## Benchmarks y rendimiento

Datos publicados por el autor en los dossiers enlazados (no son evaluación independiente). Plataforma: 2× NVIDIA DGX Spark, TensorFold CUDA SM12.1, contexto 1M, KV MXFP8, `--no-thinking` por defecto salvo indicación.

| Benchmark / metrica | Resultado | Notas |
|---|---|---|
| GSM8K-50 (thinking off) | 49/50 (98,0 %) | 36,1 tok/s, 302 s, 0 errores |
| MMLU-57 (thinking off) | 51/57 (89,5 %) | 31,1 tok/s, 196 s |
| Logic gate (thinking on / off) | 10/10 (32,8 tok/s) / 9/10 (37,8 tok/s) | 0 truncados, 0 fugas de etiquetas think |
| Vision Pixtral 30L | 6/6 (100,0 %) | 15,3 tok/s, 6,2 s totales |
| Structured xgrammar / tools | 18/18 / 5/5 | `drafted == plain` 12/12 |
| Needle recall a 991.712 tokens | 3/3 (100,0 %) | 1.709,4 s, 580,2 tok/s prefill, 19,2 tok/s decode |
| Decodificación especulativa (cool / hot) | 44,3 / 37,7 tok/s | 1,80× / 1,68× frente a plano |
| Decodificación especulativa pico (`code`) | 52,5 tok/s | 2,26× frente a 23,2 tok/s plano |
| Prefill frío 16K | 1.394 tok/s | TTFT 15,34 s |
| TTFT corto (warm / hello) | 78 ms / 193 ms | — |
| Carga en frío del clúster | 75,1 s | VRAM 103,37 GiB agregada |

No se han publicado resultados de benchmarks independientes en la información disponible. Las cifras de M5 Ultra aparecen truncadas en la model card proporcionada.

## Requisitos de hardware

- VRAM/ memoria unificada: 180,51 GiB de checkpoint en disco; 103,37 GiB de huella agregada en el clúster de 2× DGX Spark con KV MXFP8 y contexto de 1M.
- Apple M5 Ultra: requiere 256 GB o más de memoria unificada (la receta medida usa 512 GB) con Metal 4 NAX.
- NVIDIA DGX Spark: par de nodos GB10 (2×128 GB unificados) conectados por RoCE RDMA a 200 GbE.
- GPU consumer: no cabe en GPUs consumer convencionales (RTX 4090, 24 GB) ni en configuraciones de una sola GPU de 80 GB; el modelo exige memoria unificada de gran capacidad o agregación multi-nodo.
- Opciones de despliegue: TensorFold (CUDA SM12.1 y Metal 4 NAX) es el runtime usado por el autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: TTFT de 78 ms en prompt corto caliente, 1.394 tok/s de prefill frío a 16K, 44,3 tok/s de decodificación especulativa en frío y 52,5 tok/s en el perfil `code` sobre 2× DGX Spark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-EXL3-4bpw-Pruned | 422B totales / 24B activos (podado) | 1.048.576 | GSM8K-50 98,0 %, MMLU-57 89,5 % (autor) | `mistral-5-ecosystem-open-weight-license` | Hugging Face (52 descargas) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | 1.048.576 (según la ficha derivada) | No disponible | No disponible en esta ficha | Hugging Face (modelo base) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con otros modelos de la misma categoría (MoE de ~400B con visión y contexto de 1M).

## Limitaciones y advertencias

- La poda de 22.140.113 neuronas enrutadas puede degradar capacidades no cubiertas por los benchmarks del autor; no se han publicado evaluaciones independientes que cuantifiquen el impacto.
- La cuantización EXL3 de 4,0 bpw introduce pérdida de precisión frente al modelo base en BF16/MXFP4; las componentes sensibles se conservan en BF16/F32, pero no hay comparación pública frente al base.
- Los benchmarks publicados (GSM8K-50, MMLU-57, needle recall, visión) son de muestra reducida y ejecutados por el autor; no constituyen una evaluación exhaustiva.
- Riesgo de alucinación no cuantificado en la información disponible.
- Idiomas soportados no especificados; no se puede garantizar cobertura multilingüe más allá de lo que ofrezca el modelo base.
- La licencia `mistral-5-ecosystem-open-weight-license` no se detalla en la información proporcionada; es necesario consultar sus términos antes de uso comercial.
- El despliegue requiere hardware especializado (Apple M5 Ultra con ≥256 GB unificados o 2× DGX Spark con RoCE RDMA); no es viable en GPUs consumer.
- El runtime utilizado (TensorFold) es un proyecto del mismo autor de la receta; no se han verificado despliegues en otros motores de inferencia.
- El acceso a URLs de imagen está restringido a HTTPS: HTTP y loopback se rechazan con error 400.
- La model card proporcionada está truncada en la sección de métricas para Apple M5 Ultra, por lo que faltan datos de esa plataforma.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/NemoChonk-Flash-422B-A24B-EXL3-4bpw-Pruned
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Dossier M5 Ultra: https://recipes.c21r.com/target/nemochonk-flash-422b-exl3-4bpw-pruned-m5/20261221-231317-quick/
- Recipe Hub M5 Ultra: https://recipes.c21r.com/recipe/nemochonk-flash-422b-exl3-m5-ultra/
- GitHub receta M5 Ultra: https://github.com/cantkow/nemochonk-flash-422b-exl3-m5-ultra
- Logic Gate M5 Ultra: https://recipes.c21r.com/logic/nemochonk-flash-422b-exl3-4bpw-pruned-m5/
- Dossier 2× DGX Spark: https://recipes.c21r.com/target/nemochonk-flash-422b-exl3-4bpw-pruned-2xspark/20261222-010341-quick/
- Recipe Hub 2× DGX Spark: https://recipes.c21r.com/recipe/nemochonk-flash-422b-exl3-2x-dgx-sparks/
- GitHub receta 2× DGX Spark: https://github.com/cantkow/nemochonk-flash-422b-exl3-2x-dgx-sparks
- Logic Gate 2× DGX Spark: https://recipes.c21r.com/logic/nemochonk-flash-422b-exl3-4bpw-pruned-2xspark/
- Dossier especulativo 2× DGX Spark: https://recipes.c21r.com/target/nemochonk-flash-422b-exl3-4bpw-pruned-2xspark/20261222-004551-speculative/
- Runtime TensorFold: https://github.com/cantkow/TensorFold
