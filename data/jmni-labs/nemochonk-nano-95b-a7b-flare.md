# JMNI-Labs/NemoChonk-Nano-95B-A7B-FLARE

## Resumen

NemoChonk-Nano-95B-A7B-FLARE es un paquete de inferencia firmado para producción del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por JMNI-Labs bajo la licencia mistral-5-ecosystem-open-weight-license. El modelo base es un Mixture-of-Experts (MoE) híbrido de 95.000 millones de parámetros totales con 7.000 millones activos por token, que combina 32 capas Gated DeltaProduct, 8 capas Sparse MQA con KV en FP8 y un indexador DSA de 4 cabezas sin positional encoding (NoPE), más 28 capas Shortcut Latent MoE con 512 expertos enrutados en MXFP4, depth-3 MTP y visión Pixtral completa.

La particularidad de esta variante FLARE es que está empaquetada para ejecutarse en una única GPU consumer RTX 5090 (32 GiB, arquitectura Blackwell GB202) con al menos 64 GiB de RAM de sistema, mediante offload jerárquico de expertos MoE. El paquete reduce el footprint fijo en GPU a 9,8 GiB mediante pesos de embeddings y visión mapeados en host, cuantización MXFP8 en los mixers GDP, y un pool de expertos calientes en VRAM de hasta 16,88 GiB. Es relevante porque demuestra inferencia de un MoE de 95B con contexto de hasta 1M tokens en hardware de consumo, con benchmarks de velocidad y calidad verificados emparejados contra el modelo nativo en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 32× Gated DeltaProduct, 8× Sparse MQA (KV FP8 block-128, indexador DSA 4-head NoPE), 28× Shortcut Latent MoE (512 expertos enrutados OCP MXFP4), depth-3 MTP, visión Pixtral |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) con KV en VRAM; 524.288 (512K) recomendado; 655.360 (640K) opción intermedia |
| Tipos de cuantizacion | MXFP4 (expertos enrutados nativos), MXFP8 (mixers GDP online), NVFP4 (draft lm_head para MTP), FP8 (KV cache), BF16/FP32 (lm_head objetivo) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | No disponible (repo de 60,8 GB; safetensors inferido por el predictor incluido, pero no confirmado en la model card) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida que mezcla capas Gated DeltaProduct (un mecanismo de atención lineal/recurrente) con capas Sparse MQA dotadas de KV cache en FP8 con bloques de 128 y un indexador DSA (DSA lightning indexer) de 4 cabezas sin positional encoding. Las capas MoE son de tipo Shortcut Latent con 512 expertos enrutados cuantizados en OCP MXFP4 con activación clamped_relu2(16.0), y se complementan con depth-3 MTP (multi-token prediction). La torre de visión es Pixtral completa. El paquete FLARE añade cuantización MXFP8 online sobre los 32 mixers GDP en BF16 (wqkv_gate y wo), con una reducción de 2,16 GiB de VRAM y el doble de ancho de banda en GDP, validada como estrictamente equivalente en calidad (McNemar p = 1,0000 frente a GDP nativo en BF16). También incorpora un draft lm_head en NVFP4 para las propuestas MTP, manteniendo el lm_head objetivo en BF16/FP32.

El paquete incluye un predictor entrenado ShadowRecurDepthAttn (74,57 MiB, 407 tensores) entrenado sobre 1,0M de tokens de entrenamiento y 100K de validación en dominios fineweb-edu, the-stack-smol-xl, gsm8k y ultrachat_200k con tokenizador Tekken v15. Este predictor sirve para priorizar la precarga de expertos en escenarios de offload a NVMe o de alta concurrencia con KV de 1M. No se dispone de información sobre el número total de tokens de entrenamiento del modelo base, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento mediante etiquetas think verificadas en la cualificación en vivo.
- Generación de código y matemáticas (GSM8K-200 con 94,0% en configuración greedy C=4).
- Visión multimodal completa mediante la torre Pixtral, con pesos mapeados en host (3,11 GiB) y retención total de la capacidad visual.
- Tool calling y function calling con llamadas paralelas en formato DELIMITED_ARGS_JSON, verificado en producción.
- Soporte de agentes y razonamiento multi-paso, con MTP (multi-token prediction) de profundidad 3 y lanes de decodificación MTP por batch.
- Recuperación de aguja en contexto largo (needle retrieval verificado a 5K y 16K tokens, con top-k DSA superior a 2048 y supertile superior a 4096).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Compresión de KV sin pérdida en CPU (lossless-kv-compression) y caché de prefijo de hasta 16 GiB.

## Casos de uso

- Asistente de contexto largo en estación de trabajo: el modelo permite procesar documentos de hasta 512K tokens (recomendado) o 1M tokens en una única RTX 5090, útil para análisis de repositorios completos, contratos extensos o libros técnicos con recuperación de aguja verificada a 16K y superior.
- Generación de código en pipelines de CI/CD: con tool calling paralelo en DELIMITED_ARGS_JSON y 94,0% en GSM8K-200, puede integrarse en revisión automática de parches, generación de tests y resolución de incidencias con contexto de repositorio.
- Atención al cliente automatizada multi-turno: la ventana de 512K–1M tokens permite mantener historiales extensos de conversación y documentación de producto sin truncado agresivo, con caché de prefijo de 16 GiB para reutilización entre turnos.
- Análisis multimodal de documentación técnica: la torre Pixtral completa permite extraer información de capturas, diagramas y PDFs escaneados junto con texto, manteniendo los pesos de visión mapeados en host sin sacrificar el pool de expertos en GPU.
- Agentes autónomos con razonamiento multi-paso: el modo think y el MTP de profundidad 3 reducen latencia en cadenas de razonamiento, adecuado para planificación de tareas y ejecución de herramientas encadenadas.
- Investigación en eficiencia de inferencia MoE: el paquete expone configuración de pool VRAM/RAM, predictor de expertos y offload jerárquico, sirviendo como banco de pruebas reproducible para estudiar trade-offs de contexto, concurrencia y ancho de banda PCIe.
- Despliegue en entornos con restricciones de GPU de datacenter: al necesitar solo una RTX 5090 y 64 GiB de RAM de sistema, permite servir un MoE de 95B en estaciones de trabajo o nodos edge sin A100/H100.

## Benchmarks y rendimiento

Rendimiento en una única NVIDIA RTX 5090 (32 GiB, PCIe Gen5 x16, 120 GiB de RAM), con 9,8 GiB de footprint fijo en GPU:

| Configuración | VRAM KV | Pool expertos calientes | C=1 prosa (med / max) | C=4 agregado (por stream) | Prefill frío 8K | H2D en caliente |
|---|---:|---:|---:|---:|---:|---:|
| 512K VRAM KV (recomendado) | 3,3 GiB (524K tok) | 16,88 GiB (37,8%) | 165,6–173,4 / 183,7 tok/s (math: 211,8) | 250,8–284,7 (73,1) | 8.382 tok/s | 95,8 MiB/tok |
| 640K VRAM KV | 4,1 GiB (655K tok) | 16,06 GiB (36,0%) | 158,8 / 166,2 tok/s | 228,3 (64,1) | 7.447 tok/s | 117,8 MiB/tok |
| 1M VRAM KV | 6,4 GiB (1,05M tok) | 13,74 GiB (30,8%) | 147,1 / 155,5 tok/s | 225,4 (256,7 con predictor aprendido) | 7.569 tok/s | 132,8 MiB/tok |

Verificación de calidad emparejada (GDP nativo BF16 frente a MXFP8 online + draft NVFP4):

| Benchmark | GDP nativo BF16 | Este paquete | Veredicto |
|---|---:|---:|---|
| Hotel Lights (N=3, 64K, seed 42) | EXACT 3/3 | EXACT 3/3 | Idéntico 100% |
| Estonia (N=1, 32K, seed 42) | PASS 1/1 | PASS 1/1 | Idéntico 100% |
| GSM8K-200 (greedy, C=4) | 188/200 (94,0%) | 188/200 (94,0%) | Empate exacto (McNemar p = 1,0000) |

Rendimiento del predictor ShadowRecurDepthAttn incluido:

| Escenario | Métrica | Valor |
|---|---|---|
| DMA (k=2, L0..26) | Mean Top-16 recall | 0,8850 (min 0,7686, max 0,9543) |
| DMA (k=2, L0..26) | Cold VRAM-miss PR-AUC | 0,7718 |
| NVMe (k=4, L0..23) | Mean Top-16 recall | 0,8428 |
| NVMe (k=4, L0..23) | Cold VRAM-miss PR-AUC | 0,6928 |
| Embed-Reshaper (L0..L3) | Top-16 recall | L0=0,5774, L1=0,6112, L2=0,6015, L3=0,4782 |

## Requisitos de hardware

- VRAM mínima: 9,8 GiB de footprint fijo en GPU más el KV cache seleccionado (3,3 GiB para 512K, 4,1 GiB para 640K, 6,4 GiB para 1M).
- GPU objetivo: una única NVIDIA RTX 5090 (32 GiB, GB202, SM120) con PCIe Gen5 x16. El paquete está firmado como gb202-tp1.
- RAM de sistema: mínimo 64 GiB (44,6 GiB de pool de expertos en RAM más 4,6 GiB de embed/visión mapeados en host); en hosts de 64 GiB se recomienda reducir --prefix-cache-memory a 4G.
- No cabe en GPUs consumer con menos de 32 GiB (por ejemplo, RTX 4090 de 24 GiB) sin ajustar el pool de expertos por debajo de los valores documentados.
- Despliegue: runtime Flare >= v0.7.6 con soporte de transferencia asíncrona de MoE por niveles; se recomiendan los PR de Helios #1212 y #1211 para batching H2D de 64 niveles. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Comando de referencia: flare run JMNI-Labs/NemoChonk-Nano-95B-A7B-FLARE@gb202-tp1 con --kv-cache-limit 524288, --memory-limit -512M, --pool-vram 17.5G, --pool-ram 48G, --prefix-cache-memory 16G y --lossless-kv-compression cpu.
- Throughput estimado: 165,6–173,4 tok/s en C=1 (hasta 211,8 en matemáticas) y 250,8–284,7 tok/s agregados en C=4 con la configuración de 512K; prefill frío de 8.382 tok/s a 8K.
- Ancho de banda H2D en caliente: 95,8 MiB/tok con 512K KV (reducción del 15% gracias al knapsack entrenado en B300 y a la precarga empírica de prioridad).

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-FLARE (este) | 95B / 7B | Hasta 1M (512K recomendado) | GSM8K-200 94,0%; 165–173 tok/s C=1 en RTX 5090 | mistral-5-ecosystem-open-weight-license | Hugging Face (JMNI-Labs), runtime Flare |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B / 7B | No disponible | No disponible en la información proporcionada | No disponible | Hugging Face (Mistral AI) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa se limita al modelo base del que deriva este paquete.

## Limitaciones y advertencias

- Licencia "other" (mistral-5-ecosystem-open-weight-license): es necesario revisar LICENSE.md antes de cualquier uso comercial; no se garantiza permiso comercial genérico.
- El despliegue está atado al runtime Flare >= v0.7.6 y a kernels específicos de SM120 (flashinfer PRs #588, #591, #592, #593, #594); no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- Requiere hardware muy concreto: RTX 5090 (32 GiB, GB202) y al menos 64 GiB de RAM de sistema; no funciona en GPUs consumer de 24 GiB sin recortar el pool de expertos.
- El rendimiento depende críticamente del ancho de banda PCIe Gen5 x16; en configuraciones PCIe Gen4 o con menos lanes el throughput y el H2D empeorarán de forma no cuantificada en la información disponible.
- El modelo base es una versión "Preview"; el paquete hereda cualquier limitación de calidad, sesgo o alucinación de dicha versión, no documentadas en la model card.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe más allá de lo que el modelo base ofrezca.
- Riesgo de alucinación no cuantificado en la información proporcionada; los benchmarks publicados (GSM8K-200, Hotel Lights, Estonia) son de alcance reducido y no sustituyen una evaluación propia en el dominio de producción.
- El modo de razonamiento utiliza etiquetas think; en producción conviene filtrar su contenido si no se desea exponer el razonamiento interno.
- La cuantización MXFP8 de los mixers GDP y el draft NVFP4 están validados con McNemar p = 1,0000 en GSM8K-200, pero la equivalencia exacta solo se ha comprobado en los benchmarks listados, no en todos los dominios.
- El predictor ShadowRecurDepthAttn incluido está entrenado sobre un conjunto limitado (1,0M tokens de fineweb-edu, the-stack-smol-xl, gsm8k y ultrachat_200k); su recall en offload a NVMe cae a 0,8428 y el PR-AUC a 0,6928, por lo que el rendimiento con disco es inferior al de DMA.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/JMNI-Labs/NemoChonk-Nano-95B-A7B-FLARE
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime Flare (NVIDIA hyperflare-inference): https://github.com/NVIDIA/hyperflare-inference
- Licencia (LICENSE.md en el repo del paquete): https://huggingface.co/JMNI-Labs/NemoChonk-Nano-95B-A7B-FLARE/blob/main/LICENSE.md
- Predictor incluido: predictor/mistral5_shadow_predictor.safetensors (SHA256 ef60284453a1ac67e21ee4becf3639183adde146211cf8e971781d4666d18546) y predictor/mistral5_shadow_predictor_hp.safetensors en la rama main del repo del paquete.
