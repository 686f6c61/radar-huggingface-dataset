# IteraCompute/Sage-Evolve-35B-MXFP4

## Resumen

Sage-Evolve-35B-MXFP4 es una cuantización en formato OCP MXFP4 del modelo internlm/Sage-Evolve-35B, desarrollada por IteraCompute. Se trata de un modelo de mezcla de expertos (MoE) de 35B parámetros con arquitectura híbrida que combina capas de atención lineal Gated DeltaNet con capas de atención completa, orientado a generación de texto, razonamiento y auto-mejora. El modelo original procede de Shanghai AI Laboratory y se distribuye bajo licencia MIT.

La relevancia de esta build concreta reside en la compresión de memoria: reduce el checkpoint de 66,97 GiB en BF16 a 22,90 GiB, un 65,8% menos, lo que permite desplegar un MoE de 35B en una única GPU de 24-32 GB. La cuantización aplica MXFP4 únicamente a los stacks FusedMoE (expertos enrutados), manteniendo en BF16 nativo el resto de subsistemas: capas de atención, expertos compartidos, routers, codificador visual, embeddings y tensores de decodificación especulativa.

El modelo soporta contexto largo de 262K tokens, capacidades multimodales (visión) e inferencia con decodificación especulativa mediante tensores MTP. Está pensado para despliegue con vLLM en Blackwell (W4A4), Marlin en Ampere/Ada/Hopper y ROCm en AMD Instinct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (Gated DeltaNet + atención completa), con codificador visual y MTP |
| Parametros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | 8 expertos enrutados activos por token de 256 totales (no se especifica total de parámetros activos) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | MXFP4 (OCP MXFP4, W4A16, group_size=32, E8M0 con búsqueda MSE de 3 candidatos) para FusedMoE; BF16 nativo para el resto |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors), 6 shards, 1.891 tensores |

## Arquitectura y entrenamiento

El modelo base es un MoE de 40 capas con 256 expertos enrutados por capa y 8 expertos activos por token. La arquitectura es híbrida: 30 capas emplean Gated DeltaNet (atención lineal) y 10 capas usan atención completa, lo que permite manejar contextos de 262K tokens con coste computacional reducido. Cada capa incluye además un experto compartido y un router Top-8. El modelo incorpora un codificador visual (tensores `model.visual.*`) y tensores MTP para decodificación especulativa.

Esta build de IteraCompute no reentrena el modelo: parte del commit `c411848dbe0badadb89ba2107dbf560996252d28` del repositorio original y aplica cuantización post-entrenamiento. Solo se cuantizan los 80 stacks 3D FusedMoE (20.480 slices de experto) mediante búsqueda MSE por bloque sobre escalas E8M0 con candidatos `[emax, emax-1, emax+1]`. El resto de tensores (6,96 GiB) se preserva byte a byte en BF16/F32, incluyendo todas las capas de atención, expertos compartidos, routers, vocabulario de 248.320 tokens, `lm_head` y los 781 tensores MTP. No se dispone de información sobre la composición del dataset de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento multi-paso y auto-mejora (self-improvement), según la denominación del modelo.
- Procesamiento multimodal: incluye codificador visual con 333 tensores.
- Contexto largo de hasta 262K tokens, con capas de atención lineal que reducen el coste.
- Decodificación especulativa mediante tensores MTP (781 tensores preservados en BF16).
- Mezcla de expertos con 256 expertos enrutados y 8 activos por token.
- No se especifica en la información disponible soporte explícito de tool calling o function calling.
- No se especifica en la información disponible soporte de audio.

## Casos de uso

- Análisis de documentos extensos: gracias a sus 262K tokens de contexto y a las capas Gated DeltaNet, puede procesar contratos, informes o bases de código completas en una sola pasada sin truncamiento.
- Despliegue en una única GPU de consumo: al ocupar 22,90 GiB, cabe en tarjetas de 24-32 GB (RTX 4090, RTX 5090), lo que permite ejecutar un MoE de 35B en estaciones de trabajo locales.
- Asistencia conversacional multilingüe inglés-chino: adecuado para atención al cliente o soporte técnico en entornos bilingües, con conversaciones multi-turno largas.
- Procesamiento de documentos con imágenes: el codificador visual permite extraer información de capturas, diagramas o documentos escaneados combinados con texto.
- Generación de código asistida con contexto de repositorio: el contexto largo permite incluir múltiples archivos como referencia; requiere validar el soporte de tool calling antes de integrarlo en pipelines.
- Inferencia de alto rendimiento en servidores: con vLLM y decodificación especulativa MTP, puede servir cargas concurrentes en Blackwell (W4A4) o Marlin en A100/H100.
- Investigación en cuantización: la build incluye telemetría de SQNR, scripts de validación y `quantization-run.json`, útil para estudiar el impacto de MXFP4 frente a NVFP4 en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento publicados son métricas de fidelidad de cuantización:

| Metrica | Valor |
|---|---|
| Tamano del checkpoint (BF16 base) | 66,97 GiB |
| Tamano del checkpoint (MXFP4) | 22,90 GiB |
| Reduccion de VRAM | -65,8% |
| SQNR medio de expertos | 18,987 dB |
| SQNR minimo de expertos | 17,90 dB |
| SQNR medio (variante NVFP4 hermana) | 20,459 dB |

## Requisitos de hardware

- VRAM estimada para pesos: 22,90 GiB en MXFP4; se debe añadir memoria para KV cache y activaciones, por lo que se recomienda al menos 24-32 GB para contexto moderado.
- GPU recomendadas: Blackwell (W4A4 nativo), RTX 4090 / A100 / H100 mediante kernels Marlin, y AMD Instinct con ROCm.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 5090 (32 GB), con margen limitado para contexto largo.
- Despliegue: vLLM (librería declarada), con soporte de compressed-tensors; no se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.
- Para contexto completo de 262K tokens se requiere una GPU de mayor memoria (p. ej. H100 80 GB) o configuraciones multi-GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano pesos | SQNR | Licencia | Ecosistema GPU |
|---|---|---|---|---|---|---|
| Sage-Evolve-35B (BF16) | 35B MoE | 262K | 66,97 GiB | referencia | MIT | H100/A100 80 GB o 2x48 GB |
| Sage-Evolve-35B-NVFP4 | 35B MoE | 262K | 23,84 GiB | 20,459 dB | MIT | Solo Blackwell |
| Sage-Evolve-35B-MXFP4 | 35B MoE | 262K | 22,90 GiB | 18,987 dB | MIT | Blackwell, Marlin (4090/A100/H100), ROCm |

La variante NVFP4 ofrece mayor fidelidad (20,459 dB) pero queda restringida a Blackwell; MXFP4 sacrifica 1,47 dB de SQNR a cambio de compatibilidad con Ampere, Ada, Hopper y AMD ROCm, y un tamaño ligeramente menor.

## Limitaciones y advertencias

- La cuantización MXFP4 introduce pérdida de precisión en los expertos enrutados (SQNR mínimo de 17,90 dB); no se han publicado evaluaciones de calidad downstream que cuantifiquen el impacto real.
- Solo se soportan inglés y chino; el rendimiento en castellano no está documentado.
- El modelo base está orientado a auto-mejora y razonamiento; no se documenta soporte de tool calling, lo que limita su uso en agentes que dependan de function calling.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de factualidad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia MIT permite uso comercial sin restricciones, pero se recomienda verificar los términos del modelo base original.
- El contexto de 262K requiere memoria adicional significativa para KV cache; en GPU de 24 GB el contexto práctico será mucho menor.
- El recuento de parámetros no está verificado y no debe usarse para inferir VRAM.
- Modelo recién publicado (diciembre de 2026) con 0 descargas; no hay validación comunitaria independiente.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/IteraCompute/Sage-Evolve-35B-MXFP4
- Modelo base: https://huggingface.co/internlm/Sage-Evolve-35B
- Variante NVFP4: https://huggingface.co/IteraCompute/Sage-Evolve-35B-NVFP4
- Colección de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- Repositorio de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- IteraBot Desktop: https://iteracompute.com/harness/
