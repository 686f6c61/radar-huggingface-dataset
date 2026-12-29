# eidonix/NemoChonk-Flash-422B-BVT-HYB-E4M3-2.75bpw

## Resumen
NemoChonk-Flash-422B-BVT-HYB-E4M3-2.75bpw es una cuantización pura post-entrenamiento (PTQ, 0 QAD) del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview (rev 418b84aa), publicada por el usuario eidonix. Se distribuye como pesos safetensors autónomos (manifest bvt_manifest.json más 82 shards, 165 GB) con el codec congelado BVT v4 HYB-E4M3 y una tasa residente de 2,75 bpw, calibrado sobre eidonix/eidocal-ptq (v1.1.1+, BOS-fixed).
El objetivo es reducir un MoE de gran escala (36 capas MoE, 512 expertos por capa) a un formato de spa ra de espacio que, según el autor, permite servir el modelo completo en 2 GPU RTX PRO 6000 Blackwell Workstation Edition (85,88 GiB/GPU residentes, 0,0 GiB de offload a host) con el runtime flare 0.7.11 en TP=2. Es relevante para quienes necesitan evaluar inferencia local de alta capacidad sin recurrir a offload de memoria.
La información pública no declara idiomas soportados ni pipeline, y la licencia figura como "other" heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (36 capas MoE, 512 expertos/capa, activación clamped_relu2 con clamp 16,0) |
| Parámetros totales | Etiqueta nominal 422B (recuento sin verificar por el autor; no inferir de él VRAM ni tamaño de pesos) |
| Parámetros activos | Etiqueta nominal A24B (24B activos) |
| Longitud de contexto | Probada en needles exactos a 8K, 32K y 128K (3/3 PASS); valor máximo oficial no disponible |
| Tipos de cuantización | 2,75 bpw residentes, codec HYB-E4M3 (bvt_pair_e4m3_v1 / bvt_v4_n32k64), layout hbyn32k64, rate schedule [0,1,3,5,6,7] con rate_k_step [3,4,5,6,7,8] y rate_s_bits [11,11,11,10,9,8] |
| Idiomas soportados | No disponibles |
| Licencia | other |
| Formato de pesos | safetensors (82 shards, 165 GB) + bvt_manifest.json; recibo (receipt.json) y SHA256SUMS.txt |

## Arquitectura y entrenamiento
El modelo base es un MoE de 36 capas con 512 expertos por capa y activación clamped_relu2 (clamp = 16,0), distribuido en shards TP=2. La cuantización aplicada es PTQ puro (ptq_step0, sin QAD) mediante el ABI congelado BVT v4 HYB-E4M3 (eidonix-ai/bvt@dev/v4, commit 79a056b). El layout hbyn32k64 usa bloques alineados a 128 bytes (SB_BYTES = 128 * k_step) con la transformación FWHT128 → K32_PERM → [t4, ni, 8], modo de signo/XOR hash_msb_d2 en un único plano de 8 KiB de SMEM (PRMT = 0) y LUT canónica P1_8K_D2 con hash 40a285275c54999379474637b900bf8081a1001f2f65405637095329caec1a49.
La calibración se realizó sobre eidonix/eidocal-ptq (v1.1.1+, commit 44214fd, BOS-fixed). El stack de ejecución de referencia es eidonix-ai/flashinfer@dev/v4 (6a83e0cf), eidonix-ai/flare-recipes@dev/v4 (1a5613d) y flare 0.7.11. No se documenta en la información disponible qué datasets, número de tokens ni técnicas de RLHF/DPO se usaron en el entrenamiento del modelo base.

## Capacidades
- Generación de texto y razonamiento: resultados medidos en AIME 24+25 (59/60, 98,33 %) y GPQA Diamond (176/198, 88,89 %).
- Razonamiento matemático de competición con presupuesto de decodificación largo (max_new_tokens = 16384).
- Contexto largo verificado en needles exactos a 8K, 32K y 128K.
- Tool calling estructurado y diálogo multi-turno verificados (PASS, 0 errores).
- Decodificación especulativa MTP con 5 tokens de borrador (MTP-5), soportada en el runtime flare.
- Capacidades multilingües: no disponibles.
- Visión, audio u otras modalidades: no disponibles.
- No se mencionan etiquetas think ni modo de razonamiento explícito en la model card.

## Casos de uso
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo verificadas hasta 128K, con tool calling estructurado validado (PASS, 0 errores) para integración en sistemas de tickets y consultas.
- Agentes de razonamiento matemático: resolución de problemas de competición (AIME 24+25 al 98,33 %) con ventanas de decodificación de hasta 16K tokens, apto para motores de evaluación científica.
- Resumen y análisis de documentos extensos: needles exactos a 8K/32K/128K permiten procesar informes largos sin offload de memoria en 2 GPU RTX PRO 6000 Blackwell.
- Inferencia de alto rendimiento en local: con flare 0.7.11 en TP=2 se obtienen 868,3 tok/s agregados a concurrencia 32 (MTP-5), útil para servicios internos con requisito de baja latencia.
- Evaluación de cuantizaciones PTQ: el modelo sirve como referencia para medir KL lumped (0,038492 en eval_confirm_1152) frente a la LUT-E4M3 heredada (-7,10 %), útil en investigación de compresión de MoE.
- Pipelines de generación con contexto masivo: pool de KV en VRAM de 1.687.552 tokens (MTP-5) / 1.720.320 tokens (No-MTP) con 0,0 GiB de offload a host, adecuado para batching agresivo.
- Integración en CI/CD de pruebas de regresión de calidad de cuantización: el recibo receipt.json y el scorecard auditado permiten comparar emisiones posteriores con métricas reproducibles.

## Benchmarks y rendimiento

| Benchmark | Resultado | Detalles / decodificación |
|---|---|---|
| AIME 24 + 25 (n = 60) | 59/60 (98,33 %) | 0 errores; T = 0,7, top_p = 0,95, top_k = 20, max_new_tokens = 16384, seed = 42 |
| GPQA Diamond (n = 198) | 176/198 (88,89 %) | 0 errores; T = 0,7, top_p = 0,95, top_k = 20, max_new_tokens = 16384, seed = 42 |
| eval_confirm_1152 (No-MTP, Col B) | KL_lumped = 0,038492 (IC 95 % [0,036037, 0,041073]) | -7,10 % frente a LUT-E4M3 2,75 bpw heredada; Top-1 = 94,854 %; TV95 = 0,20562; 19.528 posiciones |
| eval_dev_384 (No-MTP, Col B) | KL_lumped = 0,037876 (IC 95 % [0,032277, 0,044539]) | Top-1 = 94,935 %; TV95 = 0,20250; 6.515 posiciones |
| Long-Context Needles (8K/32K/128K) | 3/3 PASS | Coincidencia exacta en `content` (T = 0,0) |
| Gate B Sanity Suite | 6/6 PASS | Coincidencia exacta en 6 comprobaciones de comportamiento |
| Tool-Call & Multi-Turn | PASS (0 errores) | Tool calling estructurado y diálogo multi-turno verificados |

Métricas de servicio en vivo (flare 0.7.11, 2× RTX PRO 6000 Blackwell de 300 W, 0 overclock):

| Métrica | Valor |
|---|---|
| Pool de KV puro en VRAM | 1.687.552 tokens (MTP-5) / 1.720.320 tokens (No-MTP); 0,0 GiB de offload a host |
| Prefill en frío (8K/32K/128K) | 5.209,4 / 6.068,4 / 6.195,4 tok/s |
| Decode agregado MTP-5 (C=1/4/8/32) | 110,9 / 292,4 / 439,3 / 868,3 tok/s |
| Auditoría de seguridad de kernels | 0 errores de memcheck en compute-sanitizer; 0 B de spills LOCAL; 0,0e+00 en roundtrip de 6 tasas |

## Requisitos de hardware
- Uso documentado: 2× NVIDIA RTX PRO 6000 Blackwell Workstation Edition con límite de 300 W y sin overclock (nvml_mem_vf_offset = 0, nvml_gpc_vf_offset = 0, reloj de memoria activo 13.365 MHz).
- Memoria residente medida: 85,88 GiB por GPU con TP=2 y 0,0 GiB de offload a host; el repositorio ocupa 177,1 GB.
- Tamaño nominal de pesos: no disponible (el recuento de parámetros está sin verificar y no debe inferirse VRAM a partir de él).
- GPU consumer: no disponible; el modelo completo no cabe en GPUs consumer por activos y shards.
- Opciones de despliegue: flare 0.7.11 con eidonix-ai/flashinfer@dev/v4 y eidonix-ai/flare-recipes@dev/v4, en configuración TP=2; vLLM, llama.cpp, Ollama o TGI no se citan como soportados.
- Latencia y throughput medidos: prefill 5.209,4–6.195,4 tok/s según longitud; decode agregado MTP-5 de 110,9 a 868,3 tok/s según concurrencia (C=1 a 32).
- La auditoría de kernels reporta 0 errores de compute-sanitizer y 0 B de spills LOCAL.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Estado |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-BVT-HYB-E4M3-2.75bpw | 422B nominales (24B activos nominales, sin verificar); 2,75 bpw | 128K en needles; máximo oficial no disponible | AIME 24+25 98,33 %; GPQA Diamond 88,89 % | other | Repo HF (0 descargas, 0 likes) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B base (24B activos) | No disponible | No disponible | No disponible | Modelo base |
| LUT-E4M3 2,75 bpw heredada | Mismo base | No disponible | KL_lumped superior (+7,10 % frente a esta versión, según el autor) | No disponible | Referencia del scorecard |
| Otras alternativas del mismo tamaño/contexto | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- El recuento de parámetros está sin verificar; no debe usarse para estimar VRAM ni tamaño de pesos.
- El modelo se distribuyó con 0 descargas y 0 likes; no hay evidencia de uso comunitario ni de validación independiente de las métricas declaradas.
- La licencia es "other": las restricciones comerciales del modelo base no están detalladas en la información disponible y deben comprobarse antes de producción.
- El runtime de referencia (flare, flashinfer y flare-recipes de desarrollo) es una dependencia técnica específica; no hay confirmación de compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Los resultados de benchmarks provienen del scorecard del autor y están condicionados a configuraciones de decodificación concretas (T = 0,7, top_p = 0,95, top_k = 20, seed = 42), por lo que pueden no ser comparables con otros modelos.
- La verificación de contexto largo se limita a needles exactos a 8K/32K/128K; no hay evidencia de rendimiento coherente en contexto largo con razonamiento.
- Idiomas soportados y sesgos conocidos no estan documentados.
- Riesgo de alucinación: no se publican tasas de error de factualidad; los tests Gate B y tool-call no miden alucinación.
- El uso documentado se sujeta a 2 GPU Blackwell Workstation Edition de 300 W con 85,88 GiB por GPU; no se publican alternativas en hardware inferior.

## Enlaces
- Hugging Face: https://huggingface.co/eidonix/NemoChonk-Flash-422B-BVT-HYB-E4M3-2.75bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Dataset de calibración: https://huggingface.co/datasets/eidonix/eidocal-ptq
- BVT: eidonix-ai/bvt@dev/v4 (commit 79a056b)
- Runtime flashinfer: eidonix-ai/flashinfer@dev/v4 (commit 6a83e0cf)
- Recetas flare: eidonix-ai/flare-recipes@dev/v4 (commit 1a5613d)
- Recibo auditable: ./receipt.json y ./SHA256SUMS.txt en el repositorio
