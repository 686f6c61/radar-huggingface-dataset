# intel-ai/DeepSeek-V3.2-NVFP4-AutoRound

## Resumen

DeepSeek-V3.2-NVFP4-AutoRound es una version cuantizada en precision mixta del modelo DeepSeek-V3.2, publicada por el equipo de Intel AI mediante la herramienta AutoRound 0.17.0. El checkpoint conserva la arquitectura Mixture-of-Experts del modelo original (344.923.558.656 parametros totales segun los pesos en safetensors) pero reduce el coste de almacenamiento e inferencia aplicando MXFP8 W8A8 a la mayoria de las capas y NVFP4 a los expertos MoE, manteniendo los modulos indexer en precision de 16 bits.

El objetivo es ofrecer un checkpoint listo para servir en vLLM con perdida de calidad practicamente nula respecto a la referencia FP8: en las evaluaciones publicadas por Intel, las ratios de rendimiento frente al modelo FP8 original oscilan entre el 99,4 % y el 100,6 % en benchmarks como AIME 2025, GPQA Diamond, GSM8K, LiveCodeBench v6 y PIQA. Esto lo hace relevante para despliegues que necesitan el nivel de razonamiento de DeepSeek-V3.2 pero con requisitos de memoria mas ajustados y compatibilidad con aceleradores que soportan formatos de baja precision (NVFP4 nativo o via plugin QDQ).

La licencia es MIT, heredada del modelo base, y el formato de pesos es `compressed-tensors` con esquema `mixed-precision`, servible directamente con transformers y vLLM. El repo ocupa 396,1 GB y esta pensado para despliegues multi-GPU con tensor parallelism (el ejemplo oficial usa `--tensor-parallel-size 4`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (deepseek_v32) |
| Parametros totales | 344.923.558.656 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 102.400 tokens en el ejemplo de servicio oficial (limite del modelo base no especificado en la informacion disponible) |
| Tipos de cuantizacion | MXFP8 W8A8 (group size 32, activaciones con escalado dinamico) + NVFP4 en capas de expertos MoE; indexer en 16 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, empaquetado `compressed-tensors` (esquema `mixed-precision`) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base deepseek-ai/DeepSeek-V3.2, por lo que hereda su arquitectura transformer con capas Mixture-of-Experts. La cuantizacion se realizo con Intel AutoRound 0.17.0 usando el esquema MXFP8 para pesos y activaciones (W8A8, group size 32 y escalado dinamico de activaciones), mientras que las capas `mlp.experts` se cuantizaron a NVFP4. Las capas `eh_proj`, `indexer` y `o_proj` se excluyeron de la cuantizacion de 8 bits, manteniendose el indexer en 16 bits para preservar la calidad del mecanismo de atencion.

El proceso de cuantizacion se ejecuto con `--iters 0` (sin optimizacion iterativa de redondeo), calibrado sobre 256 muestras de `ultrachat_200k` con `seqlen` 4096. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre la composicion exacta de su dataset, ya que la model card de esta ficha solo documenta la cuantizacion. El checkpoint resultante se sirve mediante vLLM con tokenizer, reasoning parser y tool-call parser especificos de DeepSeek-V3.2; para GPUs sin soporte nativo de NVFP4 se ofrece un plugin `vllm-qdq-plugin` (variable de entorno `VLLM_QDQ=1`) que emula el camino de quantize-dequantize.

## Capacidades

- Generacion de texto y razonamiento de nivel frontier, heredadas de DeepSeek-V3.2.
- Modo de razonamiento explicito activable mediante `chat_template_kwargs` (`enable_thinking: true`, `reasoning_effort: "max"`), con parser de razonamiento `deepseek_v3` en vLLM.
- Tool calling / function calling nativo, con `--tool-call-parser deepseek_v32` y `--enable-auto-tool-choice` en el servidor de referencia.
- Razonamiento matematico de competicion (AIME 2025 con 92,22 % en la evaluacion reportada).
- Generacion y evaluacion de codigo (LiveCodeBench v6 con 80,00 %).
- Razonamiento cientifico de nivel posgrado (GPQA Diamond con 83,67 %).
- Capacidad de agentes y razonamiento multi-paso, soportada por el formato de tool calling y el modo thinking.
- Capacidades multilingues: no disponibles en la informacion proporcionada (dependen del modelo base).

## Casos de uso

- Razonamiento matematico asistido: el modelo resuelve problemas de competicion (AIME 2025 al 92,22 %) y puede integrarse en entornos educativos o de investigacion para generar soluciones paso a paso con el modo thinking activado.
- Generacion de codigo en produccion: con LiveCodeBench v6 al 80,00 % y soporte de tool calling, encaja en pipelines de CI/CD para revision automatica de parches, generacion de tests o correccion de errores en repositorios grandes.
- Agentes autonomos multi-paso: el formato de tool calling de DeepSeek-V3.2 y el parser dedicado en vLLM permiten construir agentes que encadenan llamadas a APIs, ejecutan comandos y razonan sobre resultados intermedios.
- Atencion al cliente compleja: con contexto de hasta 102.400 tokens en el despliegue de referencia, puede gestionar conversaciones multi-turno con historial extenso y documentacion adjunta.
- Analisis cientifico y tecnico: el rendimiento en GPQA Diamond (83,67 %) lo hace util para asistir en revision de literatura, generacion de hipotesis y explicacion de conceptos de nivel posgrado.
- Despliegue en infraestructura con aceleradores de baja precision: la combinacion MXFP8/NVFP4 reduce el footprint de memoria frente a FP16 y permite servir el modelo en GPUs con soporte NVFP4 nativo (o via QDQ) manteniendo la calidad del FP8 de referencia.
- Evaluacion comparativa de modelos: al preservar las ratios de rendimiento del FP8 original (99,4-100,6 %), sirve como checkpoint de referencia para benchmarks internos sin necesidad de reentrenar ni recalibrar.

## Benchmarks y rendimiento

Resultados publicados por Intel en la model card (media de tres ejecuciones en la columna NVFP4; la columna Raw FP8 es la referencia):

| Benchmark | Muestras | Raw FP8 | Intel (NVFP4) | Ratio |
|---|---:|---:|---:|---:|
| AIME 2025 | 30 | 92,22 % | 92,22 % | 100,0 % |
| GPQA Diamond | 198 | 84,17 % | 83,67 % | 99,4 % |
| GSM8K | 1.319 | 97,45 % | 97,47 % | 100,0 % |
| LiveCodeBench v6 | 175 | 80,39 % | 80,00 % | 99,5 % |
| PIQA | 1.838 | 94,29 % | 94,81 % | 100,6 % |

Las generaciones se realizaron con temperatura 1,0, top_p 0,95, `max_tokens` 64.000 y modo thinking activado (`reasoning_effort: "max"`).

## Requisitos de hardware

- VRAM estimada: el repo pesa 396,1 GB en safetensors; para inferencia se necesita al menos esa cantidad repartida entre GPUs, mas espacio para KV cache y activaciones. El ejemplo oficial usa `--tensor-parallel-size 4`, lo que sugiere 4 GPUs de 80 GB (A100/H100) como minimo practico.
- GPUs recomendadas: H100 o B200 con soporte nativo de NVFP4 para maxima eficiencia; GPUs sin NVFP4 nativo requieren el plugin `vllm-qdq-plugin` y la variable `VLLM_QDQ=1`, con el coste adicional del camino quantize-dequantize.
- Consumer GPU: no cabe en GPUs de consumo (RTX 4090 con 24 GB) por el tamano del checkpoint; se necesitarian al menos 5-6 unidades en tensor parallel y el soporte NVFP4 no esta disponible en esas arquitecturas.
- Opciones de despliegue: vLLM es la via documentada (con `--tokenizer-mode deepseek_v32`, `--tool-call-parser deepseek_v32`, `--reasoning-parser deepseek_v3`, `--enable-chunked-prefill`, `--gpu-memory-utilization 0.95`). Tambien es compatible con transformers para carga directa.
- Latencia y throughput: no disponibles en la informacion proporcionada. La configuracion de referencia usa `--max-num-seqs 512`, `--max-num-batched-tokens 20000` y `--enable-chunked-prefill`, lo que indica un diseno orientado a alto throughput con batching agresivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| intel-ai/DeepSeek-V3.2-NVFP4-AutoRound | 344,9 B | hasta 102.400 en ejemplo | MIT | compressed-tensors (MXFP8+NVFP4) | Cuantizacion mixta con perdida <1 % frente a FP8 |
| deepseek-ai/DeepSeek-V3.2 (base) | no disponible en la informacion | no disponible | MIT | safetensors | Referencia FP8; mayor footprint de memoria |
| Otras cuantizaciones de DeepSeek-V3.2 | no disponible | no disponible | MIT | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion sobre alternativas de otros autores con el mismo esquema de cuantizacion mixta MXFP8/NVFP4 para DeepSeek-V3.2, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- El modelo puede producir contenido factualmente incorrecto, sesgado o danino; no debe usarse como unica fuente de informacion factual.
- La cuantizacion introduce una perdida de calidad medible aunque pequena (hasta 0,6 % en PIQA y 0,5 % en LiveCodeBench v6 respecto a FP8); en dominios fuera de los benchmarks evaluados el impacto no esta caracterizado.
- Los idiomas soportados no estan documentados en esta ficha; la cobertura multilingue depende del modelo base y no se ha verificado tras la cuantizacion.
- El checkpoint requiere vLLM con soporte de `compressed-tensors` y, en GPUs sin NVFP4 nativo, el plugin `vllm-qdq-plugin` de Intel Neural Compressor; esto limita la portabilidad a otros runtimes (llama.cpp, Ollama, TGI no estan documentados para este formato).
- El despliegue exige multiples GPUs de alta gama (el ejemplo usa tensor parallelism 4); no es viable en hardware de consumo.
- La licencia MIT se hereda del modelo base, pero la model card remite a los terminos de uso de DeepSeek-V3.2; conviene revisar las condiciones del modelo original antes de un uso comercial.
- El calibrado de cuantizacion uso `ultrachat_200k` con 256 muestras y `--iters 0`, lo que puede dejar margen de mejora en dominios especializados no representados en ese dataset.
- Antes de desplegar en produccion deben realizarse pruebas de seguridad, calidad y rendimiento especificas del caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/intel-ai/DeepSeek-V3.2-NVFP4-AutoRound
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V3.2
- Repositorio AutoRound: https://github.com/intel/auto-round
- Intel Neural Compressor (plugin vllm-qdq): https://github.com/intel/neural-compressor
- Paper de AutoRound: https://arxiv.org/abs/2309.05516
