# higa2515/Qwen3.8-27B-QSA-DFly2-GGUF

## Resumen

Qwen3.8-27B-QSA-DFly2-GGUF es un conjunto de pesos auxiliares (sidecars) en formato GGUF publicados por el usuario higa2515 para implementar decodificación especulativa DFly2 y, opcionalmente, el modo híbrido DMTP sobre el mecanismo Qwen Sparse Attention (QSA) en un modelo base Qwen3.8-27B. No se trata de un modelo autónomo: los ficheros del repositorio son únicamente el indexador QSA y el drafter DFly2 de 5 capas, y requieren un GGUF denso sin fusionar de Qwen3.8-27B (por ejemplo, el de unsloth) más una compilación parcheada de llama.cpp (parches 0001–0020) para funcionar.

El objetivo es acelerar la inferencia de un transformer denso de aproximadamente 27 mil millones de parámetros mediante atención dispersa Top-K y decodificación especulativa con drafter ligero, reduciendo el coste por token sin reentrenar el modelo principal. Según la model card, en una única V100 de 32 GB DFly2 alcanza entre 1,46x y 1,52x de speedup (57,49 t/s de media a 8k de contexto; 48,60 t/s a 27,4k), mientras que DMTP llega a 1,53x (57,96 t/s a 8k). El MTP integrado del propio Qwen3.8 sigue siendo más rápido hoy (1,68x–1,76x) y no necesita drafter adicional.

Es relevante porque documenta una vía práctica para exprimir hardware modesto con modelos de 27B en llama.cpp, pero su estado es de "research preview": los pesos no funcionan en llama.cpp estándar, Ollama, LM Studio ni Inference Endpoints, y exigen compilar el fork kuraneko1/llama.cpp-qsa-sidecar. La licencia del repositorio es Apache-2.0, heredada del modelo base Qwen3.8-27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3.8-27B con Qwen Sparse Attention (QSA) Top-K y drafter especulativo DFly2 de 5 capas |
| Parametros totales | 2.149.995.905 (dato de safetensors del modelo base registrado; el modelo principal Qwen3.8-27B no reporta cifra exacta en la informacion disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens configurados en los ejemplos de arranque (`-c 40960`) |
| Tipos de cuantizacion | Q4_K_M, Q8_0 y BF16 (para el drafter); Q8_0 y F32 (para el indexador) |
| Idiomas soportados | en, ja (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (sidecars: `qsa-indexer-v2-q8_0.gguf`, `qsa-indexer-v2.gguf`, `dfly2-p6c-Q4_K_M.gguf`, `dfly2-p6c-Q8_0.gguf`, `dfly2-p6c-BF16.gguf`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer denso de la familia Qwen3 con atención estándar. Sobre él, el autor aplica Qwen Sparse Attention (QSA, arXiv:2608.30320): un indexador Top-K que selecciona las claves y valores relevantes por cabeza y capa, reduciendo el coste de atención en contextos largos. El indexador se destila desde un teacher BF16 (higa2515/Qwen3.8-27B-QSA-BF16) mediante el código de kuraneko1/qsa-indexer-forge, y se publica en dos variantes: Q8_0 (55,7 MB, recomendada, con proyecciones 2D cuantizadas y RMSNorms en F32) y F32 completa (210 MB).

Sobre esa base, el drafter DFly2 (arXiv:2611.34776) es una red de 5 capas entrenada por destilación online (checkpoint Step 3100) para proponer tokens candidatos que el modelo principal verifica en paralelo. El modo DMTP (arXiv:2611.37561) combina el slot MTP integrado del modelo (blk.64) con los slots 2..N del drafter DFly2, activado mediante la variable de entorno `LLAMA_DFLY2_DMTP=1`. La implementación requiere los parches 0001–0020 del fork kuraneko1/llama.cpp-qsa-sidecar; los sidecars no son autónomos y deben combinarse con un GGUF denso sin fusionar (`-m`), ya que pasar un GGUF QSA ya fusionado junto con `--qsa-indexer` se rechaza al cargar.

## Capacidades

- Generación de texto autoregresiva con el modelo base Qwen3.8-27B (no se documentan capacidades adicionales específicas de los sidecars).
- Aceleración de inferencia mediante decodificación especulativa DFly2 (hasta 1,52x según la model card) y modo híbrido DMTP (hasta 1,53x).
- Atención dispersa Top-K mediante indexador QSA, pensada para contextos largos (hasta 40.960 tokens en los ejemplos).
- Compatibilidad con MTP integrado del modelo base (blk.64), que según la model card sigue siendo la opción más rápida (1,68x–1,76x) y solo necesita el indexador de 55,7 MB.
- Idiomas documentados: inglés y japonés.
- No se documentan tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido en la información disponible; dependen del modelo base Qwen3.8-27B, no de estos sidecars.

## Casos de uso

- Aceleración de servidores de inferencia en llama.cpp: desplegar `llama-server` con `--spec-type draft-dfly2` y el drafter Q4_K_M para reducir latencia por token en GPUs de 24 GB, manteniendo el modelo denso Q4_K_M como motor principal.
- Contextos largos con VRAM limitada: usar QSA con indexador Q8_0 (55,7 MB) y KV cache en q8_0 para servir conversaciones de hasta 40k tokens en una única V100 de 32 GB, donde un transformer denso estándar no cabría con KV en F16.
- Evaluación de investigación en decodificación especulativa: comparar DFly2, DMTP y MTP integrado con el mismo modelo base y el mismo hardware para medir speedups reales por tipo de tarea (código, matemáticas, texto general).
- Generación de código en pipelines internos: el drafter Q8_0 es lossless en tau frente a BF16 y ofrece mayor throughput en código y matemáticas en GPUs de 32 GB o más, adecuado para autocompletado o generación de tests en CI.
- Reproducción de experimentos académicos: los enlaces a los tres papers (QSA, DFly2, DMTP) y los logs de verificación permiten replicar las ablaciones y la paridad de logits documentadas en EVALUATION.md.
- Prototipado de asistentes multilingües en inglés y japonés: el modelo base soporta ambos idiomas y los sidecars no alteran la distribución de salida más allá del ruido de cuantización del drafter.
- Despliegue en entornos con requisitos de licencia permisiva: al ser Apache-2.0, se puede integrar en productos comerciales internos siempre que se respete la licencia del modelo base.

## Benchmarks y rendimiento

Datos publicados en la model card (V100 32 GB, operaciones ggml universales, contexto 8k y 27,4k):

| Modo | Speedup | Throughput (8k) | Throughput (27,4k) |
|---|---|---|---|
| DFly2 (n_max=3) | 1,46x–1,52x | 57,49 t/s | 48,60 t/s |
| DMTP | 1,53x | 57,96 t/s | no disponible |
| MTP integrado (blk.64) | 1,68x–1,76x | no disponible | no disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible; solo se documentan métricas de velocidad y la comparación de tau entre cuantizaciones del drafter (Q4_K_M con -0,04 tau frente a BF16 en código; Q8_0 lossless frente a BF16).

## Requisitos de hardware

- VRAM estimada: al menos 24 GB para Q4_K_M del modelo base más sidecars y KV cache q8_0 a 40k de contexto, según la model card.
- GPU recomendadas: V100 32 GB (mediciones oficiales), A100/H100 para mayor throughput; en 24 GB se recomienda el drafter Q4_K_M.
- Cabe en GPU de consumo de gama alta con 24 GB (por ejemplo, RTX 4090) usando Q4_K_M y drafter Q4_K_M, aunque no se publican mediciones en esa GPU.
- Opciones de despliegue: exclusivamente llama.cpp parcheado (fork kuraneko1/llama.cpp-qsa-sidecar, parches 0001–0020) con `llama-server`. No funciona en llama.cpp estándar, Ollama, LM Studio ni HF Inference Endpoints.
- Latencia y throughput: 57,49 t/s a 8k y 48,60 t/s a 27,4k con DFly2 en V100 32 GB; 57,96 t/s a 8k con DMTP. No hay datos para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aceleracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-QSA-DFly2-GGUF (este) | 27B (base) + sidecars | 40.960 | 1,46x–1,53x (DFly2/DMTP) | Apache-2.0 | GGUF sidecar, requiere llama.cpp parcheado |
| Qwen3.8-27B con MTP integrado | 27B | 40.960 | 1,68x–1,76x | Apache-2.0 | GGUF estándar (unsloth), llama.cpp estándar |
| Qwen3.8-27B-QSA-GGUF (merged) | 27B | no disponible | no disponible | Apache-2.0 | GGUF fusionado, sin drafter adicional |
| Qwen3.8-27B denso sin QSA | 27B | no disponible | 1x (referencia) | Apache-2.0 | GGUF estándar, amplia compatibilidad |

## Limitaciones y advertencias

- Los pesos son sidecars: no se ejecutan de forma autónoma y fallan en llama.cpp estándar, Ollama, LM Studio y HF Inference Endpoints.
- Requieren compilar un fork parcheado de llama.cpp; no hay soporte upstream ni binarios precompilados documentados.
- Estado de research preview: la propia model card reconoce que el MTP integrado es más rápido hoy que DFly2 y DMTP.
- El drafter Q4_K_M pierde 0,04 de tau en código frente a BF16; solo Q8_0 es lossless en tau.
- Idiomas documentados limitados a inglés y japonés; el rendimiento en castellano no está evaluado.
- No hay benchmarks de calidad publicados; el impacto de QSA en precisión solo se documenta mediante paridad de logits y ablaciones en el repositorio del autor.
- Riesgo de alucinación inherente al modelo base Qwen3.8-27B, no mitigado por los sidecars.
- La licencia Apache-2.0 del repositorio no exime de verificar la licencia del modelo base y de los GGUFs de terceros utilizados.
- El repositorio ocupa 8,1 GB, pero solo deben descargarse un indexador y un drafter; descargar todo es innecesario.
- No se debe pasar `--drop-nextn` si se planea usar MTP integrado o DMTP, ya que elimina blk.64.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/higa2515/Qwen3.8-27B-QSA-DFly2-GGUF
- Modelo base BF16 DFly2 (Step 3100): https://huggingface.co/higa2515/Qwen3.8-27B-QSA-DFly2
- Teacher QSA v2 BF16: https://huggingface.co/higa2515/Qwen3.8-27B-QSA-BF16
- GGUFs QSA fusionados: https://huggingface.co/higa2515/Qwen3.8-27B-QSA-GGUF
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.8-27B
- GGUFs densos sin fusionar: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Fork parcheado de llama.cpp: https://github.com/kuraneko1/llama.cpp-qsa-sidecar
- Verificación y paridad: https://github.com/kuraneko1/llama.cpp-qsa-sidecar/blob/main/VERIFICATION.md
- Ablaciones y Logit Lens: https://github.com/kuraneko1/qsa-dfly2/blob/main/docs/EVALUATION.md
- Código de destilación y evaluación: https://github.com/kuraneko1/qsa-dfly2
- Código del indexador: https://github.com/kuraneko1/qsa-indexer-forge
- Paper DFly2: https://arxiv.org/abs/2611.34776
- Paper QSA: https://arxiv.org/abs/2608.30320
- Paper DMTP: https://arxiv.org/abs/2611.37561
