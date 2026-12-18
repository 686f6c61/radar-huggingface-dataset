# IteraCompute/MiniCPM-V-4.7-35B-A3B-MXFP4

## Resumen

MiniCPM-V-4.7-35B-A3B-MXFP4 es una versión cuantizada en formato OCP MXFP4 del modelo multimodal openbmb/MiniCPM-V-4.7-35B-A3B, desarrollada por IteraCompute. Se trata de un modelo de visión-lenguaje con arquitectura MoE (mixture of experts) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, diseñado para tareas de image-text-to-text y conversación multimodal.

La cuantización reduce el tamaño del checkpoint desde 65,59 GiB en BF16 hasta 21,53 GiB (-67,2%), lo que permite ejecutar un modelo de 35B en una única GPU de 24-32 GB (Blackwell, Marlin o AMD ROCm) en lugar de requerir 80 GB. El proceso cuantiza únicamente las pilas de expertos enrutados (80 stacks FusedMoE, 20.480 slices) con group_size=32 y escalas E8M0 calibradas por MSE, manteniendo en BF16 nativo el vision tower (453 tensores), el merger (6 tensores), las 30 capas Gated DeltaNet, las 10 capas de atención completa, los 40 expertos compartidos, los 40 routers, embed_tokens y lm_head.

Es relevante porque demuestra que la cuantización FP4 de estándar abierto (OCP MXFP4) puede preservar los subsistemas críticos de un modelo multimodal híbrido (atención lineal + atención completa + MoE) con una fidelidad media de 18,99 dB SQNR, habilitando despliegue en GPUs de consumo y aceleradores AMD sin sacrificar la torre de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con Gated DeltaNet (atención lineal) + atención completa + vision tower + merger multimodal; base qwen3_5_moe |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | A3B (~3B activos por token, según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (W4A16, group_size=32, escalas E8M0 calibradas por MSE) en expertos enrutados; BF16 nativo en visión, merger, atención, expertos compartidos, routers, embeddings y lm_head |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 5 shards, 1.232 tensores, 21,53 GiB |

## Arquitectura y entrenamiento

El modelo base openbmb/MiniCPM-V-4.7-35B-A3B emplea una arquitectura híbrida que combina 30 capas de Gated DeltaNet (atención lineal con estado recurrente) y 10 capas de atención completa, junto con un backbone MoE de tipo qwen3_5_moe con 40 routers y 40 expertos compartidos. El componente multimodal lo aporta un vision tower (453 tensores) y un merger (6 tensores) que proyectan las representaciones visuales al espacio del modelo de lenguaje.

La versión de IteraCompute no ha sido reentrenada: es una cuantización post-entrenamiento construida desde el commit fijado 98e79ba972b586ac6146d3505771ce1467e199ba del modelo base. Los 80 stacks 3D de expertos enrutados (20.480 slices) se cuantizan a MXFP4 con búsqueda de exponente MSE por bloque (group_size=32, escalas E8M0), alcanzando 18,989 dB de SQNR medio y un mínimo de 17,95 dB (RMSE ≈ 11,23%). El resto de subsistemas permanece en BF16 nativo, lo que evita degradar la torre de visión y las capas de atención. El pipeline de cuantización es abierto y verificable (scripts/validate_artifact.py, SHA256SUMS, quantization-run.json) en el repositorio IteraCompute/qwen4-35b-a3b-quant. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y conversación multimodal image-text-to-text.
- Comprensión de imágenes mediante el vision tower y el merger en BF16 nativo.
- Razonamiento multimodal y respuesta a preguntas sobre imágenes.
- Capacidades multilingües declaradas: inglés, chino y multilingüe.
- Soporte de arquitectura MoE con enrutamiento disperso (A3B activos), lo que reduce el coste por token frente a un modelo denso de 35B.
- Compatible con vLLM (library_name: vllm) y con kernels Marlin, Blackwell y AMD ROCm.
- No se documenta en la información disponible soporte explícito de tool calling, function calling, agentes, modo thinking, audio ni vídeo.

## Casos de uso

- Atención al cliente multimodal: el modelo puede procesar capturas de pantalla, fotos de productos o documentos escaneados enviados por el usuario y responder en inglés o chino, con un coste de inferencia reducido gracias a los ~3B parámetros activos.
- Análisis de documentos e imágenes en GPU de consumo: al ocupar 21,53 GiB, puede desplegarse en una RTX 5090 de 32 GB o en una GPU Blackwell de 24 GB para extracción de información de facturas, tickets o formularios.
- Asistencia a desarrolladores con capturas de código: permite describir errores en pantallas, diagramas de arquitectura o interfaces y generar explicaciones técnicas, integrándose en herramientas de escritorio.
- Procesamiento de imágenes en producción con vLLM: el formato compressed-tensors y el soporte Marlin permiten servir el modelo detrás de una API compatible con OpenAI en infraestructura NVIDIA Hopper/Ampere o AMD ROCm.
- Despliegue en clústeres AMD ROCm: es una de las pocas builds FP4 de un modelo multimodal de 35B con soporte explícito de ROCm, útil en entornos con aceleradores MI-series.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de MXFP4 frente a NVFP4 (20,459 dB SQNR, group_size=16) en tareas de visión-lenguaje.
- Prototipado de asistentes de escritorio: el enlace a IteraBot Desktop sugiere su uso como backend local de un asistente de IA de escritorio con capacidad visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados son métricas de fidelidad de cuantización:

| Metrica | Valor |
|---|---|
| Mean Linear SQNR | 18,989 dB |
| Min SQNR | 17,95 dB |
| RMSE | ≈ 11,23% |
| Tamano checkpoint | 21,53 GiB (-67,2% vs BF16) |
| Slices cuantizados | 20.480 (80 stacks FusedMoE) |
| Tensores preservados en BF16 | 453 vision + 6 merger + 30 DeltaNet + 10 atención + 40 shared experts + 40 routers + embed + lm_head |

## Requisitos de hardware

- VRAM estimada para inferencia: ~21,5 GiB de pesos en MXFP4; con overhead de KV cache y activaciones, se recomienda una GPU de 24-32 GB.
- GPU recomendadas: RTX 5090 (32 GB), RTX PRO 6000, B200 (Blackwell); A100/L40S de 40-48 GB; GPUs AMD con ROCm.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) y en GPUs Blackwell de 24 GB; no cabe en RTX 4090 de 24 GB sin margen ajustado (el checkpoint es de 21,53 GiB y el soporte Marlin permite Ampere/Hopper, pero el margen para KV cache es limitado).
- Opciones de despliegue: vLLM (librería declarada), kernels Marlin para Ampere/Hopper, Blackwell nativo, AMD ROCm; no se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/MiniCPM-V-4.7-35B-A3B-MXFP4 | 35B (A3B) | no disponible | MXFP4 + BF16 híbrido, 21,53 GiB | Apache-2.0 | Hugging Face (25 descargas) |
| IteraCompute/MiniCPM-V-4.7-35B-A3B-NVFP4 | 35B (A3B) | no disponible | NVFP4 + BF16 híbrido, 22,46 GiB | Apache-2.0 | Hugging Face |
| openbmb/MiniCPM-V-4.7-35B-A3B (BF16) | 35B (A3B) | no disponible | BF16, 65,59 GiB | Apache-2.0 | Hugging Face |

La build NVFP4 ofrece ~1,5 dB más de SQNR (20,459 dB frente a 18,989 dB) gracias a group_size=16 y escalas FP8-E4M3, pero está orientada a Blackwell. La build MXFP4 es ~0,9 GiB más pequeña y cubre el ecosistema OCP completo (Marlin en Ampere/Hopper, Blackwell y ROCm). El modelo base BF16 requiere 80 GB o dos GPUs de 48 GB.

## Limitaciones y advertencias

- La cuantización MXFP4 introduce un error de cuantización medio de ~11,23% RMSE en los expertos enrutados; aunque los subsistemas críticos están en BF16, puede haber degradación en tareas que dependan intensamente de los expertos.
- El recuento de parámetros no está verificado por Hugging Face; el tamaño real de pesos y la VRAM deben inferirse del checkpoint (21,53 GiB) y no del nombre del modelo.
- No se han publicado benchmarks de precisión (MMLU, HumanEval, GSM8K, etc.) para esta build cuantizada, por lo que no hay evidencia cuantitativa de la pérdida de calidad frente al BF16.
- Riesgo de alucinación inherente a los modelos de lenguaje y visión-lenguaje; no se documentan mitigaciones específicas.
- Idiomas soportados limitados a inglés, chino y multilingüe genérico; el rendimiento en castellano no está verificado.
- Longitud de contexto no disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y la cuantización deben cumplir las condiciones de atribución.
- El soporte de despliegue se limita a vLLM y kernels específicos (Marlin, Blackwell, ROCm); no hay soporte documentado para llama.cpp u Ollama.
- El modelo tiene muy poca tracción (25 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/MiniCPM-V-4.7-35B-A3B-MXFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
- Build NVFP4 hermana: https://huggingface.co/IteraCompute/MiniCPM-V-4.7-35B-A3B-NVFP4
- Colección de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio del pipeline de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
