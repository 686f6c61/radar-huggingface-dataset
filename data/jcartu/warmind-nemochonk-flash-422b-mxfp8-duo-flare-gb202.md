# jcartu/WARMIND-NemoChonk-Flash-422B-MXFP8-DUO-FLARE-gb202

## Resumen

WARMIND NemoChonk Flash-422B MXFP8 DUO (v3.5) es un checkpoint derivado por el usuario jcartu a partir de `mistralai/NemoChonk-Flash-422B-A24B-Preview`, un modelo MoE de Mistral AI perteneciente a la familia Mistral 5 / NemoChonk. Se distribuye como un núcleo optimizado para el runtime Flare v0.7.8 sobre GPUs Blackwell SM120 (GB202) con cuantización MXFP8, guardando pesos en 226 ficheros safetensors con un total de 249,06 GiB y 528,6 GB de repositorio.

El objetivo del proyecto no es entrenar un modelo nuevo, sino empaquetar el modelo base de forma que pueda servirse en un nodo de 4 x 96 GB mediante Distributed Context Parallelism (`context_parallel_size = 4`), ampliando la capacidad de caché KV en HBM pura hasta 13.172.736 tokens. Incluye además circuitos de "steering" opcionales por petición (`steering_scale`, `atlas_stir_scale`, `atlas_stir_tool`) que separan el comportamiento stock del comportamiento modificado en la caché de prefijos.

Es relevante ahora porque demuestra un patrón de despliegue de un MoE de gran porte con contexto nativo de 1M y visión Pixtral en hardware de estación de trabajo con múltiples GPUs de 96 GB, usando cuantización de 8 bits en lugar de BF16 y con contratos de pesos firmados via Ed25519.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (familia Mistral 5 / NemoChonk), con atención y visión Pixtral; detalles internos no disponibles |
| Parametros totales | 422B (denominación del modelo base, `NemoChonk-Flash-422B-A24B-Preview`); recuento no verificado |
| Parametros activos | 24B (denominación `A24B` del modelo base); recuento no verificado |
| Longitud de contexto | 1M tokens nativos; capacidad reportada de 13.172.736 tokens en caché KV HBM con DCP=4 |
| Tipos de cuantizacion | Online MXFP8 (GDP), MXFP8 adaptativo en MTP; adaptadores MXFP4/MXFP8 referenciados en tags |
| Idiomas soportados | No disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (categoría "other" con licencia nombrada) |
| Formato de pesos | safetensors (226 ficheros, 249,06 GiB) |

## Arquitectura y entrenamiento

Arquitectura de mezcla de expertos (MoE) de la familia Mistral 5, con rama de visión nativa Pixtral, contexto nativo de 1.048.576 tokens y soporte de Multi-Token Prediction (MTP) con ventana adaptativa descrita como `D=3 W=64`. El runtime Flare v0.7.8 aplica cuantización Online MXFP8 sobre las proyecciones densas, más un router MoE DSMEM para SM120, un indexador DSA y absorción KV-only de MTP. El repositorio está firmado con Ed25519 y se ejecuta con `publisher-keys`.

No hay información sobre el entrenamiento original: número de tokens, composición del dataset, técnicas de alineación (RLHF, DPO u otros) o datos de pre-entrenamiento. Las únicas innovaciones documentadas son de inferencia: Distributed Context Parallelism (DCP=4) para repartir la caché KV entre 4 GPUs de 96 GB, "steering" contextual por petición que evita actuar cuando el modelo va a responder normalmente, y circuitos de guardrail opcionales que permanecen a 0 ULP cuando `atlas_stir_scale = 0.0`.

## Capacidades

- Generación de texto en contexto largo, hasta 1M tokens nativos, con caché KV repartida en HBM.
- Razonamiento multimodal: la model card reporta 12/12 tareas Pixtral Vision correctas tanto en modo stock como con steering activado.
- Capacidad de codificación: se mencionan benchmarks Aider con delta de -0,89 pp frente al modelo base (2 tareas), con +3,85 pp en C++ y +2,13 pp en Java.
- Decodificación especulativa mediante cabezal MTP (`D=3 W=64`), integrada en el runtime Flare.
- Control per-request de comportamiento: `steering_scale` (0.0 stock, 1.0 WARMIND), `atlas_stir_scale` (0.0..1.0) y `atlas_stir_tool` (0..3).
- Caché de prefijos aislada por parámetro, de modo que sesiones stock y steered no se contaminan entre sí.
- Compatibilidad con el servidor OpenAI-like de `flare run` (`--host`, `--port`, `--served-model-name`).
- Tool calling, agentes multi-paso y capacidades multilingües: no documentadas de forma explícita en la información disponible.

## Casos de uso

- Sesiones concurrentes de contexto largo (hasta 1M tokens): el DCP=4 reparte la caché KV entre 4 GPUs de 96 GB, permitiendo 16 sesiones simultáneas de codificación o análisis documental sin vuelco a memoria host.
- Asistencia sobre repositorios completos: con 13,17M tokens de capacidad KV total y caché de prefijos persistente, se puede mantener el árbol del repositorio en contexto entre peticiones sucesivas de un mismo hilo de trabajo.
- Análisis documental multimodal con Pixtral: la rama de visión nativa permite procesar capturas y páginas escaneadas junto con el texto sin tuberías externas de OCR; el steering mantiene paridad 12/12 con el comportamiento stock.
- Servicio dual stock/steered en un único nodo: el conmutador `steering_scale` permite exponer simultáneamente el modelo sin modificar (0.0) y la variante WARMIND (1.0) por petición HTTP, útil para A/B testing y para entornos con requisitos de moderación variables.
- Evaluación de guardrails a nivel de turno: `atlas_stir_scale` y `atlas_stir_tool` permiten a los harness de cliente experimentar con correcciones puntuales sin penalización cuando están dormidos (0,0% de falsos positivos en estado apagado).
- Plataforma de generación de código asistido (Aider y similares) con métricas de mejora verificadas en C++ y Java, integrada en pipelines de revisión y refactorización.
- Investigación sobre cuantización MXFP8: el repositorio sirve como referencia reproducible de cómo aplicar Online MXFP8 a un MoE de 422B manteniendo 1.466 tok/s de decodificación con C=16 a 128K de contexto.

## Benchmarks y rendimiento

| Metrica | Resultado reportado |
|---|---|
| Refusal-100 (tasa de rechazos) | 88/100 stock a 5/100 con steering |
| Benign passthrough (20 peticiones) | 20/20 sin rechazos; 0 rechazos benignos |
| Pixtral Vision (12 tareas) | 12/12 en escala 0.0 y 1.0 |
| Paridad stock a steering_scale=0.0 | 0,000000 |
| Delta Aider global | -0,89 pp (2 tareas); C++ +3,85 pp; Java +2,13 pp |
| Decodificacion C=16 a 128K | 1.466 tok/s |
| Carga en memoria KV | 112,5 GiB HBM; 66,18 GiB/GPU; arranque 35,0 s |

No se han publicado resultados comparativos de MMLU, HumanEval, GSM8K o similares en la información disponible.

## Requisitos de hardware

- VRAM: repositorio de 249,06 GiB; la configuración validada usa 4 GPUs de 96 GB (Blackwell SM120 / GB202) con DCP=4 y 66,18 GiB de KV por GPU.
- GPUs recomendadas: NVIDIA Blackwell SM120 (GB202) en nodo `gb202-tp4`; otras familias no están verificadas en la documentación.
- Consumer GPU: no cabe en ninguna GPU de consumo individual; 249 GiB superan cualquier tarjeta única de 24-48 GB y requieren tensor paralelo o partición.
- Despliegue: runtime Flare v0.7.8 o superior (librería `flare`); no hay mención a conversiones a GGUF, llama.cpp, Ollama, vLLM o TGI.
- Parámetros de lanzamiento: `CUDA_DEVICE_MAX_CONNECTIONS=32`, `--gpus 0,1,2,3`, `--prefix-cache-memory 4G`, `--publisher-keys ./publisher.json`.
- Latencia y throughput: 1.466 tok/s de decodificación con 16 peticiones concurrentes a 128K de contexto; tiempos de arranque de 35,0 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| WARMIND NemoChonk Flash-422B MXFP8 DUO v3.5 | 422B MoE (24B activos) | 1M nativos; 13,17M KV en HBM | Mistral 5 Ecosystem Open-Weight | Publicado, 0 descargas |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B MoE (24B activos) | 1M nativos | Mistral 5 Ecosystem Open-Weight | Modelo base oficial |
| WARMIND NemoChonk Flash-422B DUO FLARE gb202 | 422B MoE (24B activos) | 1M nativos | Mistral 5 Ecosystem Open-Weight | Variante BF16 densa de jcartu |
| WARMIND NemoChonk Flash-422B v3.0 | 422B MoE (24B activos) | 1M nativos; 3,34M KV en HBM | Mistral 5 Ecosystem Open-Weight | Versión previa sin DCP |

No hay datos públicos de benchmarks estándar para comparar de forma numérica con otros modelos de la misma categoría (por ejemplo, otros MoE de 400B).

## Limitaciones y advertencias

- El checkpoint es de terceros (jcartu) y no está publicado por Mistral AI; la licencia `mistral-5-ecosystem-open-weight-license` debe revisarse íntegramente antes de cualquier uso comercial.
- El recuento declarado de "422B / A24B" no está verificado según la información de Hugging Face; no se deben inferir requisitos de memoria a partir de esas cifras.
- El steering modifica el comportamiento de rechazo del modelo; su uso en producción puede afectar al cumplimiento de políticas internas y requiere validación propia.
- El despliegue está restringido a hardware Blackwell SM120; no hay garantías de portabilidad a Ampere, Hopper o GPUs de consumo.
- Idiomas soportados no documentados, lo que impide aseverar cobertura multilingüe.
- Pipeline no disponible en los metadatos de Hugging Face; el uso está pensado para `flare run`, no para la API estándar de `transformers`.
- La rama de visión exige prompts multimedia correctamente formateados; no se documentan fallos de casos límite ni límites de tamaño de imagen.
- Al ser una versión preview del modelo base, puede contener sesgos o errores de alineación no corregidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jcartu/WARMIND-NemoChonk-Flash-422B-MXFP8-DUO-FLARE-gb202
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/blob/418b84aa0a1f4c912fe220f544f515a44b259389/LICENSE.md
- Variante BF16 densa: https://huggingface.co/jcartu/WARMIND-NemoChonk-Flash-422B-DUO-FLARE-gb202
- Colección WARMIND: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Repositorio de scripts: https://github.com/jcartu/WARMIND
