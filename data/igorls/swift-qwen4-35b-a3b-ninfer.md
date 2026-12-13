# igorls/Swift-Qwen4-35B-A3B-ninfer

## Resumen

Swift-Qwen4-35B-A3B-ninfer es un artefacto de pesos preconvertidos en formato `.ninfer` (v3) del modelo base `ukisai/Swift-Qwen4-35B-A3B`, un ajuste fino de la familia Qwen4 con arquitectura MoE. Lo publica el usuario `igorls`, autor de la herramienta de inferencia NInfer, y su proposito es servir el modelo de forma optimizada sobre GPUs NVIDIA Blackwell (arquitectura `sm_120a`), concretamente la RTX PRO 6000 (96 GB) y la GeForce RTX 5090 (32 GB).

El modelo combina un LM MoE de 35B parametros con 256 expertos y top-8 de activacion, un modulo de Per-Layer Embeddings (PLE) de 20B, un cabezal MTP (Multi-Token Prediction) de 2B y un encoder de vision de 27 capas. La variante publicada, `turbo_nvfp4`, aplica cuantizacion NVFP4 (W4A4) a los expertos enrutados y FP8 con escalado por fila a las capas densas y mixers, reduciendo el artefacto a 31,20 GiB en disco.

Es relevante porque demuestra un pipeline completo de cuantizacion agresiva (FP4 + FP8 + NF4) para modelos MoE de gran contexto (1M tokens nativos) con decodificacion especulativa MTP integrada, manteniendo perplexidad ligeramente inferior a la del modelo base en la misma receta de cuantizacion y reduciendo el consumo de tokens de razonamiento entre un 15% y un 33%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida: 40 capas (30 GDN + 10 QSA), 256 expertos, top-8, con PLE y MTP |
| Parametros totales | 35B (LM MoE) + 20B (PLE) + 2B (MTP) + encoder de vision de 27 capas |
| Parametros activos | 3B (denominacion A3B, top-8 de 256 expertos) |
| Longitud de contexto | 1M tokens nativos (QSA); en servidor de ejemplo se limita a 131.072 tokens con pool KV de 16 GiB |
| Tipos de cuantizacion | Expertos enrutados W4A4 NVFP4; capas densas y mixers en FP8 con escalado por fila; PLE en NF4 paginado (`nf4_g16_e4m3fn`); vision en Q4/Q5/Q6/Q8 (`q4_g64_fp16`, `q5_g64_fp16`, `q6_g64_fp16`, `q8_g32_fp16`); KV cache FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (v3) + `.part-0001`; requiere la herramienta NInfer para su carga |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer MoE con 40 capas divididas en 30 capas GDN (probablemente variante de atencion lineal tipo Gated Delta Net) y 10 capas QSA (atencion con indexado, segun los pesos `index_q/k` mencionados). El bloque MoE usa 256 expertos con enrutamiento top-8, lo que da lugar a la denominacion A3B (aproximadamente 3B parametros activos por token). Se anaden Per-Layer Embeddings (PLE) de 20B en formato paginado, un cabezal MTP de 2B para decodificacion especulativa y un encoder de vision de 27 capas. El protocolo de chat es `encoding_qwen4`.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO en el modelo base `ukisai/Swift-Qwen4-35B-A3B`. La model card del artefacto solo documenta el proceso de conversion y cuantizacion: receta `qwen4_35b_a3b_pro6000_turbo_nvfp4`, con 82 objetos NVFP4 para expertos enrutados, 128 objetos NF4 para PLE y pesos densos en FP8. La innovacion tecnica destacable es la combinacion de cuantizacion mixta por tipo de tensor con decodificacion especulativa MTP adaptativa (K=5) y soporte de Disk PLE para GPUs con 32 GB de VRAM.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think) y parametro `reasoning_effort`.
- Generacion de codigo, con verificacion documentada al 100% en suites de razonamiento y codigo.
- Vision: OCR, lectura de graficos y capturas de codigo, mediante el encoder de 27 capas cuantizado.
- Tool calling y function calling, con salida JSON estricta validada al 100% en las pruebas del autor.
- Soporte de agentes y razonamiento multi-paso con contexto largo (recall verificado a 36,5K tokens).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa nativa via MTP con politica adaptativa y `draft-tokens` configurable.
- Contexto nativo de 1M tokens (QSA), limitado en la practica por el pool KV configurado.

## Casos de uso

- Razonamiento y codigo en produccion sobre RTX PRO 6000: el artefacto esta optimizado para esta GPU con 96 GB, permitiendo servir el modelo completo en VRAM residente con pool KV FP8 de 16 GiB y concurrencia 8, adecuado para pipelines de generacion de codigo con validacion JSON estricta.
- Analisis de documentos largos: con contexto nativo de 1M tokens y recall verificado a 36,5K, el modelo puede procesar informes extensos, contratos o bases de codigo completas en una sola pasada.
- Atencion al cliente automatizada: el soporte de tool calling y JSON estricto permite integrar el modelo en flujos de gestion de tickets con llamadas a APIs internas, con contexto multi-turno largo.
- Procesamiento de imagenes tecnicas: el encoder de vision cuantizado permite extraer texto de capturas de codigo, tablas y graficos en pipelines de documentacion o auditoria.
- Despliegue en estacion de trabajo con RTX 5090: gracias al soporte de Disk PLE, el modelo cabe en 32 GB de VRAM paginando los embeddings a disco, habilitando inferencia local de un MoE de 35B en hardware consumer de gama alta.
- Razonamiento eficiente en coste: la reduccion del 15-33% en tokens de pensamiento y la mejora de 1,56x en tiempo total en suites de razonamiento reducen el coste por consulta en cargas de agentes.
- Servicio de inferencia de alto throughput: con prefill de 36,15k tok/s y decodificacion de 346,7 tok/s en single-stream, es adecuado para backends de baja latencia en entornos con una sola GPU Blackwell.

## Benchmarks y rendimiento

Perplexity medida con `ninfer-ppl-1m-v1 --quick` (261.161 tokens, KV FP8):

| Variante | chinese_reference | english_long_form | english_reference | ninfer_code | Overall PPL | Delta |
|---|---:|---:|---:|---:|---:|---:|
| Base Qwen4-35B-A3B (`turbo_nvfp4`) | — | — | — | — | 4,7860 | baseline |
| Swift-Qwen4-35B-A3B (`turbo_nvfp4`) | 5,7408 | 7,9253 | 6,5794 | 1,6694 | 4,7378 | -1,01% |

Throughput de servicio (RTX PRO 6000 Blackwell, Windows 11, CUDA 13.3, KV FP8, MTP K=5 adaptativo):

| Metrica | Valor |
|---|---|
| Prefill en frio a 19,2K tokens | 36,15k tok/s (532 ms) |
| Prefill en frio a 36,5K tokens | 35,75k tok/s (1,02 s) |
| Decodificacion single-stream | 346,7 tok/s (aceptacion MTP 48,4%, 2,93 tok/paso) |
| Ritmo de evaluacion PPL | 12.742 tok/s |
| Eficiencia de razonamiento | -15% a -33% tokens de pensamiento; 1,56x menos tiempo total |

Verificaciones funcionales: 100% de exito en vision cuantizada (OCR, lectura de graficos, capturas de codigo), tool calling, JSON estricto, `reasoning_effort` y recall a 36,5K tokens. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM residente: aproximadamente 48,9 GiB con pool KV FP8 de 16 GiB en RTX PRO 6000 Blackwell (96 GB).
- RTX 5090 (32 GB): soportada mediante Disk PLE, paginando los embeddings de 20B a disco.
- Artefacto en disco: 31,20 GiB (`.ninfer` de 32.000.000.000 B + `.part-0001` de 1.506.930.692 B).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB) y NVIDIA GeForce RTX 5090 (32 GB); requiere arquitectura `sm_120a`.
- Despliegue: exclusivamente mediante la herramienta NInfer (`ninfer-serve.exe` o NInfer Workstation); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Parametros de servicio de referencia: `--max-context 131072`, `--context-capacity 16GiB`, `--max-concurrency 8`, `--prefill-chunk 2048`, `--desktop-reserve 8704MiB`, `--kv-dtype fp8`, `--host-cache-capacity 2GiB`, `--vision`, `--spec mtp --draft-tokens 5 --spec-length-policy adaptive --proposal-head optimized`.
- Latencia y throughput medidos: prefill 36,15k tok/s a 19,2K tokens; decodificacion 346,7 tok/s en single-stream.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-ninfer (este) | 35B MoE (3B activos) + 20B PLE + 2B MTP | 1M nativo | NVFP4 + FP8 + NF4 | Apache 2.0 | `.ninfer` |
| Base Qwen4-35B-A3B (`turbo_nvfp4`) | 35B MoE (3B activos) | 1M nativo | NVFP4 + FP8 | no disponible | `.ninfer` |
| `ukisai/Swift-Qwen4-35B-A3B` (original) | 35B MoE (3B activos) | 1M nativo | pesos sin cuantizar | no disponible | safetensors (presumible) |

No se dispone de datos de benchmarks estandar para comparar el rendimiento con modelos de otras familias; la unica comparacion cuantitativa publicada es la de perplexity frente al modelo base en la misma receta de cuantizacion.

## Limitaciones y advertencias

- Dependencia total de la herramienta NInfer: el formato `.ninfer` no es compatible con ecosistemas estandar (vLLM, llama.cpp, Transformers), lo que limita la portabilidad y crea dependencia de un unico mantenedor.
- Requiere GPU NVIDIA Blackwell (`sm_120a`); no funciona en generaciones anteriores (Ampere, Hopper, Ada).
- El contexto de 1M tokens es teorico: el ejemplo de servicio lo limita a 131.072 tokens y el pool KV de 16 GiB condiciona la concurrencia real.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Idiomas soportados no documentados; no se puede confirmar calidad multilingue.
- La licencia Apache 2.0 se declara para el artefacto, pero la licencia del modelo base `ukisai/Swift-Qwen4-35B-A3B` no se especifica en la informacion proporcionada; conviene verificarla antes de uso comercial.
- Los benchmarks publicados los aporta el propio autor del artefacto y no han sido replicados de forma independiente.
- El artefacto esta dividido en dos ficheros (`.ninfer` y `.part-0001`) que deben mantenerse en la misma carpeta; su ausencia impide la carga.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/igorls/Swift-Qwen4-35B-A3B-ninfer
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Repositorio de la herramienta NInfer: https://github.com/igorls/ninfer
