# kutup-project/Qwen4-35B-A3B-abliterated-Quark-MXFP4-FP8Attn-FP8PLE

## Resumen

Qwen4-35B-A3B-abliterated-Quark-MXFP4-FP8Attn-FP8PLE es una cuantizacion hibrida publicada por kutup-project sobre el modelo abliterado (sin mecanismos de rechazo) Qwen4-35B-A3B-abliterated de OrcaRouter, que a su vez deriva de Qwen/Qwen4-35B-A3B. El modelo base es un transformer MoE de ~35.000 millones de parametros totales con ~3.000 millones activos por token (de ahi el sufijo A3B), con 40 capas de expertos (256 expertos enrutados y 1 compartido por capa) y una mezcla de 30 capas GatedDeltaNet y 10 capas de Qwen Sparse Attention.

La aportacion de esta variante es una cuantizacion mixta orientada a servido de contexto largo en GPUs AMD RDNA4 (gfx1201, Radeon AI PRO R9700): expertos MoE en OCP MXFP4 (grupos de 32, escalas e8m0), proyecciones de atencion en FP8 E4M3 por canal con activaciones dinamicas por token, escalas KV calibradas en FP32 para las capas QSA y embeddings PLE en FP8 E4M3 descargados a RAM del host (~19 GiB por worker). El resultado pesa ~44,4 GB en disco y ocupa ~23,9 GB de VRAM en pesos, lo que permite servirlo en un host de 64 GB de RAM con una o dos R9700.

Es relevante porque demuestra una receta de cuantizacion agresiva pero selectiva (mantiene en BF16 las puertas GDN, el indexer QSA, el router MoE, el tower de vision, `lm_head` y `embed_tokens`) para reducir huella sin degradar componentes sensibles, y porque el pipeline es multimodal image-text-to-text con torre de vision y modulo MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (30x GatedDeltaNet + 10x Qwen Sparse Attention), con torre de vision y MTP |
| Parametros totales | 40.654.219.923 (~40,7B segun metadatos del Hub; el nombre comercial indica 35B-A3B) |
| Parametros activos | ~3B (sufijo A3B; no se detalla el desglose exacto) |
| Longitud de contexto | No disponible en la informacion proporcionada (el script de ejemplo usa KV_MEM=15.500.000.000 y CHUNK=4096) |
| Tipos de cuantizacion | MXFP4 (expertos MoE, group_size=32, escala e8m0), FP8 E4M3 por canal (atencion), FP8 E4M3 (PLE), BF16 (gates GDN, indexer QSA, router, vision, lm_head, embed_tokens) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (hereda los terminos de orcarouter/Qwen4-35B-A3B-abliterated) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas, cada una con 256 expertos enrutados mas 1 experto compartido, y una atencion hibrida: 30 capas GatedDeltaNet (mecanismo de estado lineal con puertas de decaimiento y beta) y 10 capas de Qwen Sparse Attention (QSA) con un indexer dedicado. Incluye Per-Layer N-gram Embeddings (PLE) repartidos en 128 shards, mixers HyperConnection y un modulo MTP (multi-token prediction). El pipeline declarado es image-text-to-text, con torre de vision (`model.visual.*`) mantenida en BF16.

La cuantizacion de kutup-project aplica OCP MXFP4 a todos los expertos MoE con escalas estaticas e8m0 y activaciones dinamicas; FP8 E4M3 por canal (escala FP32 por fila) a las 130 proyecciones GDN y QSA, con activaciones FP8 dinamicas por token y escalas escalares calibradas en FP32 para `k_proj`/`v_proj` de las 10 capas QSA; y FP8 E4M3 nativo para los PLE con una unica escala global FP32, descargados a RAM del host (~19 GiB por worker mediante `Qwen4ExpPLEFp8EmbeddingMethod`). Se conservan en BF16 exacto los elementos sensibles: puertas de decaimiento/beta GDN (`in_proj_a`, `in_proj_b`, `conv1d`), indexer QSA (`index_qk_proj`), mixers HyperConnection, router MoE y puertas del experto compartido, torre de vision, `mtp.*`, `lm_head` y `embed_tokens`.

El modelo es una derivacion abliterated (eliminacion de direcciones de rechazo) realizada por OrcaRouter sobre Qwen4-35B-A3B. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto, pipeline image-text-to-text).
- Comprension de imagenes mediante torre de vision mantenida en BF16.
- Razonamiento de multiples pasos y uso en agentes, apoyado en el modulo MTP y la atencion dispersa QSA.
- Generacion de codigo y matematicas (capacidad heredada del modelo base; no hay benchmarks publicados en la ficha).
- Contexto largo: la receta esta optimizada para servido de contexto largo con KV escalado en FP32 y PLE descargado a host.
- Sin mecanismos de rechazo (abliterated/uncensored), lo que permite respuestas sin filtros de seguridad del modelo base.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Servido de contexto largo en estaciones de trabajo AMD RDNA4: con ~23,9 GB de pesos en VRAM y ~19 GiB de PLE en RAM del host, el modelo cabe en una o dos Radeon AI PRO R9700 y permite ventanas de contexto extensas usando KV_MEM configurable (el ejemplo usa 15,5 GB de KV).
- Analisis de documentos e imagenes combinados: al ser image-text-to-text con torre de vision en BF16, es adecuado para extraer informacion de capturas, diagramas o paginas escaneadas junto con texto largo.
- Agentes autonomos y razonamiento multi-paso: el modulo MTP y la atencion dispersa QSA reducen el coste de decodificacion en tareas de varios pasos, y la ausencia de rechazo evita bloqueos en dominios sensibles.
- Generacion de codigo en pipelines internos: el modelo hereda las capacidades de codigo de Qwen4-35B-A3B y los pesos de `lm_head` y `embed_tokens` se mantienen en BF16 para preservar fidelidad en la salida.
- Investigacion en seguridad y alineamiento: al ser una variante abliterated, sirve como referencia para estudiar el efecto de la eliminacion de rechazo y comparar con el modelo base Qwen4-35B-A3B.
- Despliegue con presupuesto de RAM ajustado (64 GB): la variante FP8PLE reduce el repo a 44,4 GB frente a los 64,9 GB de la variante BF16PLE, manteniendo la misma huella de VRAM (~23,9 GB).
- Evaluacion de recetas de cuantizacion hibrida MXFP4 + FP8: util para medir el impacto de cuantizar atencion y PLE por separado frente a las variantes MXFP4 puro o BF16PLE del mismo autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para pesos: ~23,9 GB (segun la tabla de variantes de la model card).
- RAM del host: ~19 GiB por worker para los PLE en FP8 (pinned host RAM); el repo en disco ocupa 44,4 GB. La model card recomienda hosts con 64 GB de RAM para esta variante.
- GPU objetivo: AMD RDNA4 gfx1201, 1x o 2x Radeon AI PRO R9700 (el script de ejemplo usa TP=2).
- Cabe en GPU consumer: no disponible; la receta esta pensada para R9700, no se mencionan RTX 4090 ni otras consumer.
- Opciones de despliegue: kutup-project/kutup-inference (script `serve.sh` con variables MODEL, KV_MEM y CHUNK). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Configuracion de ejemplo: `KV_MEM=15500000000 CHUNK=4096` para contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | VRAM pesos | Disco | Licencia |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-Quark-MXFP4-FP8Attn-FP8PLE (este) | ~40,7B totales / ~3B activos | No disponible | MXFP4 MoE + FP8 atencion + FP8 PLE | ~23,9 GB | 44,4 GB | Apache 2.0 |
| Qwen4-35B-A3B-abliterated-Quark-MXFP4-FP8Attn-BF16PLE | ~40,7B totales / ~3B activos | No disponible | MXFP4 MoE + FP8 atencion + BF16 PLE | ~23,9 GB | 64,9 GB | Apache 2.0 |
| Qwen4-35B-A3B-abliterated-Quark-MXFP4 | ~40,7B totales / ~3B activos | No disponible | MXFP4 MoE + BF16 atencion + BF16 PLE | ~25,1 GB | 66,2 GB | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (base) | ~40,7B totales / ~3B activos | No disponible | BF16 (sin cuantizar) | No disponible | No disponible | Apache 2.0 |

Las tres variantes de kutup-project comparten arquitectura y difieren solo en que componentes se cuantizan: la variante FP8PLE sacrifica precision en los embeddings PLE para reducir el repo de 64,9 GB a 44,4 GB; la variante MXFP4 pura mantiene atencion y PLE en BF16 a cambio de ~1,2 GB mas de VRAM y 66,2 GB de disco.

## Limitaciones y advertencias

- Modelo abliterated: se han eliminado los mecanismos de rechazo del modelo base, por lo que puede generar contenido que el modelo original bloquearia. La model card recomienda anadir capas de moderacion y seguridad para cualquier despliegue en produccion.
- Riesgo de alucinacion: no hay evaluaciones publicadas en la informacion disponible; la cuantizacion agresiva de expertos a 4 bits y de atencion a FP8 puede degradar la fidelidad factual respecto al modelo base en BF16.
- Precision reducida en atencion: las proyecciones GDN y QSA usan FP8 E4M3 con escalas por canal; las escalas KV de QSA estan calibradas en FP32, pero no se documenta el metodo de calibracion ni el impacto medido.
- PLE en FP8 con una unica escala global FP32: es la cuantizacion mas agresiva del conjunto y la que mas probablemente afecte a la fidelidad; la variante BF16PLE existe precisamente para comparar.
- Dependencia de hardware: la receta esta optimizada para AMD RDNA4 (gfx1201) y el runtime kutup-inference; no se documenta compatibilidad con CUDA, vLLM ni llama.cpp.
- Contexto maximo no documentado: no se indica la longitud de contexto soportada por el modelo base ni por esta variante.
- Idiomas soportados no documentados.
- Restricciones de licencia: Apache 2.0 heredada de orcarouter/Qwen4-35B-A3B-abliterated; se deben respetar tambien los terminos de seguridad y descargo de responsabilidad de ese modelo.
- Repositorio sin descargas ni likes en el momento de la consulta (0 y 0), lo que indica que no hay validacion comunitaria publica de la receta.

## Enlaces

- Hugging Face: https://huggingface.co/kutup-project/Qwen4-35B-A3B-abliterated-Quark-MXFP4-FP8Attn-FP8PLE
- Variante BF16PLE: https://huggingface.co/kutup-project/Qwen4-35B-A3B-abliterated-Quark-MXFP4-FP8Attn-BF16PLE
- Variante MXFP4: https://huggingface.co/kutup-project/Qwen4-35B-A3B-abliterated-Quark-MXFP4
- Modelo base abliterated: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime de inferencia: https://github.com/kutup-project/kutup-inference
