# IteraCompute/MiniCPM5-15B-A2.5B-MXFP4

## Resumen

MiniCPM5-15B-A2.5B-MXFP4 es una cuantización en formato MXFP4 del modelo base openbmb/MiniCPM5-15B-A2.5B, desarrollada por IteraCompute. El modelo original, de OpenBMB, es un transformer con arquitectura Mixture of Experts (MoE) de 15.002 millones de parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, orientado a razonamiento, código y tool calling con soporte de contexto largo (hasta 512K tokens segun la model card). Esta versión cuantizada reduce el peso del checkpoint de 27,95 GiB en BF16 a 9,29 GiB, lo que permite ejecutarlo en GPUs de consumo de 12, 16 y 24 GB que no podrian alojar el modelo original.

La cuantización aplica MXFP4 (OCP MicroScaling FP4) con escalas E8M0 por bloques de 32 elementos sobre las matrices de las capas FFN y expertos enrutados, manteniendo en BF16/FP32 nativo las capas de atención con compuertas (gated attention), los expertos compartidos, los routers MoE, los embeddings, el lm_head y las RMSNorm. El resultado es un checkpoint de 9,29 GiB con un SQNR medio de 18,985 dB en los expertos, distribuido en tres shards safetensors y empaquetado con compressed-tensors para su uso con vLLM.

Su relevancia radica en que habilita el despliegue de un MoE de 15B con 2,5B activos en hardware asequible (RTX 3090, 4080, 4090, 5090) y en servidores Ampere, Hopper y ROCm mediante el kernel Marlin W4A16, manteniendo licencia Apache 2.0 y un conjunto de scripts de cuantización abiertos y verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con gated attention y expertos compartidos |
| Parametros totales | 15.002.556.640 (15,0B) |
| Parametros activos | Aproximadamente 2,5B (segun el nombre del modelo) |
| Longitud de contexto | Hasta 512K tokens en el modelo base; la configuracion de ejemplo de vLLM usa 65.536 tokens |
| Tipos de cuantizacion | MXFP4 (W4A16) con escalas E8M0 por bloques de 32 elementos; formato compressed-tensors; compatible con kernel Marlin |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards), formato OCP MXFP4 via compressed-tensors |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 28 capas de atencion con compuertas (use_gated_attention=true), 27 expertos compartidos (mlp.shared_experts.*) y 27 routers MoE (mlp.gate con e_score_correction_bias en FP32). La model card del checkpoint cuantizado no detalla el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la model card del modelo base de OpenBMB, que no se incluye en la informacion proporcionada.

La innovacion tecnica de esta version es el proceso de cuantizacion: se cuantizan a MXFP4 las 12.963 matrices de las capas FFN y de los expertos enrutados, aplicando una busqueda de escalas E8M0 por bloque de 32 elementos con tres candidatos de exponente (floor(log2(amax/6)) + {-1, 0, +1}) que minimiza el error cuadratico de reconstruccion de pesos. Se preservan byte a byte en BF16/FP32 nativo (2,54 GiB en total) las 28 capas de gated attention, los 27 expertos compartidos, los 27 routers MoE, embed_tokens, lm_head y las RMSNorm. El checkpoint se construyo desde el commit fijado 7fb38b9e63b56bf2bf9558a961bccca65fc2d2b6 del modelo base y se publica con SHA256SUMS, quantization-run.json y scripts de cuantizacion abiertos.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso, con soporte de modo de pensamiento segun las etiquetas think del modelo base.
- Generacion de codigo y tareas de programacion (etiqueta coding en la model card).
- Tool calling y function calling, con soporte de eleccion automatica de herramienta en vLLM (--enable-auto-tool-choice) y parser de llamadas hermes.
- Razonamiento agente y multi-step reasoning, segun las etiquetas long-context y tool-calling.
- Capacidades multilingues limitadas a ingles y chino.
- Soporte de contexto largo (hasta 512K tokens en el modelo base; 65.536 tokens en la configuracion de ejemplo de vLLM).
- Rendimiento de decodificacion eficiente gracias a los 2,5B parametros activos por token del MoE.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 512K tokens en el modelo base) y tool calling para consultar sistemas de ticketing o bases de conocimiento, con un coste de inferencia reducido por los 2,5B parametros activos.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar tests, ejecutandose en una unica RTX 4090 con 24 GB gracias a los 9,29 GiB del checkpoint cuantizado.
- Agentes autonomos con razonamiento multi-paso: la combinacion de contexto largo, modo de pensamiento y function calling permite construir agentes que planifican, invocan herramientas y mantienen estado a lo largo de muchas iteraciones.
- Asistentes de documentacion tecnica bilingue (ingles/chino): util para equipos que trabajan con documentacion en ambos idiomas y necesitan resumenes, traduccion o respuesta a preguntas sobre corpus extensos.
- Despliegue en estaciones de trabajo con GPU de consumo: al caber en 12, 16 y 24 GB (RTX 3090, 4070 Ti, 4080, 4090, 5070 Ti, 5080, 5090), permite prototipado y demos locales sin depender de servidores con A100 o H100.
- Servicio de inferencia en servidores Ampere, Hopper y AMD Instinct: mediante vLLM con el kernel Marlin W4A16 se puede servir el modelo en A100, L40S, H100 y GPUs ROCm, con prefix caching para cargas con prompts repetidos.
- Procesamiento de documentos extensos: la ventana de contexto del modelo base permite analizar contratos, informes o codebases completos en una sola pasada, con la ventaja de memoria del checkpoint MXFP4.

## Benchmarks y rendimiento

La model card del checkpoint cuantizado solo publica metricas de fidelidad de cuantizacion, no resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | BF16 (base) | NVFP4 (IteraCompute) | MXFP4 (este repo) |
|---|---:|---:|---:|
| Tamano del checkpoint | 27,95 GiB | 9,69 GiB | 9,29 GiB |
| Reduccion vs BF16 | linea base | -65,3% | -66,8% |
| SQNR medio en expertos | referencia | 20,447 dB | 18,985 dB |
| GPUs soportadas | 1x 48 GB | Blackwell | Blackwell, RTX 30/40 y Hopper Marlin, AMD ROCm |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,29 GiB de pesos en MXFP4; con cache KV y overhead de vLLM, la model card indica que funciona en GPUs de 12, 16 y 24 GB.
- GPU recomendadas: RTX 3090, RTX 4070 Ti, RTX 4080, RTX 4090, RTX 5070 Ti, RTX 5080 y RTX 5090 en consumo; A100, L40S y H100 en servidores mediante Marlin W4A16; AMD Instinct con ROCm.
- Cabe en GPU de consumo: si, desde 12 GB (RTX 4070 Ti, RTX 3090) y con holgura en 16 y 24 GB.
- Opciones de despliegue: vLLM (libreria declarada, con --trust-remote-code, --enable-prefix-caching y --enable-auto-tool-choice); el formato compressed-tensors con kernel Marlin es compatible con el ecosistema vLLM. No se mencionan otros motores como llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Tamano del checkpoint | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/MiniCPM5-15B-A2.5B-MXFP4 | 15,0B / ~2,5B | Hasta 512K (base); 65.536 en ejemplo vLLM | 9,29 GiB (MXFP4) | Apache 2.0 | Hugging Face, vLLM |
| openbmb/MiniCPM5-15B-A2.5B (BF16) | 15,0B / ~2,5B | Hasta 512K | 27,95 GiB (BF16) | Apache 2.0 | Hugging Face |
| IteraCompute/MiniCPM5-15B-A2.5B-NVFP4 | 15,0B / ~2,5B | Hasta 512K | 9,69 GiB (NVFP4) | Apache 2.0 | Hugging Face, solo Blackwell |

La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion MXFP4 introduce perdida de fidelidad en los expertos (SQNR medio de 18,985 dB, inferior a los 20,447 dB de la variante NVFP4); puede degradar tareas sensibles a la precision numerica.
- Solo se soportan ingles y chino; no hay soporte declarado de castellano ni de otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la model card no documenta evaluaciones de factualidad ni de sesgos.
- La model card no detalla sesgos conocidos del modelo base ni resultados de benchmarks de tareas, lo que dificulta evaluar su calidad frente a alternativas.
- El contexto maximo de 512K corresponde al modelo base; la configuracion de ejemplo de vLLM limita --max-model-len a 65.536 tokens, por lo que contextos mayores requieren ajuste manual y mas VRAM para la cache KV.
- Requiere vLLM con --trust-remote-code y el soporte de compressed-tensors y Marlin; otros motores de inferencia no estan documentados.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base de OpenBMB por si anaden condiciones adicionales.
- El checkpoint se publico en diciembre de 2026 y tiene 79 descargas y 0 likes, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/IteraCompute/MiniCPM5-15B-A2.5B-MXFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Variante NVFP4: https://huggingface.co/IteraCompute/MiniCPM5-15B-A2.5B-NVFP4
- Repositorio de scripts de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Coleccion de modelos FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
