# IteraCompute/SmolSwarm-9B-MXFP4

## Resumen
SmolSwarm-9B-MXFP4 es una cuantización en OCP MXFP4 (group_size=32, escalas E8M0 seleccionadas por búsqueda MSE de 3 candidatos por bloque) del modelo base HuggingFaceSwarms/SmolSwarm-9B, un VLM híbrido de 9B parámetros con arquitectura Qwen3_5ForConditionalGeneration. El modelo base combina 32 capas híbridas (24 bloques Gated DeltaNet y 8 bloques de atención completa) con un codificador visual de 27 bloques, orientado a razonamiento colaborativo multi-agente ("swarm"). IteraCompute publica esta build como la primera cuantización OCP MXFP4 del modelo, reduciendo el checkpoint de 17,53 GiB en BF16 a 8,07 GiB (-53,9 %) para permitir despliegue en una única GPU de 12-16 GB.

La relevancia de esta ficha radica en que el formato MXFP4 es un estándar abierto (OCP) con soporte en NVIDIA Blackwell (W4A4 nativo con FlashInfer), Hopper/Ampere vía Marlin (W4A16) y AMD ROCm, lo que lo convierte en una alternativa portable frente a NVFP4 (exclusivo de NVIDIA Blackwell). La build preserva en BF16 nativo todos los subsistemas sensibles: los 24 state gates de Gated DeltaNet, el codificador visual completo de 27 bloques y merger, embeddings de 248K, lm_head, QK-Norms y RMSNorms. La licencia es Apache-2.0 y el modelo está publicado en formato safetensors para vLLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration: transformer híbrido con 32 capas (24 Gated DeltaNet + 8 Full-Attention) y codificador visual de 27 bloques |
| Parámetros totales | 9B (según nombre del modelo; recuento sin verificar) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | OCP MXFP4 (group_size=32, escalas E8M0, 8-bit) en 200 proyecciones lineales; BF16 nativo en módulos sensibles |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 2 shards, 960 tensores |
| Librería | vLLM |
| Pipeline | image-text-to-text |
| Tamaño del checkpoint | 8,07 GiB (8,67 GB), 2 shards |
| SQNR medio | 18,935 dB (mínimo 18,23 dB) |
| RMSE | ~11,30 % |

## Arquitectura y entrenamiento
El modelo base SmolSwarm-9B emplea una arquitectura híbrida denominada Hybrid Gated DeltaNet + Vision Swarm-Reasoning VLM. De las 32 capas del transformer, 24 son bloques Gated DeltaNet (atención lineal recurrente con compuertas de estado) y 8 son bloques de atención completa, lo que reduce el coste cuadrático en secuencias largas. El codificador visual consta de 27 bloques más un merger, con 333 tensores en total, y el modelo incorpora 248K tokens de embeddings. La build MXFP4 cuantiza las 200 proyecciones lineales 2D a 4 bits con escalas E8M0 de potencia de dos, seleccionadas mediante búsqueda MSE de 3 candidatos por bloque, mientras que los state gates de Gated DeltaNet (in_proj_a, in_proj_b, conv1d, A_log, dt_bias), el codificador visual completo, embeddings, lm_head, QK-Norms y RMSNorms permanecen en BF16 nativo. La cuantización se realizó desde el commit fijado 55ca9d12254c77e106da4db89efb69212258b451 con preflight estructural (scripts/validate_artifact.py), SHA256SUMS y quantization-run.json. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades
- Generación de texto y razonamiento multimodal (image-text-to-text): acepta imágenes y texto como entrada.
- Razonamiento colaborativo multi-agente ("swarm") y multi-step reasoning, según la denominación del modelo.
- Atención híbrida con Gated DeltaNet para eficiencia en secuencias largas.
- Capacidades multilingües (inglés, chino y otros).
- Soporte de cuantización MXFP4 compatible con vLLM, Marlin y ROCm.
- No se documenta tool calling ni function calling en la información disponible.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso
- Razonamiento visual en una única GPU de 12-16 GB: el checkpoint de 8,07 GiB permite desplegar el VLM completo en RTX 4070/4080/5070 o T4, útil para prototipado y demos de análisis de imágenes con razonamiento multi-paso.
- Análisis de documentos con imágenes en entornos con VRAM limitada: la combinación de codificador visual en BF16 y cuantización MXFP4 en las proyecciones lineales permite procesar capturas, diagramas o páginas escaneadas sin requerir GPUs de 24 GB o más.
- Despliegue cross-vendor en AMD ROCm: al ser MXFP4 un estándar abierto, el modelo puede servirse en GPUs AMD además de NVIDIA, lo que facilita entornos heterogéneos de inferencia.
- Razonamiento colaborativo multi-agente: el modelo está etiquetado como swarm y collaborative-reasoning, por lo que puede integrarse en pipelines donde varios agentes comparten turnos y estado recurrente (Gated DeltaNet preservado en BF16 para decay de estado sin pérdida).
- Servicio con vLLM en producción: el formato compressed-tensors y la librería vLLM permiten servir el modelo con batching continuo y kernels Marlin W4A16 en Hopper/Ampere o W4A4 FlashInfer en Blackwell.
- Evaluación de fidelidad de cuantización: el checkpoint incluye SQNR medio (18,935 dB) y RMSE (~11,30 %), lo que lo hace útil como referencia reproducible para comparar MXFP4 frente a NVFP4 en el mismo modelo base.
- Investigación en atención lineal híbrida: la preservación en BF16 de los state gates de Gated DeltaNet permite estudiar el comportamiento de la atención recurrente bajo cuantización de las proyecciones lineales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento numérico son de fidelidad de cuantización:

| Métrica | Valor |
|---|---|
| SQNR medio (lineal) | 18,935 dB |
| SQNR mínimo | 18,23 dB |
| RMSE | ~11,30 % |
| Tamaño vs BF16 | -53,9 % (8,07 GiB frente a 17,53 GiB) |

## Requisitos de hardware
- VRAM estimada para inferencia: ~8,07 GiB de pesos en MXFP4; con overhead de KV cache y activaciones, encaja en GPUs de 12-16 GB.
- GPU recomendadas: NVIDIA Blackwell (RTX 5070/5090, PRO 6000) con W4A4 FlashInfer; Hopper/Ampere vía Marlin W4A16; AMD ROCm.
- Cabe en GPU consumer: sí, en RTX 4070, 4080, 5070, 5090 y T4 (12-16 GB).
- Opciones de despliegue: vLLM (librería declarada), con kernels Marlin y FlashInfer; no se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño checkpoint | SQNR medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HuggingFaceSwarms/SmolSwarm-9B (BF16) | 9B | no disponible | 17,53 GiB | referencia | Apache-2.0 | Hugging Face |
| IteraCompute/SmolSwarm-9B-NVFP4 | 9B | no disponible | 8,27 GiB (-52,8 %) | 20,470 dB | Apache-2.0 | Hugging Face |
| IteraCompute/SmolSwarm-9B-MXFP4 (este) | 9B | no disponible | 8,07 GiB (-53,9 %) | 18,935 dB | Apache-2.0 | Hugging Face |

La build NVFP4 ofrece mayor fidelidad (group_size=16 con escalas FP8-E4M3) pero está restringida a NVIDIA Blackwell; la build MXFP4 sacrifica ~1,5 dB de SQNR a cambio de portabilidad cross-vendor (Blackwell, Marlin, ROCm) y un checkpoint ligeramente menor. No se dispone de comparativas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- La cuantización MXFP4 introduce pérdida de fidelidad (SQNR medio 18,935 dB, RMSE ~11,30 %); puede degradar tareas sensibles a precisión numérica frente al BF16 original.
- El recuento de parámetros (9B) procede del nombre del modelo y no está verificado; no debe inferirse VRAM exacta a partir de él.
- No se documentan benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.), por lo que el impacto real de la cuantización en tareas downstream es desconocido.
- No se documenta soporte de tool calling ni function calling, lo que limita su uso en pipelines de agentes que dependan de herramientas externas.
- La longitud de contexto no está disponible; no debe asumirse una ventana concreta para planificación de producción.
- El soporte de despliegue se limita a vLLM (compressed-tensors); no hay evidencia de soporte en llama.cpp, Ollama o TGI.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; es una publicación reciente sin validación comunitaria.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base HuggingFaceSwarms/SmolSwarm-9B antes de producción.
- El riesgo de alucinación no está cuantificado en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/IteraCompute/SmolSwarm-9B-MXFP4
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Build hermana NVFP4: https://huggingface.co/IteraCompute/SmolSwarm-9B-NVFP4
- Colección HF de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
