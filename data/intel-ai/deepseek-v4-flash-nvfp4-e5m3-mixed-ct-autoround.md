# intel-ai/DeepSeek-V4-Flash-NVFP4-E5M3-Mixed-CT-AutoRound

## Resumen

DeepSeek-V4-Flash-NVFP4-E5M3-Mixed-CT-AutoRound es un checkpoint cuantizado del modelo DeepSeek-V4-Flash, publicado por Intel AI (intel-ai) mediante la herramienta AutoRound de Intel Neural Compressor. El modelo aplica una cuantizacion mixta que combina NVFP4 E5M3 para los expertos enrutados y MXFP8 para el resto de capas lineales originalmente en FP8, manteniendo la precision de origen en los tensores de mayor rango. El resultado se exporta en formato compressed-tensors, listo para su carga directa en vLLM con el plugin de Intel.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 149.210.695.634 parametros totales, orientado a generacion de texto y razonamiento. Esta variante cuantizada es relevante porque reduce el peso del repositorio a 168,7 GB y permite servir el modelo en dos GPUs NVIDIA B200 con paralelismo tensorial de 2, manteniendo una recuperacion de rendimiento proxima al 100 % en la mayoria de benchmarks frente al modelo base sin cuantizar.

La cuantizacion emplea RTN (round-to-nearest) sin optimizacion ni datos de calibracion, lo que simplifica la reproducibilidad del proceso. El checkpoint hereda la licencia MIT del modelo base y esta pensado para despliegues en produccion que necesiten maximizar el throughput por GPU sin sacrificar de forma apreciable la calidad de las respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (deepseek_v4) |
| Parametros totales | 149.210.695.634 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la configuracion de servicio de ejemplo usa 8192 tokens; la evaluacion usa un limite de generacion de 131.072 tokens) |
| Tipos de cuantizacion | NVFP4 E5M3 (grupo 16) para expertos enrutados; MXFP8 (grupo 32) para capas lineales originalmente FP8; precision de origen para tensores de mayor rango |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato compressed-tensors |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4-Flash es un transformer con arquitectura Mixture of Experts, tal como indica la etiqueta `deepseek_v4` y la presencia de capas `ffn.experts` en la configuracion de cuantizacion. La capa `wo_a` corresponde a la proyeccion de salida de la atencion, y el modelo incluye un modulo `compressor` con pesos `wgate` y `wkv`, asi como un `indexer` con `weights_proj`, lo que sugiere mecanismos de compresion de contexto y seleccion de indices en la atencion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion tecnica de este checkpoint reside en la estrategia de cuantizacion mixta. Los expertos enrutados se cuantizan a NVFP4 E5M3 con tamano de grupo 16, lo que reduce el coste de almacenamiento y computo de la parte mas voluminosa del modelo. Las capas lineales que originalmente estaban en FP8 (incluidos los expertos compartidos y `wo_a`) se cuantizan a MXFP8 con grupo 32, y los tensores de mayor precision se mantienen en su formato original. El proceso usa RTN sin iteraciones de optimizacion ni datos de calibracion, y el checkpoint resultante se carga en vLLM mediante el plugin de Intel Neural Compressor, que enruta los expertos por FP4 Marlin con cuantizacion de activaciones E5M3 y convierte `wo_a` de MXFP8 a BF16 en tiempo de carga para inferencia en CUDA.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (thinking) habilitado por defecto en la configuracion de servicio de ejemplo.
- Razonamiento matematico de nivel competitivo, evidenciado por los resultados en AIME26, MATH-500 y GSM8K.
- Resolucion de preguntas de conocimiento general y cientifico (MMLU, MMLU-Pro, GPQA Diamond).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modo thinking permite cadenas de razonamiento largas, con un limite de generacion evaluado de 131.072 tokens.
- Capacidades multilingues: no disponible.
- Capacidades especiales: modo thinking configurable mediante `--default-chat-template-kwargs` con las claves `thinking` y `enable_thinking`; parser de razonamiento `deepseek_v4` integrado en vLLM.

## Casos de uso

- Razonamiento matematico asistido: el modelo obtiene 96,67 en AIME26 y 96,89 en GSM8K tras la cuantizacion, por lo que es adecuado para tutoria matematica, verificacion de demostraciones y generacion de problemas resueltos con cadenas de razonamiento largas.
- Generacion de codigo y analisis tecnico: aunque no se publican resultados de HumanEval en la informacion disponible, el rendimiento en MMLU-Pro (85,76) y GPQA Diamond (85,76) sugiere competencia en tareas tecnicas de nivel avanzado; puede integrarse en pipelines de revision de codigo o generacion de documentacion tecnica.
- Investigacion cientifica asistida: la puntuacion en GPQA Diamond (85,76, recuperacion del 98,16 % respecto al base) lo hace util para responder preguntas de fisica, quimica y biologia a nivel de posgrado, con la salvedad de que requiere verificacion humana.
- Despliegue en infraestructura limitada: al caber en dos GPUs B200 con paralelismo tensorial de 2 y usar cuantizacion NVFP4/MXFP8, permite servir un modelo de 149.000 millones de parametros en hardware de centro de datos sin necesidad de un cluster mayor.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como referencia reproducible para medir la perdida de calidad de NVFP4 E5M3 frente a FP8/BF16, gracias a que el proceso RTN no usa calibracion y es determinista.
- Servicio de chat con razonamiento extendido: la configuracion de vLLM con `--max-model-len 8192`, `--max-num-seqs 4` y chunked prefill permite atender conversaciones multi-turno con modo thinking en entornos de baja concurrencia.
- Prototipado de agentes con contexto largo: el limite de generacion de 131.072 tokens usado en la evaluacion habilita tareas de resumen de documentos extensos y razonamiento sobre corpus grandes, siempre que la memoria de la GPU lo permita.

## Benchmarks y rendimiento

Resultados publicados en la model card. La evaluacion se realizo con EvalScope, thinking habilitado y un limite de generacion de 131.072 tokens. PIQA y HellaSwag usan exactitud (acc); MMLU es la media aritmetica de las 57 materias; AIME26 usa 30 preguntas con 10 repeticiones; GPQA Diamond usa 198 preguntas con 5 repeticiones. La recuperacion (recovery) divide la puntuacion cuantizada entre la del modelo base.

| Benchmark | Modelo base | NVFP4 E5M3 mixto | Recuperacion |
|---|---:|---:|---:|
| AIME26 | 96,00 | 96,67 | 100,70 % |
| GPQA Diamond | 87,37 | 85,76 | 98,16 % |
| PIQA | 95,16 | 95,05 | 99,88 % |
| MMLU (media 57 materias) | 92,21 | 92,42 | 100,23 % |
| MMLU-Pro | 85,37 | 85,76 | 100,46 % |
| MATH-500 | 96,80 | 96,80 | 100,00 % |
| HellaSwag | 86,34 | 86,02 | 99,63 % |
| GSM8K | 96,74 | 96,89 | 100,16 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 168,7 GB en safetensors; con el plugin de vLLM y conversion de `wo_a` a BF16 en carga, se recomienda al menos 2 GPUs con 80 GB o mas cada una para el despliegue probado.
- GPUs recomendadas: el smoke test oficial se ejecuto en dos NVIDIA B200 con paralelismo tensorial de 2. No se documenta compatibilidad con A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU consumer: no disponible; el tamano del checkpoint (168,7 GB) y la necesidad de tensor parallelism de 2 hacen improbable su despliegue en GPUs de consumo.
- Opciones de despliegue: vLLM 0.33.0 con el plugin de Intel Neural Compressor (`benchmark/vllm-qdq-plugin`, revision probada `e6825b6`), PyTorch 2.14.0, Transformers 5.20.2, compressed-tensors 0.17.0 y FlashInfer 0.7.2.post1. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La configuracion de ejemplo usa `--max-num-seqs 4`, `--max-num-batched-tokens 4096`, `--gpu-memory-utilization 0.75` y `--block-size 256`, con CUDA graphs habilitados y FlashInfer autotune desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Flash-NVFP4-E5M3-Mixed-CT-AutoRound (este) | 149,2 mil millones | no disponible | NVFP4 E5M3 + MXFP8 mixto | MIT | Hugging Face, 109 descargas |
| DeepSeek-V4-Flash (base) | 149,2 mil millones | no disponible | FP8 / BF16 de origen | MIT | Hugging Face |
| DeepSeek-V4-Flash-NVFP4-Mixed-CT-AutoRound (referencia Intel) | 149,2 mil millones | no disponible | NVFP4 mixto | MIT | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de modelos alternativos de otros autores. El checkpoint de referencia de Intel (NVFP4-Mixed) se usa como punto de comparacion en la evaluacion de recuperacion de rendimiento.

## Limitaciones y advertencias

- Hereda las limitaciones del modelo base DeepSeek-V4-Flash, incluida la posibilidad de generar contenido inexacto o sesgado, segun la propia model card.
- La cuantizacion NVFP4 E5M3 introduce una perdida de rendimiento medible: la recuperacion cae al 98,16 % en GPQA Diamond y al 99,63 % en HellaSwag, aunque en la mayoria de benchmarks se mantiene por encima del 99,8 %.
- El proceso RTN sin calibracion no optimiza los pesos para un dataset concreto; puede haber degradacion adicional en dominios no cubiertos por los benchmarks publicados.
- La evaluacion se realizo con thinking habilitado y un limite de generacion de 131.072 tokens; el rendimiento en modo no-thinking no se documenta.
- El despliegue probado requiere dos GPUs B200 y el plugin especifico de Intel Neural Compressor; no se garantiza funcionamiento en otras configuraciones de hardware o versiones de vLLM.
- La licencia MIT permite uso comercial, pero el usuario debe verificar las condiciones del modelo base y citar el trabajo de AutoRound (arXiv:2309.05516) segun corresponda.
- No se dispone de informacion sobre sesgos especificos, idiomas soportados ni riesgos de alucinacion medidos para este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/intel-ai/DeepSeek-V4-Flash-NVFP4-E5M3-Mixed-CT-AutoRound
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- Checkpoint de referencia NVFP4-Mixed: https://huggingface.co/intel-ai/DeepSeek-V4-Flash-NVFP4-Mixed-CT-AutoRound
- AutoRound (GitHub): https://github.com/intel/auto-round
- Paper AutoRound (arXiv): https://arxiv.org/abs/2309.05516
- Intel Neural Compressor (plugin vLLM): https://github.com/intel/neural-compressor
