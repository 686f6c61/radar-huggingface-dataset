# jcartu/WARMIND-NemoChonk-Nano-95B-DUO-FLARE-gb202

## Resumen

WARMIND NemoChonk Nano-95B DUO FLARE gb202 es un paquete de despliegue firmado con Ed25519 para el modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicado por el usuario jcartu. No es un modelo entrenado desde cero, sino una compilación de pesos y kernels optimizada para GPUs Blackwell SM120 (serie GB202, como la RTX 5090) sobre el runtime Flare v0.7.7 o superior. El modelo base es un Mixture-of-Experts de 95.000 millones de parámetros totales con 7.000 millones activos, 512 expertos enrutados en MXFP4, ventana de contexto de 1 millón de tokens y visión nativa Pixtral.

La aportación diferencial del paquete es el mecanismo de steering DUO v3.0, un parámetro de núcleo (`steering_scale`) que permite alternar en tiempo de ejecución entre el comportamiento exacto del modelo original (`0.0`) y una variante calibrada (`1.0`) sin recargar pesos ni reiniciar el servidor. Incluye además dos perfiles de despliegue en un único repositorio: `gb202-tp2` para dos GPUs de 96 GB con tensor parallelism y `gb202-tp1` para una sola GPU de 96 GB. El repositorio ocupa 118,6 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que empaqueta optimizaciones de inferencia muy específicas (cuantización MXFP8 en GDP y cabezas de draft, absorción KV-only de MTP, prefill FP8 con Tensor Cores y decodificación especulativa adaptativa) en un formato verificable criptográficamente, algo poco habitual en el ecosistema open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer, con visión nativa Pixtral; el paquete añade steering inline DUO v3.0 |
| Parametros totales | 95B (según el modelo base NemoChonk-Nano-95B-A7B-Preview) |
| Parametros activos | 7B (A7B); 512 expertos enrutados en MXFP4 |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (GDP y cabezas de draft), FP8 block128 para prefill; etiqueta 8-bit en el repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 118,6 GB); runtime propietario Flare (`library_name: flare`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 95B parámetros totales y 7B activos por token, con 512 expertos enrutados cuantizados en MXFP4. Incorpora visión nativa mediante el encoder Pixtral y una ventana de contexto de 1M tokens. El paquete WARMIND no modifica los pesos del modelo base en modo stock: con `steering_scale = 0.0` el comportamiento es bit-exacto respecto a NemoChonk-Nano-95B (deriva máxima de logprob de 0,000000 y cero expertos MXFP4 modificados).

Las innovaciones técnicas del paquete se concentran en el runtime Flare (rama `feat/mistral5-superstack-v3`): fusión `clamped_relu2+MXFP8` con `DecoderScratch` compartido y solapamiento decode/commit (REC#539), cuantización MXFP8 del GDP (REC#542), absorción KV-only de MTP (REC#543), tácticas KV de 4 warps (REC#545), seguimiento numérico de la visión Pixtral (REC#546) y prefill GQA disperso con Tensor Cores FP8 directos `fp8_block128` (REC#551 y FI#604). La decodificación especulativa usa MTP adaptativo con `D=3`, `speculative_token_capacity = 64` y cabezas de draft en MXFP8, lo que según el autor preserva la aceptación completa de MTP frente a nvfp4. El steering DUO v3.0 aplica calibración ortogonalizada con aislamiento de namespaces de caché de prefijo (0/0 de sangrado entre escalas).

No se dispone de datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con ventana de contexto de hasta 1M tokens.
- Visión nativa mediante Pixtral, con concurrencia de imagen configurada en 4.
- Modo de decodificación especulativa MTP adaptativo (`mtp_draft_tokens = 3`, capacidad de 64 tokens especulativos).
- Steering en tiempo de ejecución por petición mediante `steering_scale` (de 0.0 a 1.0), con paridad exacta en lotes mixtos (8/8 verificado).
- Capacidad multimodal declarada en las etiquetas del repositorio.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Servicio de inferencia de largo contexto: con 1M tokens de ventana y capacidad KV residente de 10,10M tokens en el perfil `gb202-tp2`, el modelo puede procesar documentos completos (contratos, expedientes, bases de código) en una sola petición sin troceado.
- Análisis de documentos con imágenes: la visión nativa Pixtral permite extraer información de PDF escaneados, capturas o diagramas combinándola con el texto del mismo contexto.
- Evaluación de comportamiento y seguridad: la puerta de verificación "Refusal Flip" (de 89/100 a 0/100 en `gb202-tp2`) indica que el steering permite estudiar y ajustar tasas de rechazo en tiempo de ejecución, útil para investigación en alineamiento.
- Despliegue en un solo nodo de alta gama: el perfil `gb202-tp1` ofrece 5,55M tokens de capacidad KV y 260-277 tok/s en decodificación con una única GPU de 96 GB, adecuado para equipos con un solo acelerador Blackwell.
- Atención al cliente automatizada multi-turno: la combinación de contexto de 1M tokens y concurrencia de 16 permite mantener historiales largos por sesión con throughput sostenido (hasta 2.920 tok/s en decodificación con C=16 en `gb202-tp2`).
- Prefill de prompts masivos: con 31.834 tok/s de prefill a 32K y 29.843 tok/s a 128K en `gb202-tp2`, es apto para pipelines de resumen o clasificación sobre lotes grandes de documentos.
- Investigación en decodificación especulativa: el paquete expone configuraciones de MTP y cuantización de cabezas de draft que permiten reproducir y comparar políticas de aceptación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí publica métricas de rendimiento del runtime:

| Metrica | gb202-tp2 (2x 96 GB) | gb202-tp1 (1x 96 GB) |
|---|---|---|
| Capacidad KV residente | 10,10M tokens (121,7 GiB) | 5,55M tokens (33,8 GiB) |
| Prefill 32K (tok/s) | 31.834 | 31.787 |
| Prefill 128K (tok/s) | 29.843 | 29.719 |
| Decode C=1, 0K (tok/s) | 419,4 | 260,6 |
| Decode C=1, 64K (tok/s) | 437,7 | 261,5 |
| Decode C=1, 128K (tok/s) | 417,0 | 276,9 |
| Decode pico C=16 (tok/s) | 2.920 | 1.880 |

Puertas de verificación DUO (ambos perfiles en estado PASS): deriva cero en modo 0.0 (0,000000 de logprob), aislamiento de caché de prefijo (0/0), paridad en lote concurrente mixto (8/8) y visión Pixtral nativa (12/12 en `s0` y `s1`).

## Requisitos de hardware

- VRAM: el paquete unificado ocupa 110,49 GiB, frente a 114,00 GiB si se despliegan los núcleos por separado. El perfil `gb202-tp2` requiere 2 GPUs de 96 GB (192 GB totales); el perfil `gb202-tp1` requiere 1 GPU de 96 GB.
- GPUs compatibles: exclusivamente Blackwell SM120 (serie GB202), como la RTX 5090 en su variante de 32 GB. No hay soporte declarado para A100, H100 ni generaciones anteriores.
- GPU de consumo: el paquete principal no cabe en una RTX 5090 de 32 GB; el autor publica un núcleo específico solo texto para 2x RTX 5090 en `jcartu/WARMIND-NemoChonk-Nano-95B-5090-DUO-FLARE-gb202`.
- Despliegue: runtime Flare v0.7.7 o superior con `flare run`, selección de perfil con `--deployment gb202-tp2` o `gb202-tp1`, verificación con `--publisher-keys`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de benchmarks; la decodificación en `gb202-tp2` se mantiene entre 417 y 438 tok/s con C=1 independientemente de la longitud de contexto (0K a 128K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WARMIND NemoChonk Nano-95B DUO (este) | 95B totales / 7B activos | 1M | Apache 2.0 | Hugging Face, runtime Flare |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | 1M | no disponible en esta ficha | Hugging Face |
| jcartu/WARMIND-NemoChonk-Nano-95B-5090-DUO-FLARE-gb202 | 95B totales / 7B activos | no disponible | Apache 2.0 (etiqueta del repo) | Hugging Face, solo texto, 2x RTX 5090 |
| jcartu/WARMIND-NemoChonk-Flash-422B-DUO-FLARE-gb202 | 422B (según el nombre) | no disponible | Apache 2.0 (etiqueta del repo) | Hugging Face, 4x 96 GB |

El paquete se diferencia del modelo base en el runtime optimizado, el steering en tiempo de ejecución y la firma criptográfica; frente al núcleo para RTX 5090, añade visión nativa y mayor capacidad KV a cambio de requerir GPUs de 96 GB. Los datos de benchmarks comparativos entre estas variantes no están disponibles.

## Limitaciones y advertencias

- Dependencia total del runtime Flare: los pesos no son utilizables con vLLM, llama.cpp, Ollama ni TGI según la información disponible, lo que limita la portabilidad.
- Hardware restringido a Blackwell SM120 (GB202); no hay soporte declarado para generaciones anteriores.
- El steering DUO modifica el comportamiento del modelo (la tasa de rechazo cae de 89/100 a 0/100 con `steering_scale = 1.0`); debe revisarse antes de usarlo en producción, ya que puede desactivar salvaguardas del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo base es una versión Preview: no hay evidencia pública de validación independiente.
- El recuento de parámetros está marcado como no verificado por la plataforma; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingüe.
- Datos de entrenamiento del modelo base no disponibles: se desconocen composición del dataset, sesgos y uso de RLHF o DPO.
- Los benchmarks publicados son exclusivamente de rendimiento del runtime, no de calidad de tareas; el riesgo de alucinación no está cuantificado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jcartu/WARMIND-NemoChonk-Nano-95B-DUO-FLARE-gb202
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Núcleo para 2x RTX 5090 (solo texto): https://huggingface.co/jcartu/WARMIND-NemoChonk-Nano-95B-5090-DUO-FLARE-gb202
- Núcleo hermano 422B: https://huggingface.co/jcartu/WARMIND-NemoChonk-Flash-422B-DUO-FLARE-gb202
- Núcleo hermano 422B MXFP8: https://huggingface.co/jcartu/WARMIND-NemoChonk-Flash-422B-MXFP8-DUO-FLARE-gb202
- Colección WARMIND: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Repositorio GitHub del proyecto: https://github.com/jcartu/WARMIND
