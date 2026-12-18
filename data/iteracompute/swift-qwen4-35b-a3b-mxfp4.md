# IteraCompute/Swift-Qwen4-35B-A3B-MXFP4

## Resumen
Swift-Qwen4-35B-A3B-MXFP4 es una version cuantizada en OCP MXFP4 del modelo base ukisai/Swift-Qwen4-35B-A3B, publicada por IteraCompute. El modelo base es un transformer MoE multimodal (pipeline image-text-to-text) derivado de la familia Qwen4, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B. La cuantizacion reduce los pesos en GPU de unos 67,69 GiB en BF16 a 23,63 GiB, y el tamano total en disco de 105,84 GiB a 42,70 GiB.

La relevancia de esta build radica en que combina OCP MXFP4 (formato FP4 con escala E8M0 y group_size=32) para los expertos FusedMoE enrutados con FP8-E4M3 para la tabla PLE de 20.000 millones de parametros. Esto permite ejecutar el modelo en una unica GPU de 32 GB (RTX 5090) o en aceleradores AMD ROCm, manteniendo en BF16 nativo las capas de atencion, vision, routers, embeddings y cabezas de prediccion multi-token. La licencia es Apache 2.0 y soporta al menos ingles, chino y uso multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (Gated DeltaNet + QSA Sparse-Attention, Hyper-Connections, MTP) |
| Parametros totales | 35B (denominacion del modelo; recuento no verificado) |
| Parametros activos | 3B (denominacion A3B; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (W4A16/W4A4, group_size=32, escalas E8M0) + FP8-E4M3 para PLE; BF16 nativo en atencion, vision, routers y MTP |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, compatible con vLLM) |

## Arquitectura y entrenamiento
El modelo base emplea una arquitectura MoE multimodal con 30 capas Gated DeltaNet y 10 capas QSA Sparse-Attention, 334 mixers Hyper-Connection, 40 expertos compartidos con routers y una tabla PLE (per-layer embedding) de 20.000 millones de parametros distribuida en 128 shards. Incluye 333 tensores de vision bajo `model.visual.*` y 31 tensores MTP (multi-token prediction), lo que indica capacidad de decodificacion especulativa nativa.

La build MXFP4 cuantiza unicamente los 20.480 slices de expertos enrutados (60,00 GiB en BF16) a OCP MXFP4 con busqueda MSE de tres candidatos E8M0 por bloque de 32 pesos, y la tabla PLE a FP8-E4M3 (19,07 GiB). El resto de componentes permanece en BF16 nativo. El modelo base destaca por una reduccion del 54,2% en tokens de razonamiento (thinking) respecto a Qwen4-35B-A3B, con mejoras de +7,0 pp en Terminal-Bench 2.1 y +7,1 pp en LiveCodeBench. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset.

## Capacidades
- Generacion de texto y razonamiento con modo thinking eficiente (etiquetas think) que reduce el consumo de tokens de razonamiento.
- Comprension de imagenes y texto (pipeline image-text-to-text) mediante torre de vision nativa en BF16.
- Generacion de codigo y tareas de terminal, con mejoras reportadas en LiveCodeBench y Terminal-Bench 2.1.
- Decodificacion especulativa mediante cabezas MTP incluidas en el checkpoint.
- Soporte multilingue (al menos ingles y chino).
- Compatibilidad con vLLM, incluyendo offload de la tabla PLE a RAM o SSD.
- No se documenta explicitamente soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso
- Asistente multimodal en una unica RTX 5090: con 23,63 GiB de pesos en GPU y la tabla PLE en RAM o SSD, se puede servir un modelo de 35B con vision en un equipo de escritorio con 32 GB de VRAM.
- Generacion de codigo en pipelines de CI/CD: las mejoras reportadas en LiveCodeBench (+7,1 pp) y Terminal-Bench 2.1 (+7,0 pp) lo hacen adecuado para tareas de reparacion de codigo y automatizacion de terminal.
- Razonamiento con coste reducido: el modo thinking eficiente (-54,2% de tokens de razonamiento) reduce latencia y coste en tareas de analisis multi-paso.
- Despliegue en infraestructura AMD: la compatibilidad verificada con ROCm (MI350X/MI355X) permite servir el modelo en aceleradores AMD sin recompilar.
- Servicio en Hopper y Ampere: mediante Marlin W4A16 en vLLM se puede ejecutar en H100, A100, RTX 3090 y RTX 4090, ampliando el parque de GPU disponible.
- Procesamiento de documentos con imagen y texto: la torre de vision en BF16 permite extraer informacion de capturas, diagramas o documentos escaneados junto con texto.
- Evaluacion comparativa de cuantizaciones: al existir una build hermana NVFP4 con mayor SQNR (20,476 dB frente a 18,905 dB), sirve para medir el impacto de MXFP4 frente a NVFP4 en tareas reales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks completos del modelo cuantizado en la informacion disponible. Los unicos datos reportados son relativos al modelo base y a la fidelidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR medio (MSE) de la cuantizacion | 18,905 dB |
| SQNR minimo | 17,76 dB (RMSE equivalente ~11,34%) |
| Reduccion de tokens thinking (modelo base) | -54,2% |
| Terminal-Bench 2.1 (modelo base vs Qwen4-35B-A3B) | +7,0 pp |
| LiveCodeBench (modelo base vs Qwen4-35B-A3B) | +7,1 pp |

## Requisitos de hardware
- VRAM en GPU: 23,63 GiB de pesos residentes en GPU; la tabla PLE de 19,07 GiB se puede offloadear a RAM o SSD con `--engram-config '{"disk_offload":true}'` en vLLM.
- Disco: 42,70 GiB totales (frente a 105,84 GiB en BF16).
- GPU recomendadas: NVIDIA Blackwell (RTX 5090, B200) en W4A4/W4A16; AMD ROCm (MI350X/MI355X); Hopper (H100) y Ampere (A100, RTX 3090, RTX 4090) mediante Marlin W4A16 en vLLM.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB) de forma nativa; en RTX 4090 o 3090 requiere Marlin W4A16 y gestionar la PLE fuera de GPU.
- Opciones de despliegue: vLLM (libreria declarada), con kernels Marlin y ROCm; no se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Pesos en GPU | Disco total | SQNR | Licencia |
|---|---|---|---|---|---|---|
| ukisai/Swift-Qwen4-35B-A3B (BF16) | 35B (A3B) | BF16 | ~67,69 GiB | 105,84 GiB | Referencia | Apache 2.0 |
| IteraCompute/Swift-Qwen4-35B-A3B-MXFP4 | 35B (A3B) | MXFP4 + FP8 PLE | 23,63 GiB | 42,70 GiB | 18,905 dB | Apache 2.0 |
| IteraCompute/Swift-Qwen4-35B-A3B-NVFP4 | 35B (A3B) | NVFP4 + FP8 PLE | 24,57 GiB | 43,64 GiB | 20,476 dB | Apache 2.0 |

La build NVFP4 ofrece mayor fidelidad (20,476 dB frente a 18,905 dB) con un ligero aumento de pesos en GPU (24,57 GiB frente a 23,63 GiB), por lo que MXFP4 es preferible cuando se prioriza compatibilidad cross-vendor (NVIDIA y AMD) y minimo consumo de VRAM. No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion introduce perdida de fidelidad: SQNR medio de 18,905 dB y minimo de 17,76 dB, con RMSE equivalente de aproximadamente 11,34%.
- El recuento de parametros (35B totales, 3B activos) no ha sido verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- No se documentan sesgos conocidos ni evaluaciones de seguridad del modelo.
- Riesgo de alucinacion no cuantificado; el modo thinking eficiente puede reducir la profundidad de razonamiento en tareas complejas.
- Longitud de contexto no disponible, lo que limita la planificacion de casos de uso con contexto largo.
- El soporte de tool calling y agentes no esta documentado explicitamente.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base ukisai/Swift-Qwen4-35B-A3B.
- El despliegue fuera de vLLM no esta soportado de forma documentada.
- La build se publico el 15 de diciembre de 2026 y tiene 39 descargas, por lo que su validacion en produccion es limitada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Swift-Qwen4-35B-A3B-MXFP4
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Build hermana NVFP4: https://huggingface.co/IteraCompute/Swift-Qwen4-35B-A3B-NVFP4
- Coleccion de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Sitio de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
