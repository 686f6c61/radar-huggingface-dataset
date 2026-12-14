# IteraCompute/MiniCPM5-15B-A2.5B-MXFP4

## Resumen

MiniCPM5-15B-A2.5B-MXFP4 es una cuantización de precisión mixta MXFP4 del modelo base openbmb/MiniCPM5-15B-A2.5B, desarrollado originalmente por OpenBMB y empaquetado por IteraCompute. Se trata de un transformer de tipo Mixture-of-Experts (MoE) con 15.000 millones de parámetros totales y 2.500 millones activos por token, pensado para generación de texto, razonamiento, código y tool calling en contextos largos. La versión MXFP4 reduce el peso del checkpoint de 27,95 GiB en BF16 a 9,29 GiB, lo que permite ejecutarlo en GPUs de consumo de 12, 16 y 24 GB.

La relevancia de esta ficha radica en que el empaquetado MXFP4 abre el modelo a hardware mucho más modesto que el checkpoint original: pasa de requerir una GPU de 48 GB a caber en una RTX 4090 o una RTX 5090, además de soportar servidores Ampere/Hopper mediante Marlin W4A16 y GPUs AMD vía ROCm. La cuantización conserva en BF16 nativo los componentes críticos para la calidad (atención con gated attention de 512K, shared experts, routers MoE, embeddings y lm_head), lo que limita la degradación a las matrices FFN y de expertos enrutados.

El modelo se publica bajo licencia Apache 2.0, soporta inglés y chino, y se distribuye en formato safetensors compatible con vLLM. Está etiquetado como base para tool calling, coding y contextos largos, lo que lo sitúa en la categoría de modelos MoE eficientes para despliegue en producción con presupuesto de VRAM ajustado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts) con gated attention |
| Parámetros totales | 15B (según nombre del modelo; recuento no verificado) |
| Parámetros activos | 2,5B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | 512K (gated attention; según model card) |
| Tipos de cuantización | MXFP4 W4A16 con escalas E8M0 por bloque de 32 elementos; componentes críticos en BF16/FP32 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), 3 shards, 9,29 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 28 capas de gated attention (`use_gated_attention=true`), 27 shared experts y 27 routers MoE (`mlp.gate` con `e_score_correction_bias` en FP32). La ventana de contexto alcanza los 512K tokens. La cuantización MXFP4 actúa sobre 12.963 matrices de FFN y expertos enrutados, aplicando un bloque de 32 elementos con búsqueda de escala E8M0 de tres candidatos (`floor(log2(amax/6)) + {-1, 0, +1}`) para minimizar el error cuadrático de reconstrucción. El SQNR medio de los expertos es de 18,985 dB.

Los componentes sensibles a la precisión se conservan byte a byte en BF16/FP32: las 28 capas de atención, los 27 shared experts, los 27 routers, `embed_tokens`, `lm_head` y las RMSNorms, sumando 2,54 GiB. Los tensores cuantizados ocupan 6,75 GiB. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional y de propósito general en inglés y chino.
- Razonamiento multi-paso y tool calling / function calling, según las etiquetas del modelo.
- Generación de código (coding), con soporte para integración en pipelines de desarrollo.
- Contexto largo de hasta 512K tokens gracias a la gated attention.
- Capacidades de agente y razonamiento multi-paso (etiquetas long-context, tool-calling).
- No se mencionan capacidades de visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Asistente de código en producción: el modelo soporta tool calling y puede integrarse en pipelines de CI/CD para revisión automática de parches, generación de tests y explicación de errores, con la ventaja de caber en una RTX 4090 de 24 GB.
- Atención al cliente multi-turno: la ventana de 512K tokens permite mantener conversaciones largas con historial extenso y documentación de soporte inyectada sin truncar.
- Análisis de documentos largos: resumen y extracción de información de contratos, informes o bases de código completas en una sola pasada de contexto.
- Agentes autónomos con herramientas: el soporte de function calling y razonamiento multi-paso permite orquestar llamadas a APIs externas y flujos de varios pasos.
- Despliegue en estaciones de trabajo con GPU de consumo: al ocupar 9,29 GiB, se puede servir en RTX 3090, 4070 Ti, 4080, 4090, 5070 Ti, 5080 y 5090 sin necesidad de GPUs de centro de datos.
- Servicio en servidores Ampere/Hopper: mediante vLLM con Marlin W4A16 se puede desplegar en A100, L40S y H100 con menor huella de VRAM que el checkpoint BF16.
- Inferencia en AMD Instinct: el soporte ROCm permite desplegar el modelo en GPUs AMD de centro de datos.
- Prototipado e investigación: al ser Apache 2.0 y caber en hardware asequible, facilita experimentos de ajuste fino y evaluación sin grandes presupuestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de fidelidad de cuantización:

| Métrica | Valor |
|---|---|
| SQNR medio de expertos (MXFP4) | 18,985 dB |
| SQNR medio de expertos (NVFP4, referencia) | 20,447 dB |
| Reducción de VRAM vs BF16 | 66,8% (27,95 GiB → 9,29 GiB) |
| Matrices cuantizadas | 12.963 |
| Tensores protegidos en BF16/FP32 | 2,54 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: 9,29 GiB de pesos más overhead de KV cache y activaciones; apto para GPUs de 12 GB en adelante.
- GPU recomendadas: RTX 3090, 4070 Ti, 4080, 4090, 5070 Ti, 5080 y 5090 en consumo; A100, L40S y H100 en servidores mediante Marlin W4A16; AMD Instinct con ROCm.
- Cabe en GPU de consumo: sí, desde 12 GB (RTX 4070 Ti / 5070 Ti) y con holgura en 16 GB y 24 GB.
- Opciones de despliegue: vLLM (librería indicada por el autor), con soporte de compressed-tensors y Marlin W4A16; no se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / VRAM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/MiniCPM5-15B-A2.5B-MXFP4 | 15B totales / 2,5B activos | 512K | MXFP4, 9,29 GiB | Apache 2.0 | Hugging Face |
| IteraCompute/MiniCPM5-15B-A2.5B-NVFP4 | 15B totales / 2,5B activos | 512K | NVFP4, 9,69 GiB | Apache 2.0 | Hugging Face |
| openbmb/MiniCPM5-15B-A2.5B (BF16) | 15B totales / 2,5B activos | 512K | BF16, 27,95 GiB | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base presentes en la información disponible. No se dispone de datos de benchmarks que permitan comparar el rendimiento con modelos de otras familias.

## Limitaciones y advertencias

- La cuantización MXFP4 introduce pérdida de precisión en las matrices FFN y de expertos enrutados (SQNR medio de 18,985 dB, inferior al NVFP4 de 20,447 dB); puede afectar a tareas sensibles a la precisión numérica.
- Solo se declaran idiomas inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los términos del modelo base openbmb/MiniCPM5-15B-A2.5B.
- El recuento de parámetros (15B totales / 2,5B activos) procede del nombre del modelo y no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El despliegue está orientado a vLLM con compressed-tensors; no se documentan otros runtimes en la información disponible.
- No se dispone de datos sobre sesgos conocidos ni sobre el proceso de entrenamiento (tokens, dataset, RLHF/DPO).

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/MiniCPM5-15B-A2.5B-MXFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Variante NVFP4: https://huggingface.co/IteraCompute/MiniCPM5-15B-A2.5B-NVFP4
- Toolkit de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Colección de modelos FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
