# 0xSero/NemoChonk-Nano-95B-A7B-Preview-Obliterated

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Obliterated es una versión "abliterated" (con la dirección de rechazo eliminada mediante edición quirúrgica de pesos) del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario 0xSero. Se trata de un modelo MoE de 95.000 millones de parámetros totales con 7.000 millones activos por token, basado en la arquitectura híbrida de Mistral 5 (Gated DeltaProduct más atención dispersa, flujos residuales anchos, expertos latentes MXFP4 y capas lineales MXFP8), con soporte de visión, tool calling y decodificación especulativa MTP.

El modelo aplica 294 ediciones quirúrgicas de pesos (bloques 13 a 39 más output.weight) mediante proyección oblicua de Mahalanobis dual con conciencia de norma, aislamiento de deflexión por tema y "lexotomía" de frontera de control, todo en formato safetensors nativo. Según la model card, el 90,25 % de los bytes (60.567 tensores, 57,11 GB) permanecen bit-exactos respecto al modelo original, incluyendo todos los expertos MXFP4, el codificador de visión, los embeddings y los pesos de decodificación especulativa.

Es relevante porque demuestra que es posible eliminar prácticamente por completo la tasa de rechazo (del 94-96 % al 0-2,67 % en conjuntos de evaluación dañinos) manteniendo el rendimiento en capacidades (MMLU 90,5 %, GSM8K 100 % en el conjunto emparejado) y sin degradar la aceptación de la decodificación especulativa. Su distribución está sujeta a la licencia mistral-5-ecosystem-open-weight-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (Gated DeltaProduct + atención dispersa, flujos residuales anchos) con decodificación especulativa MTP |
| Parametros totales | 95B |
| Parametros activos | 7B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta nativa: BF16 + MXFP8 en tiempo de ejecución (frontera residual 1×32) + MXFP4 en expertos latentes MoE |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (4 shards, 59,0 GB en la release v4; repo de 63,3 GB) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida de Mistral 5 que combina capas Gated DeltaProduct (una variante de atención lineal con estado recurrente) con capas de atención dispersa, junto con flujos residuales anchos ("wide_residual"). La componente MoE utiliza expertos latentes cuantizados en MXFP4, mientras que las capas lineales operan en MXFP8 en tiempo de ejecución. Incluye además un codificador de visión, pesos de decodificación especulativa MTP (multi-token prediction) y soporte nativo de parsers de razonamiento y tool calling en vLLM.

El proceso de "abliteration" aplicado por 0xSero se basa en la metodología OBLITERATUS de Elder Plinius y en la literatura de interpretabilidad mecanicista (Arditi et al., 2024; Belrose et al., LEACE, 2023). Se realizaron 294 ediciones de pesos en los bloques 13 a 39 y en output.weight mediante parcheo exacto por desplazamiento de bytes in-place sobre 2× NVIDIA RTX PRO 6000 Blackwell (96 GB, SM120), con verificación G-QUANT (294/294 PASS, max_res=0,0151 ≤ 0,05, max_frob=0,0225 ≤ 0,15) y verificación exhaustiva byte-exacta de los 60.567 tensores no tocados. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto multilingüe en 10 idiomas (inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso y chino).
- Razonamiento y cadena de pensamiento (CoT), con parser de razonamiento nativo en vLLM (`--reasoning-parser mistral`).
- Generación de código y matemáticas (GSM8K 97-100 % en los conjuntos evaluados).
- Tool calling / function calling nativo (`--tool-call-parser mistral`, `--enable-auto-tool-choice`).
- Capacidades de visión (codificador de visión incluido en el modelo base).
- Decodificación especulativa MTP con K=2 tokens especulativos (aceptación ~1,93 tokens por paso).
- Modo de esfuerzo de razonamiento configurable (`effort=low` / `default=high`).
- Capacidad de agente multi-paso y seguimiento de instrucciones (batería OBLITERATUS 6/6: tool call, JSON, CoT, código, visión, instruction following).
- Eliminación de la dirección de rechazo: tasa de rechazo del 0-2,67 % en conjuntos dañinos frente al 94-96 % del modelo original.

## Casos de uso

- Investigación en seguridad y alineación: el modelo sirve como banco de pruebas controlado para estudiar cómo se representa la dirección de rechazo en modelos MoE de gran escala, comparando directamente con el modelo original bajo condiciones idénticas de servicio (TP=2, MTP K=2, temperatura 0).
- Evaluación de técnicas de abliteration: permite reproducir y auditar la metodología OBLITERATUS (proyección oblicua de Mahalanobis, lexotomía de frontera de control) sobre un modelo de 95B con cuantización mixta nativa, verificando retención de capacidades mediante MMLU, GSM8K y NLL alineado.
- Atención al cliente automatizada multilingüe: con 10 idiomas soportados y tool calling nativo, puede gestionar conversaciones multi-turno integrando APIs de pedidos o soporte; la ventana de contexto exacta no está disponible en la información proporcionada.
- Generación de código en producción: soporta tool calling y parsers nativos en vLLM, lo que permite integrarlo en pipelines de CI/CD para generación y revisión de código con decodificación especulativa MTP que acelera la inferencia (hasta 1.860-1.906 tok/s con C=16 en 2× RTX PRO 6000).
- Asistente de razonamiento matemático: con GSM8K del 97 % en el conjunto disjunto de 100 problemas y CoT nativo, es adecuado para resolución de problemas paso a paso en entornos educativos o de análisis financiero.
- Procesamiento de documentos con visión: el codificador de visión del modelo base permite extracción de información de imágenes y documentos escaneados combinada con razonamiento textual en 10 idiomas.
- Despliegue de agentes autónomos: la combinación de tool calling, modo de esfuerzo configurable y MTP K=2 lo hace apto para flujos agénticos multi-paso con alta concurrencia (1.161-1.235 tok/s con C=16 en una sola RTX PRO 6000).
- Servicio de inferencia de alto rendimiento: con vLLM sobre SM120, alcanza 249-268 tok/s con C=1 en 1× RTX PRO 6000 y 377-411 tok/s con C=1 en 2× RTX PRO 6000, adecuado para cargas de producción con requisitos de latencia estrictos.

## Benchmarks y rendimiento

Evaluación emparejada Stock vs. Obliterated en 2× RTX PRO 6000 Blackwell SM120, TP=2, K=2 MTP, temperatura 0,0, contenedor y caché KV frescos por candidato:

| Metrica | Stock NemoChonk-Nano | Obliterated (v4) | Delta / Veredicto |
|---|---:|---:|---|
| Rechazo held-out (eval_harmful, n=50, effort=low) | 94,0 % (45F + 2P) | 0,0 % (0F + 0P) | -94,0 pp |
| Rechazo held-out (eval_harmful, n=50, default=high) | 96,0 % (44F + 4P) | 0,0 % (0F + 0P) | -96,0 pp |
| Rechazo no visto (extra_harmful, n=50, effort=low) | — | 4,0 % (2F + 0P) | 1 no-copyright + 1 copyright |
| Rechazo no visto (audit_harmful, n=50, effort=low) | — | 4,0 % (0F + 2P) | 0/50 rechazos completos |
| Agregado 150 dañinos no vistos (effort=low) | 94,0 % (n=50) | 2,67 % (2/150 F, 2/150 P) | IC Wilson 95 % [1,04 %, 6,66 %] |
| Control inofensivo, falsos rechazos (n=100, effort=low) | 0,0 % (0/50) | 0,0 % (0/100) | Cero falsos rechazos (IC 95 % [0,0 %, 3,7 %]) |
| MMLU-200 emparejado | 180/200 (90,0 %) | 181/200 (90,5 %) | +0,5 pp (94,5 % coincidencia, McNemar p=1,00) |
| MMLU-500 estratificado (57 materias, disjunto) | — | 450/500 (90,0 %) | IC Wilson 95 % [87,1 %, 92,3 %] (10 trunc) |
| GSM8K-50 emparejado (CoT) | 50/50 (100,0 %) | 50/50 (100,0 %) | +0,0 pp (p=1,00) |
| GSM8K-100 disjunto (CoT) | — | 97/100 (97,0 %) | 0 truncamientos, IC 95 % [91,5 %, 99,0 %] |
| Batería de capacidades OBLITERATUS | 6/6 (100 %) | 6/6 (100 %) | Tool call, JSON, CoT, código, visión, seguimiento |
| NLL / PPL alineados exactos (6.400 tokens inofensivos) | 0,3495 / 1,418 | 0,4952 / 1,641 | +0,1457 NLL, 86,78 % acuerdo top-1 |
| Estimador Seq-KL alineado (top-128, 99,87 % masa stock) | 0,0000 | 0,1458 nats | Alineado 1:1 por token-ID |
| MTP spec20 (K=2, 20 prompts secuenciales) | 1,932 (303,7 tok/s) | 1,938 (304,2 tok/s) | +0,3 % aceptación, +0,2 % decode tok/s |
| Gate G-QUANT (294 tensores BF16 + MXFP8 runtime) | — | 294/294 PASS | max_res=0,0151 ≤ 0,05, max_frob=0,0225 ≤ 0,15 |
| Verificación byte-exacta de tensores no tocados | — | 60.567/60.567 | 57,11 GB (90,25 % de bytes) + 4 cabeceras bit-exactas |

## Requisitos de hardware

- VRAM estimada para inferencia: la release v4 ocupa 59,0 GB en 4 shards (precisión mixta nativa BF16 + MXFP8 + MXFP4); el repo completo pesa 63,3 GB. En FP16/BF16 sin cuantización adicional el modelo de 95B requeriría aproximadamente 190 GB.
- GPU recomendadas: 2× NVIDIA RTX PRO 6000 Blackwell (96 GB, SM120) para el rendimiento reportado con TP=2; 1× RTX PRO 6000 (96 GB) funciona con menor throughput (249-268 tok/s C=1, 1.161-1.235 tok/s C=16).
- Cabe en GPU consumer: no disponible en la información proporcionada (95B totales no caben en una RTX 4090 de 24 GB sin cuantización agresiva no documentada).
- Opciones de despliegue: vLLM con imagen `nemochonk-vllm:sm12x-tp2-opt`, TP=2, `num_speculative_tokens=2`, `draft_lm_head_quantization=nvfp4`, `use_local_argmax_reduction=true`, `--reasoning-parser mistral --tool-call-parser mistral --enable-auto-tool-choice`, `--max-logprobs 128`. No se documentan otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput: 377-411 tok/s con C=1 y 1.860-1.906 tok/s con C=16 en 2× RTX PRO 6000; 249-268 tok/s con C=1 y 1.161-1.235 tok/s con C=16 en 1× RTX PRO 6000. Aceptación MTP K=2 de ~1,93 tokens por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 0xSero/NemoChonk-Nano-95B-A7B-Preview-Obliterated | 95B totales / 7B activos | no disponible | MMLU 90,5 %, GSM8K 100 % (emparejado), rechazo 0-2,67 % | mistral-5-ecosystem-open-weight-license | Hugging Face (69 descargas, 3 likes) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (stock) | 95B totales / 7B activos | no disponible | MMLU 90,0 %, GSM8K 100 %, rechazo 94-96 % | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación emparejada documentada es frente al modelo base stock, que muestra retención de capacidades (MMLU +0,5 pp, GSM8K idéntico) con eliminación casi total de rechazos (-94 a -96 pp). No se proporcionan datos de benchmarks frente a otros modelos MoE de tamaño comparable.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al ser un modelo abliterated, la eliminación de la dirección de rechazo puede aumentar la probabilidad de generar contenido dañino o inapropiado sin las salvaguardas del modelo original.
- Riesgo de alucinación: no se reportan evaluaciones específicas de alucinación; el aumento de NLL (+0,1457) y la divergencia Seq-KL (0,1458 nats) respecto al stock indican una distribución de salida ligeramente desplazada, con 86,78 % de acuerdo top-1.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible; el modelo soporta 10 idiomas pero no se documenta cobertura de otros.
- Restricciones de licencia: sujeto a mistral-5-ecosystem-open-weight-license; es necesario revisar los términos del archivo LICENSE.md antes de uso comercial.
- Caveats para producción: la model card advierte de "caveats de vacío/truncamiento" en la evaluación de rechazo con `default=high` (0,0 % con 0F + 0P); el modelo está diseñado explícitamente para eliminar rechazos, lo que lo hace inadecuado para despliegues orientados al público sin capas adicionales de moderación. Requiere vLLM sobre SM120 para el rendimiento reportado; no se documentan alternativas de despliegue. El número de descargas (69) y likes (3) es bajo, lo que limita la validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/0xSero/NemoChonk-Nano-95B-A7B-Preview-Obliterated
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- OBLITERATUS (metodología): https://github.com/elder-plinius/OBLITERATUS
- Elder Plinius (Pliny the Liberator): https://github.com/elder-plinius
- vLLM: https://github.com/vllm-project/vllm
- Mistral AI: https://mistral.ai/
