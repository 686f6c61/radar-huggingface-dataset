# eidonix/NemoChonk-Flash-422B-BVT-HYB-E4M3-2.75bpw

## Resumen

NemoChonk-Flash-422B-BVT-HYB-E4M3-2.75bpw es una cuantizacion post-entrenamiento (PTQ pura, 0 QAD) del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por el usuario eidonix. Reduce los pesos a 2,75 bits por peso (bpw) residentes mediante el codec BVT v4 con perfil HYB-E4M3, empaquetando los pesos en 82 shards safetensors (165 GB) acompanados de un manifiesto y un recibo de auditoria. El objetivo es hacer viable en hardware Blackwell de gama workstation un modelo MoE de gran escala que de otro modo no cabria en VRAM consumer/prosumer.

La relevancia practica esta en que el autor reporta metricas de servicio en vivo sobre 2x NVIDIA RTX PRO 6000 Blackwell Workstation (limite de 300 W, sin overclock), con 85,88 GiB residentes por GPU y 0,0 GiB de offload a host, manteniendo resultados de razonamiento y matematicas muy altos (AIME 60/60, MATH-500 99,00%) y verificacion de contexto largo hasta 128K. No obstante, el repositorio no documenta parametros totales, longitud de contexto oficial ni idiomas soportados del modelo base.

Se trata de un artefacto de cuantizacion especializado: requiere el stack de ejecucion del autor (flashinfer/flare-recipes @dev/v4 y flare 0.7.11) y no es un checkpoint generico utilizable con vLLM, llama.cpp u Ollama. La licencia figura como "other" sin terminos detallados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (36 capas MoE, 512 expertos por capa, activacion clamped_relu2 con clamp = 16,0); arquitectura exacta del backbone no disponible |
| Parametros totales | No disponible (el nombre sugiere 422B, no verificado) |
| Parametros activos | No disponible (el nombre sugiere A24B, no verificado) |
| Longitud de contexto | No disponible de forma oficial; se reportan pruebas needles a 8K, 32K y 128K y decodificacion con max_new_tokens de 65536 |
| Tipos de cuantizacion | Cuantizacion post-entrenamiento BVT v4 con codec HYB-E4M3 (bvt_pair_e4m3_v1, bvt_v4_n32k64) a 2,75 bpw residentes; 8-bit segun tags; schedule de tasas [3, 4, 5, 6, 7, 8] con rate_s_bits [11, 11, 11, 10, 9, 8] |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (82 shards, 165 GB) + bvt_manifest.json + receipt.json + SHA256SUMS.txt |

## Arquitectura y entrenamiento

El modelo es una cuantizacion PTQ pura (0 QAD) del checkpoint mistralai/NemoChonk-Flash-422B-A24B-Preview (revision 418b84aa), realizada con la ABI congelada BVT v4 (perfil HYB-E4M3, referencia eidonix-ai/bvt@dev/v4, commit 79a056b) y calibrada sobre el dataset eidonix/eidocal-ptq (v1.1.1+, commit 44214fd, BOS-fixed). El esquema de tiles hyb_n32k64 aplica alineacion de 128 B, transformada FWHT128, permutacion K32_PERM y empaquetado [t4, ni, 8]; el modo de signo/XOR es hash_msb_d2 con un plano unico, 8 KiB de SMEM y PRMT = 0. La LUT canonica P1_8K_D2 tiene hash SHA256 40a285275c54999379474637b900bf8081a1001f2f65405637095329caec1a49.

La topologia MoE del modelo base consta de 36 capas MoE con 512 expertos por capa, activacion clamped_relu2 (clamp = 16,0) y shards TP=2. El stack de ejecucion de referencia es eidonix-ai/flashinfer@dev/v4 (commit 6a83e0cf), eidonix-ai/flare-recipes@dev/v4 (commit 1a5613d) y flare 0.7.11. La cuantizacion es PTQ pura (ptq_step0, 0 QAD). No se informa del presupuesto de tokens de entrenamiento del modelo base ni de si hubo RLHF o DPO, y la informacion disponible no detalla innovaciones de decodificacion especulativa salvo el uso de MTP-5 (multi-token prediction con 5 tokens de borrador) en el entorno de servicio Flare.

## Capacidades

- Generacion de texto y razonamiento en tareas de matematicas avanzadas (AIME 2024/2025 con 60/60 y MATH-500 con 99,00% de acierto en la evaluacion publicada).
- Razonamiento cientifico (GPQA Diamond: 180/198, 90,91%, con 2 casos limitados por longitud en la ejecucion reportada).
- Contexto largo verificado hasta 128K en pruebas de needles (8K/32K/128K, 3/3 pass) y ventana de decodificacion de 65536 tokens en la evaluacion.
- Soporte de tool calling y dialogo multi-turno (marca PASS con 0 errores en la suite del autor).
- Suite de comprobaciones de comportamiento "Gate B Sanity Suite" (6/6 pass).
- MTP-5 como mecanismo de borrador para decodificacion especulativa en el runtime Flare.
- Capacidades multilingues, de vision o de audio no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en cuantizacion de modelos MoE a muy baja precision: el repo ofrece un caso de estudio completo (codec BVT v4 HYB-E4M3, LUT canonica, schedule de tasas, receipt.json auditable) para replicar o evaluar esquemas de cuantizacion por debajo de 3 bpw.
- Evaluacion de razonamiento y matematicas en modelos grandes: con ventana de 65536 tokens y resultados publicados en AIME y MATH-500, es util como referencia para comparar tecnicas de cuantizacion frente al modelo base sin cuantizar.
- Servicio de inferencia con tool calling estructurado: la suite reporta PASS en llamadas a herramientas y dialogo multi-turno, integrable en pipelines de agentes via el runtime Flare.
- Pruebas de contexto largo (RAG a 128K): las needles a 8K/32K/128K pasan y el pool de KV en VRAM pura alcanza 1,687,552 tokens (MTP-5) o 1,720,320 tokens (No-MTP), apropiado para indexado y consulta de documentos extensos.
- Generacion de codigo y asistente tecnico en entornos de produccion: el modelo responde a prompts de hasta 65536 tokens nuevos y soporta tool calling, encajable en un servicio interno con dos GPUs Blackwell.
- Banchmarking de hardware Blackwell: proporciona metricas de throughput en 2x RTX PRO 6000 a 300 W (prefill 5,2K-6,2K tok/s; decode MTP-5 110,9 tok/s a C=1 y 868,3 tok/s a C=32) como referencia para decisiones de capacidad.
- Auditoria de seguridad de kernels: el recibo certifica 0 errores de compute-sanitizer, 0 spills a LOCAL y 0,0e+00 en roundtrip de 6 tasas, util como plantilla de validacion en proyectos de cuantizacion propia.

## Benchmarks y rendimiento

Calidad y razonamiento (medidos por el autor en 2x RTX PRO 6000 Blackwell, 300 W, sin overclock):

| Benchmark | Resultado | Detalles |
|---|---|---|
| AIME 24 + 25 (n = 60) | 60/60 (100,00%) | 30/30 de 2024 y 30/30 de 2025; 0 errores; 0 truncados por longitud; T = 0,7, top_p = 0,95, top_k = 20, max_new_tokens = 65536, seed = 42 (con 16K macizo previo: 59/60) |
| GPQA Diamond (n = 198) | 180/198 (90,91%) | 0 errores; 2 truncados por longitud (con 16K: 176/198) |
| MATH-500 (n = 500) | 495/500 (99,00%) | math_verify; 0 errores; 0 truncados por longitud |
| eval_confirm_1152 (No-MTP) | KL_lumped = 0,038492 | IC 95% [0,036037, 0,041073]; -7,10% frente a LUT-E4M3 2,75 bpw legacy; Top-1 = 94,854%; TV95 = 0,20562; 0 faltantes (19.528 posiciones) |
| eval_dev_384 (No-MTP) | KL_lumped = 0,037876 | IC 95% [0,032277, 0,044539]; Top-1 = 94,935%; TV95 = 0,20250 (6.515 posiciones) |
| Long-context needles 8K/32K/128K | 3/3 PASS | Coincidencia exacta en contenido (T = 0,0) |
| Gate B sanity suite | 6/6 PASS | Comprobaciones de comportamiento |
| Tool-call y multi-turno | PASS (0 errores) | Tool calling estructurado y dialogo multi-turno |

Servicio en vivo (flare 0.7.11, 2x RTX PRO 6000, 300 W, TP=2, 85,88 GiB/GPU residentes, 0,0 GiB offload a host):

| Metrica | Valor |
|---|---|
| Pool de KV en VRAM pura | 1.687.552 tokens (MTP-5); 1.720.320 tokens (No-MTP) |
| Prefill en frio (8K / 32K / 128K) | 5.209,4 / 6.068,4 / 6.195,4 tok/s |
| Decode agregado MTP-5 (C = 1 / 4 / 8 / 32) | 110,9 / 292,4 / 439,3 / 868,3 tok/s |
| Auditoria de seguridad de kernels | 0 errores de compute-sanitizer memcheck; 0 B LOCAL/spills; 0,0e+00 roundtrip de 6 tasas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- 2 GPUs NVIDIA con 86 GiB o mas de VRAM cada una; el autor reporta 85,88 GiB por GPU residentes con TP=2 y 0,0 GiB de offload a host.
- Hardware de referencia validado: 2x NVIDIA RTX PRO 6000 Blackwell Workstation Edition (limite de 300 W, sin overclock, memoria a 13.365 MHz activa).
- No cabe en GPU consumer (RTX 4090 con 24 GiB, RTX 5090 con 32 GiB) ni en una sola GPU workstation de 48-80 GiB si se respeta la configuracion TP=2 reportada.
- Opciones de despliegue: unicamente el stack del autor (eidonix-ai/flashinfer@dev/v4, eidonix-ai/flare-recipes@dev/v4, flare 0.7.11) para exportar un core TP=2. No se informa soporte para vLLM, llama.cpp, Ollama o TGI.
- Comando de exportacion documentado: ignition export eidonix/NemoChonk-Flash-422B-BVT-HYB-E4M3-2.75bpw --gpus 0-1 --max-concurrency 32 --prefill-chunk-size 16384 --mtp-draft-tokens 5 --include-no-mtp --language-model-only --host-embedding.
- Throughput estimado: prefill 5,2K-6,2K tok/s; decode MTP-5 110,9 tok/s a concurrencia 1 y 868,3 tok/s a concurrencia 32.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NemoChonk-Flash-422B-BVT-HYB-E4M3-2.75bpw (este) | No disponible (nombre: 422B, activos 24B) | 2,75 bpw BVT v4 HYB-E4M3 (8-bit por tags) | 128K verificado; ventana de decodificacion 65536 | AIME 60/60; MATH-500 99,00%; GPQA-D 90,91% | other | Hugging Face, 63 descargas, 1 like |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | No disponible | No cuantizado | No disponible | No disponible en la informacion | No disponible | Hugging Face |
| LUT-E4M3 2,75 bpw legacy (referencia del autor) | No disponible | 2,75 bpw LUT-E4M3 | No disponible | KL_lumped superior (referencia -7,10% frente a HYB) | No disponible | No disponible |

No hay mas modelos comparables en la informacion disponible. Como referencia de categoria general, los modelos MoE de ~400B con cuantizacion a ~3 bpw suelen requerir dos aceleradores de 80-96 GiB, pero no se dispone de datos de terceros para contrastar en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no informados en la model card; el modelo base puede heredar sesgos no documentados.
- Riesgo de alucinacion: no evaluado en la informacion disponible; los resultados presentados miden razonamiento y KL de cuantizacion, no fidelidad factual.
- Limitacion de idiomas: no disponibles; no se puede confirmar el rendimiento en castellano u otros idiomas.
- Licencia "other" sin terminos detallados: verificar el texto de la licencia antes de cualquier uso comercial; no se especifica compatibilidad con el modelo base.
- Dependencia de stack propietario/experimental: el repositorio requiere flashinfer y flare-recipes en ramas dev/v4 (commits concretos), no hay soporte documentado para runtimes estandar (vLLM, llama.cpp, Ollama, TGI).
- Cuantizacion no verificable de forma independiente: los benchmarks y la KL provienen de la evaluacion del propio autor; el repositorio incluye receipt.json y SHA256SUMS para trazabilidad, pero no se ha publicado una evaluacion de terceros.
- Diferencias de rendimiento segun decodificacion: con 16K de max_new_tokens los resultados bajan (AIME 59/60, GPQA-D 176/198); el rendimiento completo requiere ventanas de 65536 tokens, lo que exige manejar eficientemente la KV cache.
- No asumir capacidades multimodal ni de vision: no se mencionan en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eidonix/NemoChonk-Flash-422B-BVT-HYB-E4M3-2.75bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Dataset de calibracion: https://huggingface.co/datasets/eidonix/eidocal-ptq
- Codec BVT: eidonix-ai/bvt@dev/v4 (commit 79a056b), repositorio en GitHub de eidonix-ai
- Runtime FlashInfer: eidonix-ai/flashinfer@dev/v4 (commit 6a83e0cf)
- Recetas Flare: eidonix-ai/flare-recipes@dev/v4 (commit 1a5613d)
- Artefactos de auditoria en el repo: receipt.json y SHA256SUMS.txt
