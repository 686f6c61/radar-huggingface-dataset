# IteraCompute/SmolSwarm-9B-NVFP4

## Resumen

SmolSwarm-9B-NVFP4 es una cuantización en formato NVFP4 (W4A16) del modelo multimodal SmolSwarm-9B, desarrollado originalmente por HuggingFaceSwarms y cuantizado por IteraCompute. El modelo base es un VLM híbrido de 9B parámetros con arquitectura Qwen3_5ForConditionalGeneration, que combina 32 capas híbridas (24 bloques Gated DeltaNet y 8 bloques de atención completa) con un codificador visual de 27 bloques y 333 tensores. Está orientado a razonamiento colaborativo multi-agente ("swarm") y procesamiento de imagen y texto.

La versión NVFP4 reduce el tamaño del checkpoint de 17,53 GiB en BF16 a 8,27 GiB (una reducción del 52,8%), manteniendo una fidelidad de cuantización de 20,470 dB de SQNR medio en las 200 proyecciones lineales cuantizadas. Los módulos sensibles (gates del Gated DeltaNet, codificador visual completo, embeddings, lm_head y normalizaciones) se conservan en BF16 nativo. El resultado es un modelo desplegable en una única GPU de 12-16 GB (RTX 4070, 4080, 5070, T4), lo que lo hace relevante para despliegues en hardware de consumo y edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration híbrida: 32 capas (24 Gated DeltaNet + 8 Full-Attention) + codificador visual de 27 bloques |
| Parametros totales | 9B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 E2M1 (W4A16, group_size=16, escalas FP8-E4M3, weight_global_scale en FP32); módulos sensibles en BF16 nativo |
| Idiomas soportados | Inglés, chino, multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (2 shards, 1.160 tensores), librería vLLM |

## Arquitectura y entrenamiento

El modelo base SmolSwarm-9B emplea una arquitectura híbrida de transformer con atención lineal: 24 de sus 32 capas usan Gated DeltaNet (un mecanismo de estado recurrente con compuertas que permite decaimiento controlado entre turnos) y 8 capas usan atención completa. Incorpora además un codificador visual de 27 bloques con 333 tensores para tareas de imagen-texto. La cuantización NVFP4 de IteraCompute cuantiza las 200 proyecciones lineales 2D con formato microscaling E2M1 y group_size=16, mientras que preserva en BF16 nativo los gates del Gated DeltaNet (in_proj_a, in_proj_b, conv1d, A_log, dt_bias), el codificador visual completo, los 248K embeddings, lm_head, QK-Norms y todas las RMSNorms.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La cuantización se realizó desde el commit fijado 55ca9d12254c77e106da4db89efb69212258b451 mediante un proceso reproducible con validación estructural (validate_artifact.py), SHA256SUMS y quantization-run.json.

## Capacidades

- Generación de texto y razonamiento colaborativo multi-agente ("swarm").
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text).
- Razonamiento en múltiples pasos y coordinación de agentes.
- Capacidades multilingües (inglés, chino y otros idiomas).
- Atención híbrida con Gated DeltaNet para manejo eficiente de secuencias largas y turnos recurrentes.
- Compatible con vLLM para despliegue en producción.
- No se menciona explícitamente soporte de tool calling o function calling en la información disponible.

## Casos de uso

- Enjambres de agentes en edge: el modelo cabe en una GPU de 12-16 GB (o incluso en Raspberry Pi según la model card), lo que permite desplegar múltiples instancias como agentes colaborativos en dispositivos locales sin depender de la nube.
- Razonamiento multi-agente distribuido: su diseño orientado a "swarm" y razonamiento colaborativo lo hace adecuado para sistemas donde varios agentes debaten o coordinan soluciones a problemas complejos.
- Asistentes multimodales locales: al incluir codificador visual y procesar imagen-texto, puede usarse en aplicaciones de escritorio (como IteraBot Desktop) para describir imágenes, responder preguntas sobre capturas o asistir en tareas visuales.
- Despliegue en hardware de consumo: con 8,27 GiB de pesos, es viable en RTX 4070/4080/5070 o T4 para prototipado e inferencia local de un VLM de 9B.
- Procesamiento de documentos con imagen y texto: combinando visión y contexto multilingüe (inglés/chino), puede extraer y razonar sobre información de documentos escaneados.
- Investigación en cuantización de precisión reducida: sirve como referencia reproducible (Apache-2.0, SHA256SUMS, scripts de validación) para estudiar el impacto de NVFP4 en modelos híbridos con atención lineal y componentes visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de fidelidad de cuantización: SQNR medio de 20,470 dB (mínimo 20,44 dB) y RMSE aproximado del 9,47% en las proyecciones lineales cuantizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,27 GiB de pesos en NVFP4; el modelo base en BF16 requiere 17,53 GiB.
- GPU recomendadas: 1× RTX 4070, 4080, 5070 o T4 (12-16 GB) para la versión NVFP4; 1× RTX 4090, 5090 o A10 (24-32 GB) para BF16.
- Cabe en GPU de consumo: sí, en RTX 4070/4080/5070 con 12-16 GB.
- Opciones de despliegue: vLLM (librería declarada); la model card incluye instrucciones de servicio con vLLM.
- Latencia y throughput: no disponible.
- Nota: NVFP4 está optimizado para NVIDIA Blackwell (RTX 5070/5090/PRO 6000); para compatibilidad cruzada con Hopper/Ampere (Marlin) o AMD ROCm existe la variante hermana SmolSwarm-9B-MXFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Tamaño checkpoint |
|---|---|---|---|---|---|
| IteraCompute/SmolSwarm-9B-NVFP4 | 9B | No disponible | NVFP4 (W4A16) + BF16 selectivo | Apache-2.0 | 8,27 GiB |
| HuggingFaceSwarms/SmolSwarm-9B (base) | 9B | No disponible | BF16 | Apache-2.0 | 17,53 GiB |
| IteraCompute/SmolSwarm-9B-MXFP4 | 9B | No disponible | MXFP4 (W4A16) | Apache-2.0 | 8,07 GiB |

La variante NVFP4 ofrece mayor fidelidad (20,470 dB SQNR frente a 18,935 dB de MXFP4) a costa de un tamaño ligeramente mayor y dependencia de hardware Blackwell; MXFP4 prioriza compatibilidad entre fabricantes (Blackwell, Hopper/Ampere Marlin, AMD ROCm).

## Limitaciones y advertencias

- El recuento de parámetros (9B) no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- No se han publicado benchmarks de rendimiento (MMLU, HumanEval, GSM8K, etc.), por lo que no hay evidencia cuantitativa de calidad downstream.
- La cuantización NVFP4 introduce pérdida de precisión (RMSE ≈ 9,47% en proyecciones lineales), aunque los módulos sensibles se preservan en BF16.
- NVFP4 está orientado a NVIDIA Blackwell; en otras arquitecturas puede requerir kernels específicos o no funcionar óptimamente (para ello existe la variante MXFP4).
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Longitud de contexto no especificada; no debe asumirse un valor concreto.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda verificar los términos del modelo base y de las dependencias de vLLM.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/SmolSwarm-9B-NVFP4
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Variante MXFP4: https://huggingface.co/IteraCompute/SmolSwarm-9B-MXFP4
- Colección de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
